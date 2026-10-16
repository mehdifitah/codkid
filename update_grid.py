import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_grid = """          <!-- Maze Grid wrapper for overflow -->
          <div class="w-full overflow-auto flex justify-center py-2">
            <div :class="[
              'grid shadow-xl relative mx-auto transition-all z-10 w-max min-w-[280px] max-w-[450px]',
              theme === 'kids' ? 'gap-1 sm:gap-2 bg-white/90 p-2 sm:p-4 rounded-xl sm:rounded-[2rem] border-4 border-amber-200 shadow-amber-900/20' : 'gap-[1px] bg-slate-800 p-[1px] rounded-lg border border-slate-700 overflow-hidden'
            ]" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(35px, 1fr))` }">"""

new_grid = """          <!-- Maze Grid wrapper for overflow -->
          <div class="w-full overflow-x-auto overflow-y-hidden flex py-4 px-2">
            <div :class="[
              'grid shadow-xl relative mx-auto transition-all z-10 w-full max-w-[450px] shrink-0',
              theme === 'kids' ? 'gap-1 sm:gap-2 bg-white/90 p-2 sm:p-4 rounded-xl sm:rounded-[2rem] border-4 border-amber-200 shadow-amber-900/20' : 'gap-[1px] bg-slate-800 p-[1px] rounded-lg border border-slate-700 overflow-hidden'
            ]" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(40px, 1fr))` }">"""

content = content.replace(old_grid, new_grid)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated Grid Display CSS")
