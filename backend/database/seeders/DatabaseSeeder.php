<?php

namespace Database\Seeders;

use App\Models\User;
use Illuminate\Database\Console\Seeds\WithoutModelEvents;
use Illuminate\Database\Seeder;

class DatabaseSeeder extends Seeder
{
    use WithoutModelEvents;

    /**
     * Seed the application's database.
     */
    public function run(): void
    {
        // User::factory(10)->create();

        // Create Roles / Users
        $adminPass = env('ADMIN_INITIAL_PASSWORD') ?: \Illuminate\Support\Str::password(20);
        $admin = \App\Models\User::factory()->create([
            'name' => 'Admin User',
            'email' => 'admin@codekid.com',
            'password' => bcrypt($adminPass),
            'role' => 'admin',
        ]);

        $teacher = \App\Models\User::factory()->create([
            'name' => 'Teacher User',
            'email' => 'teacher@codekid.com',
            'password' => bcrypt('password'),
            'role' => 'teacher',
        ]);

        $student = \App\Models\User::factory()->create([
            'name' => 'Alex Student',
            'email' => 'student@codekid.com',
            'password' => bcrypt('password'),
            'role' => 'student',
        ]);

        // Child profile
        \DB::table('child_profiles')->insert([
            'user_id' => $student->id,
            'avatar' => 'default.png',
            'age' => 10,
        ]);

        // Levels
        $level1 = \App\Models\Level::create(['name' => 'Level 1 — Programming Basics', 'description' => 'Learn the basics', 'difficulty' => 'easy', 'order' => 1]);
        $level2 = \App\Models\Level::create(['name' => 'Level 2 — Logic and Movement', 'description' => 'Move and turn', 'difficulty' => 'easy', 'order' => 2]);
        $level3 = \App\Models\Level::create(['name' => 'Level 3 — Loops and Conditions', 'description' => 'Repeat and think', 'difficulty' => 'medium', 'order' => 3]);

        // Lessons
        $lesson1 = \App\Models\Lesson::create(['level_id' => $level1->id, 'title' => 'Lesson 1 — What is Programming?', 'description' => 'Intro to code', 'order' => 1]);
        $lesson2 = \App\Models\Lesson::create(['level_id' => $level1->id, 'title' => 'Lesson 2 — Instructions', 'description' => 'Giving instructions', 'order' => 2]);
        $lesson3 = \App\Models\Lesson::create(['level_id' => $level2->id, 'title' => 'Lesson 3 — Sequence', 'description' => 'Order matters', 'order' => 1]);
        $lesson4 = \App\Models\Lesson::create(['level_id' => $level2->id, 'title' => 'Lesson 4 — Movement', 'description' => 'Move character', 'order' => 2]);

        // Challenges
        \App\Models\Challenge::create([
            'level_id' => $level1->id,
            'lesson_id' => $lesson2->id,
            'title' => 'First Steps',
            'description' => 'Move the character to the target.',
            'max_blocks' => 6,
            'goal' => json_encode(['x' => 3, 'y' => 3]),
            'allowed_blocks' => json_encode(['MOVE']),
        ]);

        // Achievements
        \App\Models\Achievement::insert([
            ['name' => 'First Step', 'description' => 'Completed your first challenge', 'points' => 10],
            ['name' => 'Logic Thinker', 'description' => 'Used conditions', 'points' => 20],
            ['name' => 'Loop Expert', 'description' => 'Used a loop', 'points' => 20],
            ['name' => 'Problem Solver', 'description' => 'Solved 10 challenges', 'points' => 50],
            ['name' => 'Creator', 'description' => 'Created a project', 'points' => 30],
        ]);

        // Progress
        \DB::table('progress')->insert([
            'user_id' => $student->id,
            'current_level_id' => $level1->id,
            'xp' => 10,
            'completed_lessons' => 1,
            'completed_challenges' => 0,
        ]);

        $this->call([
            LessonSystemSeeder::class,
            PlatformRealDataSeeder::class,
        ]);
    }
}
