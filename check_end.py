import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

template_str = content[content.find("<template>"):content.find("</template>")]
lines = template_str.split("\n")
for line in lines[-20:]:
    print(line.encode("ascii", "ignore").decode("ascii"))
