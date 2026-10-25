<template>
  <div class="min-h-screen bg-gradient-to-b from-[#22576b] to-[#0b1f2b] flex items-center justify-center p-4 relative overflow-hidden font-sans dir-aware">
    <!-- Language Switcher Header Landmark -->
    <header class="absolute top-4 end-4 sm:top-8 sm:end-8 z-50">
      <label for="register-language-select" class="sr-only">Language</label>
      <select id="register-language-select" aria-label="Select Language" v-model="locale" @change="changeLanguage" class="bg-white/95 backdrop-blur-md border border-slate-300 text-slate-800 text-sm rounded-lg focus:ring-2 focus:ring-[#6ba3b8] focus:border-blue-500 block p-2 shadow-sm font-bold">
        <option value="en">🇺🇸 English</option>
        <option value="ar">🇸🇦 العربية</option>
      </select>
    </header>

    <!-- Wow Background -->
    <WowBackground />

    <div class="w-full max-w-sm relative z-10">
      <!-- Logo -->
      <div class="text-center mb-8">
        <h1 class="text-4xl font-black tracking-tighter text-slate-100 drop-shadow-lg">Code<span class="text-[#ffb47b]">Kid</span></h1>
      </div>

      <div class="w-full max-w-sm bg-[#184554]/60 backdrop-blur-xl p-8 rounded-[2.5rem] shadow-xl border-t-2 border-[#29718a]">
        
        <!-- Step 1: Premium Age Selection -->
        <div v-if="step === 1" class="text-center animate-fade-in">
          <div class="text-left rtl:text-right mb-4">
            <RouterLink to="/" class="text-[#6ba3b8] hover:text-[#c3e6ed] font-bold flex items-center transition-colors inline-flex">
              <svg class="w-5 h-5 mr-1 rtl:ml-1 rtl:mr-0 rtl:rotate-180" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M15 19l-7-7 7-7"></path></svg>
              {{ t('back') }}
            </RouterLink>
          </div>

          <div class="inline-flex items-center justify-center w-16 h-16 rounded-2xl bg-gradient-to-br from-blue-500 to-indigo-600 shadow-lg shadow-indigo-500/30 mb-6">
            <span class="text-3xl text-white">🚀</span>
          </div>
          <h2 class="text-3xl font-black text-white mb-2 tracking-tight">{{ t('welcome') }}</h2>
          <p class="text-[#9ad1de] font-medium mb-8">{{ t('choose_experience') }}</p>
          
          <div class="space-y-4">
            <button @click="selectAge('kid')" class="w-full flex items-center p-5 bg-[#0b1f2b]/50 hover:bg-[#184554] border-2 border-[#29718a]/50 hover:border-[#6ba3b8] rounded-[1.5rem] transition-all duration-300 transform hover:scale-[1.02] hover:shadow-xl shadow-sm group">
              <div class="w-14 h-14 bg-yellow-100 rounded-xl flex items-center justify-center text-3xl mr-4 rtl:mr-0 rtl:ml-4 group-hover:scale-110 transition-transform">🧒</div>
              <div class="text-left rtl:text-right">
                <h3 class="text-xl font-black text-white tracking-tight group-hover:text-sky-700 transition-colors">7-10</h3>
                <p class="font-bold text-[#6ba3b8] text-xs uppercase tracking-widest mt-0.5">{{ t('years_old') }}</p>
              </div>
              <div class="ml-auto rtl:ml-0 rtl:mr-auto text-sky-300 opacity-0 group-hover:opacity-100 transition-opacity">
                <svg class="w-6 h-6 rtl:rotate-180" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M9 5l7 7-7 7"></path></svg>
              </div>
            </button>
            
            <button @click="selectAge('teen')" class="w-full flex items-center p-5 bg-[#0b1f2b]/50 hover:bg-[#184554] border-2 border-[#29718a]/50 hover:border-[#6ba3b8] rounded-[1.5rem] transition-all duration-300 transform hover:scale-[1.02] hover:shadow-xl shadow-sm group">
              <div class="w-14 h-14 bg-slate-900 rounded-xl flex items-center justify-center text-3xl mr-4 rtl:mr-0 rtl:ml-4 group-hover:scale-110 transition-transform shadow-inner">🧑‍💻</div>
              <div class="text-left rtl:text-right">
                <h3 class="text-xl font-black text-white tracking-tight group-hover:text-indigo-700 transition-colors">11-14</h3>
                <p class="font-bold text-[#6ba3b8] text-xs uppercase tracking-widest mt-0.5">{{ t('years_old') }}</p>
              </div>
              <div class="ml-auto rtl:ml-0 rtl:mr-auto text-indigo-300 opacity-0 group-hover:opacity-100 transition-opacity">
                <svg class="w-6 h-6 rtl:rotate-180" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M9 5l7 7-7 7"></path></svg>
              </div>
            </button>
          </div>
          <p class="mt-10 text-sm font-medium text-[#9ad1de]">{{ t('already_member') }} <RouterLink to="/login" class="text-[#ffb47b] font-bold hover:text-[#ff7e60]">{{ t('log_in') }}</RouterLink></p>
        </div>

        <!-- Step 2: Premium Registration Form -->
        <div v-else class="animate-fade-in text-left rtl:text-right">
          <button @click="step = 1" class="text-[#6ba3b8] hover:text-[#c3e6ed] font-bold mb-6 flex items-center inline-flex transition-colors">
            <svg class="w-5 h-5 mr-1 rtl:ml-1 rtl:mr-0 rtl:rotate-180" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M15 19l-7-7 7-7"></path></svg>
            {{ t('back') }}
          </button>
          <h2 class="text-2xl font-black text-white mb-1 tracking-tight">{{ t('create_account') }}</h2>
          <p class="text-[#9ad1de] font-medium text-sm mb-8">{{ t('setup_profile') }}</p>
          
          <form class="space-y-5" @submit.prevent="handleRegister">
            <div class="space-y-4">
              <div>
                <label for="name" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('full_name') }}</label>
                <input id="name" v-model="name" name="name" type="text" required class="appearance-none block w-full px-4 py-3.5 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium text-white transition-all text-left rtl:text-right" placeholder="Your name">
              </div>
              <div>
                <label for="email-address" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('email') }}</label>
                <input id="email-address" v-model="email" name="email" type="email" required class="appearance-none block w-full px-4 py-3.5 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium text-white transition-all text-left rtl:text-right" placeholder="name@example.com">
              </div>
              <div>
                <label for="password" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('password') }}</label>
                <input id="password" v-model="password" name="password" type="password" required class="appearance-none block w-full px-4 py-3.5 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium text-white transition-all text-left rtl:text-right" placeholder="••••••••••••">
              </div>
              <div>
                <label for="password-confirmation" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('password_conf') }}</label>
                <input id="password-confirmation" v-model="password_confirmation" name="password_confirmation" type="password" required class="appearance-none block w-full px-4 py-3.5 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium text-white transition-all text-left rtl:text-right" placeholder="••••••••••••">
              </div>

              <!-- Password Strength & Criteria Checklist -->
              <div class="pt-1">
                <PasswordStrengthIndicator :password="password" :confirmation="password_confirmation" />
              </div>
            </div>

            <div v-if="auth.error" class="text-red-300 font-bold text-xs bg-red-950/60 px-4 py-3 rounded-xl border border-red-500/50 flex items-center">
              <svg class="w-5 h-5 mr-2 rtl:ml-2 rtl:mr-0 shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
              {{ auth.error }}
            </div>

            <div class="pt-2">
              <button type="submit" :disabled="auth.loading" class="w-full flex justify-center py-4 px-4 rounded-xl text-white font-bold bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] hover:from-[#ffc496] hover:to-[#ff9177] focus:outline-none focus:ring-4 focus:ring-blue-300 disabled:opacity-50 transition-all shadow-lg shadow-indigo-500/30 transform hover:-translate-y-0.5 active:translate-y-0">
                {{ auth.loading ? t('creating') : t('launch') }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import WowBackground from '../components/WowBackground.vue'
import PasswordStrengthIndicator from '../components/PasswordStrengthIndicator.vue'
import { ref } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import { setLanguage } from '../i18n'

const { t, locale } = useI18n()

const changeLanguage = () => {
  setLanguage(locale.value as 'en' | 'ar')
}

const step = ref(1)
const age_group = ref<'kid' | 'teen'>('kid')
const name = ref('')
const email = ref('')
const password = ref('')
const password_confirmation = ref('')
const role = ref('student')

const auth = useAuthStore()
const router = useRouter()

const selectAge = (age: string) => {
  age_group.value = (age === 'teen' || age === 'teens') ? 'teen' : 'kid'
  step.value = 2
}

const handleRegister = async () => {
  try {
    await auth.register({ 
      name: name.value, 
      email: email.value, 
      password: password.value, 
      password_confirmation: password_confirmation.value,
      role: role.value,
      age_group: age_group.value
    })
    router.push('/dashboard')
  } catch (e) {}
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
.animate-fade-in {
  animation: fadeIn 0.4s ease-out;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
/* RTL specific fixes */
[dir="rtl"] .dir-aware {
  direction: rtl;
}
</style>
