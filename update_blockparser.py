import codecs

filepath = "frontend/src/coding-engine/BlockParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_parser = """        else if (currentBlock.type === 'codekid_show') {
          commands.push({ type: 'SHOW_CHARACTER', character: currentBlock.getFieldValue('CHARACTER') })
        }
        else if (currentBlock.type === 'codekid_hide') {
          commands.push({ type: 'HIDE_CHARACTER', character: currentBlock.getFieldValue('CHARACTER') })
        }
        else if (currentBlock.type === 'codekid_say_character') {
          commands.push({ type: 'SAY', character: currentBlock.getFieldValue('CHARACTER'), message: currentBlock.getFieldValue('MESSAGE') })
        }
        else if (currentBlock.type === 'codekid_wait') {
          commands.push({ type: 'WAIT', seconds: Number(currentBlock.getFieldValue('SECONDS')) })
        }
        else if (currentBlock.type === 'codekid_ask') {
          commands.push({ type: 'ASK', question: currentBlock.getFieldValue('QUESTION'), options: [currentBlock.getFieldValue('OPT1'), currentBlock.getFieldValue('OPT2')], variable: currentBlock.getFieldValue('VAR') })
        }"""

idx = content.find("else if (currentBlock.type === 'codekid_say') {")
content = content[:idx] + new_parser + "\n        " + content[idx:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("BlockParser.ts updated")
