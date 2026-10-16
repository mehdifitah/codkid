import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

start = content.find("<!-- Right/Top: Output Preview -->")
end = content.find("<!-- Workspace Areas -->")
section = content[start:end]

lines = section.split("\n")
indent = 0
for i, line in enumerate(lines):
    op = line.count("<div")
    cl = line.count("</div")
    
    if op > 0 or cl > 0:
        print(f"L{i}: +{op} -{cl} | {line.strip()[:60]}")
