import re

path = 'src/views/CodeLabView.vue'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('mr-1', 'me-1')
text = text.replace('mr-2', 'me-2')
text = text.replace('pr-2', 'pe-2')
text = text.replace('border-r ', 'border-e ')
text = text.replace('text-right ', 'text-end ')
text = text.replace('left-10', 'start-10')
text = text.replace('right-0', 'end-0')

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
