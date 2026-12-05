<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;

class CodeGameController extends Controller
{
    public function getProgress(Request $request, $game_key)
    {
        $progress = DB::table('code_game_progress')
            ->where('user_id', $request->user()->id)
            ->where('game_key', $game_key)
            ->get();

        return response()->json([
            'progress' => $progress
        ]);
    }

    public function completeLevel(Request $request, $game_key, $level_id)
    {
        $request->validate([
            'commands' => 'required|array|min:1',
            'command_count' => 'nullable|integer|min:1',
        ]);

        $levelId = (int) $level_id;
        if ($levelId < 1 || $levelId > 5) {
            return response()->json(['error' => 'Invalid level identifier.'], 400);
        }

        $commands = $request->input('commands', []);

        // Deterministic server-side simulation of the submitted game commands
        // (NEVER trust client-reported final_x, items_collected, reached_target, or hit_trap)
        if ($game_key === 'cube-counter') {
            $sim = $this->simulateCubeCounter($levelId, $commands);
        } elseif ($game_key === 'loop-runner') {
            $sim = $this->simulateLoopRunner($levelId, $commands);
        } elseif ($game_key === 'if-gate') {
            $sim = $this->simulateIfGate($levelId, $commands);
        } else {
            return response()->json(['error' => 'Unknown game key specified.'], 400);
        }

        if (!$sim['success']) {
            return response()->json([
                'error' => $sim['error'] ?? 'Level solution failed server-side verification.',
            ], 422);
        }

        $verifiedCommandCount = $sim['command_count'];
        $userId = $request->user()->id;

        $existing = DB::table('code_game_progress')
            ->where('user_id', $userId)
            ->where('game_key', $game_key)
            ->where('level_id', $levelId)
            ->first();

        if ($existing) {
            if ($verifiedCommandCount < $existing->best_command_count || is_null($existing->best_command_count)) {
                DB::table('code_game_progress')
                    ->where('id', $existing->id)
                    ->update([
                        'best_command_count' => $verifiedCommandCount,
                        'completed_at' => now(),
                        'updated_at' => now(),
                    ]);
            }
        } else {
            DB::table('code_game_progress')->insert([
                'user_id' => $userId,
                'game_key' => $game_key,
                'level_id' => $levelId,
                'completed' => true,
                'best_command_count' => $verifiedCommandCount,
                'completed_at' => now(),
                'created_at' => now(),
                'updated_at' => now(),
            ]);
        }

        $this->checkAchievements($request->user(), $game_key);

        return response()->json([
            'success' => true,
            'verified_command_count' => $verifiedCommandCount,
        ]);
    }

    private function simulateCubeCounter(int $levelId, array $commands): array
    {
        $levels = [
            1 => ['startX' => 0, 'targetX' => 1, 'minX' => -2, 'maxX' => 5],
            2 => ['startX' => 0, 'targetX' => 3, 'minX' => -2, 'maxX' => 5],
            3 => ['startX' => 3, 'targetX' => 1, 'minX' => -2, 'maxX' => 5],
            4 => ['startX' => 1, 'targetX' => 4, 'minX' => -2, 'maxX' => 5],
            5 => ['startX' => 2, 'targetX' => 0, 'minX' => -2, 'maxX' => 5],
        ];
        $lvl = $levels[$levelId] ?? null;
        if (!$lvl) {
            return ['success' => false, 'error' => 'Invalid Cube Counter level.'];
        }

        $x = $lvl['startX'];
        $count = 0;

        foreach ($commands as $cmd) {
            if (!is_array($cmd)) continue;
            $type = strtoupper((string) ($cmd['type'] ?? ''));
            $count++;
            if ($count > 100) {
                return ['success' => false, 'error' => 'Too many commands submitted.'];
            }
            if ($type === 'INCREMENT') {
                $x++;
            } elseif ($type === 'DECREMENT') {
                $x--;
            } else {
                return ['success' => false, 'error' => "Unsupported Cube Counter command '{$type}'."];
            }

            if ($x < $lvl['minX'] || $x > $lvl['maxX']) {
                return ['success' => false, 'error' => "Cube moved out of bounds at x={$x}."];
            }
        }

        if ($x !== $lvl['targetX']) {
            return ['success' => false, 'error' => "Cube finished at x={$x}, expected target x={$lvl['targetX']}."];
        }

        return ['success' => true, 'command_count' => max(1, $count)];
    }

    private function simulateLoopRunner(int $levelId, array $commands): array
    {
        $levels = [
            1 => ['w' => 5, 'h' => 1, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 3, 'ty' => 0, 'items' => [[3, 0]], 'req' => 1, 'max' => 2],
            2 => ['w' => 6, 'h' => 1, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 5, 'ty' => 0, 'items' => [[1, 0], [3, 0], [5, 0]], 'req' => 3, 'max' => null],
            3 => ['w' => 4, 'h' => 4, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 3, 'ty' => 3, 'items' => [[3, 0], [3, 3]], 'req' => 2, 'max' => null],
            4 => ['w' => 5, 'h' => 5, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 0, 'ty' => 0, 'items' => [[4, 0], [4, 4], [0, 4]], 'req' => 3, 'max' => null],
            5 => ['w' => 6, 'h' => 6, 'sx' => 1, 'sy' => 1, 'dir' => 'RIGHT', 'tx' => 1, 'ty' => 1, 'items' => [[4, 1], [4, 4], [1, 4]], 'req' => 3, 'max' => 4],
        ];
        $lvl = $levels[$levelId] ?? null;
        if (!$lvl) {
            return ['success' => false, 'error' => 'Invalid Loop Runner level.'];
        }

        $cmdCount = $this->countNestedCommands($commands);
        if ($lvl['max'] !== null && $cmdCount > $lvl['max']) {
            return ['success' => false, 'error' => "Used {$cmdCount} commands, exceeding limit of {$lvl['max']}."];
        }

        $x = $lvl['sx'];
        $y = $lvl['sy'];
        $dirs = ['UP', 'RIGHT', 'DOWN', 'LEFT'];
        $dirIdx = array_search($lvl['dir'], $dirs, true);
        $collected = [];
        $steps = 0;
        $err = null;

        $exec = function (array $list) use (&$exec, &$x, &$y, &$dirIdx, &$collected, &$steps, &$err, $lvl, $dirs) {
            foreach ($list as $cmd) {
                if ($err !== null || !is_array($cmd)) return;
                $type = strtoupper((string) ($cmd['type'] ?? ''));
                if ($type === 'REPEAT') {
                    $times = (int) ($cmd['times'] ?? 0);
                    if ($times < 0 || $times > 50) {
                        $err = 'Invalid repeat count.';
                        return;
                    }
                    $body = is_array($cmd['body'] ?? null) ? $cmd['body'] : [];
                    for ($i = 0; $i < $times; $i++) {
                        $exec($body);
                        if ($err !== null) return;
                    }
                    continue;
                }

                $steps++;
                if ($steps > 300) {
                    $err = 'Execution exceeded maximum step limit.';
                    return;
                }

                if ($type === 'TURN_LEFT') {
                    $dirIdx = ($dirIdx + 3) % 4;
                } elseif ($type === 'TURN_RIGHT') {
                    $dirIdx = ($dirIdx + 1) % 4;
                } elseif ($type === 'MOVE') {
                    $d = $dirs[$dirIdx];
                    $nx = $x + ($d === 'RIGHT' ? 1 : ($d === 'LEFT' ? -1 : 0));
                    $ny = $y + ($d === 'DOWN' ? 1 : ($d === 'UP' ? -1 : 0));
                    if ($nx < 0 || $nx >= $lvl['w'] || $ny < 0 || $ny >= $lvl['h']) {
                        $err = "Moved out of bounds at ({$nx}, {$ny}).";
                        return;
                    }
                    $x = $nx;
                    $y = $ny;
                    foreach ($lvl['items'] as $item) {
                        if ($item[0] === $x && $item[1] === $y) {
                            $collected["{$x},{$y}"] = true;
                        }
                    }
                } else {
                    $err = "Unsupported Loop Runner command '{$type}'.";
                    return;
                }
            }
        };

        $exec($commands);

        if ($err !== null) {
            return ['success' => false, 'error' => $err];
        }
        if (count($collected) < $lvl['req']) {
            return ['success' => false, 'error' => 'Not all required items were collected.'];
        }
        if ($x !== $lvl['tx'] || $y !== $lvl['ty']) {
            return ['success' => false, 'error' => "Runner stopped at ({$x}, {$y}), expected ({$lvl['tx']}, {$lvl['ty']})."];
        }

        return ['success' => true, 'command_count' => $cmdCount];
    }

    private function simulateIfGate(int $levelId, array $commands): array
    {
        $levels = [
            1 => ['w' => 3, 'h' => 1, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 2, 'ty' => 0, 'gates' => [], 'traps' => [], 'max' => 3],
            2 => ['w' => 4, 'h' => 1, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 3, 'ty' => 0, 'gates' => [[1, 0, true]], 'traps' => [], 'max' => null],
            3 => ['w' => 3, 'h' => 3, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 0, 'ty' => 2, 'gates' => [], 'traps' => [[2, 0]], 'max' => null],
            4 => ['w' => 4, 'h' => 4, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 3, 'ty' => 3, 'gates' => [[2, 0, false]], 'traps' => [[1, 3]], 'max' => null],
            5 => ['w' => 5, 'h' => 5, 'sx' => 0, 'sy' => 0, 'dir' => 'RIGHT', 'tx' => 4, 'ty' => 4, 'gates' => [[2, 0, true], [0, 2, false]], 'traps' => [[4, 0], [2, 2]], 'max' => null],
        ];
        $lvl = $levels[$levelId] ?? null;
        if (!$lvl) {
            return ['success' => false, 'error' => 'Invalid If Gate level.'];
        }

        $cmdCount = $this->countNestedCommands($commands);
        if ($lvl['max'] !== null && $cmdCount > $lvl['max']) {
            return ['success' => false, 'error' => "Used {$cmdCount} commands, exceeding limit of {$lvl['max']}."];
        }

        $x = $lvl['sx'];
        $y = $lvl['sy'];
        $dirs = ['UP', 'RIGHT', 'DOWN', 'LEFT'];
        $dirIdx = array_search($lvl['dir'], $dirs, true);
        $steps = 0;
        $err = null;

        $nextOf = function (int $cx, int $cy, int $dIdx) use ($dirs): array {
            $d = $dirs[$dIdx];
            return [
                $cx + ($d === 'RIGHT' ? 1 : ($d === 'LEFT' ? -1 : 0)),
                $cy + ($d === 'DOWN' ? 1 : ($d === 'UP' ? -1 : 0)),
            ];
        };

        $execBasic = function (string $type) use (&$x, &$y, &$dirIdx, &$steps, &$err, $lvl, $nextOf) {
            $steps++;
            if ($steps > 200) {
                $err = 'Execution exceeded maximum step limit.';
                return;
            }
            if ($type === 'TURN_LEFT') {
                $dirIdx = ($dirIdx + 3) % 4;
            } elseif ($type === 'TURN_RIGHT') {
                $dirIdx = ($dirIdx + 1) % 4;
            } elseif ($type === 'MOVE') {
                [$nx, $ny] = $nextOf($x, $y, $dirIdx);
                if ($nx < 0 || $nx >= $lvl['w'] || $ny < 0 || $ny >= $lvl['h']) {
                    $err = "Moved out of bounds at ({$nx}, {$ny}).";
                    return;
                }
                $x = $nx;
                $y = $ny;
                foreach ($lvl['traps'] as $trap) {
                    if ($trap[0] === $x && $trap[1] === $y) {
                        $err = "Triggered a trap at ({$x}, {$y}).";
                        return;
                    }
                }
                foreach ($lvl['gates'] as $gate) {
                    if ($gate[0] === $x && $gate[1] === $y && !$gate[2]) {
                        $err = "Hit a closed gate at ({$x}, {$y}).";
                        return;
                    }
                }
            } else {
                $err = "Unsupported If Gate command '{$type}'.";
            }
        };

        foreach ($commands as $cmd) {
            if ($err !== null || !is_array($cmd)) break;
            $type = strtoupper((string) ($cmd['type'] ?? ''));
            if ($type === 'IF_CLEAR' || $type === 'IF_GATE_OPEN') {
                [$nx, $ny] = $nextOf($x, $y, $dirIdx);
                $inBounds = ($nx >= 0 && $nx < $lvl['w'] && $ny >= 0 && $ny < $lvl['h']);
                $cond = false;
                if ($type === 'IF_CLEAR') {
                    $isTrap = false;
                    foreach ($lvl['traps'] as $t) {
                        if ($t[0] === $nx && $t[1] === $ny) $isTrap = true;
                    }
                    $isClosedGate = false;
                    foreach ($lvl['gates'] as $g) {
                        if ($g[0] === $nx && $g[1] === $ny && !$g[2]) $isClosedGate = true;
                    }
                    $cond = $inBounds && !$isTrap && !$isClosedGate;
                } else {
                    foreach ($lvl['gates'] as $g) {
                        if ($g[0] === $nx && $g[1] === $ny && $g[2]) $cond = true;
                    }
                }
                if ($cond && is_array($cmd['body'] ?? null)) {
                    foreach ($cmd['body'] as $child) {
                        if ($err !== null || !is_array($child)) break;
                        $execBasic(strtoupper((string) ($child['type'] ?? '')));
                    }
                }
            } else {
                $execBasic($type);
            }
        }

        if ($err !== null) {
            return ['success' => false, 'error' => $err];
        }
        if ($x !== $lvl['tx'] || $y !== $lvl['ty']) {
            return ['success' => false, 'error' => "Character stopped at ({$x}, {$y}), expected ({$lvl['tx']}, {$lvl['ty']})."];
        }

        return ['success' => true, 'command_count' => $cmdCount];
    }

    private function countNestedCommands(array $commands): int
    {
        $count = 0;
        foreach ($commands as $cmd) {
            if (!is_array($cmd)) continue;
            $count++;
            if (!empty($cmd['body']) && is_array($cmd['body'])) {
                $count += $this->countNestedCommands($cmd['body']);
            }
        }
        return max(1, $count);
    }

    private function checkAchievements($user, $game_key)
    {
        $completedCount = DB::table('code_game_progress')
            ->where('user_id', $user->id)
            ->where('game_key', $game_key)
            ->where('completed', true)
            ->count();

        if ($completedCount >= 5) {
            $achievementName = '';
            if ($game_key === 'cube-counter') {
                $achievementName = 'Variable Explorer';
            } elseif ($game_key === 'loop-runner') {
                $achievementName = 'Loop Expert';
            } elseif ($game_key === 'if-gate') {
                $achievementName = 'Logic Thinker';
            }

            if ($achievementName) {
                $achievement = DB::table('achievements')->where('name', $achievementName)->first();

                if (!$achievement) {
                    $achievementId = DB::table('achievements')->insertGetId([
                        'name' => $achievementName,
                        'description' => "Complete all $game_key levels.",
                        'icon' => 'explore',
                        'points' => 50,
                        'created_at' => now(),
                        'updated_at' => now(),
                    ]);
                    $achievement = DB::table('achievements')->where('id', $achievementId)->first();
                }

                $userHasAchievement = DB::table('user_achievements')
                    ->where('user_id', $user->id)
                    ->where('achievement_id', $achievement->id)
                    ->exists();

                if (!$userHasAchievement) {
                    DB::table('user_achievements')->insert([
                        'user_id' => $user->id,
                        'achievement_id' => $achievement->id,
                        'unlocked_at' => now(),
                        'created_at' => now(),
                        'updated_at' => now(),
                    ]);
                }
            }
        }
    }
}
