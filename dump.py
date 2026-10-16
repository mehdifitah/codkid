import codecs
with codecs.open("frontend/src/views/ProjectEditorView.vue", "r", "utf-8") as f:
    content = f.read()

import sys
print(content[:5000])
