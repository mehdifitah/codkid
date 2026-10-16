import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_toggle = """const toggleCell = (x: number, y: number) => {
  if (project.value?.project_type !== 'maze') return;

  if (activeTool.value === 'start') {
    world.value.playerStart = { x, y }
    engine = new ExecutionEngine(world.value)
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  } else if (activeTool.value === 'goal') {
    world.value.target = { x, y }
  } else if (activeTool.value === 'wall') {
    if (!world.value.obstacles.find(o => o.x === x && o.y === y)) {
      world.value.obstacles.push({ x, y })
    }
  } else if (activeTool.value === 'erase') {
    world.value.obstacles = world.value.obstacles.filter(o => o.x !== x || o.y !== y)
    if (world.value.target.x === x && world.value.target.y === y) {
      world.value.target = { x: -1, y: -1 }
    }
  }
}"""

new_toggle = """const toggleCell = (x: number, y: number) => {
  if (project.value?.project_type !== 'maze') return;

  if (activeTool.value === 'start') {
    // Prevent start and goal being the same
    if (world.value.target.x === x && world.value.target.y === y) return;
    // Remove wall if exists
    world.value.obstacles = world.value.obstacles.filter(o => o.x !== x || o.y !== y)
    
    world.value.playerStart = { x, y }
    engine = new ExecutionEngine(world.value)
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  } else if (activeTool.value === 'goal') {
    // Prevent start and goal being the same
    if (world.value.playerStart.x === x && world.value.playerStart.y === y) return;
    // Remove wall if exists
    world.value.obstacles = world.value.obstacles.filter(o => o.x !== x || o.y !== y)
    
    world.value.target = { x, y }
  } else if (activeTool.value === 'wall') {
    // Prevent wall on start or goal
    if (world.value.playerStart.x === x && world.value.playerStart.y === y) return;
    if (world.value.target.x === x && world.value.target.y === y) return;
    
    if (!world.value.obstacles.find(o => o.x === x && o.y === y)) {
      world.value.obstacles.push({ x, y })
    }
  } else if (activeTool.value === 'erase') {
    world.value.obstacles = world.value.obstacles.filter(o => o.x !== x || o.y !== y)
    if (world.value.target.x === x && world.value.target.y === y) {
      world.value.target = { x: -1, y: -1 }
    }
  }
}"""

content = content.replace(old_toggle, new_toggle)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated toggleCell validation")
