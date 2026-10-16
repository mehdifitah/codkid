import codecs

filepath = "frontend/src/coding-engine/BlockParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_parser = """        else if (currentBlock.type === 'codekid_move_object') {
          commands.push({ type: 'MOVE_OBJECT', id: currentBlock.getFieldValue('OBJECT'), dx: Number(currentBlock.getFieldValue('DX')), dy: Number(currentBlock.getFieldValue('DY')) })
        }
        else if (currentBlock.type === 'codekid_show_object') {
          commands.push({ type: 'SHOW_OBJECT', id: currentBlock.getFieldValue('OBJECT') })
        }
        else if (currentBlock.type === 'codekid_hide_object') {
          commands.push({ type: 'HIDE_OBJECT', id: currentBlock.getFieldValue('OBJECT') })
        }
        else if (currentBlock.type === 'codekid_show_score') {
          commands.push({ type: 'SHOW_SCORE', value: currentBlock.getFieldValue('SCORE_VAR') })
        }"""

idx = content.find("else if (currentBlock.type === 'codekid_say') {")
content = content[:idx] + new_parser + "\n        " + content[idx:]

# Handle condition block
old_cond = """      if (block.type === 'logic_boolean') {
        const val = block.getFieldValue('BOOL');
        return { left: val === 'TRUE' ? 1 : 0, operator: 'TRUTHY', right: 0 };
      }
      return null;"""

new_cond = """      if (block.type === 'codekid_touching') {
        return { left: block.getFieldValue('OBJ1'), operator: 'TOUCHING', right: block.getFieldValue('OBJ2') };
      }
      if (block.type === 'logic_boolean') {
        const val = block.getFieldValue('BOOL');
        return { left: val === 'TRUE' ? 1 : 0, operator: 'TRUTHY', right: 0 };
      }
      return null;"""

content = content.replace(old_cond, new_cond)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("BlockParser.ts updated for Blank Canvas")
