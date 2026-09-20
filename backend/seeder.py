import sys
with open('database/seeders/CodeLabMissionsSeeder.php', 'w', encoding='utf-8', newline='') as f:
    f.write('''<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\DB;
use App\Models\Challenge;
use App\Models\Level;

class CodeLabMissionsSeeder extends Seeder
{
    public function run(): void
    {
        DB::statement('SET FOREIGN_KEY_CHECKS=0;');
        Challenge::where('type', 'code_lab_mission')->delete();
        Challenge::where('type', 'code_lab_project')->delete();
        DB::statement('SET FOREIGN_KEY_CHECKS=1;');

        $level = Level::first();
        if (!$level) {
            $level = Level::create(['name' => 'Default Level', 'order' => 1]);
        }
        $levelId = $level->id;

        $missions = [
            [
                'level_id' => $levelId,
                'title' => 'Mission 1: First Commands',
                'description' => 'Move Robo to the flag.',
                'difficulty' => 'easy',
                'type' => 'code_lab_mission',
                'max_blocks' => 5,
                'goal' => json_encode(['x' => 4, 'y' => 0]),
                'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST'])
            ]
        ];

        foreach ($missions as $m) {
            Challenge::create($m);
        }
    }
}''')
