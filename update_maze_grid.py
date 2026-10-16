import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_maze_grid = """          <!-- Maze Grid -->
          <div :class="[
            'grid shadow-xl relative mx-auto transition-all z-10 w-full max-w-[320px] sm:max-w-[450px]',
            theme === 'kids' ? 'gap-1 sm:gap-2 bg-white/90 p-2 sm:p-4 rounded-xl sm:rounded-[2rem] border-4 border-amber-200 shadow-amber-900/20' : 'gap-[1px] bg-slate-800 p-[1px] rounded-lg border border-slate-700 overflow-hidden'
          ]" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }">"""

new_maze_grid = """          <!-- Maze Grid wrapper for overflow -->
          <div class="w-full overflow-auto flex justify-center py-2">
            <div :class="[
              'grid shadow-xl relative mx-auto transition-all z-10 w-max min-w-[280px] max-w-[450px]',
              theme === 'kids' ? 'gap-1 sm:gap-2 bg-white/90 p-2 sm:p-4 rounded-xl sm:rounded-[2rem] border-4 border-amber-200 shadow-amber-900/20' : 'gap-[1px] bg-slate-800 p-[1px] rounded-lg border border-slate-700 overflow-hidden'
            ]" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(35px, 1fr))` }">"""

# replace the first block and add </div> after the loop
idx = content.find("<!-- Maze Grid -->")
if idx != -1:
    end_idx = content.find("</div>\n        </template>", idx)
    if end_idx != -1:
        # replace the beginning
        content = content[:idx] + new_maze_grid + content[idx + len(old_maze_grid):end_idx] + "</div>\n            </div>\n        </template>" + content[end_idx + 25:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated Maze Grid layout for touch friendliness and overflow")
