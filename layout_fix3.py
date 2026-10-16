import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# 1. Remove the strict h-[100dvh] and overflow-hidden so the page can SCROLL again!
content = content.replace(
    '<div class="h-[100dvh] flex flex-col bg-slate-50 relative overflow-hidden"',
    '<div class="min-h-[100svh] flex flex-col bg-slate-50 relative"'
)
content = content.replace(
    '<div class="flex-1 flex flex-col lg:flex-row w-full mx-auto overflow-hidden">',
    '<div class="flex-1 flex flex-col lg:flex-row w-full mx-auto pb-10">'
)

# 2. Make Blockly workspace tall enough to be usable on mobile
content = content.replace(
    "'flex-1 lg:order-1 min-h-[250px] w-full relative z-0 flex flex-col'",
    "'flex-1 lg:order-1 min-h-[600px] h-[600px] lg:h-auto w-full relative z-0 flex flex-col'"
)

# 3. Increase Maze max width slightly so it looks good, but let it be scrollable
content = content.replace(
    "grid shadow-xl sm:shadow-2xl relative mx-auto transition-all z-10 w-full max-w-[280px] sm:max-w-[450px] mt-1 sm:mt-8",
    "grid shadow-xl sm:shadow-2xl relative mx-auto transition-all z-10 w-full max-w-[320px] sm:max-w-[450px] mt-2 sm:mt-8"
)

# 4. ADD A SCROLL INDICATOR ON MOBILE
# We will insert it right after the grid, before the closing div of the Right/Top section.
indicator = """
        <!-- Mobile Scroll Indicator -->
        <div class="lg:hidden w-full text-center mt-6 mb-2 animate-bounce flex flex-col items-center text-blue-600 font-black">
          <span>👇 Scroll down to add code! 👇</span>
        </div>
      </div>
"""
# Find the closing div of the Right/Top section. It is immediately before `<!-- Left/Bottom: Blockly Workspace -->`
content = content.replace(
    "      </div>\n\n      <!-- Left/Bottom: Blockly Workspace -->",
    indicator + "\n      <!-- Left/Bottom: Blockly Workspace -->"
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Scroll layout and indicator added!")
