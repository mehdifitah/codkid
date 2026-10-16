import codecs
with codecs.open("frontend/src/views/ProjectEditorView.vue", "r", "utf-8") as f:
    lines = f.readlines()
    print("".join(lines[110:130]))
