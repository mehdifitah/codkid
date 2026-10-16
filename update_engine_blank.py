import codecs

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_cases = """      case 'WAIT':
        this.currentState.status = 'WAITING';
        this.currentState.resumeTime = Date.now() + ((command.seconds || 1) * 1000);
        break;
      case 'SHOW_CHARACTER':
        if (!this.currentState.characters) this.currentState.characters = [];
        if (!this.currentState.characters.find(c => c.name === command.character)) {
          this.currentState.characters.push({ name: command.character, x: 50, y: 50 });
        }
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;
      case 'HIDE_CHARACTER':
        if (this.currentState.characters) {
          this.currentState.characters = this.currentState.characters.filter(c => c.name !== command.character);
        }
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;
      case 'ASK':"""

new_cases = """      case 'WAIT':
        this.currentState.status = 'WAITING';
        this.currentState.resumeTime = Date.now() + ((command.seconds || 1) * 1000);
        break;
      case 'SHOW_OBJECT':
      case 'SHOW_CHARACTER':
        // Handle both characters array (story) and objects array (blank canvas)
        if (!this.currentState.characters) this.currentState.characters = [];
        if (!this.currentState.characters.find(c => c.name === (command.character || command.id))) {
          this.currentState.characters.push({ name: (command.character || command.id), x: 50, y: 50 });
        }
        if (this.currentState.objects) {
          const obj = this.currentState.objects.find(o => o.id === command.id);
          if (obj) obj.visible = true;
        }
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;
      case 'HIDE_OBJECT':
      case 'HIDE_CHARACTER':
        if (this.currentState.characters) {
          this.currentState.characters = this.currentState.characters.filter(c => c.name !== (command.character || command.id));
        }
        if (this.currentState.objects) {
          const obj = this.currentState.objects.find(o => o.id === command.id);
          if (obj) obj.visible = false;
        }
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;
      case 'MOVE_OBJECT':
        if (this.currentState.objects) {
          const obj = this.currentState.objects.find(o => o.id === command.id);
          if (obj) {
             obj.x += command.dx;
             obj.y += command.dy;
          }
        }
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;
      case 'SHOW_SCORE':
        let scoreVal = 0;
        if (this.currentState.variables[command.value] !== undefined) {
           scoreVal = this.currentState.variables[command.value];
        } else {
           scoreVal = Number(command.value) || 0;
        }
        this.currentState.score = scoreVal;
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;
      case 'ASK':"""

content = content.replace(old_cases, new_cases)

# Now update evaluateCondition to handle TOUCHING
old_eval = """      switch (condition.operator) {
        case '==': return leftVal === rightVal;
        case '>': return leftVal > rightVal;
        case '<': return leftVal < rightVal;
        case '>=': return leftVal >= rightVal;
        case '<=': return leftVal <= rightVal;
        case 'TRUTHY': return leftVal > 0;
        default: return false;
      }"""

new_eval = """      switch (condition.operator) {
        case '==': return leftVal === rightVal;
        case '>': return leftVal > rightVal;
        case '<': return leftVal < rightVal;
        case '>=': return leftVal >= rightVal;
        case '<=': return leftVal <= rightVal;
        case 'TRUTHY': return leftVal > 0;
        case 'TOUCHING':
           if (this.currentState.objects) {
             const o1 = this.currentState.objects.find(o => o.id === condition.left);
             const o2 = this.currentState.objects.find(o => o.id === condition.right);
             if (o1 && o2 && o1.visible && o2.visible) {
               // 50x50 bounding box overlap
               return Math.abs(o1.x - o2.x) < 50 && Math.abs(o1.y - o2.y) < 50;
             }
           }
           return false;
        default: return false;
      }"""

content = content.replace(old_eval, new_eval)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ExecutionEngine.ts updated with Blank Canvas execution logic")
