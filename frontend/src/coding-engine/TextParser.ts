import type { Command } from './types';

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
        return null; 
      }

      // Variable declaration: int x = ...;
      if (t.type === 'keyword' && t.value === 'int') {
        current++;
        const nameT = tokens[current++];
        if (!nameT || nameT.type !== 'identifier') {
          result.errors.push(`Line ${t.line}: Expected variable name`);
          return null;
        }
        if (current < tokens.length && tokens[current].value === '=') {
          current++;
          
          // Check if RHS is a function call
          if (tokens[current] && tokens[current].type === 'identifier' && tokens[current+1] && tokens[current+1].value === '(') {
            const funcName = tokens[current].value;
            current += 2; // skip identifier and (
            
            const args = [];
            while (current < tokens.length && tokens[current].value !== ')') {
              if (tokens[current].value !== ',') {
                args.push(tokens[current].value.replace(/^["']|["']$/g, ''));
              }
              current++;
            }
            if (tokens[current]?.value === ')') current++;
            
            this.consumeSemi(current, tokens, result, nameT.line);
            
            if (funcName === 'ask') {
              return { type: 'ASK', variable: nameT.value, question: args[0], options: args.slice(1), sourceLine: t.line };
            }
          }
          
          // Else number
          const valT = tokens[current++];
          this.consumeSemi(current, tokens, result, nameT.line);
          return { type: 'SET_VARIABLE', variable: nameT.value, value: Number(valT?.value || 0), sourceLine: t.line };
        }
        this.consumeSemi(current, tokens, result, nameT.line);
        return { type: 'SET_VARIABLE', variable: nameT.value, value: 0, sourceLine: t.line };
      }

      // repeat(3) { ... }
      if ((t.type === 'keyword' || t.type === 'identifier') && t.value === 'repeat') {
        current++;
        if (tokens[current]?.value === '(') current++;
        let count = 0;
        while (current < tokens.length && tokens[current].value !== ')') {
          if (tokens[current].type === 'number') {
            count = Number(tokens[current].value);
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
            result.errors.push(`Line ${t.line}: Missing closing '}' for repeat loop`);
          }
          return { type: 'REPEAT', times: count, body, sourceLine: t.line };
        }
        result.errors.push(`Line ${t.line}: Expected '{' after repeat(...)`);
        return null;
      }

      // for (int i = 0; i < 3; i++) { ... }
      if (t.type === 'keyword' && t.value === 'for') {
        current++;
        if (tokens[current]?.value === '(') current++;
        let count = 0;
        while (current < tokens.length && tokens[current].value !== ')') {
          if (tokens[current].type === 'number') {
            count = Number(tokens[current].value);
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
          if (tokens[current]?.value === '}') current++;
          return { type: 'REPEAT', times: count, body, sourceLine: t.line };
        }
      }

      // if (...) { ... }
      if (t.type === 'keyword' && t.value === 'if') {
        current++;
        if (tokens[current]?.value === '(') current++;
        
        // Parse condition
        let left = '';
        let op = '';
        let right = '';
        
        
        if (tokens[current] && (tokens[current].value === 'pathClear' || tokens[current].value === 'pathIsClear')) {
            left = 'pathClear';
            current++;
            if (tokens[current]?.value === '(') current++;
            if (tokens[current]?.value === ')') current++;
        } else if (tokens[current] && tokens[current].value === 'touching') {
            
            op = 'TOUCHING';
            current++;
            if (tokens[current]?.value === '(') current++;
            if (tokens[current] && tokens[current].type === 'string') {
              left = tokens[current].value.replace(/^["']|["']$/g, '');
              current++;
            }
            if (tokens[current]?.value === ',') current++;
            if (tokens[current] && tokens[current].type === 'string') {
              right = tokens[current].value.replace(/^["']|["']$/g, '');
              current++;
            }
            if (tokens[current]?.value === ')') current++;
        } else {
            if (tokens[current] && tokens[current].value !== ')') left = tokens[current++].value;
            if (tokens[current] && tokens[current].value !== ')') op = tokens[current++].value;
            if (tokens[current] && tokens[current].value !== ')') right = tokens[current++].value;
        }

        while (current < tokens.length && tokens[current].value !== ')') current++;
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
        
        if (left === 'pathClear') {
          return { type: 'IF_CLEAR', body, elseBody, sourceLine: t.line };
        } else {
          return { type: 'IF', condition: { left, operator: op, right }, body, elseBody, sourceLine: t.line };
        }
      }

      // identifier (function call or var assignment)
      if (t.type === 'identifier') {
        const next = tokens[current + 1];
        if (next && next.value === '(') {
          const funcName = t.value;
          current += 2;
          
          const args: string[] = [];
          while (current < tokens.length && tokens[current].value !== ')') {
            if (tokens[current].value !== ',') {
              args.push(tokens[current].value.replace(/^["']|["']$/g, ''));
            }
            current++;
          }
          if (tokens[current]?.value === ')') current++;
          this.consumeSemi(current, tokens, result, t.line);

          let numArg0 = 0;
          if (args[0] && !isNaN(Number(args[0]))) numArg0 = Number(args[0]);
          
          if (funcName === 'move') {
            if (args.length === 3) return { type: 'MOVE_OBJECT', id: args[0], dx: Number(args[1]), dy: Number(args[2]), sourceLine: t.line };
            return { type: 'MOVE', distance: numArg0 || 1, sourceLine: t.line };
          }
          if (funcName === 'turnLeft') return { type: 'TURN_LEFT', angle: numArg0 || 90, sourceLine: t.line };
          if (funcName === 'turnRight') return { type: 'TURN_RIGHT', angle: numArg0 || 90, sourceLine: t.line };
          if (funcName === 'penDown') return { type: 'PEN_DOWN', sourceLine: t.line };
          if (funcName === 'penUp') return { type: 'PEN_UP', sourceLine: t.line };
          if (funcName === 'say') {
            if (args.length > 1) return { type: 'SAY', character: args[0], message: args[1], sourceLine: t.line };
            return { type: 'SAY', message: args[0], sourceLine: t.line };
          }
          if (funcName === 'changeScene' || funcName === 'scene') return { type: 'CHANGE_SCENE', scene: args[0], sourceLine: t.line };
          if (funcName === 'print') return { type: 'PRINT', message: args[0], sourceLine: t.line };
          if (funcName === 'showScore') {
             // can pass string or number (variable). If it's a variable, we just pass the raw string and Engine resolves it.
             return { type: 'SHOW_SCORE', value: args[0], sourceLine: t.line };
          }
          if (funcName === 'wait') return { type: 'WAIT', seconds: numArg0 || 1, sourceLine: t.line };
          if (funcName === 'show') return { type: 'SHOW_OBJECT', id: args[0], sourceLine: t.line };
          if (funcName === 'hide') return { type: 'HIDE_OBJECT', id: args[0], sourceLine: t.line };
          
          result.errors.push(`Line ${t.line}: Unknown command '${funcName}'`);
          return null;
        } 
        else if (next && next.value === '++') {
          current += 2;
          this.consumeSemi(current, tokens, result, t.line);
          return { type: 'INCREMENT', variable: t.value, sourceLine: t.line };
        }
        else if (next && next.value === '--') {
          current += 2;
          this.consumeSemi(current, tokens, result, t.line);
          return { type: 'DECREMENT', variable: t.value, sourceLine: t.line };
        }
        else if (next && next.value === '+=') {
          current += 2;
          const valT = tokens[current++];
          this.consumeSemi(current, tokens, result, t.line);
          return { type: 'ADD_TO_VARIABLE', variable: t.value, value: Number(valT?.value || 0), sourceLine: t.line }; 
        }
        else if (next && next.value === '-=') {
          current += 2;
          const valT = tokens[current++];
          this.consumeSemi(current, tokens, result, t.line);
          return { type: 'ADD_TO_VARIABLE', variable: t.value, value: -Number(valT?.value || 0), sourceLine: t.line }; 
        }
        else if (next && next.value === '=') {
          current += 2;
          const valT = tokens[current++];
          this.consumeSemi(current, tokens, result, t.line);
          return { type: 'SET_VARIABLE', variable: t.value, value: Number(valT?.value || 0), sourceLine: t.line }; 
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

  private static consumeSemi(current: number, tokens: any[], _result: ParseResult, _line: number) {
    if (tokens[current]?.value === ';') {
      tokens.splice(current, 1);
    }
  }

  private static tokenize(code: string) {
    const tokens: any[] = [];
    let line = 1;

    const tokenRegexes = [
      { type: 'comment', regex: /^\/\/.*/ },
      { type: 'comment_multi', regex: /^\/\*[\s\S]*?\*\// },
      { type: 'string', regex: /^"(?:[^"\\]|\\.)*"/ },
      { type: 'string', regex: /^'(?:[^'\\]|\\.)*'/ },
      { type: 'keyword', regex: /^(?:if|else|for|while|repeat|int)\b/ },
      { type: 'identifier', regex: /^[a-zA-Z_]\w*\b/ },
      { type: 'number', regex: /^\d+\.?\d*/ },
      { type: 'punc', regex: /^(?:\+\+|--|\+=|-=|==|!=|<=|>=|&&|\|\||[{}()\[\];,=<>!+\-*/])/ },
      { type: 'whitespace', regex: /^\s+/ }
    ];

    let remaining = code;
    
    while (remaining.length > 0) {
      let matched = false;
      for (const { type, regex } of tokenRegexes) {
        const m = remaining.match(regex);
        if (m) {
          const val = m[0];
          if (type !== 'whitespace' && type !== 'comment' && type !== 'comment_multi') {
             tokens.push({ type, value: val, line });
          }
          line += (val.match(/\n/g) || []).length;
          remaining = remaining.substring(val.length);
          matched = true;
          break;
        }
      }
      if (!matched) {
        remaining = remaining.substring(1);
      }
    }
    
    return tokens;
  }
}

