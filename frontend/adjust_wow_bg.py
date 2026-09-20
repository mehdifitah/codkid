import sys

with open("src/layouts/StudentLayout.vue", "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
skip = False
for line in lines:
    if "<!-- AWESOME WOW BACKGROUND FOR KIDS THEME -->" in line:
        skip = True
        
        wow_bg = """      <!-- AWESOME WOW BACKGROUND FOR KIDS THEME -->
      <div v-if="theme === 'kids'" class="absolute inset-0 overflow-hidden pointer-events-none z-0">
        
        <!-- Ambient Glowing Orbs -->
        <div class="absolute top-[-10%] left-[-10%] w-[50vw] h-[50vw] bg-teal-400 rounded-full mix-blend-screen filter blur-[100px] opacity-20 animate-pulse"></div>
        <div class="absolute bottom-[-10%] right-[-10%] w-[60vw] h-[60vw] bg-[#6ab9b7] rounded-full mix-blend-screen filter blur-[120px] opacity-20" style="animation: pulse 8s cubic-bezier(0.4, 0, 0.6, 1) infinite;"></div>

        <!-- Animated Constellation SVG 1 -->
        <svg class="absolute top-[15%] right-[2%] w-40 h-40 opacity-40 animate-[spin_60s_linear_infinite]" viewBox="0 0 100 100">
           <line x1="20" y1="20" x2="60" y2="35" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="3 3"/>
           <line x1="60" y1="35" x2="80" y2="70" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="3 3"/>
           <line x1="60" y1="35" x2="30" y2="80" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="3 3"/>
           <circle cx="20" cy="20" r="2.5" fill="#a2e8da" class="animate-ping"/>
           <circle cx="20" cy="20" r="2.5" fill="#fff"/>
           <circle cx="60" cy="35" r="4" fill="#ffb47b" class="animate-pulse"/>
           <circle cx="80" cy="70" r="2" fill="#fff" class="animate-pulse" style="animation-delay: 1s"/>
           <circle cx="30" cy="80" r="3" fill="#6ab9b7" class="animate-pulse" style="animation-delay: 0.5s"/>
        </svg>

        <!-- Animated Constellation SVG 2 -->
        <svg class="absolute bottom-[20%] left-[2%] w-48 h-48 opacity-30 animate-[spin_80s_linear_infinite_reverse]" viewBox="0 0 100 100">
           <line x1="10" y1="50" x2="50" y2="20" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="2 4"/>
           <line x1="50" y1="20" x2="90" y2="40" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="2 4"/>
           <line x1="50" y1="20" x2="70" y2="80" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="2 4"/>
           <circle cx="10" cy="50" r="2" fill="#fff" class="animate-pulse"/>
           <circle cx="50" cy="20" r="3" fill="#a2e8da" class="animate-pulse" style="animation-delay: 1.5s"/>
           <circle cx="90" cy="40" r="2.5" fill="#ffb47b" />
           <circle cx="70" cy="80" r="2" fill="#fff" class="animate-pulse" style="animation-delay: 0.5s"/>
        </svg>

        <!-- Glowing Code Symbols (Moved to edges) -->
        <div class="absolute top-[15%] left-[4%] -rotate-12"><div class="text-5xl font-mono font-black text-[#a2e8da] opacity-50 drop-shadow-[0_0_15px_rgba(162,232,218,0.8)] animate-[float-straight_6s_ease-in-out_infinite]">{}</div></div>
        
        <div class="absolute top-[35%] right-[4%] rotate-12"><div class="text-6xl font-mono font-black text-[#ffb47b] opacity-40 drop-shadow-[0_0_15px_rgba(255,180,123,0.8)] animate-[float-straight_7s_ease-in-out_infinite_reverse]">[]</div></div>
        
        <div class="absolute top-[65%] left-[3%] -rotate-6"><div class="text-6xl font-mono font-black text-[#6ab9b7] opacity-50 drop-shadow-[0_0_12px_rgba(106,185,183,0.8)] animate-[float-straight_8s_ease-in-out_infinite]">()</div></div>
        
        <div class="absolute bottom-[25%] right-[5%] rotate-45"><div class="text-5xl font-mono font-black text-[#c8f1e5] opacity-50 drop-shadow-[0_0_10px_rgba(200,241,229,0.8)] animate-[float-straight_5s_ease-in-out_infinite]">&lt;/&gt;</div></div>
        
        <div class="absolute top-[45%] right-[2%] rotate-12"><div class="text-4xl font-mono font-black text-[#ff7e60] opacity-40 drop-shadow-[0_0_15px_rgba(255,126,96,0.8)] animate-[float-straight_9s_ease-in-out_infinite]">=&gt;</div></div>
        
        <div class="absolute bottom-[12%] left-[8%] -rotate-12"><div class="text-5xl font-mono font-black text-[#a2e8da] opacity-40 drop-shadow-[0_0_12px_rgba(162,232,218,0.8)] animate-[float-straight_6s_ease-in-out_infinite_reverse]">;</div></div>

        <!-- 8-Bit Space Invader Pixel Art (Moved to edges) -->
        <svg class="absolute bottom-[20%] right-[8%] w-12 h-12 opacity-40 drop-shadow-[0_0_8px_rgba(255,180,123,0.5)] animate-[float-straight_4s_ease-in-out_infinite]" viewBox="0 0 11 8" fill="#ffb47b">
           <rect x="2" y="0" width="1" height="1"/><rect x="8" y="0" width="1" height="1"/>
           <rect x="3" y="1" width="1" height="1"/><rect x="7" y="1" width="1" height="1"/>
           <rect x="2" y="2" width="7" height="1"/>
           <rect x="0" y="3" width="3" height="1"/><rect x="4" y="3" width="3" height="1"/><rect x="8" y="3" width="3" height="1"/>
           <rect x="0" y="4" width="11" height="1"/>
           <rect x="0" y="5" width="1" height="1"/><rect x="2" y="5" width="7" height="1"/><rect x="10" y="5" width="1" height="1"/>
           <rect x="0" y="6" width="1" height="1"/><rect x="2" y="6" width="1" height="1"/><rect x="8" y="6" width="1" height="1"/><rect x="10" y="6" width="1" height="1"/>
           <rect x="3" y="7" width="2" height="1"/><rect x="6" y="7" width="2" height="1"/>
        </svg>

        <!-- Another Invader (Moved to edges) -->
        <svg class="absolute top-[25%] left-[6%] w-8 h-8 opacity-30 drop-shadow-[0_0_8px_rgba(162,232,218,0.5)] animate-[float-straight_5s_ease-in-out_infinite_reverse]" viewBox="0 0 11 8" fill="#a2e8da">
           <rect x="2" y="0" width="1" height="1"/><rect x="8" y="0" width="1" height="1"/>
           <rect x="3" y="1" width="1" height="1"/><rect x="7" y="1" width="1" height="1"/>
           <rect x="2" y="2" width="7" height="1"/>
           <rect x="0" y="3" width="3" height="1"/><rect x="4" y="3" width="3" height="1"/><rect x="8" y="3" width="3" height="1"/>
           <rect x="0" y="4" width="11" height="1"/>
           <rect x="0" y="5" width="1" height="1"/><rect x="2" y="5" width="7" height="1"/><rect x="10" y="5" width="1" height="1"/>
           <rect x="0" y="6" width="1" height="1"/><rect x="2" y="6" width="1" height="1"/><rect x="8" y="6" width="1" height="1"/><rect x="10" y="6" width="1" height="1"/>
           <rect x="3" y="7" width="2" height="1"/><rect x="6" y="7" width="2" height="1"/>
        </svg>
        
        <!-- Drifting Binary/Code Trails -->
        <div class="absolute top-[40%] right-[3%] text-xs font-mono font-black text-[#6ab9b7] opacity-30 rotate-90 tracking-[0.5em] animate-pulse">0100110</div>
        <div class="absolute bottom-[40%] left-[1%] text-xs font-mono font-black text-[#a2e8da] opacity-30 -rotate-90 tracking-[0.5em] animate-pulse" style="animation-delay: 1s;">1011001</div>
        
        <!-- Twinkling Sparkles -->
        <div class="absolute top-[30%] left-[70%] w-1.5 h-1.5 bg-white rounded-full shadow-[0_0_12px_3px_#fff] animate-ping"></div>
        <div class="absolute bottom-[50%] right-[30%] w-2 h-2 bg-[#ffb47b] rounded-full shadow-[0_0_15px_4px_#ffb47b] animate-ping" style="animation-delay: 0.5s;"></div>
        <div class="absolute top-[70%] left-[20%] w-1.5 h-1.5 bg-[#a2e8da] rounded-full shadow-[0_0_12px_3px_#a2e8da] animate-ping" style="animation-delay: 1.5s;"></div>
      </div>
      
      <!-- FOREGROUND 3D CODE SYMBOL FOR DEPTH-OF-FIELD -->
      <div v-if="theme === 'kids'" class="absolute bottom-[20%] -right-[8%] md:right-[15%] z-30 pointer-events-none opacity-80 filter blur-[4px] rotate-12 overflow-visible">
        <div class="text-8xl md:text-[10rem] font-mono font-black text-[#a2e8da] drop-shadow-[0_20px_40px_rgba(162,232,218,0.7)] animate-[float-straight_8s_ease-in-out_infinite]">
          }
        </div>
      </div>\n"""
        new_lines.append(wow_bg)
        
    if skip and '<header :class="[' in line:
        skip = False
        
    if not skip:
        new_lines.append(line)

with open("src/layouts/StudentLayout.vue", "w", encoding="utf-8") as f:
    f.writelines(new_lines)
