<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;
use App\Models\User;

class CodeGameController extends Controller
{
    public function getProgress(Request $request, $game_key)
    {
        $progress = DB::table('code_game_progress')
            ->where('user_id', $request->user()->id)
            ->where('game_key', $game_key)
            ->get();

        return response()->json([
            'progress' => $progress
        ]);
    }

    public function completeLevel(Request $request, $game_key, $level_id)
    {
        $request->validate([
            'command_count' => 'required|integer|min:1',
        ]);

        $levelId = (int)$level_id;
        if ($levelId < 1 || $levelId > 5) {
            return response()->json(['error' => 'Invalid level identifier.'], 400);
        }

        // Authoritative server-side level definitions to prevent client payload manipulation
        $authoritativeTargets = [
            'cube-counter' => [
                1 => 1,
                2 => 3,
                3 => 1,
                4 => 4,
                5 => 0,
            ],
            'loop-runner' => [
                1 => 1,
                2 => 3,
                3 => 2,
                4 => 3,
                5 => 4,
            ]
        ];

        if ($game_key === 'cube-counter') {
            $request->validate([
                'final_x' => 'required|integer',
            ]);
            $expectedTarget = $authoritativeTargets['cube-counter'][$levelId] ?? null;
            if ($expectedTarget === null || (int)$request->final_x !== $expectedTarget) {
                return response()->json(['error' => 'Level not solved correctly. Expected target state mismatch.'], 400);
            }
        } elseif ($game_key === 'loop-runner') {
            $request->validate([
                'items_collected' => 'required|integer|min:0',
                'reached_target' => 'required|boolean',
            ]);
            $requiredItems = $authoritativeTargets['loop-runner'][$levelId] ?? 1;
            if ((int)$request->items_collected < $requiredItems || !$request->reached_target) {
                return response()->json(['error' => 'Level not solved correctly. Required items not collected or target not reached.'], 400);
            }
        } elseif ($game_key === 'if-gate') {
            $request->validate([
                'reached_target' => 'required|boolean',
                'hit_trap' => 'required|boolean',
            ]);
            if (!$request->reached_target || $request->hit_trap) {
                return response()->json(['error' => 'Level not solved correctly. Trap triggered or goal not reached.'], 400);
            }
        } else {
            return response()->json(['error' => 'Unknown game key specified.'], 400);
        }

        $userId = $request->user()->id;

        $existing = DB::table('code_game_progress')
            ->where('user_id', $userId)
            ->where('game_key', $game_key)
            ->where('level_id', $level_id)
            ->first();

        if ($existing) {
            if ($request->command_count < $existing->best_command_count || is_null($existing->best_command_count)) {
                DB::table('code_game_progress')
                    ->where('id', $existing->id)
                    ->update([
                        'best_command_count' => $request->command_count,
                        'completed_at' => now(),
                    ]);
            }
        } else {
            DB::table('code_game_progress')->insert([
                'user_id' => $userId,
                'game_key' => $game_key,
                'level_id' => $level_id,
                'completed' => true,
                'best_command_count' => $request->command_count,
                'completed_at' => now(),
                'created_at' => now(),
                'updated_at' => now(),
            ]);
        }

        $this->checkAchievements($request->user(), $game_key);

        return response()->json(['success' => true]);
    }

    private function checkAchievements($user, $game_key)
    {
        $completedCount = DB::table('code_game_progress')
            ->where('user_id', $user->id)
            ->where('game_key', $game_key)
            ->where('completed', true)
            ->count();

        // 5 levels for each game
        if ($completedCount >= 5) {
            $achievementName = '';
            if ($game_key === 'cube-counter') {
                $achievementName = 'Variable Explorer';
            } elseif ($game_key === 'loop-runner') {
                $achievementName = 'Loop Expert';
            } elseif ($game_key === 'if-gate') {
                $achievementName = 'Logic Thinker';
            }

            if ($achievementName) {
                $achievement = DB::table('achievements')->where('name', $achievementName)->first();
                
                if (!$achievement) {
                    $achievementId = DB::table('achievements')->insertGetId([
                        'name' => $achievementName,
                        'description' => "Complete all $game_key levels.",
                        'icon' => 'explore',
                        'points' => 50,
                        'created_at' => now(),
                        'updated_at' => now(),
                    ]);
                    $achievement = DB::table('achievements')->where('id', $achievementId)->first();
                }

                $userHasAchievement = DB::table('user_achievements')
                    ->where('user_id', $user->id)
                    ->where('achievement_id', $achievement->id)
                    ->exists();

                if (!$userHasAchievement) {
                    DB::table('user_achievements')->insert([
                        'user_id' => $user->id,
                        'achievement_id' => $achievement->id,
                        'unlocked_at' => now(),
                        'created_at' => now(),
                        'updated_at' => now(),
                    ]);
                }
            }
        }
    }
}
