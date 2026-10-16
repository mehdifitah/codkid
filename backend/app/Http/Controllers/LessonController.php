<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Lesson;
use App\Models\User;
use App\Services\JourneyService;
use App\Services\LessonValidationService;
use Illuminate\Support\Facades\DB;

class LessonController extends Controller
{
    protected JourneyService $journeyService;
    protected LessonValidationService $validationService;

    public function __construct(JourneyService $journeyService, LessonValidationService $validationService)
    {
        $this->journeyService = $journeyService;
        $this->validationService = $validationService;
    }

    public function show(Request $request, $id)
    {
        $lesson = Lesson::with('level')->findOrFail($id);
        $user = $request->user();
        if ($user && $user->role === 'student') {
            $userAge = User::normalizeAgeGroup($user->age_group);
            $lessonAge = User::normalizeAgeGroup($lesson->age_group);
            if ($userAge && $lessonAge && $userAge !== $lessonAge) {
                abort(403, 'Unauthorized. This lesson is not available for your age group.');
            }

            if (!$this->journeyService->isLessonUnlocked($user, $lesson)) {
                abort(403, 'Unauthorized. This level is locked. Complete previous levels to unlock.');
            }
        }
        return response()->json($lesson);
    }

    public function complete(Request $request, $id)
    {
        $user = $request->user();
        if ($user->role !== 'student') {
            return response()->json(['message' => 'Only students can complete lessons'], 403);
        }

        $lesson = Lesson::with('level')->findOrFail($id);
        $userAge = User::normalizeAgeGroup($user->age_group);
        $lessonAge = User::normalizeAgeGroup($lesson->age_group);
        if ($userAge && $lessonAge && $userAge !== $lessonAge) {
            return response()->json(['message' => 'This lesson is not available for your age group'], 403);
        }

        if (!$this->journeyService->isLessonUnlocked($user, $lesson)) {
            return response()->json(['message' => 'This level is locked. Complete prerequisite levels first.'], 403);
        }

        // Validate server-side activity results (THINK quiz & TRY coding commands)
        $this->validationService->validateCompletion($lesson, $request->all());

        $progress = $this->journeyService->getOrCreateProgress($user);
        $completedIds = json_decode($progress->completed_lesson_ids, true) ?? [];
        $isNewlyCompleted = !in_array($id, $completedIds);

        if ($isNewlyCompleted) {
            $completedIds[] = (int) $id;
            DB::table('progress')->where('user_id', $user->id)->update([
                'completed_lessons' => count($completedIds),
                'completed_lesson_ids' => json_encode($completedIds),
                'xp' => ($progress->xp ?? 0) + 10,
                'updated_at' => now()
            ]);

            // Check achievements
            if (count($completedIds) == 1) {
                $ach = \App\Models\Achievement::where('name', 'First Step')->first();
                if ($ach) {
                    DB::table('user_achievements')->updateOrInsert(
                        ['user_id' => $user->id, 'achievement_id' => $ach->id],
                        ['updated_at' => now()]
                    );
                }
            }
        }

        // Recalculate journey state
        $journey = $this->journeyService->getStudentJourney($user);

        return response()->json([
            'message' => 'Lesson completed successfully!',
            'newly_completed' => $isNewlyCompleted,
            'journey' => [
                'completed_levels_count' => $journey['progress']['completed_levels_count'],
                'total_levels_count' => $journey['progress']['total_levels_count'],
                'percentage' => $journey['progress']['percentage'],
                'is_completed' => $journey['progress']['is_completed'],
                'current_level' => $journey['current_level'],
                'resume_url' => $journey['resume_target']['url'],
            ]
        ]);
    }
}
