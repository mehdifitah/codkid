import codecs

filepath = "frontend/src/coding-engine/TextParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_func = """          if (funcName === 'move') return { type: 'MOVE', distance: numArg0 || 1, sourceLine: t.line };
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
          if (funcName === 'wait') return { type: 'WAIT', seconds: numArg0 || 1, sourceLine: t.line };
          if (funcName === 'show') return { type: 'SHOW_CHARACTER', character: args[0], sourceLine: t.line };
          if (funcName === 'hide') return { type: 'HIDE_CHARACTER', character: args[0], sourceLine: t.line };"""

new_func = """          if (funcName === 'move') {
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
          if (funcName === 'hide') return { type: 'HIDE_OBJECT', id: args[0], sourceLine: t.line };"""

content = content.replace(old_func, new_func)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("TextParser.ts updated with Blank Canvas functions")
