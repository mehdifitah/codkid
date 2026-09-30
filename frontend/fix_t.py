import re
path = 'src/views/DashboardView.vue'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace("t(currentLevel.value?.name) || 'Level 1: Initialization'", "t(currentLevel.value?.name || 'Level 1: Programming Foundations')")

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
