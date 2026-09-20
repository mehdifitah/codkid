import sys

with open("src/layouts/StudentLayout.vue", "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
inserted = False

bg_code = """
      <!-- Background Code Symbols -->
      <div v-if="theme === 'kids'" class="absolute inset-0 overflow-hidden pointer-events-none z-0">
        <!-- We use absolute positioning and slight rotations for the symbols -->
        <div class="absolute top-[10%] left-[15%] text-4xl font-mono font-black text-[#6ab9b7] opacity-20 -rotate-12 animate-[float_6s_ease-in-out_infinite]">{}</div>
        <div class="absolute top-[30%] right-[10%] text-5xl font-mono font-black text-[#6ab9b7] opacity-20 rotate-12 animate-[float_7s_ease-in-out_infinite_reverse]">[]</div>
        <div class="absolute top-[60%] left-[10%] text-5xl font-mono font-black text-[#ffb47b] opacity-20 -rotate-6 animate-[float_8s_ease-in-out_infinite]">{}</div>
        <div class="absolute bottom-[25%] right-[20%] text-4xl font-mono font-black text-[#ffb47b] opacity-20 rotate-45 animate-[float_5s_ease-in-out_infinite]">()</div>
        <div class="absolute top-[45%] left-[25%] text-3xl font-mono font-black text-[#a2e8da] opacity-20 rotate-12 animate-[float_9s_ease-in-out_infinite]">&lt;/&gt;</div>
        <div class="absolute bottom-[10%] left-[30%] text-4xl font-mono font-black text-[#c8f1e5] opacity-20 -rotate-12 animate-[float_6s_ease-in-out_infinite_reverse]">[]</div>
        <!-- Some stars / constellations as seen in the image -->
        <div class="absolute top-[20%] left-[80%] text-2xl opacity-30 text-white animate-pulse">✨</div>
        <div class="absolute bottom-[40%] left-[85%] text-xl opacity-30 text-white animate-pulse">✨</div>
      </div>
"""

for i, line in enumerate(lines):
    new_lines.append(line)
    if not inserted and "theme === 'kids' ? 'bg-gradient-to-b from-[#1b686e] to-[#0a2e3f] text-slate-100'" in line:
        # Actually it's the next line that has "]"
        pass
    if not inserted and line.strip() == ']">':
        new_lines.append(bg_code)
        inserted = True

with open("src/layouts/StudentLayout.vue", "w", encoding="utf-8") as f:
    f.writelines(new_lines)
