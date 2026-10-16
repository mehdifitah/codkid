import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

template_str = content[content.find("<template>"):content.find("</template>")]
lines = template_str.split("\n")
indent = 0
for i, line in enumerate(lines):
    op = line.count("<div")
    cl = line.count("</div")
    
    if op > 0 or cl > 0:
        indent += op
        indent -= cl
        if indent < 0:
            print(f"L{i}: Indent went negative! {line.strip()}")
            
print(f"Final indent: {indent}")
