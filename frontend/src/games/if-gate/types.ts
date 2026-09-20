export type IGCommandType = 'MOVE' | 'TURN_LEFT' | 'TURN_RIGHT' | 'IF_CLEAR' | 'IF_GATE_OPEN'

export interface IGCommand {
  id: string
  type: IGCommandType
  body?: IGCommand[]
}

export type Direction = 'UP' | 'RIGHT' | 'DOWN' | 'LEFT'

export interface IGPosition {
  x: number
  y: number
}

export interface IGGate {
  position: IGPosition
  isOpen: boolean
}

export interface IGTrap {
  position: IGPosition
}

export interface IGLevel {
  id: number
  title: string
  description: string
  boardWidth: number
  boardHeight: number
  startPosition: IGPosition
  startDirection: Direction
  targetPosition: IGPosition
  gates: IGGate[]
  traps: IGTrap[]
  maxCommands?: number
}

export interface IGGameState {
  position: IGPosition
  direction: Direction
  status: 'IDLE' | 'RUNNING' | 'SUCCESS' | 'FAILED'
  currentStepIndex: number
  activeCommandId: string | null
  evaluatedConditions: Record<string, boolean> // tracks true/false for IF blocks
  hitTrap: boolean
}
