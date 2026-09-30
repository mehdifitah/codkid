import codecs

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# 1. Main Workspace Area: flex-col -> flex-col-reverse
content = content.replace(
    '<div class="flex-1 flex flex-col md:flex-row overflow-hidden relative z-0">',
    '<div class="flex-1 flex flex-col-reverse md:flex-row overflow-hidden relative z-0">'
)

# 2. Right Panel (Game & Output) overflow
content = content.replace(
    '<div id="codelab-canvas" class="flex-1 flex flex-col max-w-full md:max-w-md bg-slate-100 dark:bg-slate-950 border-t md:border-t-0 border-slate-300 dark:border-slate-800">',
    '<div id="codelab-canvas" class="flex-1 flex flex-col max-w-full md:max-w-md bg-slate-100 dark:bg-slate-950 border-b md:border-b-0 md:border-t-0 border-slate-300 dark:border-slate-800 overflow-y-auto md:overflow-hidden">'
)

# 3. Game Area: h-1/2 -> flex-none h-auto
content = content.replace(
    '<div class="h-1/2 flex flex-col shrink-0 relative bg-gradient-to-b',
    '<div class="flex-none h-auto md:h-1/2 flex flex-col shrink-0 relative bg-gradient-to-b'
)

# 4. Cell Sizes: make them smaller on mobile to prevent overflow
old_cell = "'flex items-center justify-center text-xl sm:text-2xl transition-colors duration-300 w-8 h-8 sm:w-12 sm:h-12 relative border-2 border-transparent bg-clip-padding',"
new_cell = "'flex items-center justify-center text-lg sm:text-2xl transition-colors duration-300 w-7 h-7 min-[400px]:w-9 min-[400px]:h-9 lg:w-12 lg:h-12 relative border border-transparent bg-clip-padding',"
if old_cell in content:
    content = content.replace(old_cell, new_cell)
else:
    print("Warning: old_cell not found!")
    # Try a regex approach for cell classes
    import re
    content = re.sub(
        r"'flex items-center justify-center text-xl sm:text-2xl transition-colors duration-300 w-8 h-8 sm:w-12 sm:h-12 relative border-2 border-transparent bg-clip-padding',",
        new_cell,
        content
    )

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Applied mobile responsive fixes!")
