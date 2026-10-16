import codecs
with codecs.open("frontend/src/views/ProjectEditorView.vue", "r", "utf-8") as f:
    for i, line in enumerate(f):
        if "wall" in line.lower() or "click" in line.lower() or "flag" in line.lower():
            print(f"{i}: {line.strip()}")
