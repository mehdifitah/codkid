import codecs

replacements = {
    "ðŸ ¢": "🐢",
    "ðŸš¶": "🚶",
    "ðŸš€": "🚀",
    '<button id="btn-help" @click="showHowToPlay = true" :class="[ @click="showHowToPlay = true" :class="[': '<button id="btn-help" @click="showHowToPlay = true" :class="['
}

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

for bad, good in replacements.items():
    content = content.replace(bad, good)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
