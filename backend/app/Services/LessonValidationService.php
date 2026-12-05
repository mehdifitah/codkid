<?php

namespace App\Services;

use App\Models\Lesson;
use Illuminate\Validation\ValidationException;

class LessonValidationService
{
    /**
     * Validate student's submitted lesson completion against server-side lesson definitions.
     *
     * @param Lesson $lesson
     * @param array $payload
     * @return array Result containing status and message
     * @throws ValidationException
     */
    public function validateCompletion(Lesson $lesson, array $payload): array
    {
        if (empty($lesson->content)) {
            throw ValidationException::withMessages([
                'lesson' => ['Lesson content is empty or unconfigured. Cannot register completion on an empty lesson.'],
            ]);
        }

        $steps = json_decode($lesson->content, true);
        if (json_last_error() !== JSON_ERROR_NONE || !is_array($steps) || count($steps) === 0) {
            throw ValidationException::withMessages([
                'lesson' => ['Lesson content is corrupted, empty, or contains invalid JSON structure.'],
            ]);
        }

        $hasThinkStep = false;
        $hasTryStep = false;

        $thinkStep = null;
        $tryStep = null;

        foreach ($steps as $step) {
            $interactiveType = $step['interactiveType'] ?? null;
            if ($interactiveType === 'think') {
                $hasThinkStep = true;
                $thinkStep = $step;
            } elseif ($interactiveType === 'try' || $interactiveType === 'blocks_to_code') {
                $hasTryStep = true;
                $tryStep = $step;
            }
        }

        // If the lesson has neither a think step nor a try step, it is text/informational
        if (!$hasThinkStep && !$hasTryStep) {
            return [
                'valid' => true,
                'message' => 'Informational lesson verified.',
            ];
        }

        // 1. Verify THINK Step if present
        if ($hasThinkStep) {
            if (!isset($payload['think_answer']) && !isset($payload['think_solution'])) {
                throw ValidationException::withMessages([
                    'think_answer' => ['Missing answer for the interactive quiz step.'],
                ]);
            }

            $submittedAnswer = $payload['think_answer'] ?? $payload['think_solution'];
            $expectedAnswer = $thinkStep['correct'] ?? null;

            if ($expectedAnswer !== null && (int)$submittedAnswer !== (int)$expectedAnswer) {
                throw ValidationException::withMessages([
                    'think_answer' => ['The submitted quiz answer is incorrect.'],
                ]);
            }
        }

        // 2. Verify TRY Step if present
        if ($hasTryStep) {
            $commands = $payload['try_commands'] ?? $payload['commands'] ?? $payload['solution'] ?? null;

            if (is_string($commands)) {
                $decoded = json_decode($commands, true);
                if (is_array($decoded)) {
                    $commands = $decoded;
                }
            }

            if (empty($commands) || !is_array($commands)) {
                throw ValidationException::withMessages([
                    'try_commands' => ['A valid sequence of commands is required to complete the coding activity.'],
                ]);
            }

            $world = $tryStep['world'] ?? null;
            if (!$world) {
                throw ValidationException::withMessages([
                    'try_commands' => ['Lesson world is not properly configured.'],
                ]);
            }

            $simulationResult = $this->simulateCommands($world, $commands);
            if (!$simulationResult['success']) {
                throw ValidationException::withMessages([
                    'try_commands' => [$simulationResult['error'] ?? 'The submitted code did not solve the activity.'],
                ]);
            }
        }

        return [
            'valid' => true,
            'message' => 'Solution verified successfully by server.',
        ];
    }

    /**
     * Deterministic server-side simulation of CodeKid command language.
     *
     * @param array $world
     * @param array $commands
     * @return array
     */
    public function simulateCommands(array $world, array $commands): array
    {
        $width = (int)($world['width'] ?? 5);
        $height = (int)($world['height'] ?? 5);
        $playerStart = $world['playerStart'] ?? ['x' => 0, 'y' => 0];
        $direction = strtoupper($world['playerStartDirection'] ?? 'EAST');
        $target = $world['target'] ?? null;
        $obstacles = $world['obstacles'] ?? [];

        $posX = (int)($playerStart['x'] ?? 0);
        $posY = (int)($playerStart['y'] ?? 0);

        $dirs = ['NORTH', 'EAST', 'SOUTH', 'WEST'];
        $dirIndex = array_search($direction, $dirs);
        if ($dirIndex === false) {
            $dirIndex = 1; // Default EAST
        }

        $stepCount = 0;
        $maxSteps = 500;

        $executionError = null;

        $executeList = function (array $cmdList) use (
            &$executeList, &$posX, &$posY, &$dirIndex, &$stepCount, $maxSteps,
            $width, $height, $obstacles, $dirs, &$executionError
        ) {
            foreach ($cmdList as $cmd) {
                if ($executionError !== null) {
                    return;
                }

                $stepCount++;
                if ($stepCount > $maxSteps) {
                    $executionError = 'Execution exceeded step limit (infinite loop detected).';
                    return;
                }

                $type = strtoupper($cmd['type'] ?? '');

                switch ($type) {
                    case 'MOVE':
                        $dist = isset($cmd['distance']) ? (int)$cmd['distance'] : 1;
                        if ($dist <= 0) $dist = 1;
                        for ($d = 0; $d < $dist; $d++) {
                            $curDir = $dirs[$dirIndex];
                            $nextX = $posX;
                            $nextY = $posY;

                            if ($curDir === 'NORTH') $nextY -= 1;
                            elseif ($curDir === 'SOUTH') $nextY += 1;
                            elseif ($curDir === 'EAST') $nextX += 1;
                            elseif ($curDir === 'WEST') $nextX -= 1;

                            // Bounds check
                            if ($nextX < 0 || $nextX >= $width || $nextY < 0 || $nextY >= $height) {
                                $executionError = "Moved out of bounds at ({$nextX}, {$nextY}).";
                                return;
                            }

                            // Obstacle check
                            foreach ($obstacles as $obs) {
                                if (($obs['x'] ?? -1) === $nextX && ($obs['y'] ?? -1) === $nextY) {
                                    $executionError = "Collided with an obstacle at ({$nextX}, {$nextY}).";
                                    return;
                                }
                            }

                            $posX = $nextX;
                            $posY = $nextY;
                        }
                        break;

                    case 'TURN_LEFT':
                        $dirIndex = ($dirIndex + 3) % 4;
                        break;

                    case 'TURN_RIGHT':
                        $dirIndex = ($dirIndex + 1) % 4;
                        break;

                    case 'REPEAT':
                        $times = (int)($cmd['times'] ?? 0);
                        if ($times > 100) {
                            $executionError = 'Repeat iterations exceed safety limit.';
                            return;
                        }
                        $body = $cmd['body'] ?? [];
                        if (is_array($body)) {
                            for ($i = 0; $i < $times; $i++) {
                                $executeList($body);
                                if ($executionError !== null) return;
                            }
                        }
                        break;

                    case 'IF_CLEAR':
                        $curDir = $dirs[$dirIndex];
                        $checkX = $posX;
                        $checkY = $posY;
                        if ($curDir === 'NORTH') $checkY -= 1;
                        elseif ($curDir === 'SOUTH') $checkY += 1;
                        elseif ($curDir === 'EAST') $checkX += 1;
                        elseif ($curDir === 'WEST') $checkX -= 1;

                        $isClear = ($checkX >= 0 && $checkX < $width && $checkY >= 0 && $checkY < $height);
                        if ($isClear) {
                            foreach ($obstacles as $obs) {
                                if (($obs['x'] ?? -1) === $checkX && ($obs['y'] ?? -1) === $checkY) {
                                    $isClear = false;
                                    break;
                                }
                            }
                        }

                        if ($isClear) {
                            $body = $cmd['body'] ?? [];
                            if (is_array($body)) {
                                $executeList($body);
                            }
                        } else {
                            $elseBody = $cmd['elseBody'] ?? [];
                            if (is_array($elseBody)) {
                                $executeList($elseBody);
                            }
                        }
                        break;

                    case 'COLLECT':
                    case 'PEN_DOWN':
                    case 'PEN_UP':
                    case 'SET_VARIABLE':
                    case 'INCREMENT':
                    case 'ADD_TO_VARIABLE':
                    case 'DECREMENT':
                    case 'WAIT':
                    case 'SAY':
                    case 'SHOW_OBJECT':
                    case 'SHOW_CHARACTER':
                        // Safe no-op or state tracking commands in maze
                        break;

                    default:
                        $executionError = "Unsupported command '{$type}'.";
                        return;
                }
            }
        };

        $executeList($commands);

        if ($executionError !== null) {
            return [
                'success' => false,
                'error' => $executionError,
            ];
        }

        // Check if destination was reached
        if ($target && isset($target['x'], $target['y'])) {
            $tX = (int)$target['x'];
            $tY = (int)$target['y'];
            if ($posX === $tX && $posY === $tY) {
                return ['success' => true];
            } else {
                return [
                    'success' => false,
                    'error' => "Program finished at position ({$posX}, {$posY}) but target is at ({$tX}, {$tY}).",
                ];
            }
        }

        return ['success' => true];
    }
}
