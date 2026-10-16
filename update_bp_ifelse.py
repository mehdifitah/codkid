import codecs

filepath = "frontend/src/coding-engine/BlockParser.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

new_parser = """      else if (currentBlock.type === 'codekid_if_else') {
        const doBlock = currentBlock.getInputTargetBlock('DO')
        const elseBlock = currentBlock.getInputTargetBlock('ELSE')
        const doCommands = doBlock ? this.parseBlock(doBlock) : []
        const elseCommands = elseBlock ? this.parseBlock(elseBlock) : []
        
        commands.push({
          type: 'IF_CLEAR',
          body: doCommands,
          elseBody: elseCommands
        })
      }"""

idx = content.find("else if (currentBlock.type === 'codekid_if') {")
content = content[:idx] + new_parser + "\n      " + content[idx:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated BlockParser.ts with codekid_if_else")

# update ProjectEditorView.vue getToolboxXml
filepath_vue = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath_vue, "r", "utf-8") as f:
    content_vue = f.read()

content_vue = content_vue.replace(
"""    <category name="Logic" colour="210">
      <block type="codekid_if"></block>
    </category>""",
"""    <category name="Logic" colour="210">
      <block type="codekid_if"></block>
      <block type="codekid_if_else"></block>
    </category>"""
)

with codecs.open(filepath_vue, "w", "utf-8") as f:
    f.write(content_vue)

print("Updated ProjectEditorView.vue toolbox")
