import sys

with open("src/views/CodeLabView.vue", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace("import En from 'blockly/msg/en'", "import * as En from 'blockly/msg/en'")

with open("src/views/CodeLabView.vue", "w", encoding="utf-8") as f:
    f.write(text)
