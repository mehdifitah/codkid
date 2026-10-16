import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Replace toggleCell completely
old_toggle = """const toggleCell = (x: number, y: number, event: MouseEvent) => {
  if (project.value?.project_type !== 'maze') return
  
  handleReset()
  
  if (event.shiftKey) {
    world.value.target = { x, y }
  } else if (event.ctrlKey || event.metaKey) {
    world.value.playerStart = { x, y }
    engine = new ExecutionEngine(world.value)
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  } else {
    // Toggle obstacle
    const existingIdx = world.value.obstacles.findIndex(o => o.x === x && o.y === y)
    const newObstacles = [...world.value.obstacles]
    if (existingIdx >= 0) {
      newObstacles.splice(existingIdx, 1)
    } else {
      newObstacles.push({ x, y })
    }
    world.value.obstacles = newObstacles
    
    engine = new ExecutionEngine(world.value)
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  }
}"""

new_toggle = """const toggleCell = (x: number, y: number, event: MouseEvent) => {
  if (project.value?.project_type !== 'maze') return
  
  if (event.shiftKey) {
    world.value.target = { x, y }
  } else if (event.ctrlKey || event.metaKey) {
    world.value.playerStart = { x, y }
  } else {
    // Toggle obstacle
    const existingIdx = world.value.obstacles.findIndex(o => o.x === x && o.y === y)
    const newObstacles = [...world.value.obstacles]
    if (existingIdx >= 0) {
      newObstacles.splice(existingIdx, 1)
    } else {
      newObstacles.push({ x, y })
    }
    world.value.obstacles = newObstacles
  }
  
  // ALWAYS rebuild the engine immediately after modifying the world map
  engine = new ExecutionEngine(world.value)
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}"""

content = content.replace(old_toggle, new_toggle)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Toggle cell fixed to universally rebuild engine!")
