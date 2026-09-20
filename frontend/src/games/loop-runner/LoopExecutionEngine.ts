import type { LRCommand, LRGameState, LRLevel, LRPosition, Direction } from './types'

export class LoopExecutionEngine {
  private level: LRLevel
  private commands: LRCommand[]
  private state: LRGameState
  private flattenedExecutionPath: { commandId: string, action: () => void, loopId?: string, iteration?: number }[] = []

  constructor(level: LRLevel, commands: LRCommand[]) {
    this.level = level
    this.commands = commands
    this.state = {
      position: { ...level.startPosition },
      direction: level.startDirection,
      collected: [],
      status: 'IDLE',
      currentStepIndex: -1,
      loopIterations: {},
      activeCommandId: null
    }
    this.buildExecutionPath(this.commands)
  }

  private buildExecutionPath(cmds: LRCommand[], loopId?: string, iteration?: number) {
    for (const cmd of cmds) {
      if (cmd.type === 'REPEAT') {
        const times = cmd.times || 1
        for (let i = 1; i <= times; i++) {
          this.flattenedExecutionPath.push({
            commandId: cmd.id,
            loopId: cmd.id,
            iteration: i,
            action: () => {
              this.state.loopIterations[cmd.id] = i
            }
          })
          if (cmd.body) {
            this.buildExecutionPath(cmd.body, cmd.id, i)
          }
        }
      } else {
        this.flattenedExecutionPath.push({
          commandId: cmd.id,
          loopId: loopId,
          iteration: iteration,
          action: () => this.executeBasicCommand(cmd)
        })
      }
    }
  }

  private executeBasicCommand(cmd: LRCommand) {
    if (cmd.type === 'TURN_LEFT') {
      const dirs: Direction[] = ['UP', 'LEFT', 'DOWN', 'RIGHT']
      const idx = dirs.indexOf(this.state.direction)
      this.state.direction = dirs[(idx + 1) % 4]
    } else if (cmd.type === 'TURN_RIGHT') {
      const dirs: Direction[] = ['UP', 'RIGHT', 'DOWN', 'LEFT']
      const idx = dirs.indexOf(this.state.direction)
      this.state.direction = dirs[(idx + 1) % 4]
    } else if (cmd.type === 'MOVE') {
      const nextPos = { ...this.state.position }
      if (this.state.direction === 'UP') nextPos.y -= 1
      if (this.state.direction === 'DOWN') nextPos.y += 1
      if (this.state.direction === 'LEFT') nextPos.x -= 1
      if (this.state.direction === 'RIGHT') nextPos.x += 1

      // Boundary check
      if (
        nextPos.x >= 0 && nextPos.x < this.level.boardWidth &&
        nextPos.y >= 0 && nextPos.y < this.level.boardHeight
      ) {
        this.state.position = nextPos
        this.checkCollectibles(nextPos)
      } else {
        this.state.status = 'FAILED'
      }
    }
  }

  private checkCollectibles(pos: LRPosition) {
    const isCollected = this.state.collected.some(c => c.x === pos.x && c.y === pos.y)
    if (!isCollected) {
      const item = this.level.collectibles.find(c => c.x === pos.x && c.y === pos.y)
      if (item) {
        this.state.collected.push({ ...item })
      }
    }
  }

  public step(): LRGameState {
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
    const hasItems = this.state.collected.length >= this.level.requiredItems

    if (atTarget && hasItems) {
      this.state.status = 'SUCCESS'
    } else {
      this.state.status = 'FAILED'
    }
    this.state.activeCommandId = null
  }

  public getState(): LRGameState {
    return this.state
  }
}
