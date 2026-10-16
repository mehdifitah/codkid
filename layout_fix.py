import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Replace the layout containers to be mobile-friendly.
content = content.replace(
    '<div class="h-screen flex flex-col bg-slate-50 relative overflow-hidden"',
    '<div class="min-h-screen flex flex-col bg-slate-50"'
)

# Replace the Main Editor Layout wrapper:
content = content.replace(
    '<div class="flex-1 flex flex-col lg:flex-row relative z-10 overflow-hidden">',
    '<div class="flex-1 flex flex-col lg:flex-row w-full max-w-7xl mx-auto">'
)

# Replace Output Preview wrapper:
content = content.replace(
    "        'h-[50vh] lg:h-full lg:w-[45%] lg:order-2 shrink-0 flex flex-col items-center justify-center p-4 relative',",
    "        'lg:w-[45%] lg:order-2 flex flex-col items-center justify-center p-4 relative w-full overflow-hidden shrink-0 min-h-[400px]',"
)

# Make Blockly Workspace fully fluid on mobile:
content = content.replace(
    "      <div :class=\"['flex-1 lg:order-1 relative z-0 flex flex-col', theme === 'kids' ? 'bg-white' : 'bg-[#1e1e1e]']\">",
    "      <div :class=\"['flex-1 lg:order-1 h-[70vh] lg:h-auto min-h-[500px] w-full relative z-0 flex flex-col', theme === 'kids' ? 'bg-white' : 'bg-[#1e1e1e]']\">"
)

# Fix the grid layout cells to scale responsively.
old_cell_class = """                    theme === 'kids' ? 'w-14 h-14 sm:w-20 sm:h-20 rounded-2xl' : 'w-12 h-12 sm:w-16 sm:h-16',"""
new_cell_class = """                    'aspect-square w-full min-w-0 min-h-0',
                    theme === 'kids' ? 'rounded-lg sm:rounded-2xl' : 'rounded-md sm:rounded-xl',"""
content = content.replace(old_cell_class, new_cell_class)

# The grid parent wrapper:
content = content.replace(
    "'grid shadow-2xl relative mx-auto transition-all z-10 mt-8',",
    "'grid shadow-2xl relative mx-auto transition-all z-10 mt-8 w-full max-w-[500px]',"
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Mobile layout applied!")
