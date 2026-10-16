import codecs

filepath = "frontend/src/coding-engine/TextParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_eq = """          else if (next && next.value === '=') {
            current += 2;
            const valT = tokens[current++];
            this.consumeSemi(current, tokens, result, t.line);
            return { type: 'SET_VARIABLE', variable: t.value, value: Number(valT?.value || 0), sourceLine: t.line }; 
          }"""

new_eq = """          else if (next && next.value === '=') {
            current += 2;
            let valT = tokens[current++];
            
            // Check for var = var + val;
            if (tokens[current] && tokens[current].value === '+') {
               current++; // skip '+'
               let addT = tokens[current++];
               this.consumeSemi(current, tokens, result, t.line);
               // For simplicity, we just output an INCREMENT or SET_VARIABLE logic
               // Since our AST commands are limited, if it's `score = score + 10`, we can translate it to a SET_VARIABLE that is evaluated at runtime, or just a new command 'ADD_TO_VARIABLE'
               return { type: 'ADD_TO_VARIABLE', variable: t.value, value: Number(addT?.value || 0), sourceLine: t.line };
            }

            this.consumeSemi(current, tokens, result, t.line);
            return { type: 'SET_VARIABLE', variable: t.value, value: Number(valT?.value || 0), sourceLine: t.line }; 
          }"""

content = content.replace(old_eq, new_eq)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated parser to support var = var + val")

filepath_engine = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath_engine, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_eng = """      case 'INCREMENT':
        if (this.currentState.variables[command.variable] !== undefined) {
          this.currentState.variables[command.variable]++;
        } else {
          this.currentState.variables[command.variable] = 1;
        }
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;"""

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

content = content.replace(old_eng, new_eng)

with codecs.open(filepath_engine, "w", "utf-8") as f:
    f.write(content)

print("Updated engine to support ADD_TO_VARIABLE")
