<template>
  <div>
    <!-- 1. Service Worker Update Notification Banner -->
    <transition name="slide-fade">
      <div 
        v-if="needRefresh" 
        class="fixed bottom-4 inset-x-4 sm:inset-x-auto sm:end-4 z-50 max-w-md p-4 bg-[#184554]/95 backdrop-blur-md border-2 border-[#ffb47b] text-white rounded-2xl shadow-2xl flex items-center justify-between gap-3 text-xs font-sans dir-aware"
        role="alert"
      >
        <div class="flex items-center gap-2.5">
          <span class="text-xl">🚀</span>
          <div>
            <p class="font-bold text-white">{{ t('app_update_ready') }}</p>
          </div>
        </div>
        <div class="flex items-center gap-2">
          <button 
            @click="updateApp" 
            class="px-3 py-1.5 bg-[#ffb47b] hover:bg-[#ffc496] text-slate-900 font-extrabold rounded-lg transition-transform active:scale-95 shadow-sm"
          >
            {{ t('update_btn') }}
          </button>
          <button 
            @click="needRefresh = false" 
            class="text-slate-300 hover:text-white p-1"
            :aria-label="t('dismiss')"
          >
            ✕
          </button>
        </div>
      </div>
    </transition>

    <!-- 2. Install Prompt Banner (Android, Chromium Desktop, Windows) -->
    <transition name="slide-fade">
      <div 
        v-if="canInstall && !isDismissed && !isStandalone" 
        class="fixed bottom-4 inset-x-4 sm:inset-x-auto sm:start-4 z-50 max-w-sm p-4 bg-[#184554]/95 backdrop-blur-md border border-[#29718a] text-white rounded-2xl shadow-2xl text-xs font-sans dir-aware"
      >
        <div class="flex items-start justify-between gap-3 mb-2">
          <div class="flex items-center gap-2.5">
            <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-[#29718a] to-[#ffb47b] flex items-center justify-center text-lg shadow-sm">
              💻
            </div>
            <div>
              <h4 class="font-black text-white text-sm tracking-tight">{{ t('install_app') }}</h4>
              <p class="text-[#9ad1de] text-[11px] leading-tight mt-0.5">{{ t('install_desc') }}</p>
            </div>
          </div>
          <button 
            @click="dismissPrompt" 
            class="text-slate-400 hover:text-white p-1" 
            :aria-label="t('dismiss')"
          >
            ✕
          </button>
        </div>
        <div class="flex items-center justify-end gap-2 pt-2 border-t border-[#29718a]/40">
          <button 
            @click="dismissPrompt" 
            class="px-3 py-1.5 text-slate-300 hover:text-white font-semibold transition-colors"
          >
            {{ t('dismiss') }}
          </button>
          <button 
            @click="installApp" 
            class="px-4 py-1.5 bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] text-slate-900 font-extrabold rounded-xl hover:from-[#ffc496] hover:to-[#ff9177] transition-all transform active:scale-95 shadow-md flex items-center gap-1.5"
          >
            <span>📲</span>
            <span>{{ t('install_btn') }}</span>
          </button>
        </div>
      </div>
    </transition>

    <!-- 3. iOS Safari "Add to Home Screen" Instructions Banner -->
    <transition name="slide-fade">
      <div 
        v-if="showIosGuide && !isDismissed && !isStandalone" 
        class="fixed bottom-4 inset-x-4 sm:inset-x-auto sm:start-4 z-50 max-w-sm p-4 bg-[#184554]/95 backdrop-blur-md border border-[#29718a] text-white rounded-2xl shadow-2xl text-xs font-sans dir-aware"
      >
        <div class="flex items-start justify-between gap-3 mb-2.5">
          <div class="flex items-center gap-2">
            <span class="text-xl">🍏</span>
            <h4 class="font-black text-white text-sm">{{ t('install_ios_title') }}</h4>
          </div>
          <button 
            @click="dismissPrompt" 
            class="text-slate-400 hover:text-white p-1"
            :aria-label="t('dismiss')"
          >
            ✕
          </button>
        </div>

        <ol class="space-y-2 text-[11px] text-[#c3e6ed] pl-2 rtl:pr-2 rtl:pl-0">
          <li class="flex items-center gap-2">
            <span class="w-5 h-5 rounded-full bg-[#0b1f2b] flex items-center justify-center font-bold text-[#ffb47b] text-[10px] shrink-0">1</span>
            <span>{{ t('install_ios_step1') }} ( <svg class="inline w-3.5 h-3.5 text-sky-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path></svg> )</span>
          </li>
          <li class="flex items-center gap-2">
            <span class="w-5 h-5 rounded-full bg-[#0b1f2b] flex items-center justify-center font-bold text-[#ffb47b] text-[10px] shrink-0">2</span>
            <span>{{ t('install_ios_step2') }} ( <svg class="inline w-3.5 h-3.5 text-sky-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path></svg> )</span>
          </li>
          <li class="flex items-center gap-2">
            <span class="w-5 h-5 rounded-full bg-[#0b1f2b] flex items-center justify-center font-bold text-[#ffb47b] text-[10px] shrink-0">3</span>
            <span>{{ t('install_ios_step3') }}</span>
          </li>
        </ol>

        <div class="mt-3 pt-2 border-t border-[#29718a]/40 text-end rtl:text-start">
          <button 
            @click="dismissPrompt" 
            class="px-3 py-1 bg-[#0b1f2b] text-slate-300 hover:text-white rounded-lg font-semibold text-[11px]"
          >
            {{ t('dismiss') }}
          </button>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useI18n } from 'vue-i18n'
import { Capacitor } from '@capacitor/core'
import { useRegisterSW } from 'virtual:pwa-register/vue'

const { t } = useI18n()
const isNativeApp = Capacitor.isNativePlatform()

// Service Worker update registration (web browser only — skip inside Capacitor native APK)
let needRefresh = ref(false)
let updateServiceWorker: (reloadPage?: boolean) => Promise<void> = async () => {}

if (!isNativeApp) {
  const sw = useRegisterSW({
    immediate: true,
    onRegistered(r) {
      if (r) {
        // Check for updates periodically (every 1 hour)
        setInterval(() => {
          r.update().catch(() => {})
        }, 60 * 60 * 1000)
      }
    },
    onRegisterError() {
      // Ignore offline/webview SW registration errors gracefully
    }
  })
  needRefresh = sw.needRefresh
  updateServiceWorker = sw.updateServiceWorker
}

const updateApp = async () => {
  try {
    await updateServiceWorker(true)
  } catch {
    // Ignore SW update errors
  }
}

// Installation prompt state
const deferredPrompt = ref<any>(null)
const canInstall = ref(false)
const showIosGuide = ref(false)
const isDismissed = ref(false)
const isStandalone = ref(false)

const checkStandalone = () => {
  if (typeof window === 'undefined') return false
  return (
    window.matchMedia('(display-mode: standalone)').matches ||
    window.matchMedia('(display-mode: window-controls-overlay)').matches ||
    (window.navigator as any).standalone === true ||
    document.referrer.includes('android-app://')
  )
}

onMounted(() => {
  if (isNativeApp) {
    isStandalone.value = true
    return
  }
  isStandalone.value = checkStandalone()

  // Check if dismissed within the last 3 days
  const dismissedTime = localStorage.getItem('codekid_pwa_dismissed')
  if (dismissedTime) {
    const elapsed = Date.now() - parseInt(dismissedTime, 10)
    if (elapsed < 3 * 24 * 60 * 60 * 1000) {
      isDismissed.value = true
    }
  }

  // 1. Android / Desktop beforeinstallprompt
  window.addEventListener('beforeinstallprompt', (e: Event) => {
    e.preventDefault()
    deferredPrompt.value = e
    canInstall.value = true
  })

  window.addEventListener('appinstalled', () => {
    canInstall.value = false
    deferredPrompt.value = null
    isStandalone.value = true
  })

  // 2. iOS Safari detection
  const isIos = /iphone|ipad|ipod/i.test(navigator.userAgent) && !(window as any).MSStream
  const isSafari = /safari/i.test(navigator.userAgent) && !/chrome|crios|fxios/i.test(navigator.userAgent)

  if (isIos && isSafari && !isStandalone.value && !isDismissed.value) {
    // Show iOS installation helper
    showIosGuide.value = true
  }
})

const installApp = async () => {
  if (!deferredPrompt.value) return
  deferredPrompt.value.prompt()
  const { outcome } = await deferredPrompt.value.userChoice
  if (outcome === 'accepted') {
    canInstall.value = false
  }
  deferredPrompt.value = null
}

const dismissPrompt = () => {
  isDismissed.value = true
  canInstall.value = false
  showIosGuide.value = false
  localStorage.setItem('codekid_pwa_dismissed', Date.now().toString())
}
</script>

<style scoped>
.slide-fade-enter-active {
  transition: all 0.3s ease-out;
}
.slide-fade-leave-active {
  transition: all 0.2s cubic-bezier(1, 0.5, 0.8, 1);
}
.slide-fade-enter-from,
.slide-fade-leave-to {
  transform: translateY(20px);
  opacity: 0;
}
/* RTL specific fixes */
[dir="rtl"] .dir-aware {
  direction: rtl;
}
</style>
