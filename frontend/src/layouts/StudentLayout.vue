<template>
  <div class="h-screen w-full flex overflow-hidden font-sans">
    
    <!-- Mobile/Tablet Layout (Teal Theme for Kids) -->
    <div :class="[
      'flex-1 flex flex-col h-full overflow-hidden relative transition-colors duration-500 dir-aware',
      theme === 'kids' ? 'bg-gradient-to-b from-[#22576b] to-[#0b1f2b] text-slate-100' : 'bg-slate-950 text-slate-100'
    ]">

      <!-- AWESOME WOW BACKGROUND FOR KIDS THEME -->
      <WowBackground v-if="theme === 'kids'" />

      <!-- Presentation Demo Header Bar -->
      <div v-if="auth.user?.is_demo" class="shrink-0 bg-gradient-to-r from-amber-500 via-orange-500 to-amber-500 text-slate-950 font-black text-xs px-4 py-2 flex items-center justify-between shadow-lg z-50 border-b border-amber-400">
        <div class="flex items-center gap-2">
          <span class="text-base">🎓</span>
          <span class="tracking-wide">Graduation Presentation Demo Mode <span class="hidden sm:inline opacity-80">(11/12 Levels Completed — Stage 12 Capstone Ready)</span></span>
        </div>
        <button 
          id="header-restart-demo-btn"
          @click="resetDemo" 
          :disabled="isResettingDemo"
          class="px-3 py-1 bg-slate-950 hover:bg-slate-800 text-amber-300 rounded-lg font-bold text-xs uppercase tracking-wider transition-all flex items-center gap-1 shadow disabled:opacity-50"
        >
          <span>🔄</span> {{ isResettingDemo ? 'Resetting...' : 'Restart Demo' }}
        </button>
      </div>

      <header v-if="!isFullScreenApp" :class="[
        'shrink-0 h-20 flex items-center justify-between px-6 z-10 pt-safe transition-all duration-500',
        theme === 'kids' ? 'bg-transparent' : 'bg-slate-950/80 backdrop-blur-md border-b border-slate-800/50'
      ]">
        <div :class="[
          'text-2xl font-black tracking-tighter',
          theme === 'kids' ? 'text-white' : 'text-transparent bg-clip-text bg-gradient-to-r from-indigo-400 to-cyan-400'
        ]">
          CodeKid.
        </div>
        
        <div class="flex items-center space-x-3 rtl:space-x-reverse">
          <div :class="[
            'flex items-center rounded-full px-3 py-1.5 shadow-sm font-bold',
            theme === 'kids' ? 'bg-[#4b8499]/40 text-white border border-[#6ba3b8]/30 backdrop-blur-md' : 'bg-slate-800 border border-slate-700'
          ]">
            <span class="text-sm ltr:me-1 rtl:ml-1" aria-hidden="true">🌐</span>
            <label for="student-language-select" class="sr-only">Language</label>
            <select id="student-language-select" aria-label="Select Language" v-model="locale" @change="changeLanguage" :class="[
              'bg-transparent border-none text-xs font-bold focus:ring-0 cursor-pointer outline-none appearance-none',
              theme === 'kids' ? 'text-white' : 'text-slate-300'
            ]">
              <option value="en" class="text-slate-800">English</option>
              <option value="ar" class="text-slate-800">العربية</option>
            </select>
          </div>
          <button 
            type="button"
            @click="isProfileOpen = true"
            class="flex items-center cursor-pointer group focus:outline-none focus:ring-2 focus:ring-cyan-300 rounded-full transition-all active:scale-95 p-0.5"
            :title="t('profile') || 'View Profile'"
          >
            <span v-if="theme === 'kids'" class="text-white font-extrabold text-sm ms-2 me-2 hidden sm:inline-block group-hover:text-cyan-200 transition-colors">
              {{ auth.user?.name.split(' ')[0] || 'Student' }}
            </span>
            <div :class="[
              'h-10 w-10 rounded-full flex items-center justify-center font-bold text-sm shadow-inner group-hover:ring-2 group-hover:ring-white/50 transition-all',
              theme === 'kids' ? 'bg-gradient-to-br from-[#c3e6ed] to-[#96cdd9] text-[#1d4f61]' : 'bg-gradient-to-br from-indigo-500 to-purple-600 text-white'
            ]">
              {{ auth.user?.name.charAt(0).toUpperCase() || '?' }}
            </div>
          </button>
        </div>
      </header>

      <!-- Profile Information Modal -->
      <UserProfileModal :is-open="isProfileOpen" @close="isProfileOpen = false" />

      <main :class="['relative z-10 transition-all duration-300', isFullScreenApp ? 'flex-1 overflow-hidden' : 'flex-1 overflow-y-auto pb-64 pt-4 px-6 hide-scrollbar']">
        <RouterView v-slot="{ Component }">
          <Transition name="fade" mode="out-in">
            <component :is="Component" />
          </Transition>
        </RouterView>
      </main>

      <!-- Bottom Floating Nav -->
      <nav v-if="!isFullScreenApp" class="absolute bottom-6 left-1/2 transform -translate-x-1/2 w-[92%] max-w-md z-50">
        <div :class="[
          'flex justify-around items-center h-16 px-4 rounded-[2rem] shadow-2xl transition-all duration-500',
          theme === 'kids' 
            ? 'bg-[#184554] border border-[#265e70] shadow-[#000000]/50' 
            : 'bg-slate-900/90 backdrop-blur-xl border border-slate-700/50 shadow-black/50'
        ]">
          <RouterLink to="/dashboard" class="flex flex-col items-center justify-center w-full h-full relative group" v-slot="{ isActive }">
            <span :class="['text-2xl relative z-10 transition-transform duration-300', isActive ? 'scale-110 text-cyan-300 drop-shadow-[0_0_8px_rgba(103,232,249,0.8)]' : 'scale-100 opacity-60 grayscale']">🏠</span>
          </RouterLink>
          <RouterLink to="/journey" class="flex flex-col items-center justify-center w-full h-full relative group" title="Learning Journey" v-slot="{ isActive }">
            <span :class="['text-2xl relative z-10 transition-transform duration-300', isActive ? 'scale-110 text-cyan-300 drop-shadow-[0_0_8px_rgba(103,232,249,0.8)]' : 'scale-100 opacity-60 grayscale']">🗺️</span>
          </RouterLink>
          <RouterLink to="/learn" class="flex flex-col items-center justify-center w-full h-full relative group" v-slot="{ isActive }">
            <span :class="['text-2xl relative z-10 transition-transform duration-300', isActive ? 'scale-110 text-cyan-300 drop-shadow-[0_0_8px_rgba(103,232,249,0.8)]' : 'scale-100 opacity-60 grayscale']">📚</span>
          </RouterLink>
          <RouterLink to="/code-games" class="flex flex-col items-center justify-center w-full h-full relative group" v-slot="{ isActive }">
            <span :class="['text-2xl relative z-10 transition-transform duration-300', isActive ? 'scale-110 text-cyan-300 drop-shadow-[0_0_8px_rgba(103,232,249,0.8)]' : 'scale-100 opacity-60 grayscale']">🎮</span>
          </RouterLink>
          <RouterLink to="/challenges" class="flex flex-col items-center justify-center w-full h-full relative group" v-slot="{ isActive }">
            <span :class="['text-2xl relative z-10 transition-transform duration-300', isActive ? 'scale-110 text-cyan-300 drop-shadow-[0_0_8px_rgba(103,232,249,0.8)]' : 'scale-100 opacity-60 grayscale']">🎯</span>
          </RouterLink>
          <div class="flex flex-col items-center justify-center w-full h-full relative group cursor-pointer" @click="logout">
            <span class="text-2xl relative z-10 transition-transform duration-300 opacity-60 grayscale group-hover:grayscale-0 group-hover:opacity-100">🚪</span>
          </div>
        </div>
      </nav>
      
    </div>
  </div>
</template>

<script setup lang="ts">
import WowBackground from '../components/WowBackground.vue'
import UserProfileModal from '../components/UserProfileModal.vue'
import { ref, computed } from 'vue'
import { RouterLink, RouterView, useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import { setLanguage } from '../i18n'

import api from '../services/api'

const isProfileOpen = ref(false)
const isResettingDemo = ref(false)

const { t, locale } = useI18n()
const route = useRoute()

const isFullScreenApp = computed(() => {
  return ['cubeCounter', 'loopRunner', 'ifGate', 'codeLab', 'projectEditor', 'lessonDetails'].includes(route.name as string)
})

const auth = useAuthStore()
const router = useRouter()
const theme = computed(() => auth.theme)

const resetDemo = async () => {
  if (isResettingDemo.value) return
  isResettingDemo.value = true
  try {
    await api.post('/demo/reset')
    await auth.fetchUser()
    window.location.reload()
  } catch (err) {
    console.error('Demo reset error:', err)
  } finally {
    isResettingDemo.value = false
  }
}

const changeLanguage = () => {
  setLanguage(locale.value as 'en' | 'ar')
}

const logout = async () => {
  await auth.logout()
  router.push('/')
}
</script>

<style>
[dir="rtl"] .dir-aware {
  direction: rtl;
}
</style>

