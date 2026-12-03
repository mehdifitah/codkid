<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Challenge;

class ChallengeController extends Controller
{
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
            'success' => 'required|boolean',
            'score' => 'required|integer|min:0',
            'submitted_solution' => 'nullable|string',
        ]);

        $userId = $request->user()->id;
        $isSuccess = (bool)$request->success;

        // Server-side validation: solution cannot be empty for successful completion
        if ($isSuccess && empty(trim($request->submitted_solution ?? ''))) {
            return response()->json([
                'message' => 'Cannot mark challenge successful with an empty solution.'
            ], 422);
        }

        // Server-side constraint check: verify max blocks if specified on challenge
        if ($challenge->max_blocks && $request->blocks_used > $challenge->max_blocks) {
            $isSuccess = false;
        }

        $attempt = \App\Models\ChallengeAttempt::create([
            'user_id' => $userId,
            'challenge_id' => $id,
            'blocks_used' => $request->blocks_used,
            'execution_steps' => $request->execution_steps,
            'success' => $isSuccess,
            'score' => $isSuccess ? $request->score : 0,
            'submitted_solution' => $request->submitted_solution,
        ]);

        $newAchievements = [];
        $xpAwarded = 0;

        if ($isSuccess) {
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

            // Phase 8: Calculate achievements based on distinct completed challenges
            $completedCount = \Illuminate\Support\Facades\DB::table('challenge_attempts')
                ->where('user_id', $userId)
                ->where('success', true)
                ->distinct('challenge_id')
                ->count('challenge_id');

            // 1. First Step
            if ($completedCount == 1) {
                $this->awardAchievement($userId, 'First Step', $newAchievements);
            }

            // 4. Problem Solver
            if ($completedCount >= 10) {
                $this->awardAchievement($userId, 'Problem Solver', $newAchievements);
            }

            $solution = $request->submitted_solution ?? '';
            
            // 2. Logic Thinker
            if (str_contains($solution, 'codekid_if')) {
                $this->awardAchievement($userId, 'Logic Thinker', $newAchievements);
            }

            // 3. Loop Expert
            if (str_contains($solution, 'codekid_repeat')) {
                $this->awardAchievement($userId, 'Loop Expert', $newAchievements);
            }
        }

        $response = $attempt->toArray();
        $response['xp_awarded'] = $xpAwarded;
        $response['new_achievements'] = $newAchievements;

        return response()->json($response, 201);
    }

    private function awardAchievement($userId, $achievementName, &$newAchievements) {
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
