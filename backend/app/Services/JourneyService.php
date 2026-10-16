<?php

namespace App\Services;

use App\Models\User;
use App\Models\Level;
use App\Models\Lesson;
use App\Models\Certificate;
use Illuminate\Support\Facades\DB;

class JourneyService
{
    public function getStudentJourney(User $user): array
    {
        $ageGroup = User::normalizeAgeGroup($user->age_group) ?? 'kid';
        $progress = $this->getOrCreateProgress($user);

        $completedLessonIds = json_decode($progress->completed_lesson_ids, true) ?? [];
        $levels = Level::whereIn('age_group', [$ageGroup, $ageGroup . 's'])
            ->orderBy('order')
            ->with(['lessons' => function($q) use ($ageGroup) {
                $q->whereIn('age_group', [$ageGroup, $ageGroup . 's'])->orderBy('order');
            }])
            ->get();

        $totalLevels = $levels->count();
        $completedLevelIds = [];
        $levelsData = [];
        $prevLevelCompleted = true;
        $currentLevel = null;
        $resumeLessonId = null;
        $resumeLevelId = null;

        foreach ($levels as $level) {
            $lessonIds = $level->lessons->pluck('id')->toArray();
            $levelLessonsCount = count($lessonIds);
            $completedInLevel = array_intersect($lessonIds, $completedLessonIds);
            $isLevelCompleted = $levelLessonsCount > 0 && count($completedInLevel) === $levelLessonsCount;

            if ($isLevelCompleted) {
                $completedLevelIds[] = $level->id;
            }

            $isUnlocked = $prevLevelCompleted;
            $isCurrent = false;

            if ($isUnlocked && !$isLevelCompleted && !$currentLevel) {
                $isCurrent = true;
                $currentLevel = $level;

                // Find first uncompleted lesson in this level
                foreach ($level->lessons as $l) {
                    if (!in_array($l->id, $completedLessonIds)) {
                        $resumeLessonId = $l->id;
                        $resumeLevelId = $level->id;
                        break;
                    }
                }
            }

            $levelsData[] = [
                'id' => $level->id,
                'order' => $level->order,
                'name' => $level->name,
                'description' => $level->description,
                'difficulty' => $level->difficulty,
                'is_unlocked' => $isUnlocked,
                'is_completed' => $isLevelCompleted,
                'is_current' => $isCurrent,
                'lessons_count' => $levelLessonsCount,
                'completed_lessons_count' => count($completedInLevel),
                'lessons' => $level->lessons->map(function($les) use ($completedLessonIds) {
                    return [
                        'id' => $les->id,
                        'title' => $les->title,
                        'order' => $les->order,
                        'description' => $les->description,
                        'is_completed' => in_array($les->id, $completedLessonIds),
                    ];
                }),
            ];

            $prevLevelCompleted = $isLevelCompleted;
        }

        $completedLevelsCount = count($completedLevelIds);
        $isJourneyCompleted = $totalLevels > 0 && $completedLevelsCount === $totalLevels;

        if (!$currentLevel && $levels->isNotEmpty()) {
            // All completed or none completed
            $currentLevel = $isJourneyCompleted ? $levels->last() : $levels->first();
            if (!$resumeLessonId && $currentLevel && $currentLevel->lessons->isNotEmpty()) {
                $resumeLessonId = $currentLevel->lessons->first()->id;
                $resumeLevelId = $currentLevel->id;
            }
        }

        // Persist level progress and completion
        $progressUpdate = [
            'completed_level_ids' => json_encode($completedLevelIds),
            'completed_lessons' => count($completedLessonIds),
            'current_level_id' => $currentLevel ? $currentLevel->id : null,
            'journey_completed' => $isJourneyCompleted,
            'updated_at' => now(),
        ];
        if ($isJourneyCompleted && empty($progress->journey_completed_at)) {
            $progressUpdate['journey_completed_at'] = now();
        }
        DB::table('progress')->where('id', $progress->id)->update($progressUpdate);

        $certificate = Certificate::where('user_id', $user->id)
            ->where('learning_path', $ageGroup)
            ->first();

        $profile = DB::table('child_profiles')->where('user_id', $user->id)->first();
        $achievements = DB::table('user_achievements')
            ->join('achievements', 'user_achievements.achievement_id', '=', 'achievements.id')
            ->where('user_achievements.user_id', $user->id)
            ->select('achievements.*')
            ->get();

        $percentage = $totalLevels > 0 ? (int) round(($completedLevelsCount / $totalLevels) * 100) : 0;

        return [
            'student' => [
                'id' => $user->id,
                'name' => $user->name,
                'email' => $user->email,
                'age_group' => $ageGroup,
                'age' => $profile ? $profile->age : null,
                'avatar' => $profile ? $profile->avatar : 'default.png',
                'xp' => $progress->xp ?? 0,
            ],
            'path_info' => [
                'age_group' => $ageGroup,
                'title' => $ageGroup === 'teen' 
                    ? 'Teen Track: Advanced Programming & Computational Logic'
                    : 'Kid Track: Foundations of Computer Science & Visual Coding',
                'age_range' => $ageGroup === 'teen' ? 'Ages 11–14' : 'Ages 7–10',
                'total_levels' => $totalLevels,
                'expected_duration' => $ageGroup === 'teen' ? '16 Levels · 16 Modules' : '12 Levels · 12 Modules',
            ],
            'progress' => [
                'completed_levels_count' => $completedLevelsCount,
                'total_levels_count' => $totalLevels,
                'percentage' => $percentage,
                'completed_lessons_count' => count($completedLessonIds),
                'xp' => $progress->xp ?? 0,
                'is_completed' => $isJourneyCompleted,
                'completed_at' => $progress->journey_completed_at,
            ],
            'current_level' => $currentLevel ? [
                'id' => $currentLevel->id,
                'order' => $currentLevel->order,
                'name' => $currentLevel->name,
                'description' => $currentLevel->description,
                'difficulty' => $currentLevel->difficulty,
            ] : null,
            'resume_target' => [
                'level_id' => $resumeLevelId,
                'lesson_id' => $resumeLessonId,
                'url' => ($resumeLevelId && $resumeLessonId) ? "/learn/{$resumeLevelId}/lesson/{$resumeLessonId}" : "/learn",
            ],
            'levels' => $levelsData,
            'achievements' => $achievements,
            'certificate' => $certificate,
        ];
    }

    public function isLevelUnlocked(User $user, Level $level): bool
    {
        $ageGroup = User::normalizeAgeGroup($user->age_group) ?? 'kid';
        $levelAge = User::normalizeAgeGroup($level->age_group);
        if ($levelAge && $levelAge !== $ageGroup) {
            return false;
        }

        if ($level->order == 1) {
            return true;
        }

        $progress = $this->getOrCreateProgress($user);
        $completedLessonIds = json_decode($progress->completed_lesson_ids, true) ?? [];

        // Check if previous level is completed
        $prevLevel = Level::whereIn('age_group', [$ageGroup, $ageGroup . 's'])
            ->where('order', $level->order - 1)
            ->with(['lessons' => function($q) use ($ageGroup) {
                $q->whereIn('age_group', [$ageGroup, $ageGroup . 's']);
            }])
            ->first();

        if (!$prevLevel) {
            return true;
        }

        $prevLessonIds = $prevLevel->lessons->pluck('id')->toArray();
        if (empty($prevLessonIds)) {
            return true;
        }

        return count(array_intersect($prevLessonIds, $completedLessonIds)) === count($prevLessonIds);
    }

    public function isLessonUnlocked(User $user, Lesson $lesson): bool
    {
        $level = $lesson->level ?: Level::find($lesson->level_id);
        if (!$level) {
            return false;
        }
        return $this->isLevelUnlocked($user, $level);
    }

    public function getOrCreateProgress(User $user)
    {
        $progress = DB::table('progress')->where('user_id', $user->id)->first();
        if (!$progress) {
            DB::table('progress')->insert([
                'user_id' => $user->id,
                'xp' => 0,
                'completed_lessons' => 0,
                'completed_challenges' => 0,
                'completed_lesson_ids' => json_encode([]),
                'completed_level_ids' => json_encode([]),
                'journey_completed' => false,
                'created_at' => now(),
                'updated_at' => now(),
            ]);
            $progress = DB::table('progress')->where('user_id', $user->id)->first();
        }
        return $progress;
    }
}
