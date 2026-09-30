import re
path = 'src/views/ChallengeDetailsView.vue'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('class="p-6 h-full pb-32"', 'class="min-h-full pb-32"')
text = text.replace('class="h-full flex flex-col space-y-6"', 'class="flex flex-col space-y-6 min-h-full"')

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
