import type { CubeLevel } from './types'

export const CUBE_LEVELS: CubeLevel[] = [
  {
    id: 1,
    title: 'First Increment',
    description: 'Use x++ to move the cube to the target.',
    startX: 0,
    targetX: 1,
    minX: -2,
    maxX: 5
  },
  {
    id: 2,
    title: 'Move Forward',
    description: 'Use multiple x++ commands to reach x=3.',
    startX: 0,
    targetX: 3,
    minX: -2,
    maxX: 5
  },
  {
    id: 3,
    title: 'Use Decrement',
    description: 'Use x-- to go backwards to x=1.',
    startX: 3,
    targetX: 1,
    minX: -2,
    maxX: 5
  },
  {
    id: 4,
    title: 'Fix the Value',
    description: 'Combine commands to reach the target exactly.',
    startX: 1,
    targetX: 4,
    minX: -2,
    maxX: 5
  },
  {
    id: 5,
    title: 'Think Carefully',
    description: 'Go backwards from x=2 to x=0.',
    startX: 2,
    targetX: 0,
    minX: -2,
    maxX: 5
  }
]
