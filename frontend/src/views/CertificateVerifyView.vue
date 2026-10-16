<template>
  <div class="min-h-screen bg-slate-950 text-slate-100 flex flex-col justify-between p-4 sm:p-6 font-sans">
    
    <!-- Top Nav / Header -->
    <header class="max-w-4xl w-full mx-auto flex items-center justify-between py-4">
      <RouterLink to="/" class="text-2xl font-black tracking-tight text-white flex items-center gap-2">
        <span>Code<span class="text-cyan-400">Kid</span>.</span>
        <span class="text-xs uppercase tracking-widest px-2.5 py-1 rounded-full bg-cyan-400/10 text-cyan-300 border border-cyan-400/20 font-bold">Verify</span>
      </RouterLink>

      <div class="flex items-center gap-3">
        <RouterLink to="/login" class="px-4 py-2 rounded-xl text-xs font-bold text-slate-300 hover:text-white bg-slate-900 border border-slate-800 transition">
          Sign In
        </RouterLink>
      </div>
    </header>

    <!-- Main Container -->
    <main class="max-w-2xl w-full mx-auto my-auto py-8">
      
      <!-- Lookup Form if searching -->
      <div class="mb-8 bg-slate-900/60 border border-slate-800 rounded-3xl p-6 backdrop-blur-md shadow-xl">
        <h1 class="text-xl sm:text-2xl font-black text-white mb-2 text-center">
          Certificate Credential Verification
        </h1>
        <p class="text-xs sm:text-sm text-slate-400 text-center mb-6">
          Verify the authenticity of an official CodeKid completion certificate using its unique Certificate ID or token.
        </p>

        <form @submit.prevent="handleSearch" class="flex flex-col sm:flex-row gap-3">
          <input 
            v-model="inputIdentifier" 
            type="text" 
            placeholder="e.g. CK-KID-2026-ABC123 or UUID" 
            class="flex-1 bg-slate-950 border border-slate-700 rounded-xl px-4 py-3 text-sm font-mono text-white placeholder-slate-500 focus:outline-none focus:ring-2 focus:ring-cyan-400"
            required
          />
          <button 
            type="submit" 
            :disabled="loading"
            class="px-6 py-3 rounded-xl font-black text-xs uppercase tracking-wider text-white bg-cyan-500 hover:bg-cyan-400 active:scale-95 transition-all shadow-lg shadow-cyan-500/20 disabled:opacity-50"
          >
            {{ loading ? 'Verifying...' : 'Verify Now' }}
          </button>
        </form>
      </div>

      <!-- Result Section -->
      <div v-if="loading" class="text-center py-12 flex flex-col items-center justify-center gap-3">
        <div class="w-10 h-10 border-4 border-cyan-400 border-t-transparent rounded-full animate-spin"></div>
        <p class="text-sm font-bold text-slate-400">Querying verified academic records...</p>
      </div>

      <div v-else-if="searched && result">
        <!-- Valid Active Certificate Card -->
        <div v-if="result.valid && result.status === 'active'" class="bg-gradient-to-br from-slate-900 via-slate-900 to-emerald-950/40 border-2 border-emerald-500/50 rounded-3xl p-6 sm:p-8 shadow-2xl relative overflow-hidden">
          <div class="absolute -top-10 -right-10 w-40 h-40 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none"></div>

          <div class="flex items-center gap-3 mb-6">
            <div class="w-12 h-12 rounded-2xl bg-emerald-500/20 border border-emerald-500/40 flex items-center justify-center text-2xl text-emerald-400">
              ✓
            </div>
            <div>
              <div class="flex items-center gap-2">
                <span class="text-xs font-black uppercase tracking-widest text-emerald-400">Verified & Authentic</span>
                <span class="px-2 py-0.5 rounded text-[10px] font-black uppercase bg-emerald-500/20 text-emerald-300">Active</span>
              </div>
              <h2 class="text-lg sm:text-xl font-black text-white">Official Certificate Verified</h2>
            </div>
          </div>

          <div class="space-y-4 text-xs sm:text-sm border-t border-b border-white/10 py-5 my-5">
            <div class="flex justify-between items-center">
              <span class="text-slate-400 font-medium">Recipient:</span>
              <span class="font-bold text-white text-base">{{ result.student }}</span>
            </div>
            <div class="flex justify-between items-center">
              <span class="text-slate-400 font-medium">Curriculum Track:</span>
              <span class="font-bold text-cyan-300">{{ result.learning_path }}</span>
            </div>
            <div class="flex justify-between items-center">
              <span class="text-slate-400 font-medium">Certificate ID:</span>
              <span class="font-mono font-bold text-white bg-slate-950 px-2 py-1 rounded border border-slate-800">{{ result.certificate_id }}</span>
            </div>
            <div class="flex justify-between items-center">
              <span class="text-slate-400 font-medium">Issue Date:</span>
              <span class="font-bold text-slate-200">{{ result.issued_at }}</span>
            </div>
            <div class="flex justify-between items-center">
              <span class="text-slate-400 font-medium">Issuing Body:</span>
              <span class="font-bold text-slate-200">{{ result.issuer }}</span>
            </div>
          </div>

          <div class="text-[11px] text-slate-400 flex items-center gap-2">
            <span>🔒</span>
            <span>Verified against cryptographic registry. Student privacy is preserved by privacy masking.</span>
          </div>
        </div>

        <!-- Revoked Certificate Card -->
        <div v-else-if="result.status === 'revoked'" class="bg-rose-950/40 border-2 border-rose-500/50 rounded-3xl p-6 sm:p-8 shadow-2xl">
          <div class="flex items-center gap-3 mb-4">
            <div class="w-12 h-12 rounded-2xl bg-rose-500/20 border border-rose-500/40 flex items-center justify-center text-2xl text-rose-400">
              ✕
            </div>
            <div>
              <div class="text-xs font-black uppercase tracking-widest text-rose-400">Certificate Status</div>
              <h2 class="text-lg sm:text-xl font-black text-rose-200">Revoked Credential</h2>
            </div>
          </div>
          <p class="text-xs text-rose-300 font-medium mb-3">
            This certificate (ID: {{ result.certificate_id }}) has been officially revoked and is no longer valid.
          </p>
          <div v-if="result.revoked_reason" class="p-3 rounded-xl bg-black/40 border border-rose-800/40 text-xs text-rose-200 font-mono">
            Reason: {{ result.revoked_reason }}
          </div>
        </div>
      </div>

      <!-- Not Found / Error State -->
      <div v-else-if="searched && error" class="bg-amber-950/30 border border-amber-500/40 rounded-3xl p-6 text-center shadow-xl">
        <div class="text-3xl mb-2">⚠️</div>
        <h3 class="text-base font-black text-amber-200 mb-1">Certificate Not Found</h3>
        <p class="text-xs text-amber-300/80 max-w-sm mx-auto">
          {{ error }} Please verify the certificate identifier and try again.
        </p>
      </div>

    </main>

    <!-- Footer -->
    <footer class="max-w-4xl w-full mx-auto py-4 text-center text-xs text-slate-500 border-t border-slate-900">
      &copy; 2026 CodeKid Academy. All educational credentials digitally validated.
    </footer>

  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../services/api'

const route = useRoute()
const router = useRouter()

const inputIdentifier = ref('')
const loading = ref(false)
const searched = ref(false)
const result = ref<any>(null)
const error = ref<string | null>(null)

const verifyIdentifier = async (id: string) => {
  if (!id) return
  loading.value = true
  searched.value = true
  error.value = null
  result.value = null

  try {
    const { data } = await api.get(`/certificates/verify/${encodeURIComponent(id)}`)
    result.value = data
  } catch (e: any) {
    if (e.response && e.response.data && e.response.data.message) {
      error.value = e.response.data.message
    } else {
      error.value = 'No matching certificate found for the provided identifier.'
    }
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  const trimmed = inputIdentifier.value.trim()
  if (trimmed) {
    router.replace(`/verify/${encodeURIComponent(trimmed)}`)
    verifyIdentifier(trimmed)
  }
}

onMounted(() => {
  const idFromParam = route.params.identifier as string
  if (idFromParam) {
    inputIdentifier.value = idFromParam
    verifyIdentifier(idFromParam)
  }
})
</script>
