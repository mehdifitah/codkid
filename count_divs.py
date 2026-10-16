import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

template_str = content[content.find("<template>"):content.find("</template>")]
open_divs = template_str.count("<div")
close_divs = template_str.count("</div")

print(f"Open divs: {open_divs}, Close divs: {close_divs}")
