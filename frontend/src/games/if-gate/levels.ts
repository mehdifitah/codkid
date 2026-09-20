import type { IGLevel } from './types'

export const IF_GATE_LEVELS: IGLevel[] = [
  {
    id: 1,
    title: 'First Decision',
    description: 'Use IF PATH CLEAR to move forward safely.',
    boardWidth: 3,
    boardHeight: 1,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 2, y: 0 },
    gates: [],
    traps: [],
    maxCommands: 3
  },
  {
    id: 2,
    title: 'Open Gate',
    description: 'Use IF GATE OPEN to move through the gate.',
    boardWidth: 4,
    boardHeight: 1,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 3, y: 0 },
    gates: [{ position: { x: 1, y: 0 }, isOpen: true }],
    traps: [],
  },
  {
    id: 3,
    title: 'Avoid the Trap',
    description: 'Use a condition to avoid moving into the trap.',
    boardWidth: 3,
    boardHeight: 3,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 0, y: 2 },
    gates: [],
    traps: [{ position: { x: 2, y: 0 } }], // trap straight ahead
  },
  {
    id: 4,
    title: 'Choose the Safe Path',
    description: 'Combine turning and conditions to find the safe path.',
    boardWidth: 4,
    boardHeight: 4,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 3, y: 3 },
    gates: [{ position: { x: 2, y: 0 }, isOpen: false }], // closed gate straight ahead
    traps: [{ position: { x: 1, y: 3 } }]
  },
  {
    id: 5,
    title: 'Logic Master',
    description: 'Use multiple decisions to reach the target safely.',
    boardWidth: 5,
    boardHeight: 5,
    startPosition: { x: 0, y: 0 },
    startDirection: 'RIGHT',
    targetPosition: { x: 4, y: 4 },
    gates: [{ position: { x: 2, y: 0 }, isOpen: true }, { position: { x: 0, y: 2 }, isOpen: false }],
    traps: [{ position: { x: 4, y: 0 } }, { position: { x: 2, y: 2 } }],
  }
]
