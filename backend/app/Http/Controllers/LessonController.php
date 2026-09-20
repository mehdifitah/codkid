<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Lesson;

class LessonController extends Controller
{
    public function show($id)
    {
        return response()->json(Lesson::with('level')->findOrFail($id));
    }

    public function complete(Request $request, $id)
    {
        $user = $request->user();
        if ($user->role !== 'student') {
            return response()->json(['message' => 'Only students can complete lessons'], 403);
        }

        $progress = \DB::table('progress')->where('user_id', $user->id)->first();
        if ($progress) {
            $completedIds = json_decode($progress->completed_lesson_ids, true) ?? [];
            if (!in_array($id, $completedIds)) {
                $completedIds[] = $id;
                \DB::table('progress')->where('user_id', $user->id)->update([
                    'completed_lessons' => count($completedIds),
                    'completed_lesson_ids' => json_encode($completedIds),
                    'xp' => $progress->xp + 10,
                    'updated_at' => now()
                ]);

                // Check achievements
                if (count($completedIds) == 1) {
                    $ach = \App\Models\Achievement::where('name', 'First Step')->first();
                    if ($ach) {
                        \DB::table('user_achievements')->updateOrInsert(
                            ['user_id' => $user->id, 'achievement_id' => $ach->id],
                            ['unlocked_at' => now()]
                        );
                    }
                }
            }
        }
        
        return response()->json(['message' => 'Lesson completed successfully!']);
    }
}
