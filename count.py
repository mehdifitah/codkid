import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

template_str = content[content.find("<template>"):content.find("</template>")]
open_divs = template_str.count("<div")
close_divs = template_str.count("</div")
print(f"Div Diff: {open_divs - close_divs}")

open_template = template_str.count("<template")
close_template = template_str.count("</template")
print(f"Template Diff: {open_template - close_template}")
