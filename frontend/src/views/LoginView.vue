<template>
  <div class="min-h-screen bg-gradient-to-b from-[#22576b] to-[#0b1f2b] flex items-center justify-center p-4 relative overflow-hidden font-sans dir-aware">
    <!-- Language Switcher Header Landmark -->
    <header class="absolute top-4 end-4 sm:top-8 sm:end-8 z-50">
      <label for="login-language-select" class="sr-only">Language</label>
      <select id="login-language-select" aria-label="Select Language" v-model="locale" @change="changeLanguage" class="bg-white/95 backdrop-blur-md border border-slate-300 text-slate-800 text-sm rounded-lg focus:ring-2 focus:ring-[#6ba3b8] focus:border-blue-500 block p-2 shadow-sm font-bold">
        <option value="en">🇺🇸 English</option>
        <option value="ar">🇸🇦 العربية</option>
      </select>
    </header>

    <!-- Wow Background (Decorative, aria-hidden inside component) -->
    <WowBackground />

    <!-- Main Content Landmark -->
    <main class="w-full max-w-sm relative z-10 text-center text-left rtl:text-right">
      <!-- Logo -->
      <div class="text-center mb-8">
        <h1 class="text-4xl font-black tracking-tighter text-slate-100 drop-shadow-lg">Code<span class="text-[#ffb47b]">Kid</span></h1>
      </div>

      <div class="w-full max-w-sm bg-[#184554]/60 backdrop-blur-xl p-8 rounded-[2.5rem] shadow-xl border-t-2 border-[#29718a]">
        <h2 class="text-2xl font-black text-white mb-1 tracking-tight">{{ t('sign_in') }}</h2>
        <p class="text-[#9ad1de] font-medium text-sm mb-8">{{ t('continue_adventure') }}</p>

        <form class="space-y-5" @submit.prevent="handleLogin">
          <div class="space-y-4">
            <div>
              <label for="email-address" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('email') }}</label>
              <input id="email-address" v-model="email" name="email" type="email" autocomplete="email" required class="appearance-none block w-full px-4 py-3.5 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium text-white transition-all text-left rtl:text-right" placeholder="name@example.com">
            </div>
            <div>
              <label for="password" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('password') }}</label>
              <input id="password" v-model="password" name="password" type="password" autocomplete="current-password" required class="appearance-none block w-full px-4 py-3.5 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium text-white transition-all text-left rtl:text-right" placeholder="••••••••">
              <div class="flex justify-end mt-1.5 mr-1 rtl:mr-0 rtl:ml-1">
                <RouterLink id="forgot-password-link" to="/forgot-password" class="text-xs font-semibold text-[#ffb47b] hover:text-[#ffc496] focus:outline-none focus:ring-2 focus:ring-[#ffb47b] rounded px-1 transition-colors">
                  {{ t('forgot_password') }}
                </RouterLink>
              </div>
            </div>
          </div>

          <div v-if="auth.error" class="text-red-600 font-bold text-sm bg-red-50 px-4 py-3 rounded-xl border border-red-100 flex items-center">
            <svg class="w-5 h-5 mr-2 rtl:ml-2 rtl:mr-0 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            {{ auth.error }}
          </div>

          <div class="pt-2">
            <button id="login-submit-button" type="submit" :disabled="auth.loading" class="w-full flex justify-center py-4 px-4 rounded-xl text-white font-bold bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] hover:from-[#ffc496] hover:to-[#ff9177] focus:outline-none focus:ring-4 focus:ring-blue-300 disabled:opacity-50 transition-all shadow-lg shadow-indigo-500/30 transform hover:-translate-y-0.5 active:translate-y-0">
              {{ auth.loading ? t('signing_in') : t('log_in') }}
            </button>
          </div>
        </form>
        
        <p class="mt-8 text-center text-sm font-medium text-[#9ad1de]">{{ t('need_account') }} <RouterLink id="create-account-link" to="/register" class="text-[#ffb47b] font-bold hover:text-[#ff7e60] focus:outline-none focus:ring-2 focus:ring-[#ffb47b] rounded px-1">{{ t('create_one') }}</RouterLink></p>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import WowBackground from '../components/WowBackground.vue'
import { ref } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import { setLanguage } from '../i18n'

const { t, locale } = useI18n()

const changeLanguage = () => {
  setLanguage(locale.value as 'en' | 'ar')
}

const email = ref('')
const password = ref('')
const auth = useAuthStore()
const router = useRouter()

const handleLogin = async () => {
  try {
    await auth.login({ email: email.value.trim(), password: password.value })
    if (auth.user?.role === 'admin') {
      router.push('/admin/dashboard')
    } else {
      router.push('/dashboard')
    }
  } catch (e) {
    // Error is handled in the store
  }
}
</script>

<style>
@keyframes blob {
  0% { transform: translate(0px, 0px) scale(1); }
  33% { transform: translate(30px, -50px) scale(1.1); }
  66% { transform: translate(-20px, 20px) scale(0.9); }
  100% { transform: translate(0px, 0px) scale(1); }
}
.animate-blob {
  animation: blob 7s infinite;
}
.animation-delay-2000 {
  animation-delay: 2s;
}
/* RTL specific fixes */
[dir="rtl"] .dir-aware {
  direction: rtl;
}
</style>
