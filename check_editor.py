import codecs

filepath = 'frontend/src/views/ProjectEditorView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

print(len(content))
