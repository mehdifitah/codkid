<template>
  <div class="h-full flex flex-col bg-gradient-to-b from-[#22576b] to-[#0b1f2b] overflow-y-auto pb-safe relative dir-aware text-slate-100 font-sans">
    
    <!-- AWESOME WOW BACKGROUND FOR LANDING PAGE -->
    <div class="absolute inset-0 overflow-hidden pointer-events-none z-0 fixed">
      
          <WowBackground />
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
import WowBackground from '../components/WowBackground.vue'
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
