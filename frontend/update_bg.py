import sys

with open("src/layouts/StudentLayout.vue", "r", encoding="utf-8") as f:
    code = f.read()

old_bg = """      <!-- Background Code Symbols -->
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
      </div>"""

new_bg = """      <!-- Background Code Symbols -->
      <div v-if="theme === 'kids'" class="absolute inset-0 overflow-hidden pointer-events-none z-0">
        <!-- We use absolute positioning and slight rotations for the symbols -->
        <div class="absolute top-[10%] left-[15%] -rotate-12"><div class="text-4xl font-mono font-black text-[#6ab9b7] opacity-20 animate-[float-straight_6s_ease-in-out_infinite]">{}</div></div>
        <div class="absolute top-[30%] right-[10%] rotate-12"><div class="text-5xl font-mono font-black text-[#6ab9b7] opacity-20 animate-[float-straight_7s_ease-in-out_infinite_reverse]">[]</div></div>
        <div class="absolute top-[60%] left-[10%] -rotate-6"><div class="text-5xl font-mono font-black text-[#ffb47b] opacity-20 animate-[float-straight_8s_ease-in-out_infinite]">{}</div></div>
        <div class="absolute bottom-[25%] right-[20%] rotate-45"><div class="text-4xl font-mono font-black text-[#ffb47b] opacity-20 animate-[float-straight_5s_ease-in-out_infinite]">()</div></div>
        <div class="absolute top-[45%] left-[25%] rotate-12"><div class="text-3xl font-mono font-black text-[#a2e8da] opacity-20 animate-[float-straight_9s_ease-in-out_infinite]">&lt;/&gt;</div></div>
        <div class="absolute bottom-[10%] left-[30%] -rotate-12"><div class="text-4xl font-mono font-black text-[#c8f1e5] opacity-20 animate-[float-straight_6s_ease-in-out_infinite_reverse]">[]</div></div>
        <!-- Some stars / constellations as seen in the image -->
        <div class="absolute top-[20%] left-[80%] text-2xl opacity-30 text-white animate-pulse">✨</div>
        <div class="absolute bottom-[40%] left-[85%] text-xl opacity-30 text-white animate-pulse">✨</div>
      </div>"""

code = code.replace(old_bg, new_bg)

with open("src/layouts/StudentLayout.vue", "w", encoding="utf-8") as f:
    f.write(code)
