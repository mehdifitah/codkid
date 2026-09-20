import type { IGCommand, IGGameState, IGLevel, IGPosition, Direction } from './types'

export class IfExecutionEngine {
  private level: IGLevel
  private commands: IGCommand[]
  private state: IGGameState
  private flattenedExecutionPath: { commandId: string, action: () => void }[] = []

  constructor(level: IGLevel, commands: IGCommand[]) {
    this.level = level
    this.commands = commands
    this.state = {
      position: { ...level.startPosition },
      direction: level.startDirection,
      status: 'IDLE',
      currentStepIndex: -1,
      evaluatedConditions: {},
      activeCommandId: null,
      hitTrap: false
    }
    this.buildExecutionPath(this.commands)
  }

  private buildExecutionPath(cmds: IGCommand[]) {
    for (const cmd of cmds) {
      if (cmd.type === 'IF_CLEAR' || cmd.type === 'IF_GATE_OPEN') {
        this.flattenedExecutionPath.push({
          commandId: cmd.id,
          action: () => this.evaluateCondition(cmd)
        })
        if (cmd.body) {
          for (const child of cmd.body) {
            this.flattenedExecutionPath.push({
              commandId: child.id,
              action: () => {
                // Only execute if condition was true
                if (this.state.evaluatedConditions[cmd.id]) {
                  this.executeBasicCommand(child)
                }
              }
            })
          }
        }
      } else {
        this.flattenedExecutionPath.push({
          commandId: cmd.id,
          action: () => this.executeBasicCommand(cmd)
        })
      }
    }
  }

  private getNextPosition(): IGPosition {
    const nextPos = { ...this.state.position }
    if (this.state.direction === 'UP') nextPos.y -= 1
    if (this.state.direction === 'DOWN') nextPos.y += 1
    if (this.state.direction === 'LEFT') nextPos.x -= 1
    if (this.state.direction === 'RIGHT') nextPos.x += 1
    return nextPos
  }

  private evaluateCondition(cmd: IGCommand) {
    const nextPos = this.getNextPosition()
    
    // Boundary check
    const inBounds = nextPos.x >= 0 && nextPos.x < this.level.boardWidth &&
                     nextPos.y >= 0 && nextPos.y < this.level.boardHeight

    if (cmd.type === 'IF_CLEAR') {
      const isTrap = this.level.traps.some(t => t.position.x === nextPos.x && t.position.y === nextPos.y)
      const isClosedGate = this.level.gates.some(g => g.position.x === nextPos.x && g.position.y === nextPos.y && !g.isOpen)
      
      this.state.evaluatedConditions[cmd.id] = inBounds && !isTrap && !isClosedGate
    } else if (cmd.type === 'IF_GATE_OPEN') {
      const gate = this.level.gates.find(g => g.position.x === nextPos.x && g.position.y === nextPos.y)
      this.state.evaluatedConditions[cmd.id] = gate ? gate.isOpen : false
    }
  }

  private executeBasicCommand(cmd: IGCommand) {
    if (cmd.type === 'TURN_LEFT') {
      const dirs: Direction[] = ['UP', 'LEFT', 'DOWN', 'RIGHT']
      const idx = dirs.indexOf(this.state.direction)
      this.state.direction = dirs[(idx + 1) % 4]
    } else if (cmd.type === 'TURN_RIGHT') {
      const dirs: Direction[] = ['UP', 'RIGHT', 'DOWN', 'LEFT']
      const idx = dirs.indexOf(this.state.direction)
      this.state.direction = dirs[(idx + 1) % 4]
    } else if (cmd.type === 'MOVE') {
      const nextPos = this.getNextPosition()

      // Boundary check
      if (
        nextPos.x >= 0 && nextPos.x < this.level.boardWidth &&
        nextPos.y >= 0 && nextPos.y < this.level.boardHeight
      ) {
        this.state.position = nextPos
        this.checkHazards(nextPos)
      } else {
        this.state.status = 'FAILED'
      }
    }
  }

  private checkHazards(pos: IGPosition) {
    // Trap
    if (this.level.traps.some(t => t.position.x === pos.x && t.position.y === pos.y)) {
      this.state.hitTrap = true
      this.state.status = 'FAILED'
    }
    // Closed Gate
    if (this.level.gates.some(g => g.position.x === pos.x && g.position.y === pos.y && !g.isOpen)) {
      this.state.status = 'FAILED'
    }
  }

  public step(): IGGameState {
    if (this.state.status === 'SUCCESS' || this.state.status === 'FAILED') {
      return this.state
    }

    if (this.state.status === 'IDLE') {
      this.state.status = 'RUNNING'
    }

    this.state.currentStepIndex++
    if (this.state.currentStepIndex >= this.flattenedExecutionPath.length) {
      this.evaluateSuccess()
      return this.state
    }

    const step = this.flattenedExecutionPath[this.state.currentStepIndex]
    this.state.activeCommandId = step.commandId
    
    // Execute action
    step.action()
    
    // Check if failed during execution (e.g. wall)
    if ((this.state.status as string) === 'FAILED') {
      return this.state
    }
    
    // If it's the last step, evaluate success
    if (this.state.currentStepIndex === this.flattenedExecutionPath.length - 1) {
      this.evaluateSuccess()
    }

    return this.state
  }

  private evaluateSuccess() {
    const atTarget = this.state.position.x === this.level.targetPosition.x && 
                     this.state.position.y === this.level.targetPosition.y

    if (atTarget && !this.state.hitTrap) {
      this.state.status = 'SUCCESS'
    } else {
      this.state.status = 'FAILED'
    }
    this.state.activeCommandId = null
  }

  public getState(): IGGameState {
    return this.state
  }
}
