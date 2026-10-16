import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Change top tabs to Code Editor
content = content.replace(
    "📝 Code",
    "📝 Code Editor"
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated top tab name")
