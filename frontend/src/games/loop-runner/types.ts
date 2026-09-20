export type LRCommandType = 'MOVE' | 'TURN_LEFT' | 'TURN_RIGHT' | 'REPEAT'

export interface LRCommand {
  id: string
  type: LRCommandType
  times?: number
  body?: LRCommand[]
}

export type Direction = 'UP' | 'RIGHT' | 'DOWN' | 'LEFT'

export interface LRPosition {
  x: number
  y: number
}

export interface LRLevel {
  id: number
  title: string
  description: string
  boardWidth: number
  boardHeight: number
  startPosition: LRPosition
  startDirection: Direction
  targetPosition: LRPosition
  collectibles: LRPosition[]
  requiredItems: number // How many need to be collected
  maxCommands?: number
}

export interface LRGameState {
  position: LRPosition
  direction: Direction
  collected: LRPosition[] // Which specific items we have collected
  status: 'IDLE' | 'RUNNING' | 'SUCCESS' | 'FAILED'
  currentStepIndex: number
  loopIterations: Record<string, number> // tracks current iteration of specific REPEAT blocks
  activeCommandId: string | null
}
