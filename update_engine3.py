import re
import codecs

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_logic = """case 'SAY':
        this.currentState.speechMessage = command.message;
        this.currentState.speechCharacter = command.character || '';
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;
      case 'WAIT':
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
      case 'ASK':
        this.currentState.status = 'WAITING_FOR_INPUT';
        this.currentState.activeQuestion = {
          text: command.question,
          options: command.options || [],
          variable: command.variable || 'choice'
        };
        break;"""

content = re.sub(
    r"case 'SAY':\s+this\.currentState\.speechMessage = command\.message;\s+if \(this\.stack\.length > 0\) this\.stack\[this\.stack\.length - 1\]\.pc\+\+;\s+break;",
    new_logic,
    content
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Injected via Regex!")
