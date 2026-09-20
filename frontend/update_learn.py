import sys
import re

with open("src/views/LearnView.vue", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace('completedIds.length }} / 15', 'completedIds.length }} / 28')

with open("src/views/LearnView.vue", "w", encoding="utf-8") as f:
    f.write(text)
