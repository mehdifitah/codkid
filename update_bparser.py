import codecs

filepath = "frontend/src/coding-engine/BlockParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_code = """      else if (currentBlock.type === 'codekid_change_scene') {
        commands.push({ type: 'CHANGE_SCENE', scene: currentBlock.getFieldValue('SCENE') })
      }"""

new_code = """      else if (currentBlock.type === 'codekid_change_scene') {
        commands.push({ type: 'CHANGE_SCENE', scene: currentBlock.getFieldValue('SCENE') })
      }
      else if (currentBlock.type === 'codekid_print') {
        commands.push({ type: 'PRINT', message: currentBlock.getFieldValue('MESSAGE') })
      }
      else if (currentBlock.type === 'codekid_set_variable') {
        commands.push({ type: 'SET_VARIABLE', variable: currentBlock.getFieldValue('VAR'), value: Number(currentBlock.getFieldValue('VAL')) })
      }
      else if (currentBlock.type === 'codekid_increment') {
        commands.push({ type: 'INCREMENT', variable: currentBlock.getFieldValue('VAR') })
      }"""

content = content.replace(old_code, new_code)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated BlockParser.ts")
