<template>
  <div class="min-h-screen bg-gradient-to-b from-[#22576b] to-[#0b1f2b] flex items-center justify-center p-4 relative overflow-hidden font-sans dir-aware">
    <!-- Language Switcher Header Landmark -->
    <header class="absolute top-4 end-4 sm:top-8 sm:end-8 z-50">
      <label for="reset-language-select" class="sr-only">Language</label>
      <select id="reset-language-select" aria-label="Select Language" v-model="locale" @change="changeLanguage" class="bg-white/95 backdrop-blur-md border border-slate-300 text-slate-800 text-sm rounded-lg focus:ring-2 focus:ring-[#6ba3b8] focus:border-blue-500 block p-2 shadow-sm font-bold">
        <option value="en">🇺🇸 English</option>
        <option value="ar">🇸🇦 العربية</option>
      </select>
    </header>

    <!-- Wow Background -->
    <WowBackground />

    <div class="w-full max-w-sm sm:max-w-md relative z-10 text-left rtl:text-right">
      <!-- Logo -->
      <div class="text-center mb-8">
        <h1 class="text-4xl font-black tracking-tighter text-slate-100 drop-shadow-lg">Code<span class="text-[#ffb47b]">Kid</span></h1>
      </div>

      <div class="w-full bg-[#184554]/60 backdrop-blur-xl p-8 rounded-[2.5rem] shadow-xl border-t-2 border-[#29718a]">
        <div class="mb-4">
          <RouterLink to="/login" class="text-[#6ba3b8] hover:text-[#c3e6ed] font-bold flex items-center transition-colors inline-flex text-sm">
            <svg class="w-4 h-4 mr-1 rtl:ml-1 rtl:mr-0 rtl:rotate-180" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M15 19l-7-7 7-7"></path></svg>
            {{ t('back_to_login') }}
          </RouterLink>
        </div>

        <h2 class="text-2xl font-black text-white mb-1 tracking-tight">{{ t('reset_password') }}</h2>
        <p class="text-[#9ad1de] font-medium text-xs mb-6">{{ t('reset_password_desc') }}</p>

        <!-- Success Notification -->
        <div v-if="successMessage" class="space-y-4">
          <div class="p-4 rounded-xl bg-emerald-950/60 border border-emerald-500/40 text-emerald-300 text-xs font-semibold flex items-center gap-2">
            <svg class="w-6 h-6 shrink-0 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
            <span>{{ successMessage }}</span>
          </div>

          <RouterLink 
            to="/login"
            class="w-full flex justify-center py-4 px-4 rounded-xl text-white font-bold bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 shadow-lg shadow-emerald-500/30 transition-all text-sm"
          >
            {{ t('login') }} &rarr;
          </RouterLink>
        </div>

        <!-- Error Notification -->
        <div v-if="errorMessage" class="mb-5 p-4 rounded-xl bg-red-950/60 border border-red-500/40 text-red-300 text-xs font-semibold flex items-center gap-2">
          <svg class="w-5 h-5 shrink-0 text-red-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
          <span>{{ errorMessage }}</span>
        </div>

        <!-- Reset Form -->
        <form v-if="!successMessage" class="space-y-4" @submit.prevent="handleReset">
          <div>
            <label for="email" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('email') }}</label>
            <input 
              id="email" 
              v-model="email" 
              name="email" 
              type="email" 
              required 
              class="appearance-none block w-full px-4 py-3 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium transition-all text-left rtl:text-right text-sm" 
              placeholder="name@example.com"
            >
          </div>

          <div v-if="!tokenFromRoute">
            <label for="token" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">Reset Token</label>
            <input 
              id="token" 
              v-model="token" 
              name="token" 
              type="text" 
              required 
              class="appearance-none block w-full px-4 py-3 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-mono text-xs transition-all text-left rtl:text-right" 
              placeholder="Paste 64-character token"
            >
          </div>

          <div>
            <label for="new-password" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('new_password') }}</label>
            <input 
              id="new-password" 
              v-model="password" 
              name="new-password" 
              type="password" 
              required 
              class="appearance-none block w-full px-4 py-3 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium transition-all text-left rtl:text-right text-sm" 
              placeholder="••••••••••••"
            >
          </div>

          <div>
            <label for="password-confirm" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('password_conf') }}</label>
            <input 
              id="password-confirm" 
              v-model="passwordConfirmation" 
              name="password-confirm" 
              type="password" 
              required 
              class="appearance-none block w-full px-4 py-3 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium transition-all text-left rtl:text-right text-sm" 
              placeholder="••••••••••••"
            >
          </div>

          <!-- Password Strength Indicator -->
          <div class="pt-1">
            <PasswordStrengthIndicator :password="password" :confirmation="passwordConfirmation" />
          </div>

          <div class="pt-3">
            <button 
              type="submit" 
              :disabled="loading" 
              class="w-full flex justify-center py-4 px-4 rounded-xl text-white font-bold bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] hover:from-[#ffc496] hover:to-[#ff9177] focus:outline-none focus:ring-4 focus:ring-blue-300 disabled:opacity-50 transition-all shadow-lg shadow-indigo-500/30 transform hover:-translate-y-0.5 active:translate-y-0"
            >
              {{ loading ? t('saving_progress') : t('reset_password') }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import WowBackground from '../components/WowBackground.vue'
import PasswordStrengthIndicator from '../components/PasswordStrengthIndicator.vue'
import { ref, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { setLanguage } from '../i18n'
import api from '../services/api'

const { t, locale } = useI18n()
const route = useRoute()

const changeLanguage = () => {
  setLanguage(locale.value as 'en' | 'ar')
}

const email = ref('')
const token = ref('')
const password = ref('')
const passwordConfirmation = ref('')
const loading = ref(false)
const errorMessage = ref<string | null>(null)
const successMessage = ref<string | null>(null)
const tokenFromRoute = ref(false)

onMounted(() => {
  if (route.query.email && typeof route.query.email === 'string') {
    email.value = route.query.email
  }
  const routeToken = (route.params.token as string) || (route.query.token as string)
  if (routeToken) {
    token.value = routeToken
    tokenFromRoute.value = true
  }
})

const handleReset = async () => {
  loading.value = true
  errorMessage.value = null
  successMessage.value = null

  try {
    const res = await api.post('/reset-password', {
      token: token.value.trim(),
      email: email.value.trim(),
      password: password.value,
      password_confirmation: passwordConfirmation.value,
    })
    successMessage.value = res.data?.message || t('password_reset_success')
  } catch (err: any) {
    const data = err.response?.data
    if (data?.errors) {
      const firstErr = Object.values(data.errors)[0] as string[]
      errorMessage.value = firstErr?.[0] || data.message || 'Password reset failed.'
    } else {
      errorMessage.value = data?.message || 'Password reset failed. Please ensure the token has not expired.'
    }
  } finally {
    loading.value = false
  }
}
</script>

<style>
/* RTL specific fixes */
[dir="rtl"] .dir-aware {
  direction: rtl;
}
</style>
