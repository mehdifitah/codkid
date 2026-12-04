<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Hash;
use App\Models\User;
use App\Models\Challenge;
use App\Models\Achievement;
use App\Models\Project;

class PlatformRealDataSeeder extends Seeder
{
    public function run(): void
    {
        // 1. Clean up automated test leftovers (e.g. livekid_*, liveteen_*)
        $deletedTestUsers = User::where('email', 'like', 'livekid_%')
            ->orWhere('email', 'like', 'liveteen_%')
            ->orWhere('email', 'like', 'test_kid_%')
            ->orWhere('email', 'like', 'test_teen_%')
            ->get();

        foreach ($deletedTestUsers as $tu) {
            DB::table('child_profiles')->where('user_id', $tu->id)->delete();
            DB::table('progress')->where('user_id', $tu->id)->delete();
            DB::table('user_achievements')->where('user_id', $tu->id)->delete();
            DB::table('projects')->where('user_id', $tu->id)->delete();
            $tu->delete();
        }

        // 2. Ensure core accounts exist with clean data
        $coreAccounts = [
            [
                'email' => 'admin@codekid.com',
                'name' => 'Admin User',
                'role' => 'admin',
                'age_group' => 'kid',
                'password' => Hash::make(env('ADMIN_INITIAL_PASSWORD') ?: \Illuminate\Support\Str::password(20)),
                'preserve_existing_password' => true,
            ],
            [
                'email' => 'teacher@codekid.com',
                'name' => 'Prof. Alan Vance',
                'role' => 'teacher',
                'age_group' => 'kid',
                'password' => Hash::make('password123'),
            ],
            [
                'email' => 'sarah.jenkins@codekid.com',
                'name' => 'Sarah Jenkins',
                'role' => 'teacher',
                'age_group' => 'kid',
                'password' => Hash::make('password123'),
            ],
            [
                'email' => 'student@codekid.com',
                'name' => 'Alex Student',
                'role' => 'student',
                'age_group' => 'kid',
                'password' => Hash::make('password123'),
            ],
            [
                'email' => 'mehdikid@test.com',
                'name' => 'Mehdi Kid',
                'role' => 'student',
                'age_group' => 'kid',
                'password' => Hash::make('password123'),
            ],
            [
                'email' => 'mehditeen@test.com',
                'name' => 'Mehdi Teen',
                'role' => 'student',
                'age_group' => 'teen',
                'password' => Hash::make('password123'),
            ],
            [
                'email' => 'mehditeen@gmail.com',
                'name' => 'Mehdi Teen',
                'role' => 'student',
                'age_group' => 'teen',
                'password' => Hash::make('password123'),
            ],
        ];

        foreach ($coreAccounts as $acc) {
            $preservePassword = $acc['preserve_existing_password'] ?? false;
            unset($acc['preserve_existing_password']);
            $user = User::where('email', $acc['email'])->first();
            if ($user) {
                $updateData = [
                    'name' => $acc['name'],
                    'role' => $acc['role'],
                    'age_group' => $acc['age_group'],
                ];
                if (!$preservePassword) {
                    $updateData['password'] = $acc['password'];
                }
                $user->update($updateData);
            } else {
                User::create($acc);
            }
        }

        // 3. Add realistic student accounts
        $realStudents = [
            // Kids (Ages 7-10)
            [
                'email' => 'leo.rossi@codekid.com',
                'name' => 'Leo Rossi',
                'age_group' => 'kid',
                'xp' => 380,
                'completed_lessons' => 4,
                'completed_challenges' => 2,
                'avatar' => 'avatar_leo.png',
                'age' => 8
            ],
            [
                'email' => 'maya.chen@codekid.com',
                'name' => 'Maya Chen',
                'age_group' => 'kid',
                'xp' => 560,
                'completed_lessons' => 6,
                'completed_challenges' => 3,
                'avatar' => 'avatar_maya.png',
                'age' => 9
            ],
            [
                'email' => 'yasmine.benali@codekid.com',
                'name' => 'Yasmine Benali',
                'age_group' => 'kid',
                'xp' => 290,
                'completed_lessons' => 3,
                'completed_challenges' => 1,
                'avatar' => 'avatar_yasmine.png',
                'age' => 7
            ],
            [
                'email' => 'adam.smith@codekid.com',
                'name' => 'Adam Smith',
                'age_group' => 'kid',
                'xp' => 420,
                'completed_lessons' => 5,
                'completed_challenges' => 2,
                'avatar' => 'avatar_adam.png',
                'age' => 10
            ],
            // Teens (Ages 11-14)
            [
                'email' => 'zack.taylor@codekid.com',
                'name' => 'Zack Taylor',
                'age_group' => 'teen',
                'xp' => 880,
                'completed_lessons' => 9,
                'completed_challenges' => 5,
                'avatar' => 'avatar_zack.png',
                'age' => 12
            ],
            [
                'email' => 'layla.mansoor@codekid.com',
                'name' => 'Layla Mansoor',
                'age_group' => 'teen',
                'xp' => 960,
                'completed_lessons' => 11,
                'completed_challenges' => 6,
                'avatar' => 'avatar_layla.png',
                'age' => 13
            ],
            [
                'email' => 'marcus.vance@codekid.com',
                'name' => 'Marcus Vance',
                'age_group' => 'teen',
                'xp' => 670,
                'completed_lessons' => 7,
                'completed_challenges' => 4,
                'avatar' => 'avatar_marcus.png',
                'age' => 11
            ],
            [
                'email' => 'amina.idrissi@codekid.com',
                'name' => 'Amina Idrissi',
                'age_group' => 'teen',
                'xp' => 810,
                'completed_lessons' => 8,
                'completed_challenges' => 4,
                'avatar' => 'avatar_amina.png',
                'age' => 14
            ],
            [
                'email' => 'david.kim@codekid.com',
                'name' => 'David Kim',
                'age_group' => 'teen',
                'xp' => 1240,
                'completed_lessons' => 14,
                'completed_challenges' => 8,
                'avatar' => 'avatar_david.png',
                'age' => 13
            ],
        ];

        foreach ($realStudents as $rs) {
            $u = User::where('email', $rs['email'])->first();
            if (!$u) {
                $u = User::create([
                    'name' => $rs['name'],
                    'email' => $rs['email'],
                    'password' => Hash::make('password123'),
                    'role' => 'student',
                    'age_group' => $rs['age_group'],
                ]);
            } else {
                $u->update([
                    'name' => $rs['name'],
                    'role' => 'student',
                    'age_group' => $rs['age_group'],
                ]);
            }

            // Upsert profile
            DB::table('child_profiles')->updateOrInsert(
                ['user_id' => $u->id],
                [
                    'avatar' => $rs['avatar'],
                    'age' => $rs['age'],
                    'created_at' => now(),
                    'updated_at' => now(),
                ]
            );

            // Upsert progress
            DB::table('progress')->updateOrInsert(
                ['user_id' => $u->id],
                [
                    'xp' => $rs['xp'],
                    'completed_lessons' => $rs['completed_lessons'],
                    'completed_challenges' => $rs['completed_challenges'],
                    'created_at' => now(),
                    'updated_at' => now(),
                ]
            );
        }

        // Ensure primary students have child_profiles and progress
        $primaryStudentEmails = ['student@codekid.com', 'mehdikid@test.com', 'mehditeen@test.com', 'mehditeen@gmail.com'];
        foreach ($primaryStudentEmails as $pse) {
            $u = User::where('email', $pse)->first();
            if ($u) {
                DB::table('child_profiles')->updateOrInsert(
                    ['user_id' => $u->id],
                    [
                        'avatar' => 'default.png',
                        'age' => $u->age_group === 'teen' ? 12 : 8,
                        'created_at' => now(),
                        'updated_at' => now(),
                    ]
                );
                DB::table('progress')->updateOrInsert(
                    ['user_id' => $u->id],
                    [
                        'xp' => $u->age_group === 'teen' ? 750 : 350,
                        'completed_lessons' => $u->age_group === 'teen' ? 8 : 4,
                        'completed_challenges' => $u->age_group === 'teen' ? 5 : 2,
                        'created_at' => now(),
                        'updated_at' => now(),
                    ]
                );
            }
        }

        // 4. Seed Full Suite of 12 Coding Challenges
        DB::statement('SET FOREIGN_KEY_CHECKS=0;');
        DB::table('challenges')->truncate();
        DB::statement('SET FOREIGN_KEY_CHECKS=1;');

        $challenges = [
            // Easy Challenges
            [
                'id' => 1,
                'level_id' => 1,
                'title' => 'Mission 1: First Commands',
                'description' => 'Guide Robo 3 tiles forward to reach the destination flag.',
                'difficulty' => 'easy',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 3, 'y' => 0]),
                'max_blocks' => 5,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 2,
                'level_id' => 2,
                'title' => 'Mission 2: Zigzag Trail',
                'description' => 'Turn corners carefully to navigate through the winding corridor.',
                'difficulty' => 'easy',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 2, 'y' => 2]),
                'max_blocks' => 6,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 3,
                'level_id' => 3,
                'title' => 'Mission 3: Star Patrol',
                'description' => 'Navigate around the perimeter and land directly on the energy checkpoint.',
                'difficulty' => 'easy',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 4, 'y' => 1]),
                'max_blocks' => 7,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 4,
                'level_id' => 4,
                'title' => 'Mission 4: Avoid the Spikes',
                'description' => 'Plan an alternate route around hazardous tiles to reach safety.',
                'difficulty' => 'easy',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 3, 'y' => 3]),
                'max_blocks' => 8,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT']),
                'type' => 'code_lab_mission',
            ],

            // Medium Challenges
            [
                'id' => 5,
                'level_id' => 5,
                'title' => 'Mission 5: Repeat Runner',
                'description' => 'Traverse a long 6-step stretch using a repeat loop with minimal blocks.',
                'difficulty' => 'medium',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 6, 'y' => 0]),
                'max_blocks' => 4,
                'allowed_blocks' => json_encode(['MOVE', 'REPEAT', 'TURN_RIGHT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 6,
                'level_id' => 6,
                'title' => 'Mission 6: Square Patrol',
                'description' => 'Use nested commands to patrol the courtyard and reach the exit portal.',
                'difficulty' => 'medium',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 4, 'y' => 4]),
                'max_blocks' => 6,
                'allowed_blocks' => json_encode(['MOVE', 'REPEAT', 'TURN_RIGHT', 'TURN_LEFT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 7,
                'level_id' => 13,
                'title' => 'Mission 7: Algorithmic Sprint',
                'description' => 'Program an efficient coordinate path across the grid.',
                'difficulty' => 'medium',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 5, 'y' => 2]),
                'max_blocks' => 7,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT', 'REPEAT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 8,
                'level_id' => 15,
                'title' => 'Mission 8: Variable Cache',
                'description' => 'Calculate your movements strategically to conserve energy and reach the core.',
                'difficulty' => 'medium',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 4, 'y' => 3]),
                'max_blocks' => 6,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT', 'REPEAT', 'SET_VAR']),
                'type' => 'code_lab_mission',
            ],

            // Hard Challenges
            [
                'id' => 9,
                'level_id' => 18,
                'title' => 'Mission 9: Conditional Bypass',
                'description' => 'Use conditional IF logic to check obstacles before advancing.',
                'difficulty' => 'hard',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 5, 'y' => 4]),
                'max_blocks' => 8,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT', 'IF', 'REPEAT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 10,
                'level_id' => 20,
                'title' => 'Mission 10: Loop Optimization',
                'description' => 'Traverse a complex distance using strict block limits and advanced looping.',
                'difficulty' => 'hard',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 7, 'y' => 2]),
                'max_blocks' => 5,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT', 'REPEAT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 11,
                'level_id' => 22,
                'title' => 'Mission 11: Nested Labyrinth',
                'description' => 'Master a multi-tiered obstacle grid combining loops and conditional turns.',
                'difficulty' => 'hard',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 6, 'y' => 5]),
                'max_blocks' => 10,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT', 'IF', 'REPEAT']),
                'type' => 'code_lab_mission',
            ],
            [
                'id' => 12,
                'level_id' => 26,
                'title' => 'Mission 12: Master Algorithm Challenge',
                'description' => 'The ultimate logic test: navigate dynamic hazards with an optimized algorithm.',
                'difficulty' => 'hard',
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
                'goal' => json_encode(['x' => 7, 'y' => 5]),
                'max_blocks' => 9,
                'allowed_blocks' => json_encode(['MOVE', 'TURN_RIGHT', 'TURN_LEFT', 'IF', 'REPEAT']),
                'type' => 'code_lab_mission',
            ],
        ];

        foreach ($challenges as $c) {
            DB::table('challenges')->insert(array_merge($c, [
                'created_at' => now(),
                'updated_at' => now(),
            ]));
        }

        // 5. Seed Real Diverse Projects (All 4 types)
        $mehdikid = User::where('email', 'mehdikid@test.com')->first();
        $mehditeen = User::where('email', 'mehditeen@test.com')->first();
        $alex = User::where('email', 'student@codekid.com')->first();
        $maya = User::where('email', 'maya.chen@codekid.com')->first();
        $zack = User::where('email', 'zack.taylor@codekid.com')->first();
        $layla = User::where('email', 'layla.mansoor@codekid.com')->first();

        $realProjects = [
            // Maze Builders
            [
                'user_id' => $alex ? $alex->id : 1,
                'title' => 'Cyber Maze Escape',
                'project_type' => 'maze',
                'description' => 'A cyber-themed labyrinth with moving obstacles and key doors.',
                'is_public' => 1,
            ],
            [
                'user_id' => $mehditeen ? $mehditeen->id : 1,
                'title' => 'Space Station Orbit Maze',
                'project_type' => 'maze',
                'description' => 'Navigate the zero-gravity orbital corridors to reach the docking bay.',
                'is_public' => 1,
            ],
            [
                'user_id' => $maya ? $maya->id : 1,
                'title' => 'Desert Ruins Labyrinth',
                'project_type' => 'maze',
                'description' => 'Dodge sand traps and ancient stone blocks to find the golden idol.',
                'is_public' => 1,
            ],

            // Interactive Stories
            [
                'user_id' => $mehdikid ? $mehdikid->id : 1,
                'title' => 'Merlin and the Secret Key',
                'project_type' => 'story',
                'description' => 'An interactive fantasy branching dialogue adventure with Merlin.',
                'is_public' => 1,
            ],
            [
                'user_id' => $layla ? $layla->id : 1,
                'title' => 'Whispering Forest Quest',
                'project_type' => 'story',
                'description' => 'Choose your path through the enchanted woods and meet magical creatures.',
                'is_public' => 1,
            ],
            [
                'user_id' => $zack ? $zack->id : 1,
                'title' => 'Mission to Mars: The Choice',
                'project_type' => 'story',
                'description' => 'Interactive sci-fi simulation making critical crew decisions.',
                'is_public' => 1,
            ],

            // Drawing Apps
            [
                'user_id' => $alex ? $alex->id : 1,
                'title' => 'Geometric Mandalas',
                'project_type' => 'drawing',
                'description' => 'Algorithmic geometric art using nested rotational loops.',
                'is_public' => 1,
            ],
            [
                'user_id' => $mehditeen ? $mehditeen->id : 1,
                'title' => 'Neon Starburst Matrix',
                'project_type' => 'drawing',
                'description' => 'Multi-colored mathematical starburst generator with code.',
                'is_public' => 1,
            ],
            [
                'user_id' => $maya ? $maya->id : 1,
                'title' => 'Pixel Art Rainbow Castle',
                'project_type' => 'drawing',
                'description' => 'Programmatic pen drawing creating vibrant rainbow fortress towers.',
                'is_public' => 1,
            ],

            // Blank Canvas Projects
            [
                'user_id' => $mehditeen ? $mehditeen->id : 1,
                'title' => 'Coin Catcher Mini-Game',
                'project_type' => 'free',
                'description' => 'A real visual mini-game with score variables and collision detection.',
                'is_public' => 1,
            ],
            [
                'user_id' => $mehdikid ? $mehdikid->id : 1,
                'title' => 'Bouncing Star Sandbox',
                'project_type' => 'free',
                'description' => 'Physics simulation where sprites bounce off walls and react to clicks.',
                'is_public' => 1,
            ],
            [
                'user_id' => $zack ? $zack->id : 1,
                'title' => 'Robo Dodge & Sprint',
                'project_type' => 'free',
                'description' => 'Fast-paced mini-game avoiding falling meteors with keyboard inputs.',
                'is_public' => 1,
            ],
        ];

        // Replace projects with real set
        DB::statement('SET FOREIGN_KEY_CHECKS=0;');
        DB::table('projects')->truncate();
        DB::statement('SET FOREIGN_KEY_CHECKS=1;');

        foreach ($realProjects as $rp) {
            DB::table('projects')->insert(array_merge($rp, [
                'created_at' => now(),
                'updated_at' => now(),
            ]));
        }

        // 6. Seed Complete Achievements
        DB::statement('SET FOREIGN_KEY_CHECKS=0;');
        DB::table('achievements')->truncate();
        DB::statement('SET FOREIGN_KEY_CHECKS=1;');

        $achievements = [
            ['id' => 1, 'name' => 'First Step', 'description' => 'Completed your first coding mission', 'points' => 10],
            ['id' => 2, 'name' => 'Logic Thinker', 'description' => 'Mastered conditional IF statements', 'points' => 20],
            ['id' => 3, 'name' => 'Loop Expert', 'description' => 'Automated repetitive actions using loops', 'points' => 20],
            ['id' => 4, 'name' => 'Problem Solver', 'description' => 'Solved 10 coding challenges', 'points' => 50],
            ['id' => 5, 'name' => 'Creative Creator', 'description' => 'Built and published a custom project', 'points' => 30],
            ['id' => 6, 'name' => 'Code Explorer', 'description' => 'Explored different programming modules', 'points' => 15],
            ['id' => 7, 'name' => 'Algorithm Master', 'description' => 'Solved a Hard difficulty challenge', 'points' => 40],
            ['id' => 8, 'name' => 'Bug Hunter', 'description' => 'Optimized and debugged code under block limits', 'points' => 25],
        ];

        foreach ($achievements as $ach) {
            DB::table('achievements')->insert(array_merge($ach, [
                'created_at' => now(),
                'updated_at' => now(),
            ]));
        }

        // 7. Seed sample user_achievements for realistic student profiles
        DB::table('user_achievements')->truncate();
        $sampleStudents = User::where('role', 'student')->get();
        foreach ($sampleStudents as $s) {
            // Give all students 'First Step'
            DB::table('user_achievements')->insert([
                'user_id' => $s->id,
                'achievement_id' => 1,
                'created_at' => now(),
                'updated_at' => now(),
            ]);

            // Give teens and advanced students more achievements
            if ($s->age_group === 'teen') {
                DB::table('user_achievements')->insert([
                    ['user_id' => $s->id, 'achievement_id' => 2, 'created_at' => now(), 'updated_at' => now()],
                    ['user_id' => $s->id, 'achievement_id' => 3, 'created_at' => now(), 'updated_at' => now()],
                    ['user_id' => $s->id, 'achievement_id' => 5, 'created_at' => now(), 'updated_at' => now()],
                ]);
            }
        }

        // 8. Ensure the presentation demo student account exists and is initialized
        app(\App\Services\DemoAccountService::class)->setupDemoUser();
    }
}
