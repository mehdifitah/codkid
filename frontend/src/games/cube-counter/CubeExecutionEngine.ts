import { ref, reactive } from 'vue'
import type { CubeCommand, CubeLevel, CubeGameState } from './types'

export function useCubeEngine() {
  const state = reactive<CubeGameState>({
    x: 0,
    cubePosition: 0,
    targetPosition: 0,
    currentStep: -1,
    status: 'IDLE'
  })

  const currentLevel = ref<CubeLevel | null>(null)
  const commands = ref<CubeCommand[]>([])
  const delayMs = 600

  function loadLevel(level: CubeLevel) {
    currentLevel.value = level
    commands.value = []
    resetState()
  }

  function resetState() {
    if (!currentLevel.value) return
    state.x = currentLevel.value.startX
    state.cubePosition = currentLevel.value.startX
    state.targetPosition = currentLevel.value.targetX
    state.currentStep = -1
    state.status = 'IDLE'
  }

  function addCommand(type: 'INCREMENT' | 'DECREMENT') {
    commands.value.push({ id: Math.random().toString(36).substr(2, 9), type })
  }

  function removeCommand(index: number) {
    commands.value.splice(index, 1)
  }

  function clearCommands() {
    commands.value = []
  }

  // Execute a single step and update state
  function executeStep(stepIndex: number): boolean {
    if (!currentLevel.value) return false
    if (stepIndex >= commands.value.length) return false
    
    state.currentStep = stepIndex
    const cmd = commands.value[stepIndex]
    
    let newX = state.x
    if (cmd.type === 'INCREMENT') newX += 1
    if (cmd.type === 'DECREMENT') newX -= 1

    // Bounds check
    if (newX < currentLevel.value.minX || newX > currentLevel.value.maxX) {
      state.status = 'FAILED'
      return false
    }

    state.x = newX
    state.cubePosition = newX
    return true
  }

  // Validate end condition
  function validateSuccess() {
    if (state.status === 'FAILED') return // Already failed from out of bounds
    if (state.x === state.targetPosition) {
      state.status = 'SUCCESS'
    } else {
      state.status = 'FAILED'
    }
  }

  // Full sequential run
  async function runAll() {
    if (!currentLevel.value || commands.value.length === 0) return
    
    resetState()
    state.status = 'RUNNING'
    
    for (let i = 0; i < commands.value.length; i++) {
      if (state.status !== 'RUNNING') break // If stopped or failed
      
      const success = executeStep(i)
      if (!success) break

      await new Promise(resolve => setTimeout(resolve, delayMs))
    }

    if (state.status === 'RUNNING') {
      validateSuccess()
    }
  }

  // Run just one step manually
  function step() {
    if (!currentLevel.value || commands.value.length === 0) return
    
    if (state.status === 'IDLE') {
      resetState()
      state.status = 'RUNNING'
    }
    
    if (state.status !== 'RUNNING') return

    const nextIndex = state.currentStep + 1
    
    if (nextIndex < commands.value.length) {
      executeStep(nextIndex)
      
      // If that was the last step, validate immediately
      if (nextIndex === commands.value.length - 1) {
        // Wait a tiny bit for UI update before showing success/fail
        setTimeout(() => validateSuccess(), delayMs)
      }
    } else {
      validateSuccess()
    }
  }

  return {
    state,
    currentLevel,
    commands,
    loadLevel,
    resetState,
    addCommand,
    removeCommand,
    clearCommands,
    runAll,
    step
  }
}
