import codecs
import re

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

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

content = re.sub(
    r"      } else if \(data\.project_type === 'free'\) \{.*?      \} else \{",
    new_init,
    content,
    flags=re.DOTALL
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ProjectEditorView.vue Blank Canvas initialization inserted")
