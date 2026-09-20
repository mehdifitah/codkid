export type CubeCommandType = 'INCREMENT' | 'DECREMENT'

export interface CubeCommand {
  id: string
  type: CubeCommandType
}

export interface CubeLevel {
  id: number
  title: string
  description: string
  startX: number
  targetX: number
  minX: number
  maxX: number
  maxCommands?: number
}

export interface CubeGameState {
  x: number
  cubePosition: number
  targetPosition: number
  currentStep: number
  status: 'IDLE' | 'RUNNING' | 'SUCCESS' | 'FAILED'
}
