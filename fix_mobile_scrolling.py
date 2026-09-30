import codecs

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# 1. Main Workspace Area
old_main = '<div class="flex-1 flex flex-col-reverse md:flex-row overflow-hidden relative z-0">'
new_main = '<div class="flex-1 flex flex-col-reverse md:flex-row overflow-y-auto md:overflow-hidden relative z-0">'
content = content.replace(old_main, new_main)

# 2. Editor Panel
old_editor = '<div id="codelab-editor" class="flex-1 flex flex-col relative md:border-e border-slate-300 dark:border-slate-800">'
new_editor = '<div id="codelab-editor" class="w-full flex-none min-h-[400px] md:min-h-0 md:flex-1 flex flex-col relative md:border-e border-slate-300 dark:border-slate-800">'
content = content.replace(old_editor, new_editor)

# 3. Canvas Panel
old_canvas = '<div id="codelab-canvas" class="flex-1 flex flex-col max-w-full md:max-w-md bg-slate-100 dark:bg-slate-950 border-b md:border-b-0 md:border-t-0 border-slate-300 dark:border-slate-800 overflow-y-auto md:overflow-hidden">'
new_canvas = '<div id="codelab-canvas" class="w-full flex-none h-auto md:flex-1 flex flex-col max-w-full md:max-w-md bg-slate-100 dark:bg-slate-950 border-b md:border-b-0 md:border-t-0 border-slate-300 dark:border-slate-800 overflow-visible md:overflow-hidden">'
content = content.replace(old_canvas, new_canvas)

# 4. Terminal Panel
old_term = '<div class="flex-1 flex flex-col bg-[#0d1117] overflow-hidden">'
new_term = '<div class="flex-none h-[180px] md:flex-1 flex flex-col bg-[#0d1117] overflow-hidden">'
content = content.replace(old_term, new_term)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Applied column scroll responsive fixes!")
