import codecs

filepath_engine = "frontend/src/coding-engine/ExecutionEngine.ts"
filepath_types = "frontend/src/coding-engine/types.ts"

# 1. Update types.ts
with codecs.open(filepath_types, "r", "utf-8") as f:
    types_content = f.read()

types_content = types_content.replace(
    "sceneBackground?: string;",
    "sceneBackground?: string;\n  consoleOutput?: string[];"
)
with codecs.open(filepath_types, "w", "utf-8") as f:
    f.write(types_content)

# 2. Update ExecutionEngine.ts
with codecs.open(filepath_engine, "r", "utf-8") as f:
    engine_content = f.read()

old_print = """      case 'PRINT':
        // For Sandbox / Blank canvas
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;"""

new_print = """      case 'PRINT':
        if (!this.currentState.consoleOutput) this.currentState.consoleOutput = [];
        let msg = command.message;
        // If it's a variable, look it up
        if (msg && !msg.startsWith('"') && !msg.startsWith("'") && this.currentState.variables[msg] !== undefined) {
          msg = this.currentState.variables[msg];
        } else if (msg) {
          msg = msg.replace(/['"]/g, '');
        }
        this.currentState.consoleOutput.push(String(msg));
        if (this.stack.length > 0) this.stack[this.stack.length - 1].pc++;
        break;"""

engine_content = engine_content.replace(old_print, new_print)

with codecs.open(filepath_engine, "w", "utf-8") as f:
    f.write(engine_content)

print("Updated types and ExecutionEngine for PRINT")
