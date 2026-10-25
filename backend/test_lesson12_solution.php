<?php
require __DIR__ . '/vendor/autoload.php';
$app = require_once __DIR__ . '/bootstrap/app.php';
$kernel = $app->make(Illuminate\Contracts\Console\Kernel::class);
$kernel->bootstrap();

$lesson = App\Models\Lesson::find(12);
$steps = json_decode($lesson->content, true);
$tryStep = null;
foreach ($steps as $s) {
    if (($s['interactiveType'] ?? '') === 'try') {
        $tryStep = $s;
    }
}

print_r($tryStep['world']);

// Test a solution
$validator = new App\Services\LessonValidationService();
// World:
// Start: (0,0), direction EAST.
// Obstacles: (1,0), (2,1), (3,2).
// Target: (3,3).
// If we start at (0,0) facing EAST:
// (1,0) is blocked! So we can't move EAST immediately!
// We can TURN_RIGHT (facing SOUTH), MOVE to (0,1), (0,2), (0,3)?
// Let's test a sequence of commands:
$commands = [
    ['type' => 'TURN_RIGHT'], // facing SOUTH
    ['type' => 'MOVE', 'distance' => 3], // to (0,3)
    ['type' => 'TURN_LEFT'],  // facing EAST
    ['type' => 'MOVE', 'distance' => 3], // to (3,3) - TARGET!
];

$res = $validator->simulateCommands($tryStep['world'], $commands);
print_r($res);
