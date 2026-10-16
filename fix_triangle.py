import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("â–²", "\u25B2")
content = content.replace("â†º", "\u21BA")
content = content.replace("â†»", "\u21BB")

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Fixed triangle!")
