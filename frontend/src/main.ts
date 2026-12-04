import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { Capacitor } from '@capacitor/core'

import App from './App.vue'
import router from './router'
import { i18n } from './i18n'

import './assets/style.css'

// Inside the native Capacitor Android app, clear any legacy PWA service workers or caches
// left over from older APK installations so they can never serve stale assets or break routing.
if (Capacitor.isNativePlatform() && typeof window !== 'undefined') {
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.getRegistrations()
      .then((regs) => Promise.all(regs.map((r) => r.unregister())))
      .catch(() => {})
  }
  if ('caches' in window) {
    window.caches.keys()
      .then((keys) => Promise.all(keys.map((k) => window.caches.delete(k))))
      .catch(() => {})
  }
}

const app = createApp(App)

app.use(createPinia())
app.use(router)
app.use(i18n)

app.mount('#app')
