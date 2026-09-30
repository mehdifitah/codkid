import codecs
import re

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Replace `gap-1` with ``
content = content.replace('<div class="relative grid gap-1"', '<div class="relative grid"')

# Add border to cells to simulate gap
cell_old = "'flex items-center justify-center text-xl sm:text-2xl transition-colors duration-300 w-8 h-8 sm:w-12 sm:h-12 relative',"
cell_new = "'flex items-center justify-center text-xl sm:text-2xl transition-colors duration-300 w-8 h-8 sm:w-12 sm:h-12 relative border-2 border-transparent bg-clip-padding',"
content = content.replace(cell_old, cell_new)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
