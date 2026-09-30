import re
path = 'src/views/HomeView.vue'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()
text = text.replace('-right-12', '-end-12')
with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
