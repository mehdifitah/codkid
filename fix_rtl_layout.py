import codecs
import re

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# 1. Remove executionSpeed from <header>
bad_header = """<div class="flex items-center gap-2">
          <select v-model="executionSpeed" class="text-sm rounded-full px-2 py-1.5 bg-white dark:bg-slate-800 text-slate-800 dark:text-white border border-slate-300 dark:border-slate-700 outline-none shadow-sm cursor-pointer font-bold">
            <option :value="800">\U0001F422 Slow</option>
            <option :value="400">\U0001F6B6 Normal</option>
            <option :value="150">\U0001F680 Fast</option>
          </select>
          <button id="btn-help" @click="showHowToPlay = true" :class="[
            'font-bold text-sm px-3 py-1.5 rounded-full transition-colors flex items-center shadow-sm',
            theme === 'kids' ? 'bg-yellow-400 text-yellow-900 hover:bg-yellow-300' : 'bg-indigo-600 text-white hover:bg-indigo-500'
          ]">
            <span class="mr-1">\u2753</span> How to Play
          </button>
          <button @click="handleReset" :class="["""
          
good_header = """<div class="flex items-center gap-2">
          <button id="btn-help" @click="showHowToPlay = true" :class="[
            'font-bold text-sm px-3 py-1.5 rounded-full transition-colors flex items-center shadow-sm',
            theme === 'kids' ? 'bg-yellow-400 text-yellow-900 hover:bg-yellow-300' : 'bg-indigo-600 text-white hover:bg-indigo-500'
          ]">
            <span class="mr-1">\u2753</span> How to Play
          </button>
          <button @click="handleReset" :class="["""

content = content.replace(bad_header, good_header)

# Wait, the emoji in bad_header might have been replaced to \u2753. Let's just use regex to remove the select.
content = re.sub(
    r'<select v-model="executionSpeed".*?</select>\s*',
    '',
    content,
    flags=re.DOTALL
)

# 2. Add executionSpeed to Terminal Header
terminal_header_old = """<div class="bg-[#161b22] px-3 py-1 flex justify-between items-center shrink-0">
            <span class="text-[10px] font-mono font-bold text-green-400 uppercase tracking-widest">{{ $t("terminal") }}</span>
            <button @click="terminalEvents = []" class="text-[10px] text-slate-500 hover:text-white">Clear</button>
          </div>"""

terminal_header_new = """<div class="bg-[#161b22] px-3 py-1 flex justify-between items-center shrink-0">
            <span class="text-[10px] font-mono font-bold text-green-400 uppercase tracking-widest">{{ $t("terminal") }}</span>
            <div class="flex items-center gap-3">
                <select v-model="executionSpeed" class="text-[10px] bg-[#0d1117] text-slate-300 border border-slate-700 rounded px-1 outline-none">
                  <option :value="800">\U0001F422 Slow</option>
                  <option :value="400">\U0001F6B6 Normal</option>
                  <option :value="150">\U0001F680 Fast</option>
                </select>
                <button @click="terminalEvents = []" class="text-[10px] text-slate-500 hover:text-white">Clear</button>
            </div>
          </div>"""
content = content.replace(terminal_header_old, terminal_header_new)

# 3. Fix RTL positioning in Grid
# left: `calc(...)` -> insetInlineStart: `calc(...)`
content = content.replace("left: `calc(", "insetInlineStart: `calc(")

# 4. In CSS, if insetInlineStart isn't widely supported, we can just write a style binding object
# But insetInlineStart works perfectly in Vue 3 style bindings on modern browsers.

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Applied RTL and layout fixes")
