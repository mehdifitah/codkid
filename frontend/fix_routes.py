import re

path = 'src/router/index.ts'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace("{ path: 'challenges/:id',", "{ path: '/challenges/:id',")
text = text.replace("{ path: 'code-lab',", "{ path: '/code-lab',")
text = text.replace("{ path: 'projects',", "{ path: '/projects',")
text = text.replace("{ path: 'projects/:id',", "{ path: '/projects/:id',")
text = text.replace("{ path: 'certificate',", "{ path: '/certificate',")

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
