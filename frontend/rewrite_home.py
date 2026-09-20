import sys

new_home_vue = r"""<template>
  <div class="h-full flex flex-col bg-gradient-to-b from-[#22576b] to-[#0b1f2b] overflow-y-auto pb-safe relative dir-aware text-slate-100 font-sans">
    
    <!-- AWESOME WOW BACKGROUND FOR LANDING PAGE -->
    <div class="absolute inset-0 overflow-hidden pointer-events-none z-0 fixed">
      
      <!-- Ambient Glowing Orbs -->
      <div class="absolute top-[-10%] left-[-10%] w-[50vw] h-[50vw] bg-cyan-600 rounded-full mix-blend-screen filter blur-[100px] opacity-20 animate-pulse"></div>
      <div class="absolute bottom-[-10%] right-[-10%] w-[60vw] h-[60vw] bg-[#6ba3b8] rounded-full mix-blend-screen filter blur-[120px] opacity-20" style="animation: pulse 8s cubic-bezier(0.4, 0, 0.6, 1) infinite;"></div>

      <!-- Animated Constellation SVG 1 -->
      <svg class="absolute top-[15%] right-[2%] w-40 h-40 opacity-40 animate-[spin_60s_linear_infinite]" viewBox="0 0 100 100">
         <line x1="20" y1="20" x2="60" y2="35" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="3 3"/>
         <line x1="60" y1="35" x2="80" y2="70" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="3 3"/>
         <line x1="60" y1="35" x2="30" y2="80" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="3 3"/>
         <circle cx="20" cy="20" r="2.5" fill="#9ad1de" class="animate-ping"/>
         <circle cx="20" cy="20" r="2.5" fill="#fff"/>
         <circle cx="60" cy="35" r="4" fill="#ffb47b" class="animate-pulse"/>
         <circle cx="80" cy="70" r="2" fill="#fff" class="animate-pulse" style="animation-delay: 1s"/>
         <circle cx="30" cy="80" r="3" fill="#6ba3b8" class="animate-pulse" style="animation-delay: 0.5s"/>
      </svg>

      <!-- Animated Constellation SVG 2 -->
      <svg class="absolute bottom-[20%] left-[2%] w-48 h-48 opacity-30 animate-[spin_80s_linear_infinite_reverse]" viewBox="0 0 100 100">
         <line x1="10" y1="50" x2="50" y2="20" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="2 4"/>
         <line x1="50" y1="20" x2="90" y2="40" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="2 4"/>
         <line x1="50" y1="20" x2="70" y2="80" stroke="rgba(255,255,255,0.4)" stroke-width="1.5" stroke-dasharray="2 4"/>
         <circle cx="10" cy="50" r="2" fill="#fff" class="animate-pulse"/>
         <circle cx="50" cy="20" r="3" fill="#9ad1de" class="animate-pulse" style="animation-delay: 1.5s"/>
         <circle cx="90" cy="40" r="2.5" fill="#ffb47b" />
         <circle cx="70" cy="80" r="2" fill="#fff" class="animate-pulse" style="animation-delay: 0.5s"/>
      </svg>

      <!-- Glowing Code Symbols (Moved to edges) -->
      <div class="absolute top-[15%] left-[4%] -rotate-12"><div class="text-5xl font-mono font-black text-[#9ad1de] opacity-50 drop-shadow-[0_0_15px_rgba(154,209,222,0.8)] animate-[float-straight_6s_ease-in-out_infinite]">{}</div></div>
      
      <div class="absolute top-[35%] right-[4%] rotate-12"><div class="text-6xl font-mono font-black text-[#ffb47b] opacity-40 drop-shadow-[0_0_15px_rgba(255,180,123,0.8)] animate-[float-straight_7s_ease-in-out_infinite_reverse]">[]</div></div>
      
      <div class="absolute top-[65%] left-[3%] -rotate-6"><div class="text-6xl font-mono font-black text-[#6ba3b8] opacity-50 drop-shadow-[0_0_12px_rgba(107,163,184,0.8)] animate-[float-straight_8s_ease-in-out_infinite]">()</div></div>
      
      <div class="absolute bottom-[25%] right-[5%] rotate-45"><div class="text-5xl font-mono font-black text-[#c3e6ed] opacity-50 drop-shadow-[0_0_10px_rgba(195,230,237,0.8)] animate-[float-straight_5s_ease-in-out_infinite]">&lt;/&gt;</div></div>
      
      <div class="absolute top-[45%] right-[2%] rotate-12"><div class="text-4xl font-mono font-black text-[#ff7e60] opacity-40 drop-shadow-[0_0_15px_rgba(255,126,96,0.8)] animate-[float-straight_9s_ease-in-out_infinite]">=&gt;</div></div>
      
      <div class="absolute bottom-[12%] left-[8%] -rotate-12"><div class="text-5xl font-mono font-black text-[#9ad1de] opacity-40 drop-shadow-[0_0_12px_rgba(154,209,222,0.8)] animate-[float-straight_6s_ease-in-out_infinite_reverse]">;</div></div>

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
      <svg class="absolute top-[25%] left-[6%] w-8 h-8 opacity-30 drop-shadow-[0_0_8px_rgba(154,209,222,0.5)] animate-[float-straight_5s_ease-in-out_infinite_reverse]" viewBox="0 0 11 8" fill="#9ad1de">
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
      <div class="absolute top-[40%] right-[3%] text-xs font-mono font-black text-[#6ba3b8] opacity-30 rotate-90 tracking-[0.5em] animate-pulse">0100110</div>
      <div class="absolute bottom-[40%] left-[1%] text-xs font-mono font-black text-[#9ad1de] opacity-30 -rotate-90 tracking-[0.5em] animate-pulse" style="animation-delay: 1s;">1011001</div>
      
      <!-- Twinkling Sparkles -->
      <div class="absolute top-[30%] left-[70%] w-1.5 h-1.5 bg-white rounded-full shadow-[0_0_12px_3px_#fff] animate-ping"></div>
      <div class="absolute bottom-[50%] right-[30%] w-2 h-2 bg-[#ffb47b] rounded-full shadow-[0_0_15px_4px_#ffb47b] animate-ping" style="animation-delay: 0.5s;"></div>
      <div class="absolute top-[70%] left-[20%] w-1.5 h-1.5 bg-[#9ad1de] rounded-full shadow-[0_0_12px_3px_#9ad1de] animate-ping" style="animation-delay: 1.5s;"></div>
    </div>
    
    <!-- FOREGROUND 3D CODE SYMBOL FOR DEPTH-OF-FIELD -->
    <div class="absolute bottom-[10%] -right-[8%] md:right-[5%] z-30 pointer-events-none opacity-80 filter blur-[4px] rotate-12 overflow-visible fixed">
      <div class="text-8xl md:text-[12rem] font-mono font-black text-[#9ad1de] drop-shadow-[0_20px_40px_rgba(154,209,222,0.7)] animate-[float-straight_8s_ease-in-out_infinite]">
        }
      </div>
    </div>

    <!-- Navigation -->
    <nav class="relative z-40 sticky top-0 bg-[#184554]/60 backdrop-blur-xl border-b border-[#29718a]/50 shadow-lg shrink-0 transition-all duration-300">
      <div class="px-6 h-20 flex justify-between items-center pt-safe max-w-7xl mx-auto">
        <div class="text-3xl font-black text-white tracking-tighter drop-shadow-md">CodeKid.</div>
        <div class="space-x-4 rtl:space-x-reverse flex items-center">
          <!-- Language Switcher -->
          <div class="flex items-center rounded-full px-3 py-1.5 shadow-sm border bg-[#4b8499]/40 border-[#6ba3b8]/30 mr-2 rtl:ml-2">
            <span class="text-sm ltr:mr-1 rtl:ml-1">🌐</span>
            <select v-model="locale" @change="changeLanguage" class="bg-transparent border-none text-xs font-bold text-white focus:ring-0 cursor-pointer outline-none appearance-none">
              <option value="en" class="text-slate-800">English</option>
              <option value="ar" class="text-slate-800">العربية</option>
            </select>
          </div>

          <RouterLink to="/login" class="text-[#c3e6ed] font-bold text-sm hover:text-white transition-colors">{{ t('log_in') }}</RouterLink>
          <RouterLink to="/register" class="px-6 py-2.5 bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] text-white font-black text-sm rounded-full shadow-lg shadow-orange-500/30 hover:scale-105 active:scale-95 transition-all">{{ t('join_free') }}</RouterLink>
        </div>
      </div>
    </nav>

    <main class="flex-1 relative z-20 max-w-7xl mx-auto w-full">
      <!-- Hero -->
      <section class="py-24 px-6 text-center">
        <div class="inline-flex items-center justify-center p-5 bg-[#184554]/50 backdrop-blur-md rounded-[2rem] shadow-xl border border-[#29718a]/50 mb-8 transform hover:-translate-y-2 transition duration-500 animate-[float-straight_4s_ease-in-out_infinite]">
          <span class="text-6xl drop-shadow-xl">🚀</span>
        </div>
        <h1 class="text-5xl md:text-7xl font-black text-white mb-6 leading-[1.1] tracking-tighter drop-shadow-lg">
          {{ t('master_code') }}<br/>
          <span class="text-transparent bg-clip-text bg-gradient-to-r from-[#ffb47b] to-[#ff7e60]">{{ t('shape_future') }}</span>
        </h1>
        <p class="text-xl md:text-2xl text-[#9ad1de] mb-12 px-2 font-medium max-w-2xl mx-auto leading-relaxed drop-shadow-md">
          {{ t('ultimate_platform') }}
        </p>
        <div class="flex flex-col px-4 max-w-sm mx-auto">
          <RouterLink to="/register" class="w-full py-5 bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] text-white font-black text-xl rounded-2xl shadow-[0_0_30px_rgba(255,126,96,0.6)] active:scale-95 transition-all transform hover:-translate-y-1 hover:shadow-[0_0_40px_rgba(255,126,96,0.8)] border border-orange-400/50">{{ t('start_learning') }}</RouterLink>
        </div>
      </section>

      <!-- Features -->
      <section class="py-16 px-6 mt-12 mb-20 relative z-20">
        <div class="flex justify-between items-end mb-10 text-center w-full">
          <h2 class="text-4xl font-black text-white tracking-tight drop-shadow-md w-full">{{ t('the_journey') }}</h2>
        </div>
        
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div class="flex flex-col p-8 bg-[#184554]/60 backdrop-blur-lg rounded-[2.5rem] border-t-2 border-[#29718a] shadow-xl hover:-translate-y-2 transition-transform duration-300 relative overflow-hidden group">
            <div class="absolute -top-12 -right-12 w-32 h-32 bg-[#ffb47b] rounded-full opacity-10 group-hover:scale-150 transition-transform duration-700"></div>
            <div class="h-16 w-16 bg-[#29718a] text-white rounded-2xl flex items-center justify-center text-3xl mb-6 shadow-inner border border-[#6ba3b8]/30">📚</div>
            <h3 class="font-black text-white text-2xl tracking-tight mb-3 relative z-10">{{ t('learn_concepts') }}</h3>
            <p class="text-base text-[#9ad1de] font-medium leading-relaxed relative z-10">{{ t('learn_desc') }}</p>
          </div>
          
          <div class="flex flex-col p-8 bg-[#184554]/60 backdrop-blur-lg rounded-[2.5rem] border-t-2 border-[#29718a] shadow-xl hover:-translate-y-2 transition-transform duration-300 relative overflow-hidden group">
            <div class="absolute -top-12 -right-12 w-32 h-32 bg-cyan-400 rounded-full opacity-10 group-hover:scale-150 transition-transform duration-700"></div>
            <div class="h-16 w-16 bg-[#29718a] text-white rounded-2xl flex items-center justify-center text-3xl mb-6 shadow-inner border border-[#6ba3b8]/30">🧩</div>
            <h3 class="font-black text-white text-2xl tracking-tight mb-3 relative z-10">{{ t('solve_puzzles') }}</h3>
            <p class="text-base text-[#9ad1de] font-medium leading-relaxed relative z-10">{{ t('solve_desc') }}</p>
          </div>
          
          <div class="flex flex-col p-8 bg-[#184554]/60 backdrop-blur-lg rounded-[2.5rem] border-t-2 border-[#29718a] shadow-xl hover:-translate-y-2 transition-transform duration-300 relative overflow-hidden group">
            <div class="absolute -top-12 -right-12 w-32 h-32 bg-green-400 rounded-full opacity-10 group-hover:scale-150 transition-transform duration-700"></div>
            <div class="h-16 w-16 bg-[#29718a] text-white rounded-2xl flex items-center justify-center text-3xl mb-6 shadow-inner border border-[#6ba3b8]/30">🎯</div>
            <h3 class="font-black text-white text-2xl tracking-tight mb-3 relative z-10">{{ t('build_win') }}</h3>
            <p class="text-base text-[#9ad1de] font-medium leading-relaxed relative z-10">{{ t('build_desc') }}</p>
          </div>
        </div>
      </section>
    </main>
    
    <footer class="bg-[#0b1f2b]/80 backdrop-blur-md py-12 px-6 text-center shrink-0 border-t border-[#184554] relative z-40">
      <div class="text-3xl font-black text-white tracking-tighter mb-2 opacity-80">CodeKid.</div>
      <p class="text-sm mb-8 text-[#6ba3b8] font-medium">{{ t('empowering') }}</p>
      <div class="flex justify-center space-x-8 rtl:space-x-reverse text-sm font-bold">
        <RouterLink to="/login" class="text-[#9ad1de] hover:text-white transition-colors">{{ t('log_in') }}</RouterLink>
        <RouterLink to="/register" class="text-[#9ad1de] hover:text-white transition-colors">{{ t('create_account') }}</RouterLink>
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { setLanguage } from '../i18n'

const { t, locale } = useI18n()

const changeLanguage = () => {
  setLanguage(locale.value as 'en' | 'ar')
}
</script>

<style>
[dir="rtl"] .dir-aware {
  direction: rtl;
}
</style>
"""

with open("src/views/HomeView.vue", "w", encoding="utf-8") as f:
    f.write(new_home_vue)

print("HomeView rewritten to Wow Aesthetic!")
