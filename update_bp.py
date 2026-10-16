import codecs

filepath = "frontend/src/coding-engine/BlockParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_parsers = """      else if (currentBlock.type === 'codekid_draw_move') {
        commands.push({ type: 'MOVE', distance: Number(currentBlock.getFieldValue('DISTANCE')) })
      }
      else if (currentBlock.type === 'codekid_draw_turn') {
        const dir = currentBlock.getFieldValue('DIRECTION')
        commands.push({ type: `TURN_${dir}`, angle: Number(currentBlock.getFieldValue('ANGLE')) })
      }"""

idx = content.find("else if (currentBlock.type === 'codekid_pen_down') {")
content = content[:idx] + new_parsers + "\n      " + content[idx:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated BlockParser.ts")
