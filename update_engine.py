import codecs

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Insert the waiting logic at the top of step()
old_step = """  public step(): ExecutionStepRecord | null {
    if (this.currentState.status === 'ERROR' || this.currentState.status === 'SUCCESS' || this.currentState.status === 'FAILED') {
      return null;
    }

    if (this.currentState.step === 0) {
      this.emitEvent('PROGRAM_STARTED', 'Program started');
      this.currentState.status = 'RUNNING';
    }

    // Process stack"""

new_step = """  public step(): ExecutionStepRecord | null {
    if (this.currentState.status === 'ERROR' || this.currentState.status === 'SUCCESS' || this.currentState.status === 'FAILED') {
      return null;
    }

    if (this.currentState.status === 'WAITING') {
      if (Date.now() >= (this.currentState.resumeTime || 0)) {
        this.currentState.status = 'RUNNING';
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
      } else {
        return null;
      }
    }
    
    if (this.currentState.status === 'WAITING_FOR_INPUT') {
      return null;
    }

    if (this.currentState.step === 0) {
      this.emitEvent('PROGRAM_STARTED', 'Program started');
      this.currentState.status = 'RUNNING';
    }

    // Process stack"""

content = content.replace(old_step, new_step)

# Add the new commands to the switch statement
old_say = """        case 'SAY':
          this.currentState.speechMessage = command.message;
          if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
          break;"""

new_say = """        case 'SAY':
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

content = content.replace(old_say, new_say)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ExecutionEngine.ts updated")
