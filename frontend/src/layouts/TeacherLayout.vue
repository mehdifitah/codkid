<template>
  <div class="flex h-screen bg-slate-50 text-slate-900 overflow-hidden font-sans dir-aware">
    
    <!-- Sidebar -->
    <aside class="w-64 bg-slate-900 text-slate-300 flex flex-col hidden md:flex shrink-0">
      <div class="h-16 flex items-center px-6 bg-slate-950 border-b border-slate-800">
        <span class="text-xl font-black text-white tracking-tight">CodeKid <span class="text-indigo-400 font-normal">Educator</span></span>
      </div>
      
      <nav class="flex-1 py-6 px-3 space-y-2">
        <RouterLink to="/teacher/dashboard" class="flex items-center px-4 py-3 rounded-xl transition-all" active-class="bg-indigo-600 text-white shadow-lg shadow-indigo-600/20" :class="{ 'hover:bg-slate-800 hover:text-white': $route.name !== 'teacherDashboard' }">
          <svg class="w-5 h-5 ltr:mr-3 rtl:ml-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4.354a4 4 0 110 5.292M15 21H3v-1a6 6 0 0112 0v1zm0 0h6v-1a6 6 0 00-9-5.197M13 7a4 4 0 11-8 0 4 4 0 018 0z"></path></svg>
          <span class="font-bold text-sm">{{ t('users') }}</span>
        </RouterLink>
      </nav>

      <div class="p-4 border-t border-slate-800">
        <div @click="isProfileOpen = true" class="flex items-center mb-4 px-2 cursor-pointer hover:bg-slate-800/80 p-2 rounded-xl transition-all active:scale-95 group" title="View Profile">
          <div class="h-8 w-8 rounded-full bg-indigo-500 text-white flex items-center justify-center font-bold text-sm shadow-inner ltr:mr-3 rtl:ml-3 group-hover:ring-2 ring-indigo-400">
            {{ auth.user?.name.charAt(0).toUpperCase() || 'T' }}
          </div>
          <div>
            <div class="text-sm font-bold text-white group-hover:text-indigo-300 transition-colors">{{ auth.user?.name }}</div>
            <div class="text-xs text-slate-500 uppercase tracking-widest">{{ auth.user?.role }}</div>
          </div>
        </div>
        
        <!-- Language Switcher -->
        <label for="teacher-desktop-lang" class="sr-only">Language</label>
        <select id="teacher-desktop-lang" aria-label="Select Language" v-model="locale" @change="changeLanguage" class="w-full bg-slate-800 border-none text-xs font-bold text-slate-300 focus:ring-0 cursor-pointer rounded-lg mb-2 py-2">
          <option value="en">English</option>
          <option value="ar">العربية</option>
        </select>

        <button @click="logout" class="w-full flex items-center justify-center px-4 py-2 bg-slate-800 hover:bg-red-500/20 text-slate-400 hover:text-red-400 rounded-lg transition-colors font-bold text-xs uppercase tracking-widest">
          {{ t('sign_out') }}
        </button>
      </div>
    </aside>

    <!-- Mobile Header -->
    <div class="md:hidden absolute top-0 left-0 right-0 h-16 bg-slate-900 border-b border-slate-800 flex items-center justify-between px-4 z-50">
      <span class="text-lg font-black text-white tracking-tight">CodeKid <span class="text-indigo-400 font-normal">Educator</span></span>
      <div class="flex items-center space-x-2 rtl:space-x-reverse">
        <button @click="isProfileOpen = true" class="h-8 w-8 rounded-full bg-indigo-500 text-white flex items-center justify-center font-bold text-xs shadow-inner active:scale-90 transition-transform">
          {{ auth.user?.name.charAt(0).toUpperCase() || 'T' }}
        </button>
        <label for="teacher-mobile-lang" class="sr-only">Language</label>
        <select id="teacher-mobile-lang" aria-label="Select Language" v-model="locale" @change="changeLanguage" class="bg-transparent border-none text-xs font-bold text-slate-300 focus:ring-0 cursor-pointer p-0">
          <option value="en">EN</option>
          <option value="ar">AR</option>
        </select>
        <button @click="logout" class="text-xs font-bold text-slate-400 uppercase tracking-widest">{{ t('sign_out') }}</button>
      </div>
    </div>

    <!-- User Profile Modal -->
    <UserProfileModal :is-open="isProfileOpen" @close="isProfileOpen = false" />

    <!-- Main Content -->
    <main class="flex-1 overflow-y-auto pt-16 md:pt-0 relative bg-slate-50">
      <RouterView />
    </main>

  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import UserProfileModal from '../components/UserProfileModal.vue'
import { RouterLink, RouterView, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import { setLanguage } from '../i18n'

const isProfileOpen = ref(false)

const { t, locale } = useI18n()
const auth = useAuthStore()
const router = useRouter()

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
