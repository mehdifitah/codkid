<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Achievement;
use Illuminate\Support\Facades\DB;

class ProgressController extends Controller
{
    public function getProgress(Request $request)
    {
        $userId = $request->user()->id;
        $progress = DB::table('progress')->where('user_id', $userId)->first();
        if (!$progress && $request->user()->role === 'student') {
             DB::table('progress')->insert([
                 'user_id' => $userId,
                 'created_at' => now(),
                 'updated_at' => now(),
             ]);
             $progress = DB::table('progress')->where('user_id', $userId)->first();
        }
        
        if ($progress) {
            $progress->completed_lesson_ids = json_decode($progress->completed_lesson_ids, true) ?? [];
        }
        
        $ageGroup = \App\Models\User::normalizeAgeGroup($request->user()->age_group);
        $level = null;
        if ($progress && $progress->current_level_id) {
            $level = DB::table('levels')->where('id', $progress->current_level_id)->first();
            if ($level && $ageGroup && !empty($level->age_group)) {
                $lvlAge = \App\Models\User::normalizeAgeGroup($level->age_group);
                if ($lvlAge !== $ageGroup) {
                    $level = null;
                }
            }
        }
        if (!$level) {
            $query = DB::table('levels');
            if ($ageGroup) {
                $query->whereIn('age_group', [$ageGroup, $ageGroup . 's']);
            }
            $level = $query->orderBy('order')->first();
        }

        // Extra stats for Phase 8
        $totalAttempts = DB::table('challenge_attempts')->where('user_id', $userId)->count();
        $successfulAttempts = DB::table('challenge_attempts')->where('user_id', $userId)->where('success', true)->count();
        $challengesAttempted = DB::table('challenge_attempts')->where('user_id', $userId)->distinct()->count('challenge_id');
        $challengesCompleted = DB::table('challenge_attempts')->where('user_id', $userId)->where('success', true)->distinct()->count('challenge_id');
        
        $unlockedAchievements = DB::table('user_achievements')->where('user_id', $userId)->count();
             
        return response()->json([
            'progress' => $progress,
            'current_level' => $level,
            'stats' => [
                'total_attempts' => $totalAttempts,
                'successful_attempts' => $successfulAttempts,
                'challenges_attempted' => $challengesAttempted,
                'challenges_completed' => $challengesCompleted,
                'unlocked_achievements' => $unlockedAchievements
            ]
        ]);
    }

    public function getAchievements(Request $request)
    {
        $all = Achievement::all();
        $unlockedIds = DB::table('user_achievements')
            ->where('user_id', $request->user()->id)
            ->pluck('achievement_id')
            ->toArray();
            
        $achievements = $all->map(function($ach) use ($unlockedIds) {
            $ach->unlocked = in_array($ach->id, $unlockedIds);
            return $ach;
        });
        
        return response()->json($achievements);
    }
}
