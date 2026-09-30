import codecs
import re

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

terminal_header_pattern = r'<div class="bg-\[#161b22\] px-3 py-1 flex justify-between items-center shrink-0">.*?<button @click="terminalEvents = \[\]" class="text-\[10px\] text-slate-500 hover:text-white">Clear</button>\s*</div>'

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

content = re.sub(terminal_header_pattern, terminal_header_new, content, flags=re.DOTALL)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
