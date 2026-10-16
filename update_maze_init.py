import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_maze_init = """      } else {
        textCode.value = "move();\\nturnRight();\\nmove();\\n";
      }"""

new_maze_init = """      } else {
        if (data.project_type === 'maze') {
          world.value = {
            width: 6, height: 5,
            playerStart: { x: 1, y: 1 },
            playerStartDirection: 'EAST',
            target: { x: 4, y: 1 },
            obstacles: [{x:2, y:0}, {x:2, y:2}, {x:2, y:3}, {x:3, y:2}]
          };
          textCode.value = "move();\\nmove();\\nmove();\\n";
        } else {
          textCode.value = "move();\\nturnRight();\\nmove();\\n";
        }
      }"""

content = content.replace(old_maze_init, new_maze_init)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated Maze Builder initial world")
