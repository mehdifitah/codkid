import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_draw = 'textCode.value = "penDown();\\nfor (int i=0; i<4; i++) {\\n  move();\\n  turnRight();\\n}\\npenUp();\\n";'
new_draw = 'textCode.value = "penDown();\\n\\nfor (int i=0; i<4; i++) {\\n  move(100);\\n  turnRight(90);\\n}\\n";'
content = content.replace(old_draw, new_draw)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated Drawing Example code")
