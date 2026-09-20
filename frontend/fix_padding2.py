import sys

with open("src/layouts/StudentLayout.vue", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('<main class="flex-1 overflow-y-auto pb-40', '<main class="flex-1 overflow-y-auto pb-64')

with open("src/layouts/StudentLayout.vue", "w", encoding="utf-8") as f:
    f.write(text)
