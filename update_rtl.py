import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace(
    '<div ref="blocklyDiv" class="absolute inset-0 blockly-custom-theme"></div>',
    '<div ref="blocklyDiv" class="absolute inset-0 blockly-custom-theme" dir="ltr"></div>'
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Forced LTR on Blockly div")
