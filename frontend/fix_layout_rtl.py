import re

path = 'src/layouts/StudentLayout.vue'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('ml-2', 'ms-2')
text = text.replace('mr-1', 'me-1')
text = text.replace('pl-', 'ps-')
text = text.replace('pr-', 'pe-')

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
