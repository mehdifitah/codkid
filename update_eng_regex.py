import codecs
import re

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

new_eng = """      case 'INCREMENT':
        if (this.currentState.variables[command.variable] !== undefined) {
          this.currentState.variables[command.variable]++;
        } else {
          this.currentState.variables[command.variable] = 1;
        }
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;
      case 'ADD_TO_VARIABLE':
        if (this.currentState.variables[command.variable] !== undefined) {
          this.currentState.variables[command.variable] += command.value;
        } else {
          this.currentState.variables[command.variable] = command.value;
        }
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;"""

content = re.sub(
    r"      case 'INCREMENT':.*?        break;",
    new_eng,
    content,
    flags=re.DOTALL
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)
print("ExecutionEngine.ts ADD_TO_VARIABLE regex fix")
