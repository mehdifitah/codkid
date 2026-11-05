<template>
  <div class="max-w-4xl mx-auto py-8 px-4 sm:px-6 lg:px-8 pb-36">
    <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-8 gap-4 print:hidden">
      <div>
        <h1 :class="['text-2xl sm:text-3xl font-black tracking-tight', theme === 'kids' ? 'text-white' : 'text-white']">
          {{ $t('your_cert') || 'Certificate of Completion' }}
        </h1>
        <p :class="['text-xs sm:text-sm font-medium mt-1', theme === 'kids' ? 'text-cyan-200' : 'text-slate-400']">
          {{ isUnlocked ? 'Official verified credential issued by CodeKid Academy.' : 'Complete your learning path to unlock your official certificate.' }}
        </p>
      </div>

      <div class="flex items-center gap-3">
        <RouterLink 
          id="back-to-dashboard-btn"
          to="/dashboard"
          class="px-4 py-3 font-bold rounded-xl bg-white/10 hover:bg-white/20 text-white text-xs uppercase tracking-wider transition-all flex items-center gap-1.5 shadow-md"
        >
          <span>&larr;</span>
          <span>Back to Dashboard</span>
        </RouterLink>

        <button 
          v-if="isUnlocked"
          id="cert-download-btn"
          @click="downloadPdf" 
          :disabled="downloading"
          :class="[
            'px-5 py-3 font-black rounded-xl transition-all shadow-lg flex items-center gap-2 text-xs uppercase tracking-wider',
            theme === 'kids' ? 'bg-[#ffb47b] hover:bg-[#ffc496] text-[#0b1f2b] shadow-orange-500/30' : 'bg-indigo-600 hover:bg-indigo-500 text-white shadow-indigo-600/40'
          ]"
        >
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path></svg>
          <span>{{ downloading ? 'Generating PDF...' : 'Download PDF' }}</span>
        </button>

        <button 
          v-if="isUnlocked"
          id="cert-print-btn"
          @click="printCert" 
          class="px-4 py-3 font-bold rounded-xl bg-white/10 hover:bg-white/20 text-white text-xs uppercase tracking-wider transition-all"
        >
          🖨️ Print
        </button>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="py-24 text-center animate-pulse flex flex-col items-center justify-center gap-3">
      <div class="w-10 h-10 border-4 border-cyan-400 border-t-transparent rounded-full animate-spin"></div>
      <div class="text-cyan-300 font-bold text-sm">Verifying graduation records...</div>
    </div>

    <!-- Locked State -->
    <div v-else-if="!isUnlocked" :class="[
      'p-8 sm:p-12 rounded-[2rem] text-center border-2 shadow-xl backdrop-blur-md',
      theme === 'kids' ? 'bg-[#184554]/80 border-cyan-400/30 text-white' : 'bg-slate-900 border-slate-800 text-white'
    ]">
      <div :class="['mx-auto w-20 h-20 rounded-full flex items-center justify-center mb-6 text-4xl shadow-inner', theme === 'kids' ? 'bg-[#29718a]/60 text-amber-300' : 'bg-slate-800 text-slate-400']">
        🔒
      </div>
      <h2 class="text-2xl font-black mb-2">{{ $t('cert_locked') || 'Certificate Locked' }}</h2>
      <p class="font-medium max-w-md mx-auto text-sm opacity-80 mb-4">
        You have completed <strong class="text-amber-300">{{ completedLevels }}</strong> of <strong class="text-cyan-300">{{ totalLevels }}</strong> levels.
        Complete all levels and pass the final capstone activity to earn your verified certificate.
      </p>

      <!-- Mini Progress Bar -->
      <div class="max-w-xs mx-auto bg-black/30 rounded-full h-3 p-0.5 overflow-hidden border border-white/10 mb-8">
        <div class="h-full rounded-full bg-gradient-to-r from-cyan-400 to-amber-400"
             :style="{ width: `${progressPercent}%` }"></div>
      </div>

      <div class="flex flex-col sm:flex-row items-center justify-center gap-3">
        <RouterLink to="/journey" class="px-6 py-3.5 rounded-xl font-black text-xs uppercase tracking-wider bg-cyan-500 hover:bg-cyan-400 text-white transition-all shadow-lg shadow-cyan-500/30">
          🗺️ View Learning Journey
        </RouterLink>
        <RouterLink :to="resumeUrl" class="px-6 py-3.5 rounded-xl font-black text-xs uppercase tracking-wider bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] hover:brightness-110 text-white transition-all shadow-lg">
          ▶ Resume Next Lesson
        </RouterLink>
      </div>

      <!-- Demo Presentation info in locked state -->
      <div v-if="isDemoCertificate" class="mt-8 pt-4 border-t border-white/10 flex flex-col sm:flex-row items-center justify-between gap-3 bg-amber-500/10 p-4 rounded-2xl">
        <div class="text-left text-xs font-bold text-amber-200">
          <span class="text-sm">🎓</span> <strong>Demo Mode Active:</strong> Complete Stage 12 Capstone to unlock your demo certificate.
        </div>
        <button 
          @click="resetDemoAccount" 
          :disabled="resettingDemo"
          class="px-4 py-2 bg-amber-500 hover:bg-amber-400 text-slate-950 font-black rounded-xl text-xs uppercase tracking-wider transition-all shadow-md shrink-0 disabled:opacity-50"
        >
          {{ resettingDemo ? 'Resetting...' : '🔄 Restart Demo' }}
        </button>
      </div>
    </div>

    <!-- Unlocked State (The Certificate) -->
    <div v-else class="print:m-0 print:p-0 w-full overflow-hidden">
      <!-- Graduation Demo Banner -->
      <div v-if="isDemoCertificate" class="mb-6 w-full bg-amber-500/15 border-2 border-amber-500/40 text-amber-200 rounded-2xl p-4 flex flex-col sm:flex-row items-center justify-between gap-3 shadow-lg print:hidden">
        <div class="flex items-center gap-3 text-left">
          <span class="text-2xl">🎓</span>
          <div>
            <div class="font-black text-sm uppercase tracking-wider text-amber-400">Presentation Demo Mode Active</div>
            <div class="text-xs text-amber-200/80">Official academic demonstration certificate. You can restart the capstone demo anytime.</div>
          </div>
        </div>
        <button 
          id="cert-restart-demo-btn"
          @click="resetDemoAccount" 
          :disabled="resettingDemo"
          class="px-4 py-2 bg-amber-500 hover:bg-amber-400 text-slate-950 font-black rounded-xl text-xs uppercase tracking-wider transition-all shadow-md shrink-0 disabled:opacity-50"
        >
          {{ resettingDemo ? 'Resetting...' : '🔄 Restart Demo' }}
        </button>
      </div>

      <div 
        id="printable-certificate"
        :class="[
          'relative w-full rounded-3xl overflow-hidden shadow-2xl p-6 sm:p-12 md:p-16 flex flex-col items-center justify-center text-center print:shadow-none print:h-[100vh] print:w-[100vw] print:rounded-none print:border-none print:m-0', 
          theme === 'kids' ? 'bg-white border-8 border-amber-400 text-slate-900' : 'bg-slate-950 border border-slate-800 text-white'
        ]"
      >
        <!-- Background Decor Kids -->
        <div v-if="theme === 'kids'" class="absolute inset-0 pointer-events-none opacity-20 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-blue-100 via-transparent to-transparent"></div>
        <div v-if="theme === 'kids'" class="absolute -top-10 -left-10 w-40 h-40 bg-amber-300 rounded-full mix-blend-multiply filter blur-3xl opacity-30"></div>
        <div v-if="theme === 'kids'" class="absolute -bottom-10 -right-10 w-40 h-40 bg-cyan-400 rounded-full mix-blend-multiply filter blur-3xl opacity-30"></div>

        <!-- Background Decor Teen -->
        <div v-if="theme === 'teen'" class="absolute inset-0 pointer-events-none bg-[radial-gradient(ellipse_at_center,_var(--tw-gradient-stops))] from-indigo-900/40 via-slate-950 to-slate-950"></div>
        <div v-if="theme === 'teen'" class="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-transparent via-cyan-500 to-transparent opacity-50"></div>
        <div v-if="theme === 'teen'" class="absolute bottom-0 right-0 w-full h-1 bg-gradient-to-r from-transparent via-indigo-500 to-transparent opacity-50"></div>

        <!-- Content -->
        <div class="relative z-10 w-full max-w-2xl mx-auto flex flex-col items-center">
          
          <!-- Academic Demo Badge watermark -->
          <div v-if="isDemoCertificate" id="cert-demo-badge" class="w-full bg-amber-500/20 text-amber-900 dark:text-amber-300 border border-amber-500/40 font-black text-xs uppercase tracking-widest py-1.5 px-4 rounded-full mb-4">
            🎓 Demonstration Certificate — For Academic Evaluation Only
          </div>

          <!-- Logo area -->
          <div class="mb-4">
            <h2 id="cert-brand-title" class="text-3xl sm:text-4xl font-black tracking-tighter" :class="theme === 'kids' ? 'text-slate-900' : 'text-white'">
              CODEKID <span :class="theme === 'kids' ? 'text-sky-600' : 'text-indigo-400'">ACADEMY</span>
            </h2>
          </div>

          <h3 id="cert-heading" :class="[
            'text-xl sm:text-3xl font-black uppercase tracking-widest mb-2',
            theme === 'kids' ? 'text-amber-500' : 'text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-indigo-400'
          ]">
            Certificate of Completion
          </h3>

          <p class="text-xs sm:text-sm font-semibold uppercase tracking-wider mb-6" :class="theme === 'kids' ? 'text-slate-400' : 'text-slate-500'">
            Official Computer Science Credential
          </p>

          <p class="text-xs sm:text-sm italic mb-2" :class="theme === 'kids' ? 'text-slate-500' : 'text-slate-400'">
            This certificate is proudly awarded to
          </p>

          <div id="cert-student-name" :class="[
            'text-2xl sm:text-4xl md:text-5xl font-black mb-4 px-6 py-2 border-b-2 tracking-tight',
            theme === 'kids' ? 'text-sky-600 border-sky-200' : 'text-white border-slate-700'
          ]">
            {{ certificate?.student_name || studentName }}
          </div>

          <div class="mb-6">
            <span id="cert-track-title" class="inline-block px-4 py-1.5 rounded-full text-xs font-black uppercase tracking-wider text-white"
                  :class="theme === 'kids' ? 'bg-sky-600' : 'bg-indigo-600'">
              {{ certificate?.path_title || (theme === 'teen' ? 'Teen Track: 16-Level Software Architecture' : 'Kid Track: 12-Level Visual Programming') }}
            </span>
          </div>

          <p id="cert-congratulations" :class="['text-xs sm:text-sm font-medium leading-relaxed max-w-lg mb-8', theme === 'kids' ? 'text-slate-600' : 'text-slate-300']">
            For outstanding dedication in completing the curriculum, mastering algorithmic logic, computational thinking, problem-solving, and successfully demonstrating core programming fundamentals.
          </p>

          <!-- Footer Metadata -->
          <div class="w-full flex justify-between items-end border-t pt-6" :class="theme === 'kids' ? 'border-slate-200' : 'border-slate-800'">
            <div class="text-left">
              <div class="text-[10px] font-bold uppercase tracking-wider opacity-60">Date of Issue</div>
              <div id="cert-issue-date" class="text-xs sm:text-sm font-bold">{{ issueDate }}</div>
              <div id="cert-id" class="text-[10px] font-mono opacity-60 mt-1">ID: {{ certificate?.certificate_id }}</div>
            </div>

            <div class="text-center">
              <div :class="[
                'w-14 h-14 rounded-full flex items-center justify-center border-2 text-xl',
                theme === 'kids' ? 'border-amber-400 text-amber-500 bg-amber-50' : 'border-indigo-400 text-indigo-400 bg-slate-900'
              ]">
                ★
              </div>
              <div id="cert-seal-text" class="text-[9px] font-bold uppercase tracking-wider mt-1 opacity-60">
                {{ isDemoCertificate ? 'Academic Demo' : 'Verified' }}
              </div>
            </div>

            <div class="text-right">
              <div class="text-xs sm:text-sm font-black italic" :class="theme === 'kids' ? 'text-sky-600' : 'text-indigo-400'">
                CodeKid Team
              </div>
              <div class="text-[10px] font-bold uppercase tracking-wider opacity-60 border-t pt-0.5 mt-0.5">
                Official Validator
              </div>
            </div>
          </div>

        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'

const auth = useAuthStore()
const theme = computed(() => auth.theme)
const studentName = computed(() => auth.user?.name || 'Student')

const loading = ref(true)
const isUnlocked = ref(false)
const downloading = ref(false)
const resettingDemo = ref(false)
const journey = ref<any>(null)
const certificate = ref<any>(null)

const isDemoCertificate = computed(() => {
  return Boolean(
    auth.user?.is_demo ||
    auth.isDemo ||
    certificate.value?.certificate_id?.startsWith('DEMO-') ||
    certificate.value?.metadata?.is_demo
  )
})

const completedLevels = computed(() => journey.value?.progress?.completed_levels_count || 0)
const totalLevels = computed(() => journey.value?.progress?.total_levels_count || (auth.ageGroup === 'teen' ? 16 : 12))
const progressPercent = computed(() => journey.value?.progress?.percentage || 0)
const resumeUrl = computed(() => journey.value?.resume_target?.url || '/journey')
const issueDate = computed(() => {
  if (certificate.value?.issued_at) {
    return new Date(certificate.value.issued_at).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })
  }
  return new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })
})

const resetDemoAccount = async () => {
  resettingDemo.value = true
  try {
    await api.post('/demo/reset')
    await fetchState()
  } catch (err) {
    console.error('Failed to reset demo account:', err)
  } finally {
    resettingDemo.value = false
  }
}

const fetchState = async () => {
  try {
    const { data: jData } = await api.get('/journey')
    journey.value = jData

    if (jData.certificate) {
      certificate.value = jData.certificate
      isUnlocked.value = true
    } else if (auth.user?.is_demo || auth.isDemo) {
      // Auto-claim demo certificate for presentation account
      try {
        const { data: claimData } = await api.post('/certificates/claim')
        certificate.value = claimData.certificate
        isUnlocked.value = true
      } catch (err) {
        console.error('Demo claim error:', err)
      }
    } else if (jData.progress?.is_completed) {
      // Auto-claim if eligible
      try {
        const { data: claimData } = await api.post('/certificates/claim')
        certificate.value = claimData.certificate
        isUnlocked.value = true
      } catch (err) {
        console.error('Auto claim error:', err)
      }
    } else {
      certificate.value = null
      isUnlocked.value = false
    }
  } catch (e) {
    console.error('Failed to fetch certificate status', e)
  } finally {
    loading.value = false
  }
}

const downloadPdf = async () => {
  if (!certificate.value?.id) return
  downloading.value = true
  try {
    const res = await api.get(`/certificates/${certificate.value.id}/download`, {
      responseType: 'blob'
    })
    const blob = new Blob([res.data], { type: 'application/pdf' })
    const link = document.createElement('a')
    link.href = window.URL.createObjectURL(blob)
    link.download = `CodeKid-Certificate-${certificate.value.certificate_id}.pdf`
    link.click()
    window.URL.revokeObjectURL(link.href)
  } catch (e) {
    console.error('Download PDF error:', e)
  } finally {
    downloading.value = false
  }
}

const printCert = () => {
  window.print()
}

onMounted(() => {
  fetchState()
})
</script>

<style>
@media print {
  @page {
    size: landscape;
    margin: 0;
  }
  body * {
    visibility: hidden;
  }
  #printable-certificate, #printable-certificate * {
    visibility: visible;
  }
  #printable-certificate {
    position: absolute;
    left: 0;
    top: 0;
    width: 100vw !important;
    height: 100vh !important;
    margin: 0 !important;
    padding: 2rem !important;
    box-sizing: border-box;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
}
</style>
