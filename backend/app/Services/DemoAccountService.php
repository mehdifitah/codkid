<?php

namespace App\Services;

use App\Models\User;
use App\Models\Level;
use App\Models\Certificate;
use App\Models\Achievement;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Hash;

class DemoAccountService
{
    public const DEFAULT_EMAIL = 'demo.kid@codekid.test';
    public const DEFAULT_PASSWORD = 'DemoGraduation2026!';

    /**
     * Create or re-initialize the dedicated presentation demo student account.
     */
    public function setupDemoUser(string $email = self::DEFAULT_EMAIL, string $password = self::DEFAULT_PASSWORD): User
    {
        $cleanEmail = strtolower(trim($email));

        $user = User::whereRaw('LOWER(email) = ?', [$cleanEmail])->first();

        if ($user) {
            $user->update([
                'name' => 'Demo Student',
                'role' => 'student',
                'age_group' => 'kid',
                'is_demo' => true,
                'password' => Hash::make($password),
            ]);
        } else {
            $user = User::create([
                'name' => 'Demo Student',
                'email' => $cleanEmail,
                'password' => Hash::make($password),
                'role' => 'student',
                'age_group' => 'kid',
                'is_demo' => true,
            ]);
        }

        // Ensure child profile exists
        DB::table('child_profiles')->updateOrInsert(
            ['user_id' => $user->id],
            [
                'avatar' => 'ninja.png',
                'age' => 8,
                'updated_at' => now(),
            ]
        );

        // Put account in pre-graduation capstone state (11/12 levels completed)
        $this->resetDemoState($user);

        return $user;
    }

    /**
     * Atomically reset the demo student account back to the 11-level completed state.
     * Only works on verified demo users.
     */
    public function resetDemoState(User $user): bool
    {
        if (!$user->isDemo()) {
            return false;
        }

        // Fetch Kid track levels ordered by curriculum sequence
        $levels = Level::whereIn('age_group', ['kid', 'kids'])
            ->orderBy('order')
            ->with(['lessons' => function ($q) {
                $q->whereIn('age_group', ['kid', 'kids'])->orderBy('order');
            }])
            ->get();

        $completedLevelIds = [];
        $completedLessonIds = [];
        $capstoneLevelId = null;

        // If 12 levels exist, levels 1..11 are marked completed; level 12 is current/unlocked
        $totalLevels = $levels->count();
        foreach ($levels as $index => $level) {
            $isFinalLevel = ($level->order >= $totalLevels || $index === ($totalLevels - 1));

            if (!$isFinalLevel) {
                $completedLevelIds[] = $level->id;
                foreach ($level->lessons as $lesson) {
                    $completedLessonIds[] = $lesson->id;
                }
            } else {
                $capstoneLevelId = $level->id;
            }
        }

        if (!$capstoneLevelId && $levels->isNotEmpty()) {
            $capstoneLevelId = $levels->last()->id;
        }

        $completedLessonsCount = count($completedLessonIds);
        $calculatedXp = $completedLessonsCount * 10; // 110 XP for 11 completed lessons

        // Atomically update progress record
        DB::table('progress')->updateOrInsert(
            ['user_id' => $user->id],
            [
                'current_level_id' => $capstoneLevelId ?? 12,
                'xp' => $calculatedXp,
                'completed_lessons' => $completedLessonsCount,
                'completed_challenges' => 0,
                'completed_lesson_ids' => json_encode(array_values($completedLessonIds)),
                'completed_level_ids' => json_encode(array_values($completedLevelIds)),
                'journey_completed' => 0,
                'journey_completed_at' => null,
                'updated_at' => now(),
            ]
        );

        // Pre-issue the official demonstration certificate so it is immediately available for the graduation presentation
        Certificate::where('user_id', $user->id)->delete();
        app(CertificateService::class)->issueCertificate($user);

        // Reset achievements: grant 'First Step' (since lessons 1-11 are completed), clear others
        DB::table('user_achievements')->where('user_id', $user->id)->delete();
        $firstStep = Achievement::where('name', 'First Step')->first();
        if ($firstStep) {
            DB::table('user_achievements')->insert([
                'user_id' => $user->id,
                'achievement_id' => $firstStep->id,
                'created_at' => now(),
                'updated_at' => now(),
            ]);
        }

        return true;
    }
}
