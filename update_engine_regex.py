import codecs, re

filepath = 'frontend/src/coding-engine/ExecutionEngine.ts'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Replace switch
if "case 'PEN_DOWN':" not in content:
    content = re.sub(r"      switch \(command\.type\) \{\s*case 'MOVE':", 
"""      switch (command.type) {
        case 'PEN_DOWN':
          this.currentState.penDown = true;
          if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
          break;
        case 'PEN_UP':
          this.currentState.penDown = false;
          if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
          break;
        case 'SAY':
          this.currentState.speechMessage = command.message;
          if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
          break;
        case 'CHANGE_SCENE':
          this.currentState.sceneBackground = command.scene;
          if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
          break;
        case 'MOVE':""", content)

# Replace reset
if "sceneBackground: 'day'" not in content:
    content = re.sub(r"collectiblesCollected: 0\s*\};",
"""collectiblesCollected: 0,
      penDown: false,
      drawnLines: [],
      speechMessage: '',
      sceneBackground: 'day'
    };""", content)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Updated ExecutionEngine.ts with regex!")
