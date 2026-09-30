import re
paths = ['src/views/LoginView.vue', 'src/views/RegisterView.vue']
for path in paths:
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    text = text.replace('right-4', 'end-4')
    text = text.replace('right-8', 'end-8')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
