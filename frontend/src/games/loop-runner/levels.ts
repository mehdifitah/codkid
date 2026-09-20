import type { LRLevel } from './types'

export const LOOP_RUNNER_LEVELS: LRLevel[] = [
  {
    id: 1,
    title: 'First Loop',
    description: 'Use a loop to repeat the MOVE command 3 times to reach the star.',
    boardWidth: 5,
    boardHeight: 1,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 3, y: 0 },
    collectibles: [{ x: 3, y: 0 }],
    requiredItems: 1,
    maxCommands: 2 // 1 REPEAT block containing 1 MOVE block
  },
  {
    id: 2,
    title: 'Collect the Stars',
    description: 'Use a loop to collect several items in a straight path.',
    boardWidth: 6,
    boardHeight: 1,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 5, y: 0 },
    collectibles: [{ x: 1, y: 0 }, { x: 3, y: 0 }, { x: 5, y: 0 }],
    requiredItems: 3
  },
  {
    id: 3,
    title: 'Turn and Run',
    description: 'Combine movement and turning to navigate the corner.',
    boardWidth: 4,
    boardHeight: 4,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 3, y: 3 },
    collectibles: [{ x: 3, y: 0 }, { x: 3, y: 3 }],
    requiredItems: 2
  },
  {
    id: 4,
    title: 'Run the Track',
    description: 'Use REPEAT with multiple commands inside to run around the track.',
    boardWidth: 5,
    boardHeight: 5,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 0, y: 0 }, // loop back
    collectibles: [{ x: 4, y: 0 }, { x: 4, y: 4 }, { x: 0, y: 4 }],
    requiredItems: 3
  },
  {
    id: 5,
    title: 'Efficient Runner',
    description: 'Solve the level using the fewest number of blocks possible by maximizing your loop.',
    boardWidth: 6,
    boardHeight: 6,
    startPosition: { x: 1, y: 1 },
    startDirection: 'RIGHT',
    targetPosition: { x: 1, y: 1 },
    collectibles: [{ x: 4, y: 1 }, { x: 4, y: 4 }, { x: 1, y: 4 }],
    requiredItems: 3,
    maxCommands: 4
  }
]
