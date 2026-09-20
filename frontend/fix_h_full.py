import sys

with open("src/views/DashboardView.vue", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('<div class="p-4 sm:p-6 space-y-6 sm:space-y-8 h-full max-w-lg mx-auto">', '<div class="p-4 sm:p-6 space-y-6 sm:space-y-8 min-h-full max-w-lg mx-auto pb-32">')

with open("src/views/DashboardView.vue", "w", encoding="utf-8") as f:
    f.write(text)
