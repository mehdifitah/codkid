<?php

namespace App\Services;

use App\Models\User;
use App\Models\Level;
use App\Models\Certificate;
use App\Models\Achievement;
use App\Models\Challenge;
use App\Models\Project;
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

        // Put account in 100% completed graduation state (all levels, lessons, challenges, games, projects & certificate)
        $this->resetDemoState($user);

        return $user;
    }

    /**
     * Atomically reset the demo student account to the 100% completed state:
     * all Kid levels/lessons, all challenges, all code games, all 4 project types,
     * all achievements, and the official graduation certificate.
     * Only works on verified demo users.
     */
    public function resetDemoState(User $user): bool
    {
        if (!$user->isDemo()) {
            return false;
        }

        // 1. Complete ALL Kid track levels and lessons (12/12)
        $levels = Level::whereIn('age_group', ['kid', 'kids'])
            ->orderBy('order')
            ->with(['lessons' => function ($q) {
                $q->whereIn('age_group', ['kid', 'kids'])->orderBy('order');
            }])
            ->get();

        $completedLevelIds = [];
        $completedLessonIds = [];
        $lastLevelId = null;

        foreach ($levels as $level) {
            $completedLevelIds[] = $level->id;
            $lastLevelId = $level->id;
            foreach ($level->lessons as $lesson) {
                $completedLessonIds[] = $lesson->id;
            }
        }

        // 2. Complete ALL Coding Challenges
        DB::table('challenge_attempts')->where('user_id', $user->id)->delete();
        $challenges = Challenge::all();
        $now = now();
        foreach ($challenges as $challenge) {
            DB::table('challenge_attempts')->insert([
                'user_id' => $user->id,
                'challenge_id' => $challenge->id,
                'submitted_solution' => json_encode(['code' => 'repeat(3) { move(); }', 'completed_by' => 'demo']),
                'blocks_used' => max(1, min(3, (int) ($challenge->max_blocks ?? 3))),
                'execution_steps' => 5,
                'success' => true,
                'score' => 100,
                'execution_result' => json_encode(['status' => 'SUCCESS']),
                'created_at' => $now,
                'updated_at' => $now,
            ]);
        }

        $completedLessonsCount = count($completedLessonIds);
        $completedChallengesCount = $challenges->count();
        $calculatedXp = ($completedLessonsCount * 20) + ($completedChallengesCount * 50);

        // 3. Atomically update progress record to 100% complete
        DB::table('progress')->updateOrInsert(
            ['user_id' => $user->id],
            [
                'current_level_id' => $lastLevelId ?? 12,
                'xp' => $calculatedXp,
                'completed_lessons' => $completedLessonsCount,
                'completed_challenges' => $completedChallengesCount,
                'completed_lesson_ids' => json_encode(array_values($completedLessonIds)),
                'completed_level_ids' => json_encode(array_values($completedLevelIds)),
                'journey_completed' => 1,
                'journey_completed_at' => $now,
                'updated_at' => $now,
            ]
        );

        // 4. Complete ALL 3 Code Games (all 5 levels each = 15/15)
        DB::table('code_game_progress')->where('user_id', $user->id)->delete();
        foreach (['cube-counter', 'loop-runner', 'if-gate'] as $gameKey) {
            for ($lvl = 1; $lvl <= 5; $lvl++) {
                DB::table('code_game_progress')->insert([
                    'user_id' => $user->id,
                    'game_key' => $gameKey,
                    'level_id' => $lvl,
                    'completed' => true,
                    'best_command_count' => max(1, $lvl),
                    'completed_at' => $now,
                    'created_at' => $now,
                    'updated_at' => $now,
                ]);
            }
        }

        // 5. Create ALL 4 completed showcase projects (Maze, Story, Drawing, Blank Canvas)
        Project::where('user_id', $user->id)->delete();
        $demoProjects = [
            [
                'title' => 'Graduation Maze Adventure',
                'description' => 'Completed maze navigation game using loops and turns',
                'project_type' => 'maze',
                'blocks_data' => json_encode([
                    'text_code' => "repeat(3) {\n  move();\n}\n",
                    'codingMode' => 'text',
                ]),
            ],
            [
                'title' => 'Robo Space Odyssey Story',
                'description' => 'Completed interactive story with scenes and dialogue',
                'project_type' => 'story',
                'blocks_data' => json_encode([
                    'text_code' => "changeScene(\"space\");\nshow(\"robot\");\nsay(\"robot\", \"Mission accomplished!\");\n",
                    'codingMode' => 'text',
                ]),
            ],
            [
                'title' => 'Geometric Star Drawing',
                'description' => 'Completed turtle drawing studio project',
                'project_type' => 'drawing',
                'blocks_data' => json_encode([
                    'text_code' => "penDown();\nrepeat(4) {\n  move(80);\n  turnRight(90);\n}\npenUp();\n",
                    'codingMode' => 'text',
                ]),
            ],
            [
                'title' => 'CodeKid Arcade Sandbox',
                'description' => 'Completed blank canvas world with hero movement and score',
                'project_type' => 'free',
                'blocks_data' => json_encode([
                    'text_code' => "int score = 100;\nshowScore(score);\nprint(\"All CodeKid projects completed!\");\n",
                    'codingMode' => 'text',
                ]),
            ],
        ];

        foreach ($demoProjects as $projData) {
            $project = Project::create([
                'user_id' => $user->id,
                'title' => $projData['title'],
                'description' => $projData['description'],
                'project_type' => $projData['project_type'],
                'is_public' => false,
            ]);

            DB::table('project_blocks')->insert([
                'project_id' => $project->id,
                'blocks_data' => $projData['blocks_data'],
                'created_at' => $now,
                'updated_at' => $now,
            ]);
        }

        // 6. Pre-issue the official demonstration certificate
        Certificate::where('user_id', $user->id)->delete();
        app(CertificateService::class)->issueCertificate($user);

        // 7. Unlock ALL platform achievements
        DB::table('user_achievements')->where('user_id', $user->id)->delete();
        $achievements = Achievement::all();
        foreach ($achievements as $ach) {
            DB::table('user_achievements')->insert([
                'user_id' => $user->id,
                'achievement_id' => $ach->id,
                'created_at' => $now,
                'updated_at' => $now,
            ]);
        }

        return true;
    }
}
