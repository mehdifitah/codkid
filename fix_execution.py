import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Add a timeout handle
old_setup = """let engine = new ExecutionEngine(world.value)
const engineState = ref<ExecutionState>(JSON.parse(JSON.stringify(engine.currentState)))
const status = computed(() => engineState.value.status)"""

new_setup = """let engine = new ExecutionEngine(world.value)
const engineState = ref<ExecutionState>(JSON.parse(JSON.stringify(engine.currentState)))
const status = computed(() => engineState.value.status)
let executionTimeout: any = null"""

content = content.replace(old_setup, new_setup)

# Update handleRun and handleReset
old_run_block = """const handleRun = async () => {
  if (!workspace) return
  handleReset() // Reset before run
  
  const commands = BlockParser.parseWorkspace(workspace)
  engine.loadProgram(commands)
  
  const executeNext = () => {
    engine.step()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
    
    if (engineState.value.status === 'RUNNING') {
      setTimeout(executeNext, 300)
    }
  }
  executeNext()
}

const handleReset = () => {
  engine = new ExecutionEngine(world.value)
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}"""

new_run_block = """const handleRun = async () => {
  if (!workspace) return
  handleReset() // Reset before run
  
  const commands = BlockParser.parseWorkspace(workspace)
  engine.loadProgram(commands)
  
  const executeNext = () => {
    engine.step()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
    
    if (engineState.value.status === 'RUNNING') {
      executionTimeout = setTimeout(executeNext, 300)
    }
  }
  executeNext()
}

const handleReset = () => {
  if (executionTimeout) {
    clearTimeout(executionTimeout)
    executionTimeout = null
  }
  engine = new ExecutionEngine(world.value)
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}"""

content = content.replace(old_run_block, new_run_block)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Execution loop fixed!")
