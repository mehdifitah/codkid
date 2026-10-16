import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_init = """      } else if (data.project_type === 'free') {
        textCode.value = "int score = 0;\nscore++;\nprint(score);\n";
      } else {"""

new_init = """      } else if (data.project_type === 'free') {
        world.value = {
          width: 400, height: 300,
          playerStart: { x: 50, y: 50 },
          playerStartDirection: 'EAST',
          target: { x: -1, y: -1 },
          obstacles: [],
          objects: [
            { id: 'hero', type: 'character', x: 50, y: 150, visible: true }
          ],
          stageBackground: ''
        };
        textCode.value = "move(\"hero\", 50, 0);\n";
      } else {"""

content = content.replace(old_init, new_init)

# Check if `data.settings` is used to restore objects
old_blocks_data = """    if (data.blocks_data && data.blocks_data !== '{}') {
      const json = JSON.parse(data.blocks_data)
      if (json.codekid_world) {
        // ... handled below in my script logic ...
      }
    }"""

# Actually, I need to restore `world.value` objects from `data.settings` if it exists.
# Let's search for `data.settings` in `ProjectEditorView.vue`.
