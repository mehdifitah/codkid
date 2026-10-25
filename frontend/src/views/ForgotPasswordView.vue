<template>
  <div class="min-h-screen bg-gradient-to-b from-[#22576b] to-[#0b1f2b] flex items-center justify-center p-4 relative overflow-hidden font-sans dir-aware">
    <!-- Language Switcher Header Landmark -->
    <header class="absolute top-4 end-4 sm:top-8 sm:end-8 z-50">
      <label for="forgot-language-select" class="sr-only">Language</label>
      <select id="forgot-language-select" aria-label="Select Language" v-model="locale" @change="changeLanguage" class="bg-white/95 backdrop-blur-md border border-slate-300 text-slate-800 text-sm rounded-lg focus:ring-2 focus:ring-[#6ba3b8] focus:border-blue-500 block p-2 shadow-sm font-bold">
        <option value="en">🇺🇸 English</option>
        <option value="ar">🇸🇦 العربية</option>
      </select>
    </header>

    <!-- Wow Background -->
    <WowBackground />

    <div class="w-full max-w-sm relative z-10 text-left rtl:text-right">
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

        <h2 class="text-2xl font-black text-white mb-1 tracking-tight">{{ t('forgot_password') }}</h2>
        <p class="text-[#9ad1de] font-medium text-xs mb-6">{{ t('forgot_password_desc') }}</p>

        <!-- Success Notification -->
        <div v-if="successMessage" class="mb-5 p-4 rounded-xl bg-emerald-950/60 border border-emerald-500/40 text-emerald-300 text-xs font-semibold space-y-3">
          <div class="flex items-center gap-2">
            <svg class="w-5 h-5 shrink-0 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path></svg>
            <span>{{ successMessage }}</span>
          </div>
          <!-- In local / test mode if backend returned test_token, offer direct link -->
          <div v-if="testToken" class="pt-2 border-t border-emerald-500/20">
            <RouterLink 
              :to="{ path: '/reset-password', query: { email: email, token: testToken } }"
              class="block text-center py-2 px-3 rounded-lg bg-emerald-600 hover:bg-emerald-500 text-white font-bold text-xs transition-colors"
            >
              {{ t('reset_password') }} &rarr;
            </RouterLink>
          </div>
        </div>

        <!-- Error Notification -->
        <div v-if="errorMessage" class="mb-5 p-4 rounded-xl bg-red-950/60 border border-red-500/40 text-red-300 text-xs font-semibold flex items-center gap-2">
          <svg class="w-5 h-5 shrink-0 text-red-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
          <span>{{ errorMessage }}</span>
        </div>

        <form v-if="!successMessage" class="space-y-4" @submit.prevent="handleSubmit">
          <div>
            <label for="email-address" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('email') }}</label>
            <input 
              id="email-address" 
              v-model="email" 
              name="email" 
              type="email" 
              required 
              class="appearance-none block w-full px-4 py-3.5 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium transition-all text-left rtl:text-right" 
              placeholder="name@example.com"
            >
          </div>

          <div class="pt-2">
            <button 
              type="submit" 
              :disabled="loading" 
              class="w-full flex justify-center py-4 px-4 rounded-xl text-white font-bold bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] hover:from-[#ffc496] hover:to-[#ff9177] focus:outline-none focus:ring-4 focus:ring-blue-300 disabled:opacity-50 transition-all shadow-lg shadow-indigo-500/30 transform hover:-translate-y-0.5 active:translate-y-0"
            >
              {{ loading ? t('saving_progress') : t('send_reset_link') }}
            </button>
          </div>
        </form>

        <p class="mt-6 text-center text-xs font-medium text-[#9ad1de]">
          <RouterLink to="/login" class="text-[#ffb47b] font-bold hover:text-[#ff7e60]">
            {{ t('back_to_login') }}
          </RouterLink>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import WowBackground from '../components/WowBackground.vue'
import { ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { setLanguage } from '../i18n'
import api from '../services/api'

const { t, locale } = useI18n()

const changeLanguage = () => {
  setLanguage(locale.value as 'en' | 'ar')
}

const email = ref('')
const loading = ref(false)
const errorMessage = ref<string | null>(null)
const successMessage = ref<string | null>(null)
const testToken = ref<string | null>(null)

const handleSubmit = async () => {
  loading.value = true
  errorMessage.value = null
  successMessage.value = null
  testToken.value = null

  try {
    const res = await api.post('/forgot-password', { email: email.value.trim() })
    successMessage.value = res.data?.message || t('reset_sent_success')
    if (res.data?.test_token) {
      testToken.value = res.data.test_token
    }
  } catch (err: any) {
    errorMessage.value = err.response?.data?.message || 'Failed to request password reset. Please try again.'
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
