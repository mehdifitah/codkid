<?php
require __DIR__ . '/vendor/autoload.php';
$app = require_once __DIR__ . '/bootstrap/app.php';
$kernel = $app->make(Illuminate\Contracts\Console\Kernel::class);
$kernel->bootstrap();

$user = App\Models\User::firstOrCreate(
    ['email' => 'test_acceptance_student@codekid.test'],
    [
        'name' => 'Acceptance Test Student',
        'password' => bcrypt('AcceptancePass2026!'),
        'role' => 'student',
        'age_group' => 'kid',
    ]
);

$user->password = bcrypt('AcceptancePass2026!');
$user->role = 'student';
$user->age_group = 'kid';
$user->save();

\Illuminate\Support\Facades\DB::table('progress')->updateOrInsert(
    ['user_id' => $user->id],
    [
        'xp' => 0,
        'current_level_id' => 1,
        'completed_lessons' => 0,
        'completed_challenges' => 0,
        'completed_lesson_ids' => '[]',
        'completed_level_ids' => '[]',
        'journey_completed' => 0,
        'journey_completed_at' => null,
        'updated_at' => now(),
    ]
);

\Illuminate\Support\Facades\DB::table('user_achievements')->where('user_id', $user->id)->delete();

echo "Clean reset completed for test student ID: " . $user->id . "\n";
