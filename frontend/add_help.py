import codecs

filepath = 'src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

replacement = """      <div class="flex items-center gap-2">
        <button id="btn-help" @click="showHowToPlay = true" :class="[
          'font-bold text-sm px-3 py-1.5 rounded-full transition-colors flex items-center shadow-sm',
          theme === 'kids' ? 'bg-yellow-400 text-yellow-900 hover:bg-yellow-300' : 'bg-indigo-600 text-white hover:bg-indigo-500'
        ]">
          <span class="mr-1">❓</span> How to Play
        </button>
        <button @click="handleReset" :class="[
          'font-bold text-sm px-3 py-1.5 rounded-full transition-colors',
          theme === 'kids' ? 'text-slate-500 bg-slate-100 hover:bg-slate-200' : 'text-slate-400 bg-slate-800 hover:bg-slate-700 hover:text-white'
        ]">
          Reset
        </button>
      </div>"""

# Replace the Reset button block
import re
new_content = re.sub(
    r'<button @click="handleReset".*?Reset\s*</button>', 
    replacement, 
    content, 
    flags=re.DOTALL
)

if new_content != content:
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(new_content)
    print("Added How to Play button to CodeLabView")
else:
    print("Could not find Reset button to replace")
