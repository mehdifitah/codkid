import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace('textCode.value = "move("hero", 50, 0);\n";', 'textCode.value = "move(\'hero\', 50, 0);\\n";')

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)
