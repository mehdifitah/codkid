<template>
  <div class="flex h-screen bg-neutral-100 text-neutral-900 overflow-hidden font-sans dir-aware">
    
    <!-- Sidebar -->
    <aside class="w-64 bg-neutral-950 text-neutral-400 flex flex-col hidden md:flex shrink-0">
      <div class="h-16 flex items-center px-6 border-b border-neutral-900">
        <span class="text-xl font-black text-white tracking-tight">CodeKid <span class="text-red-500 font-normal">Admin</span></span>
      </div>
      
      <nav class="flex-1 py-6 px-3 space-y-2">
        <RouterLink to="/admin/dashboard" class="flex items-center px-4 py-3 rounded-lg transition-all" active-class="bg-red-600 text-white shadow-lg shadow-red-600/20" :class="{ 'hover:bg-neutral-900 hover:text-white': $route.name !== 'adminDashboard' }">
          <svg class="w-5 h-5 ltr:mr-3 rtl:ml-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path></svg>
          <span class="font-bold text-sm">{{ t('overview') }}</span>
        </RouterLink>
        <RouterLink to="/admin/users" class="flex items-center px-4 py-3 rounded-lg transition-all" active-class="bg-red-600 text-white shadow-lg shadow-red-600/20" :class="{ 'hover:bg-neutral-900 hover:text-white': $route.name !== 'adminUsers' }">
          <svg class="w-5 h-5 ltr:mr-3 rtl:ml-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z"></path></svg>
          <span class="font-bold text-sm">{{ t('users') }}</span>
        </RouterLink>
        <RouterLink to="/admin/journeys" class="flex items-center px-4 py-3 rounded-lg transition-all" active-class="bg-red-600 text-white shadow-lg shadow-red-600/20" :class="{ 'hover:bg-neutral-900 hover:text-white': $route.name !== 'adminJourneys' }">
          <svg class="w-5 h-5 ltr:mr-3 rtl:ml-3" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"></path></svg>
          <span class="font-bold text-sm">Journeys & Certs</span>
        </RouterLink>
      </nav>

      <div class="p-4 border-t border-neutral-900">
        <div @click="isProfileOpen = true" class="flex items-center mb-4 px-2 cursor-pointer hover:bg-neutral-900 p-2 rounded-xl transition-all active:scale-95 group" title="View Profile">
          <div class="h-8 w-8 rounded-full bg-red-600 text-white flex items-center justify-center font-bold text-sm shadow-inner ltr:mr-3 rtl:ml-3 group-hover:ring-2 ring-red-400">
            {{ auth.user?.name.charAt(0).toUpperCase() || 'A' }}
          </div>
          <div>
            <div class="text-sm font-bold text-white group-hover:text-red-400 transition-colors">{{ auth.user?.name }}</div>
            <div class="text-[10px] text-neutral-500 uppercase tracking-widest">{{ auth.user?.role }}</div>
          </div>
        </div>

        <button @click="logout" class="w-full flex items-center justify-center px-4 py-2 bg-neutral-900 hover:bg-neutral-800 text-neutral-400 hover:text-red-400 rounded-lg transition-colors font-bold text-xs uppercase tracking-widest border border-neutral-800">
          {{ t('terminate_session') }}
        </button>
      </div>
    </aside>

    <!-- Mobile Header -->
    <div class="md:hidden absolute top-0 left-0 right-0 h-16 bg-neutral-950 border-b border-neutral-900 flex items-center justify-between px-4 z-50">
      <span class="text-lg font-black text-white tracking-tight">CodeKid <span class="text-red-500 font-normal">Admin</span></span>
      <div class="flex items-center space-x-2">
        <button @click="isProfileOpen = true" class="h-8 w-8 rounded-full bg-red-600 text-white flex items-center justify-center font-bold text-xs shadow-inner active:scale-90 transition-transform">
          {{ auth.user?.name.charAt(0).toUpperCase() || 'A' }}
        </button>
        <button @click="logout" class="text-xs font-bold text-neutral-400 uppercase tracking-widest">{{ t('sign_out') }}</button>
      </div>
    </div>

    <!-- User Profile Modal -->
    <UserProfileModal :is-open="isProfileOpen" @close="isProfileOpen = false" />

    <!-- Main Content -->
    <main class="flex-1 overflow-y-auto pt-16 pb-20 md:pt-0 md:pb-0 relative bg-neutral-100">
      <RouterView />
    </main>

    <!-- Mobile Bottom Navigation -->
    <nav class="md:hidden fixed bottom-0 left-0 right-0 h-16 bg-neutral-950 border-t border-neutral-800 flex items-center justify-around px-2 z-50">
      <RouterLink to="/admin/dashboard" class="flex flex-col items-center justify-center flex-1 py-1.5 rounded-lg text-neutral-400" active-class="text-red-400 font-black">
        <span class="text-lg">📊</span>
        <span class="text-[10px] font-bold uppercase tracking-wider">{{ t('overview') }}</span>
      </RouterLink>
      <RouterLink to="/admin/users" class="flex flex-col items-center justify-center flex-1 py-1.5 rounded-lg text-neutral-400" active-class="text-red-400 font-black">
        <span class="text-lg">👥</span>
        <span class="text-[10px] font-bold uppercase tracking-wider">{{ t('users') }}</span>
      </RouterLink>
      <RouterLink to="/admin/journeys" class="flex flex-col items-center justify-center flex-1 py-1.5 rounded-lg text-neutral-400" active-class="text-red-400 font-black">
        <span class="text-lg">🎓</span>
        <span class="text-[10px] font-bold uppercase tracking-wider">Journeys</span>
      </RouterLink>
    </nav>

  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import UserProfileModal from '../components/UserProfileModal.vue'
import { RouterLink, RouterView, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'

const isProfileOpen = ref(false)

const { t } = useI18n()
const auth = useAuthStore()
const router = useRouter()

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
