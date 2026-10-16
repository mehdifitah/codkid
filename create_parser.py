import codecs

content = """import { Command } from './types';

export interface ParseResult {
  commands: Command[];
  errors: string[];
}

export class TextParser {
  static parse(code: string): ParseResult {
    const tokens = this.tokenize(code);
    const result: ParseResult = { commands: [], errors: [] };
    let current = 0;

    const parseStatement = (): Command | null => {
      if (current >= tokens.length) return null;
      const t = tokens[current];

      // Block
      if (t.type === 'punc' && t.value === '{') {
        current++;
        const blockBody: Command[] = [];
        while (current < tokens.length && tokens[current].value !== '}') {
          const stmt = parseStatement();
          if (stmt) blockBody.push(stmt);
        }
        if (current < tokens.length && tokens[current].value === '}') {
          current++;
        } else {
          result.errors.push(`Line ${t.line}: Missing closing '}'`);
        }
        // Blocks themselves aren't commands, they are lists. We handle them inside loops/ifs.
        return null; 
      }

      // Variable declaration: int x = 5;
      if (t.type === 'keyword' && t.value === 'int') {
        current++;
        const nameT = tokens[current++];
        if (!nameT || nameT.type !== 'identifier') {
          result.errors.push(`Line ${t.line}: Expected variable name`);
          return null;
        }
        if (current < tokens.length && tokens[current].value === '=') {
          current++;
          const valT = tokens[current++];
          if (!valT || valT.type !== 'number') {
            result.errors.push(`Line ${t.line}: Expected number after =`);
            return null;
          }
          this.consumeSemi(current, tokens, result, nameT.line);
          return { type: 'SET_VARIABLE', variable: nameT.value, value: Number(valT.value), sourceLine: t.line };
        }
        this.consumeSemi(current, tokens, result, nameT.line);
        return { type: 'SET_VARIABLE', variable: nameT.value, value: 0, sourceLine: t.line };
      }

      // for (int i = 0; i < 3; i++) { ... }
      if (t.type === 'keyword' && t.value === 'for') {
        current++;
        if (tokens[current]?.value === '(') current++;
        
        // Skip initialization and condition for now, just extract the number roughly
        let count = 0;
        while (current < tokens.length && tokens[current].value !== ')') {
          if (tokens[current].type === 'number') {
            count = Number(tokens[current].value); // naive grab of the loop count
          }
          current++;
        }
        if (tokens[current]?.value === ')') current++;

        if (tokens[current]?.value === '{') {
          current++;
          const body: Command[] = [];
          while (current < tokens.length && tokens[current].value !== '}') {
            const stmt = parseStatement();
            if (stmt) body.push(stmt);
          }
          if (tokens[current]?.value === '}') {
            current++;
          } else {
            result.errors.push(`Line ${t.line}: Missing closing '}' for loop`);
          }
          return { type: 'REPEAT', times: count, body, sourceLine: t.line };
        }
      }

      // if (pathClear()) { ... }
      if (t.type === 'keyword' && t.value === 'if') {
        current++;
        if (tokens[current]?.value === '(') current++;
        let condition = 'pathClear'; // simplified for now
        while (current < tokens.length && tokens[current].value !== ')') {
          current++;
        }
        if (tokens[current]?.value === ')') current++;

        const body: Command[] = [];
        if (tokens[current]?.value === '{') {
          current++;
          while (current < tokens.length && tokens[current].value !== '}') {
            const stmt = parseStatement();
            if (stmt) body.push(stmt);
          }
          if (tokens[current]?.value === '}') current++;
        }

        const elseBody: Command[] = [];
        if (current < tokens.length && tokens[current].value === 'else') {
          current++;
          if (tokens[current]?.value === '{') {
            current++;
            while (current < tokens.length && tokens[current].value !== '}') {
              const stmt = parseStatement();
              if (stmt) elseBody.push(stmt);
            }
            if (tokens[current]?.value === '}') current++;
          }
        }
        
        return { type: 'IF_CLEAR', body, elseBody, sourceLine: t.line };
      }

      // identifier (function call or var assignment)
      if (t.type === 'identifier') {
        const next = tokens[current + 1];
        if (next && next.value === '(') {
          // Function call
          const funcName = t.value;
          current += 2; // skip identifier and (
          let arg = null;
          if (tokens[current] && tokens[current].value !== ')') {
            arg = tokens[current].value;
            current++;
          }
          if (tokens[current]?.value === ')') current++;
          this.consumeSemi(current, tokens, result, t.line);

          if (funcName === 'move') return { type: 'MOVE', sourceLine: t.line };
          if (funcName === 'turnLeft') return { type: 'TURN_LEFT', sourceLine: t.line };
          if (funcName === 'turnRight') return { type: 'TURN_RIGHT', sourceLine: t.line };
          if (funcName === 'penDown') return { type: 'PEN_DOWN', sourceLine: t.line };
          if (funcName === 'penUp') return { type: 'PEN_UP', sourceLine: t.line };
          if (funcName === 'say') return { type: 'SAY', message: arg?.replace(/"/g, ''), sourceLine: t.line };
          
          result.errors.push(`Line ${t.line}: Unknown function '${funcName}()'`);
          return null;
        } 
        else if (next && next.value === '++') {
          current += 2;
          this.consumeSemi(current, tokens, result, t.line);
          return { type: 'INCREMENT', variable: t.value, sourceLine: t.line };
        }
        else if (next && next.value === '+=') {
          current += 2;
          const valT = tokens[current++];
          this.consumeSemi(current, tokens, result, t.line);
          return { type: 'SET_VARIABLE', variable: t.value, value: Number(valT.value), sourceLine: t.line }; // rough
        }
      }

      current++; // Skip unknown
      return null;
    };

    while (current < tokens.length) {
      const stmt = parseStatement();
      if (stmt) result.commands.push(stmt);
    }

    return result;
  }

  private static consumeSemi(current: number, tokens: any[], result: ParseResult, line: number) {
    // Semi colons are somewhat optional but we check for them
    if (tokens[current]?.value === ';') {
      tokens.splice(current, 1); // remove it so cursor stays accurate
    } else {
      result.errors.push(`Line ${line}: Missing semicolon`);
    }
  }

  private static tokenize(code: string) {
    const tokens = [];
    const regex = /\s*(?:\/\/[^\n]*|\/\*[\s\S]*?\*\/|"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|\b(?:if|else|for|while|int)\b|\b[a-zA-Z_]\w*\b|\d+\.?\d*|\+\+|--|\+=|-=|==|!=|<=|>=|&&|\|\||[{}()\[\];,=<>!+\-*/])\s*/g;
    let match;
    let line = 1;
    let lastIndex = 0;

    while ((match = regex.exec(code)) !== null) {
      const skipped = code.substring(lastIndex, match.index);
      line += (skipped.match(/\n/g) || []).length;
      lastIndex = regex.lastIndex;

      let val = match[0].trim();
      line += (match[0].substring(0, match[0].indexOf(val)).match(/\n/g) || []).length;

      if (val.startsWith('//') || val.startsWith('/*')) continue;

      let type = 'unknown';
      if (/^[a-zA-Z_]\w*$/.test(val)) {
        if (['if', 'else', 'for', 'int'].includes(val)) type = 'keyword';
        else type = 'identifier';
      } else if (/^\d+/.test(val)) {
        type = 'number';
      } else if (val.startsWith('"') || val.startsWith("'")) {
        type = 'string';
      } else {
        type = 'punc';
      }

      tokens.push({ type, value: val, line });
      line += (val.match(/\n/g) || []).length;
    }
    return tokens;
  }
}
"""
with codecs.open("frontend/src/coding-engine/TextParser.ts", "w", "utf-8") as f:
    f.write(content)

print("TextParser created.")
