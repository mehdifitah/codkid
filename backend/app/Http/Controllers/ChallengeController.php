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
        $request->validate([
            'blocks_used' => 'required|integer',
            'execution_steps' => 'required|integer',
            'success' => 'required|boolean',
            'score' => 'required|integer',
            'submitted_solution' => 'nullable|string',
        ]);

        $userId = $request->user()->id;

        $attempt = \App\Models\ChallengeAttempt::create([
            'user_id' => $userId,
            'challenge_id' => $id,
            'blocks_used' => $request->blocks_used,
            'execution_steps' => $request->execution_steps,
            'success' => $request->success,
            'score' => $request->score,
            'submitted_solution' => $request->submitted_solution,
        ]);

        $newAchievements = [];

        if ($request->success) {
            $progress = \Illuminate\Support\Facades\DB::table('progress')->where('user_id', $userId)->first();
            if ($progress) {
                \Illuminate\Support\Facades\DB::table('progress')->where('user_id', $userId)->update([
                    'completed_challenges' => $progress->completed_challenges + 1,
                    'xp' => $progress->xp + 50,
                    'updated_at' => now()
                ]);
            }

            // Phase 8: Calculate achievements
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
