import re
path = 'src/views/LearnView.vue'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()
text = text.replace('-right-4', '-end-4')
text = text.replace('Completed: {{ completedIds.length }} / 28', '{{ $t("completed_count") }}: {{ completedIds.length }} / 28')
with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
