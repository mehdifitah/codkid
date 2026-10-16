import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# I need to update the default world initialization based on project_type!
# Wait, world is a ref initialized BEFORE data is fetched.
# But when data is fetched in onMounted:
old_fetch = """        if (data.blocks_data && data.blocks_data !== '{}') {
          const json = JSON.parse(data.blocks_data)
          if (json.codekid_world) {
            world.value = json.codekid_world
            engine = new ExecutionEngine(world.value)
            engineState.value = JSON.parse(JSON.stringify(engine.currentState))
          }"""

new_fetch = """        if (!data.blocks_data || data.blocks_data === '{}') {
          if (data.project_type === 'draw') {
            world.value = {
              width: 400, height: 400,
              playerStart: { x: 200, y: 200 },
              playerStartDirection: 'NORTH',
              target: { x: -1, y: -1 },
              obstacles: []
            };
          }
        }
        
        if (data.blocks_data && data.blocks_data !== '{}') {
          const json = JSON.parse(data.blocks_data)
          if (json.codekid_world) {
            world.value = json.codekid_world
          }
        }
        
        engine = new ExecutionEngine(world.value)
        engineState.value = JSON.parse(JSON.stringify(engine.currentState))"""

# Wait, `engine` and `engineState` are currently re-assigned in onMounted:
# Let's cleanly replace the initialization block.
old_inject = """        if (data.blocks_data && data.blocks_data !== '{}') {
          const json = JSON.parse(data.blocks_data)
          if (json.codekid_world) {
            world.value = json.codekid_world
            engine = new ExecutionEngine(world.value)
            engineState.value = JSON.parse(JSON.stringify(engine.currentState))
          }
          if (json.blocks) {
              Blockly.serialization.workspaces.load(json, workspace)
          }
          if (json.text_code) {
              textCode.value = json.text_code
          }
          if (json.codingMode) {
              codingMode.value = json.codingMode
          }
        } else {
          showGuide.value = true
        }"""

new_inject = """        if (!data.blocks_data || data.blocks_data === '{}') {
          if (data.project_type === 'draw') {
            world.value = {
              width: 400, height: 400,
              playerStart: { x: 200, y: 200 },
              playerStartDirection: 'NORTH',
              target: { x: -1, y: -1 },
              obstacles: []
            };
          }
        }
        
        if (data.blocks_data && data.blocks_data !== '{}') {
          const json = JSON.parse(data.blocks_data)
          if (json.codekid_world) {
            world.value = json.codekid_world
          }
        }
        
        engine = new ExecutionEngine(world.value)
        engineState.value = JSON.parse(JSON.stringify(engine.currentState))

        if (data.blocks_data && data.blocks_data !== '{}') {
          const json = JSON.parse(data.blocks_data)
          if (json.blocks) Blockly.serialization.workspaces.load(json, workspace)
          if (json.text_code) textCode.value = json.text_code
          if (json.codingMode) codingMode.value = json.codingMode
        } else {
          showGuide.value = true
        }"""

content = content.replace(old_inject, new_inject)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated ProjectEditorView.vue for World initialization")
