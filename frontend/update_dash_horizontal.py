import sys
import re

with open("src/views/DashboardView.vue", "r", encoding="utf-8") as f:
    text = f.read()

old_extra = """        <!-- Extra Modules -->
        <div class="grid grid-cols-2 gap-4 mt-6">
          <RouterLink to="/code-games" class="bg-[#184554] rounded-3xl p-5 border-t border-[#29718a] shadow-lg flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-colors relative overflow-hidden">
            <div class="absolute inset-0 bg-gradient-to-br from-cyan-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <svg viewBox="0 0 24 24" class="w-12 h-12 mb-2 text-cyan-400 group-hover:scale-110 group-hover:drop-shadow-[0_0_10px_rgba(34,211,238,0.8)] transition-all duration-300" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <rect x="2" y="6" width="20" height="12" rx="2" ry="2"></rect>
              <path d="M12 12h.01M6 12h.01M16 12h.01M8 12h.01"></path>
              <path d="M16 12v.01M12 12v.01M8 12v.01"></path>
            </svg>
            <h3 class="font-black text-white text-sm relative z-10">Code Games</h3>
          </RouterLink>
          <RouterLink to="/projects" class="bg-[#184554] rounded-3xl p-5 border-t border-[#29718a] shadow-lg flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-colors relative overflow-hidden">
            <div class="absolute inset-0 bg-gradient-to-br from-pink-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <svg viewBox="0 0 24 24" class="w-12 h-12 mb-2 text-pink-400 group-hover:scale-110 group-hover:drop-shadow-[0_0_10px_rgba(244,114,182,0.8)] transition-all duration-300" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"></path>
            </svg>
            <h3 class="font-black text-white text-sm relative z-10">Projects</h3>
          </RouterLink>
        </div>"""

new_extra = """        <!-- Explore Modules (Horizontal Scrollable List) -->
        <h3 class="font-black text-white text-xl mt-10 mb-4 tracking-tight px-2 drop-shadow-md">Explore</h3>
        <div class="flex overflow-x-auto gap-4 pb-6 -mx-6 px-6 snap-x hide-scrollbar" style="scroll-behavior: smooth; -webkit-overflow-scrolling: touch;">
          
          <RouterLink to="/code-games" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
            <div class="absolute inset-0 bg-gradient-to-br from-cyan-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(34,211,238,0.8)]">🎮</span>
            <h3 class="font-black text-white text-base relative z-10">Games</h3>
          </RouterLink>
          
          <RouterLink to="/projects" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
            <div class="absolute inset-0 bg-gradient-to-br from-pink-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(244,114,182,0.8)]">🚀</span>
            <h3 class="font-black text-white text-base relative z-10">Projects</h3>
          </RouterLink>
          
          <RouterLink to="/challenges" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
            <div class="absolute inset-0 bg-gradient-to-br from-yellow-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(250,204,21,0.8)]">🎯</span>
            <h3 class="font-black text-white text-base relative z-10">Challenges</h3>
          </RouterLink>

          <RouterLink to="/achievements" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
            <div class="absolute inset-0 bg-gradient-to-br from-purple-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(168,85,247,0.8)]">🏆</span>
            <h3 class="font-black text-white text-base relative z-10">Awards</h3>
          </RouterLink>

        </div>"""

# Standardize newlines before replacement to ensure it matches
text = text.replace('\r\n', '\n')
old_extra = old_extra.replace('\r\n', '\n')

if old_extra in text:
    text = text.replace(old_extra, new_extra)
else:
    print("Could not find the exact block to replace. Will attempt regex.")
    text = re.sub(r'<!-- Extra Modules -->.*?</div>\s*</template>', new_extra + '\n      </template>', text, flags=re.DOTALL)

with open("src/views/DashboardView.vue", "w", encoding="utf-8") as f:
    f.write(text)
