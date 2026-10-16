import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("import api from '../api'", "import api from '../services/api'")
content = content.replace("import { defineTheme } from '../coding-engine/theme'", "")
content = content.replace("defineTheme()", "")

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Fixed imports")
