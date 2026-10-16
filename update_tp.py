import codecs

filepath = "frontend/src/coding-engine/TextParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_move = """          if (funcName === 'move') return { type: 'MOVE', sourceLine: t.line };
          if (funcName === 'turnLeft') return { type: 'TURN_LEFT', sourceLine: t.line };
          if (funcName === 'turnRight') return { type: 'TURN_RIGHT', sourceLine: t.line };"""

new_move = """          let numArg = 0;
          if (arg && !isNaN(Number(arg))) numArg = Number(arg);
          
          if (funcName === 'move') return { type: 'MOVE', distance: numArg || 1, sourceLine: t.line };
          if (funcName === 'turnLeft') return { type: 'TURN_LEFT', angle: numArg || 90, sourceLine: t.line };
          if (funcName === 'turnRight') return { type: 'TURN_RIGHT', angle: numArg || 90, sourceLine: t.line };"""

content = content.replace(old_move, new_move)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated TextParser.ts")
