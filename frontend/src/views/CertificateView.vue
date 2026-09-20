<template>
  <div class="max-w-4xl mx-auto py-8 px-4 sm:px-6 lg:px-8">
    <div class="flex items-center justify-between mb-8 print:hidden">
      <div>
        <h1 :class="['text-3xl font-black tracking-tight', theme === 'kids' ? 'text-slate-800' : 'text-white']">
          {{ $t('your_cert') }}
        </h1>
        <p :class="['font-medium mt-1', theme === 'kids' ? 'text-slate-500' : 'text-slate-400']">
          {{ $t('cert_subtitle') }}
        </p>
      </div>
      <button 
        v-if="isUnlocked" 
        @click="downloadPdf" 
        :class="['px-6 py-3 font-bold rounded-xl transition-all shadow-lg flex items-center space-x-2', theme === 'kids' ? 'bg-blue-500 hover:bg-blue-400 text-white shadow-blue-500/30' : 'bg-indigo-500 hover:bg-indigo-400 text-white shadow-[0_0_20px_rgba(99,102,241,0.4)]']"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path></svg>
        <span>{{ $t('download_pdf') }}</span>
      </button>
    </div>

    <!-- Locked State -->
    <div v-if="!isUnlocked && !loading" :class="['p-12 rounded-[2rem] text-center border-2 border-dashed', theme === 'kids' ? 'bg-white border-slate-200' : 'bg-slate-900 border-slate-700']">
      <div :class="['mx-auto w-20 h-20 rounded-full flex items-center justify-center mb-6', theme === 'kids' ? 'bg-slate-100 text-slate-400' : 'bg-slate-800 text-slate-500']">
        <svg class="w-10 h-10" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"></path></svg>
      </div>
      <h2 :class="['text-2xl font-black mb-2', theme === 'kids' ? 'text-slate-800' : 'text-white']">{{ $t('cert_locked') }}</h2>
      <p :class="['font-medium max-w-md mx-auto mb-8', theme === 'kids' ? 'text-slate-500' : 'text-slate-400']">
        {{ $t('cert_locked_desc') }}
      </p>
      <RouterLink to="/challenges" :class="['inline-block px-8 py-4 font-bold rounded-xl transition-all', theme === 'kids' ? 'bg-green-500 hover:bg-green-400 text-white shadow-lg shadow-green-500/30' : 'bg-indigo-600 hover:bg-indigo-500 text-white border border-indigo-500']">
        {{ $t('go_to_challenges') }}
      </RouterLink>
    </div>

    <!-- Loading State -->
    <div v-else-if="loading" class="py-20 text-center animate-pulse">
      <div class="text-blue-500 font-bold">{{ $t('verifying') }}</div>
    </div>

    <!-- Unlocked State (The Certificate) -->
    <div v-else class="print:m-0 print:p-0 w-full overflow-hidden">
      <!-- Certificate Container -->
      <div 
        id="printable-certificate"
        :class="['relative w-full aspect-[1.414/1] md:aspect-auto md:h-[600px] rounded-3xl overflow-hidden shadow-2xl p-8 md:p-16 flex flex-col items-center justify-center text-center print:shadow-none print:h-[100vh] print:w-[100vw] print:rounded-none print:border-none print:m-0', 
        theme === 'kids' ? 'bg-white border-8 border-yellow-400' : 'bg-slate-950 border border-slate-800']"
      >
        <!-- Background Decor Kids -->
        <div v-if="theme === 'kids'" class="absolute inset-0 pointer-events-none opacity-20 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-blue-100 via-transparent to-transparent"></div>
        <div v-if="theme === 'kids'" class="absolute -top-10 -left-10 w-40 h-40 bg-pink-400 rounded-full mix-blend-multiply filter blur-3xl opacity-30"></div>
        <div v-if="theme === 'kids'" class="absolute -bottom-10 -right-10 w-40 h-40 bg-blue-400 rounded-full mix-blend-multiply filter blur-3xl opacity-30"></div>

        <!-- Background Decor Teen -->
        <div v-if="theme === 'teen'" class="absolute inset-0 pointer-events-none bg-[radial-gradient(ellipse_at_center,_var(--tw-gradient-stops))] from-indigo-900/40 via-slate-950 to-slate-950"></div>
        <div v-if="theme === 'teen'" class="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-transparent via-cyan-500 to-transparent opacity-50"></div>
        <div v-if="theme === 'teen'" class="absolute bottom-0 right-0 w-full h-1 bg-gradient-to-r from-transparent via-indigo-500 to-transparent opacity-50"></div>

        <!-- Content -->
        <div class="relative z-10 w-full max-w-2xl mx-auto flex flex-col items-center">
          <!-- Logo area -->
          <div class="mb-6">
            <h1 :class="['text-4xl md:text-5xl font-black tracking-tighter drop-shadow-sm', theme === 'kids' ? 'text-slate-900' : 'text-white']">
              Code<span :class="theme === 'kids' ? 'text-blue-600' : 'text-indigo-500'">Kid</span>
            </h1>
          </div>

          <h2 :class="['text-2xl md:text-4xl font-black uppercase tracking-widest mb-8', theme === 'kids' ? 'text-yellow-500' : 'text-transparent bg-clip-text bg-gradient-to-r from-cyan-400 to-indigo-400']">
            {{ $t('cert_title') }}
          </h2>

          <p :class="['text-sm md:text-lg font-medium mb-4', theme === 'kids' ? 'text-slate-500' : 'text-slate-400']">
            {{ $t('cert_presented') }}
          </p>

          <div :class="['text-4xl md:text-6xl font-black mb-6 px-8 py-4 w-full border-b-2', theme === 'kids' ? 'text-blue-600 border-blue-200' : 'text-white border-slate-700']">
            {{ studentName }}
          </div>

          <p :class="['text-sm md:text-base font-medium max-w-lg mx-auto mb-6', theme === 'kids' ? 'text-slate-600' : 'text-slate-300']">
            {{ $t('cert_reason_1') }} <strong>{{ milestone }}</strong> {{ $t('cert_reason_2') }}
          </p>

          <div v-if="firstProjectName" :class="['px-6 py-3 rounded-2xl mb-8', theme === 'kids' ? 'bg-amber-50 border border-amber-200 text-amber-800' : 'bg-slate-900/50 border border-slate-800 text-emerald-400']">
            <span class="text-xs font-bold uppercase tracking-widest block opacity-70 mb-1">{{ $t('first_project') }}</span>
            <span class="font-bold text-lg">"{{ firstProjectName }}"</span>
          </div>

          <div class="w-full flex justify-between items-end mt-12 px-8">
            <div class="text-left">
              <div :class="['text-lg font-bold border-b border-slate-300 pb-1 mb-1', theme === 'kids' ? 'text-slate-800' : 'text-slate-200']">
                {{ currentDate }}
              </div>
              <div :class="['text-xs font-bold uppercase tracking-widest', theme === 'kids' ? 'text-slate-400' : 'text-slate-500']">{{ $t('award_date') }}</div>
            </div>
            
            <div class="text-center">
              <div :class="['w-20 h-20 rounded-full flex items-center justify-center border-4 transform -rotate-12', theme === 'kids' ? 'border-yellow-400 text-yellow-500 bg-yellow-50' : 'border-indigo-500 text-indigo-400 bg-slate-900']">
                <svg class="w-10 h-10" fill="currentColor" viewBox="0 0 24 24"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
              </div>
            </div>

            <div class="text-right">
              <div :class="['text-xl font-black signature-font border-b border-slate-300 pb-1 mb-1', theme === 'kids' ? 'text-blue-600' : 'text-cyan-400']">
                CodeKid Team
              </div>
              <div :class="['text-xs font-bold uppercase tracking-widest', theme === 'kids' ? 'text-slate-400' : 'text-slate-500']">{{ $t('validator') }}</div>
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
import { useI18n } from 'vue-i18n'
import api from '../services/api'

const { t } = useI18n()
const auth = useAuthStore()
const theme = computed(() => auth.theme)
const studentName = computed(() => auth.user?.name || 'Student')
const currentDate = computed(() => new Date().toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }))

const loading = ref(true)
const isUnlocked = ref(false)
const milestone = ref('their first Coding Challenge')
const firstProjectName = ref('')

onMounted(async () => {
  try {
    // Check progress
    const { data: progData } = await api.get('/progress')
    const completedChallenges = progData.progress?.completed_challenges || 0
    const achievementsCount = progData.stats?.unlocked_achievements || 0
    
    if (completedChallenges > 0 || achievementsCount > 0) {
      isUnlocked.value = true
      
      if (achievementsCount > 0) {
        milestone.value = `${achievementsCount} ${t('achievements_milestone')}`
      } else {
        milestone.value = t('first_challenge_milestone')
      }
    }

    // Check projects for the project showcase
    const { data: projData } = await api.get('/projects')
    if (projData && projData.length > 0) {
      // Find the first non-template project
      const firstRealProject = projData.find((p: any) => !p.is_template)
      if (firstRealProject) {
        firstProjectName.value = firstRealProject.title
      }
    }
  } catch (e) {
    console.error("Failed to fetch certificate eligibility", e)
  }
  loading.value = false
})

const downloadPdf = () => {
  window.print()
}
</script>

<style>
/* Print Specific Styling */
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
