import re

path = 'src/views/DashboardView.vue'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

# Replace left/right with start/end
text = text.replace('-right-8', '-end-8')
text = text.replace('right-8', 'end-8')
text = text.replace('left-8', 'start-8')
text = text.replace('left-2', 'start-2')
text = text.replace('right-0', 'end-0')
text = text.replace('pr-12', 'pe-12')
text = text.replace('ltr:right-0 rtl:left-0', '') # Just use end-0

with open(path, 'w', encoding='utf-8') as f:
    f.write(text)
