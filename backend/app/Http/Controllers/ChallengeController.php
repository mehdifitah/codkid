<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Challenge;
use App\Services\LessonValidationService;

class ChallengeController extends Controller
{
    private const MISSION_OBSTACLES = [
        1 => [['x' => 0, 'y' => 1], ['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 3, 'y' => 1], ['x' => 4, 'y' => 1]],
        2 => [['x' => 0, 'y' => 1], ['x' => 1, 'y' => 2], ['x' => 3, 'y' => 0], ['x' => 3, 'y' => 1]],
        3 => [['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 3, 'y' => 1], ['x' => 2, 'y' => 2]],
        4 => [['x' => 1, 'y' => 0], ['x' => 2, 'y' => 1], ['x' => 1, 'y' => 2], ['x' => 3, 'y' => 2]],
        5 => [['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 3, 'y' => 1], ['x' => 4, 'y' => 1], ['x' => 5, 'y' => 1]],
        6 => [['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 1, 'y' => 2], ['x' => 2, 'y' => 2], ['x' => 3, 'y' => 3]],
        7 => [['x' => 2, 'y' => 1], ['x' => 3, 'y' => 1], ['x' => 4, 'y' => 1], ['x' => 1, 'y' => 3], ['x' => 2, 'y' => 3]],
        8 => [['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 3, 'y' => 2], ['x' => 1, 'y' => 3]],
        9 => [['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 3, 'y' => 1], ['x' => 2, 'y' => 3], ['x' => 3, 'y' => 3], ['x' => 4, 'y' => 2]],
        10 => [['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 3, 'y' => 1], ['x' => 4, 'y' => 1], ['x' => 5, 'y' => 1], ['x' => 6, 'y' => 1]],
        11 => [['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 3, 'y' => 1], ['x' => 4, 'y' => 1], ['x' => 2, 'y' => 3], ['x' => 3, 'y' => 3], ['x' => 4, 'y' => 3], ['x' => 5, 'y' => 3], ['x' => 1, 'y' => 4]],
        12 => [['x' => 1, 'y' => 1], ['x' => 2, 'y' => 1], ['x' => 3, 'y' => 1], ['x' => 5, 'y' => 1], ['x' => 2, 'y' => 3], ['x' => 3, 'y' => 3], ['x' => 4, 'y' => 3], ['x' => 5, 'y' => 3], ['x' => 6, 'y' => 3], ['x' => 1, 'y' => 4]],
    ];

    public function index()
    {
        return response()->json(Challenge::with('level')->get());
    }

    public function show($id)
    {
        return response()->json(Challenge::with('level')->findOrFail($id));
    }

    public function submitAttempt(Request $request, $id)
    {
        $challenge = Challenge::findOrFail($id);

        $request->validate([
            'blocks_used' => 'required|integer|min:1',
            'execution_steps' => 'required|integer|min:1',
            'success' => 'nullable|boolean',
            'score' => 'nullable|integer|min:0|max:100',
            'submitted_solution' => 'nullable|string',
            'commands' => 'nullable|array',
        ]);

        $userId = $request->user()->id;

        // Extract executable command AST from either `commands` array or JSON `submitted_solution`
        $commands = $request->input('commands');
        if (!is_array($commands) && is_string($request->submitted_solution)) {
            $decoded = json_decode($request->submitted_solution, true);
            if (is_array($decoded)) {
                $commands = $decoded;
            }
        }

        if (empty($commands) || !is_array($commands)) {
            return response()->json([
                'message' => 'A valid executable command sequence is required to verify this challenge.'
            ], 422);
        }

        // Authoritative server-side simulation (NEVER trust client-reported `success`)
        $world = $this->buildAuthoritativeWorld($challenge);
        $simulation = app(LessonValidationService::class)->simulateCommands($world, $commands);
        $isSuccess = (bool) ($simulation['success'] ?? false);

        // Enforce max_blocks constraint on the server
        $serverCommandCount = $this->countCommands($commands);
        $effectiveBlocks = max((int) $request->blocks_used, $serverCommandCount);
        if ($challenge->max_blocks && $effectiveBlocks > $challenge->max_blocks) {
            $isSuccess = false;
        }

        $storedSolution = $request->submitted_solution
            ? json_encode(['raw' => $request->submitted_solution, 'commands' => $commands])
            : json_encode($commands);

        $attempt = \App\Models\ChallengeAttempt::create([
            'user_id' => $userId,
            'challenge_id' => $id,
            'blocks_used' => $effectiveBlocks,
            'execution_steps' => (int) $request->execution_steps,
            'success' => $isSuccess,
            'score' => $isSuccess ? 100 : 0,
            'submitted_solution' => $storedSolution,
            'execution_result' => json_encode($simulation),
        ]);

        if (!$isSuccess) {
            return response()->json([
                'message' => $simulation['error'] ?? 'Submitted solution did not satisfy challenge constraints.',
                'success' => false,
                'xp_awarded' => 0,
                'attempt' => $attempt,
            ], 422);
        }

        $newAchievements = [];
        $xpAwarded = 0;

        // Check if the student has ALREADY successfully completed this challenge previously
        $alreadySolved = \Illuminate\Support\Facades\DB::table('challenge_attempts')
            ->where('user_id', $userId)
            ->where('challenge_id', $id)
            ->where('success', true)
            ->where('id', '!=', $attempt->id)
            ->exists();

        // ONLY award XP and increment count on the FIRST successful completion (prevents XP duplication)
        if (!$alreadySolved) {
            $xpAwarded = 50;
            $progress = \Illuminate\Support\Facades\DB::table('progress')->where('user_id', $userId)->first();
            if ($progress) {
                \Illuminate\Support\Facades\DB::table('progress')->where('user_id', $userId)->update([
                    'completed_challenges' => $progress->completed_challenges + 1,
                    'xp' => $progress->xp + 50,
                    'updated_at' => now()
                ]);
            }
        }

        // Calculate achievements based on distinct completed challenges
        $completedCount = \Illuminate\Support\Facades\DB::table('challenge_attempts')
            ->where('user_id', $userId)
            ->where('success', true)
            ->distinct('challenge_id')
            ->count('challenge_id');

        if ($completedCount == 1) {
            $this->awardAchievement($userId, 'First Step', $newAchievements);
        }

        if ($completedCount >= 10) {
            $this->awardAchievement($userId, 'Problem Solver', $newAchievements);
        }

        $serializedCmds = json_encode($commands);
        if (str_contains($serializedCmds, 'IF_CLEAR') || str_contains($serializedCmds, '"IF"')) {
            $this->awardAchievement($userId, 'Logic Thinker', $newAchievements);
        }
        if (str_contains($serializedCmds, 'REPEAT')) {
            $this->awardAchievement($userId, 'Loop Expert', $newAchievements);
        }

        $response = $attempt->toArray();
        $response['xp_awarded'] = $xpAwarded;
        $response['new_achievements'] = $newAchievements;

        return response()->json($response, 201);
    }

    private function buildAuthoritativeWorld(Challenge $challenge): array
    {
        $init = is_string($challenge->initial_world)
            ? (json_decode($challenge->initial_world, true) ?: [])
            : (is_array($challenge->initial_world) ? $challenge->initial_world : []);

        $goal = is_string($challenge->goal)
            ? (json_decode($challenge->goal, true) ?: [])
            : (is_array($challenge->goal) ? $challenge->goal : []);

        $startX = (int) ($init['x'] ?? 0);
        $startY = (int) ($init['y'] ?? 0);
        $startDir = strtoupper($init['dir'] ?? $init['playerStartDirection'] ?? 'EAST');
        $targetX = (int) ($goal['x'] ?? 3);
        $targetY = (int) ($goal['y'] ?? 0);

        $width = max((int) ($init['width'] ?? 6), $startX + 2, $targetX + 1);
        $height = max((int) ($init['height'] ?? 5), $startY + 2, $targetY + 1);

        $rawObstacles = is_array($init['obstacles'] ?? null)
            ? $init['obstacles']
            : (self::MISSION_OBSTACLES[(int) $challenge->id] ?? []);

        $safeObstacles = array_values(array_filter($rawObstacles, function ($o) use ($width, $height, $startX, $startY, $targetX, $targetY) {
            $ox = (int) ($o['x'] ?? -1);
            $oy = (int) ($o['y'] ?? -1);
            return $ox >= 0 && $ox < $width
                && $oy >= 0 && $oy < $height
                && !($ox === $startX && $oy === $startY)
                && !($ox === $targetX && $oy === $targetY);
        }));

        return [
            'width' => $width,
            'height' => $height,
            'playerStart' => ['x' => $startX, 'y' => $startY],
            'playerStartDirection' => $startDir,
            'target' => ['x' => $targetX, 'y' => $targetY],
            'obstacles' => $safeObstacles,
        ];
    }

    private function countCommands(array $commands): int
    {
        $count = 0;
        foreach ($commands as $cmd) {
            if (!is_array($cmd)) continue;
            $count++;
            if (!empty($cmd['body']) && is_array($cmd['body'])) {
                $count += $this->countCommands($cmd['body']);
            }
            if (!empty($cmd['elseBody']) && is_array($cmd['elseBody'])) {
                $count += $this->countCommands($cmd['elseBody']);
            }
        }
        return max(1, $count);
    }

    private function awardAchievement($userId, $achievementName, &$newAchievements)
    {
        $ach = \Illuminate\Support\Facades\DB::table('achievements')->where('name', $achievementName)->first();
        if ($ach) {
            $exists = \Illuminate\Support\Facades\DB::table('user_achievements')
                ->where('user_id', $userId)
                ->where('achievement_id', $ach->id)
                ->exists();
            if (!$exists) {
                \Illuminate\Support\Facades\DB::table('user_achievements')->insert([
                    'user_id' => $userId,
                    'achievement_id' => $ach->id,
                    'created_at' => now(),
                    'updated_at' => now()
                ]);
                $newAchievements[] = $ach;
            }
        }
    }
}
