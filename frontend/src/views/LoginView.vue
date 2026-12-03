<template>
  <div class="min-h-screen bg-gradient-to-b from-[#22576b] to-[#0b1f2b] flex items-center justify-center p-4 relative overflow-hidden font-sans dir-aware">
    <!-- Wow Background (Decorative, aria-hidden inside component) -->
    <WowBackground />

    <!-- Main Content Landmark -->
    <main class="w-full max-w-sm relative z-10 text-center text-left rtl:text-right">
      <!-- Logo -->
      <div class="text-center mb-8">
        <h1 class="text-4xl font-black tracking-tighter text-slate-100 drop-shadow-lg">Code<span class="text-[#ffb47b]">Kid</span></h1>
      </div>

      <div class="w-full max-w-sm bg-[#184554]/60 backdrop-blur-xl p-7 rounded-[2.5rem] shadow-xl border-t-2 border-[#29718a]">
        
        <!-- Engine Mode Switcher (Native Mobile App Only) -->
        <div v-if="isNativeApp" class="flex items-center p-1 bg-[#0b1f2b]/80 rounded-2xl mb-4 border border-[#29718a]/40 shadow-inner">
          <button 
            type="button" 
            @click="changeMode(true)"
            :class="standalone ? 'bg-gradient-to-r from-emerald-500 to-teal-600 text-white shadow-lg shadow-emerald-900/30' : 'text-slate-400 hover:text-white'"
            class="flex-1 py-1.5 px-2 rounded-xl text-xs font-bold transition-all flex items-center justify-center gap-1.5"
          >
            <span>📱 On-Device (Phone)</span>
            <span class="text-[9px] bg-emerald-950/70 text-emerald-200 px-1 py-0.5 rounded font-bold">100% Offline</span>
          </button>
          <button 
            type="button" 
            @click="changeMode(false)"
            :class="!standalone ? 'bg-[#29718a] text-white shadow-lg' : 'text-slate-400 hover:text-white'"
            class="flex-1 py-1.5 px-2 rounded-xl text-xs font-bold transition-all flex items-center justify-center gap-1.5"
          >
            <span>🌐 Laptop Server</span>
          </button>
        </div>

        <!-- Standalone Phone Mode Info (Native Mobile App Only) -->
        <div v-if="isNativeApp && standalone" class="mb-4 p-3 rounded-2xl bg-emerald-950/40 border border-emerald-500/30 text-left text-xs">
          <div class="flex items-center gap-1.5 font-bold mb-1.5 text-emerald-300">
            <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            <span>Standalone On-Device Active</span>
          </div>
          <p class="text-[11px] text-emerald-100/80 mb-2 leading-relaxed">
            Runs locally on your phone with password-verified offline student accounts.
          </p>
        </div>

        <h2 class="text-2xl font-black text-white mb-1 tracking-tight">{{ t('sign_in') }}</h2>
        <p class="text-[#9ad1de] font-medium text-sm mb-6">{{ t('continue_adventure') }}</p>

        <form class="space-y-4" @submit.prevent="handleLogin">
          <div class="space-y-3.5">
            <div>
              <label for="email-address" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('email') }}</label>
              <input id="email-address" v-model="email" name="email" type="email" autocomplete="email" required class="appearance-none block w-full px-4 py-3 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium text-white transition-all text-left rtl:text-right" placeholder="name@example.com">
            </div>
            <div>
              <label for="password" class="block text-xs font-bold text-[#9ad1de] uppercase tracking-widest mb-1.5 ml-1 rtl:ml-0 rtl:mr-1">{{ t('password') }}</label>
              <input id="password" v-model="password" name="password" type="password" autocomplete="current-password" required class="appearance-none block w-full px-4 py-3 bg-[#0b1f2b]/50 border-2 border-[#29718a]/50 text-white rounded-xl focus:bg-[#184554] focus:outline-none focus:ring-2 focus:ring-[#6ba3b8] focus:border-transparent font-medium text-white transition-all text-left rtl:text-right" placeholder="••••••••">
              <div class="flex justify-end mt-1 mr-1 rtl:mr-0 rtl:ml-1">
                <RouterLink id="forgot-password-link" to="/forgot-password" class="text-xs font-semibold text-[#ffb47b] hover:text-[#ffc496] focus:outline-none focus:ring-2 focus:ring-[#ffb47b] rounded px-1 transition-colors">
                  {{ t('forgot_password') }}
                </RouterLink>
              </div>
            </div>
          </div>

          <div v-if="auth.error" class="text-red-300 font-semibold text-xs bg-red-950/70 p-3.5 rounded-xl border border-red-500/50 flex flex-col gap-2 text-left">
            <div class="flex items-start gap-1.5 font-bold text-red-200">
              <svg class="w-4 h-4 shrink-0 text-red-400 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
              <span>{{ auth.error }}</span>
            </div>
            <button v-if="!showServerPanel && auth.error.toLowerCase().includes('cannot connect')" type="button" @click="showServerPanel = true" class="text-xs text-[#ffb47b] underline self-start hover:text-white">
              ⚙️ Configure laptop server connection
            </button>
          </div>

          <div class="pt-1">
            <button id="login-submit-button" type="submit" :disabled="auth.loading" class="w-full flex justify-center py-3.5 px-4 rounded-xl text-white font-bold bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] hover:from-[#ffc496] hover:to-[#ff9177] focus:outline-none focus:ring-4 focus:ring-blue-300 disabled:opacity-50 transition-all shadow-lg shadow-indigo-500/30 transform hover:-translate-y-0.5 active:translate-y-0">
              {{ auth.loading ? t('signing_in') : t('log_in') }}
            </button>
          </div>
        </form>
        
        <p class="mt-6 text-center text-sm font-medium text-[#9ad1de]">{{ t('need_account') }} <RouterLink id="create-account-link" to="/register" class="text-[#ffb47b] font-bold hover:text-[#ff7e60] focus:outline-none focus:ring-2 focus:ring-[#ffb47b] rounded px-1">{{ t('create_one') }}</RouterLink></p>

        <!-- Server Connection Controls -->
        <div class="mt-5 pt-3 border-t border-[#29718a]/40 text-center">
          <!-- Toggle Pill -->
          <button 
            type="button" 
            @click="showServerPanel = !showServerPanel"
            class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-slate-900/60 hover:bg-slate-900/80 border border-emerald-500/40 text-emerald-300 text-xs font-semibold shadow-inner transition-colors max-w-full truncate"
          >
            <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse shrink-0"></span>
            <span class="truncate">Server: {{ currentDisplay }}</span>
            <span class="text-slate-400 text-[10px]">⚙️</span>
          </button>

          <!-- Expandable Server Panel -->
          <div v-if="showServerPanel" class="mt-3 p-3.5 bg-[#0b1f2b]/80 border border-[#29718a] rounded-2xl text-left space-y-2.5 shadow-2xl">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-[#9ad1de] uppercase tracking-wider">⚙️ Server Connection</span>
              <button type="button" @click="showServerPanel = false" class="text-slate-400 hover:text-white text-xs px-1">✕</button>
            </div>

            <!-- Server Input -->
            <div>
              <input 
                v-model="serverIpInput" 
                type="text" 
                placeholder="https://... or 192.168.x.x:8000" 
                class="w-full px-3 py-2 text-xs bg-[#184554]/70 border border-[#29718a] rounded-lg text-white font-mono focus:outline-none focus:ring-1 focus:ring-[#6ba3b8]"
              />
            </div>

            <!-- Quick Preset Buttons -->
            <div class="flex items-center gap-1.5 flex-wrap">
              <button 
                type="button" 
                @click="applyPreset(DEFAULT_CLOUD_URL)" 
                class="px-2 py-1 text-[11px] rounded bg-emerald-900/60 hover:bg-emerald-800/80 border border-emerald-500/50 text-emerald-200 font-medium"
              >
                ☁️ Cloud Live
              </button>
              <button 
                type="button" 
                @click="applyPreset(DEFAULT_LOCAL_IP + ':8000')" 
                class="px-2 py-1 text-[11px] rounded bg-blue-900/60 hover:bg-blue-800/80 border border-blue-500/50 text-blue-200 font-medium"
              >
                🏠 Wi-Fi ({{ DEFAULT_LOCAL_IP }})
              </button>
              <button 
                type="button" 
                @click="resetToDefault" 
                class="px-2 py-1 text-[11px] rounded bg-slate-800 hover:bg-slate-700 text-slate-300"
              >
                Reset
              </button>
            </div>

            <!-- Test Connection Result -->
            <div v-if="testResult" class="text-[11px] font-semibold px-2 py-1 rounded" :class="testResult.success ? 'bg-emerald-950/80 text-emerald-300 border border-emerald-600/40' : 'bg-red-950/80 text-red-300 border border-red-600/40'">
              {{ testResult.success ? '✅ ' : '❌ ' }}{{ testResult.message }}
            </div>

            <!-- Action Buttons -->
            <div class="flex items-center gap-2 pt-1">
              <button 
                type="button" 
                :disabled="isTesting"
                @click="runTest" 
                class="flex-1 py-1.5 px-2 bg-[#29718a]/50 hover:bg-[#29718a] text-white text-xs font-bold rounded-lg transition-colors border border-[#6ba3b8]/40 disabled:opacity-50"
              >
                {{ isTesting ? 'Testing...' : '⚡ Test Connection' }}
              </button>
              <button 
                type="button" 
                @click="saveServer" 
                class="flex-1 py-1.5 px-2 bg-emerald-600 hover:bg-emerald-500 text-white text-xs font-bold rounded-lg transition-colors shadow"
              >
                Save & Apply
              </button>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import WowBackground from '../components/WowBackground.vue'
import { ref, computed } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import { Capacitor } from '@capacitor/core'
import { 
  DEFAULT_CLOUD_URL, 
  DEFAULT_LOCAL_IP, 
  getDisplayServer, 
  testConnection, 
  isStandaloneMode, 
  setStandaloneMode 
} from '../services/api'

const { t } = useI18n()

const email = ref('')
const password = ref('')
const auth = useAuthStore()
const router = useRouter()

// Standalone Mode State (Native APK Only)
const isNativeApp = Capacitor.isNativePlatform()
const standalone = ref(isStandaloneMode())

const changeMode = (val: boolean) => {
  if (!isNativeApp) return
  standalone.value = val
  setStandaloneMode(val)
  auth.error = null
}

// Server Connection Management
const showServerPanel = ref(false)
const savedServer = ref(localStorage.getItem('codekid_server_ip') || '')
const serverIpInput = ref(savedServer.value || DEFAULT_CLOUD_URL)
const isTesting = ref(false)
const testResult = ref<{ success: boolean; message: string } | null>(null)

const currentDisplay = computed(() => {
  return getDisplayServer()
})

const applyPreset = (preset: string) => {
  serverIpInput.value = preset
  testResult.value = null
}

const resetToDefault = () => {
  localStorage.removeItem('codekid_server_ip')
  savedServer.value = ''
  serverIpInput.value = DEFAULT_CLOUD_URL
  testResult.value = null
}

const runTest = async () => {
  isTesting.value = true
  testResult.value = null
  try {
    const res = await testConnection(serverIpInput.value)
    testResult.value = res
  } catch (err: any) {
    testResult.value = { success: false, message: 'Test failed' }
  } finally {
    isTesting.value = false
  }
}

const saveServer = () => {
  const clean = serverIpInput.value.trim()
  if (clean) {
    localStorage.setItem('codekid_server_ip', clean)
    savedServer.value = clean
    auth.error = null
    showServerPanel.value = false
  }
}

const handleLogin = async () => {
  try {
    await auth.login({ email: email.value.trim(), password: password.value })
    if (auth.user?.role === 'admin') {
      router.push('/admin/dashboard')
    } else {
      router.push('/dashboard')
    }
  } catch (e: any) {
    // If connection error, expand panel to help user
    if (auth.error?.toLowerCase().includes('cannot connect')) {
      showServerPanel.value = true
    }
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
