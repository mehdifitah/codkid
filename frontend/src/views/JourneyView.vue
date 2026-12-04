<template>
  <div :class="[
    'min-h-full pb-36 max-w-4xl mx-auto px-4 sm:px-6 transition-colors duration-300',
    theme === 'kids' ? 'text-slate-800' : 'text-slate-100'
  ]">
    
    <!-- Top Header -->
    <div class="pt-4 pb-6 text-center sm:text-left flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
      <div>
        <div class="inline-flex items-center gap-2 px-3.5 py-1 rounded-full text-xs font-black uppercase tracking-wider mb-2 shadow-sm"
             :class="isTeen ? 'bg-indigo-900/60 text-indigo-300 border border-indigo-700/50' : 'bg-amber-100 text-amber-800 border border-amber-200'">
          <span>{{ isTeen ? '🧑‍💻 Teen Track (Ages 11–14)' : '🧒 Kid Track (Ages 7–10)' }}</span>
          <span>•</span>
          <span>{{ journey?.path_info?.total_levels || (isTeen ? 16 : 12) }} Levels</span>
        </div>
        <h1 class="text-2xl sm:text-4xl font-black tracking-tight"
            :class="theme === 'kids' ? 'text-white drop-shadow-sm' : 'text-white'">
          My Learning Journey
        </h1>
        <p class="text-xs sm:text-sm font-medium mt-1"
           :class="theme === 'kids' ? 'text-[#c3e6ed]' : 'text-slate-400'">
          {{ journey?.path_info?.title || 'Personalized Coding Roadmap' }}
        </p>
      </div>

      <!-- Quick Action Button -->
      <div v-if="journey?.resume_target?.url && !journey?.progress?.is_completed" class="shrink-0">
        <RouterLink :to="journey.resume_target.url"
          class="inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-2xl font-black text-sm text-white shadow-xl transform active:scale-95 transition-all"
          :class="theme === 'kids' ? 'bg-gradient-to-r from-[#ffb47b] to-[#ff7e60] hover:brightness-110 shadow-orange-500/30' : 'bg-indigo-600 hover:bg-indigo-500 shadow-indigo-600/40'">
          <span>▶ Resume Learning</span>
        </RouterLink>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="py-20 flex flex-col items-center justify-center gap-3">
      <div class="w-10 h-10 border-4 border-cyan-400 border-t-transparent rounded-full animate-spin"></div>
      <p class="text-sm font-bold opacity-75">Loading your journey...</p>
    </div>

    <!-- Error / Empty Fallback -->
    <div v-else-if="!journey" class="py-16 text-center space-y-4">
      <div class="text-5xl">🗺️</div>
      <p class="text-base font-bold text-white">Could not load your learning journey.</p>
      <button @click="loadJourney" class="px-5 py-2.5 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-white font-black text-sm shadow-lg">
        Try Again
      </button>
    </div>

    <div v-else class="space-y-6">

      <!-- Overall Journey Progress Card -->
      <div :class="[
        'rounded-[2rem] p-6 sm:p-8 shadow-xl border backdrop-blur-md relative overflow-hidden transition-all',
        theme === 'kids' 
          ? 'bg-[#184554]/90 border-[#29718a] text-white shadow-cyan-950/30' 
          : 'bg-slate-900/90 border-slate-800 text-white shadow-black/40'
      ]">
        
        <!-- Background Ambient Glow -->
        <div class="absolute -top-12 -right-12 w-48 h-48 rounded-full pointer-events-none opacity-20 filter blur-3xl"
             :class="isTeen ? 'bg-indigo-500' : 'bg-cyan-400'"></div>

        <div class="flex flex-col sm:flex-row items-center justify-between gap-6 relative z-10">
          <div class="flex items-center gap-4 text-center sm:text-left">
            <div class="w-16 h-16 sm:w-20 sm:h-20 rounded-2xl flex items-center justify-center text-3xl sm:text-4xl shadow-inner shrink-0"
                 :class="theme === 'kids' ? 'bg-[#29718a]/60 text-amber-300 border border-white/20' : 'bg-slate-800 text-indigo-400 border border-slate-700'">
              {{ isTeen ? '🧑‍💻' : '🧒' }}
            </div>
            <div>
              <h2 class="text-xl sm:text-2xl font-black">{{ journey.student?.name || auth.user?.name || 'Student' }}</h2>
              <p class="text-xs sm:text-sm font-medium opacity-80 mt-0.5">
                {{ journey.path_info?.expected_duration || (isTeen ? '16 Levels · 16 Modules' : '12 Levels · 12 Modules') }}
              </p>
              <div class="flex items-center gap-3 mt-2 flex-wrap justify-center sm:justify-start text-xs font-bold">
                <span class="px-2.5 py-1 rounded-lg bg-amber-400/20 text-amber-300 border border-amber-300/30">
                  ⚡ {{ journey.student?.xp ?? journey.progress?.xp ?? 0 }} XP
                </span>
                <span class="px-2.5 py-1 rounded-lg bg-cyan-400/20 text-cyan-300 border border-cyan-300/30">
                  🎯 {{ journey.progress?.completed_levels_count ?? 0 }} / {{ journey.progress?.total_levels_count ?? 0 }} Levels
                </span>
              </div>
            </div>
          </div>

          <!-- Progress Ring / Percentage Box -->
          <div class="flex flex-col items-center justify-center shrink-0 w-full sm:w-auto">
            <div class="text-4xl sm:text-5xl font-black tracking-tight"
                 :class="theme === 'kids' ? 'text-[#ffb47b]' : 'text-indigo-400'">
              {{ journey.progress.percentage }}%
            </div>
            <span class="text-[11px] font-bold uppercase tracking-wider opacity-75 mt-1">Journey Complete</span>
          </div>
        </div>

        <!-- Progress Bar -->
        <div class="mt-6 w-full bg-black/30 rounded-full h-3.5 p-0.5 overflow-hidden border border-white/10">
          <div class="h-full rounded-full transition-all duration-1000 ease-out"
               :style="{ width: `${journey.progress.percentage}%` }"
               :class="theme === 'kids' ? 'bg-gradient-to-r from-cyan-400 to-[#ffb47b]' : 'bg-gradient-to-r from-indigo-500 to-cyan-400'">
          </div>
        </div>

        <!-- Status Bar Note -->
        <div class="mt-4 flex flex-col sm:flex-row items-center justify-between text-xs font-bold gap-2 opacity-90">
          <div>
            <span v-if="journey.progress.is_completed" class="text-green-300 flex items-center gap-1">
              ✓ All {{ journey.progress.total_levels_count }} levels completed! Capstone passed.
            </span>
            <span v-else class="text-slate-200">
              Current Focus: {{ journey.current_level?.name || 'Level 1' }}
            </span>
          </div>
          <RouterLink :to="journey.resume_target?.url || '/learn'" class="text-cyan-300 hover:underline inline-flex items-center gap-1">
            <span>Continue where you left off &rarr;</span>
          </RouterLink>
        </div>
      </div>

      <!-- Certificate Banner / Unlock Box -->
      <div class="rounded-[2rem] p-6 sm:p-8 border shadow-xl relative overflow-hidden transition-all"
           :class="isCertificateReady 
             ? (theme === 'kids' ? 'bg-gradient-to-br from-amber-500/30 via-[#184554] to-[#0b1f2b] border-amber-400/50' : 'bg-gradient-to-br from-indigo-900/40 via-slate-900 to-slate-950 border-indigo-500/50')
             : (theme === 'kids' ? 'bg-[#184554]/50 border-dashed border-[#29718a]' : 'bg-slate-900/40 border-dashed border-slate-800')">
        
        <div class="flex flex-col sm:flex-row items-center justify-between gap-6">
          <div class="flex items-center gap-4 text-center sm:text-left">
            <div class="w-16 h-16 rounded-2xl flex items-center justify-center text-3xl shrink-0"
                 :class="isCertificateReady ? 'bg-amber-400/20 text-amber-300 border border-amber-400/40' : 'bg-white/5 text-slate-400 border border-white/10'">
              {{ isCertificateReady ? '🎓' : '🔒' }}
            </div>
            <div>
              <div class="flex items-center gap-2 justify-center sm:justify-start">
                <h3 class="text-lg sm:text-xl font-black text-white">Official Completion Certificate</h3>
                <span v-if="isCertificateReady" class="px-2 py-0.5 rounded text-[10px] font-black uppercase bg-green-500/20 text-green-300 border border-green-500/30">Unlocked</span>
                <span v-else class="px-2 py-0.5 rounded text-[10px] font-black uppercase bg-white/10 text-slate-300">Locked</span>
              </div>
              <p class="text-xs sm:text-sm font-medium opacity-80 mt-1 max-w-md">
                <span v-if="isCertificateReady">
                  Congratulations! You have earned your verified CodeKid Certificate of Completion in {{ isTeen ? 'Teen Computational Thinking' : 'Kid Visual Programming' }}.
                </span>
                <span v-else>
                  Finish all {{ journey.progress.total_levels_count }} curriculum levels and the capstone programming challenge to unlock your personalized PDF certificate.
                </span>
              </p>
            </div>
          </div>

          <!-- Certificate Action Buttons -->
          <div class="shrink-0 flex flex-col sm:flex-row gap-3 w-full sm:w-auto">
            <template v-if="isCertificateReady">
              <button v-if="!journey.certificate" @click="claimCertificate" :disabled="claiming"
                      class="px-5 py-3 rounded-xl font-black text-xs uppercase tracking-wider text-white bg-green-500 hover:bg-green-400 active:scale-95 transition-all shadow-lg shadow-green-500/30 flex items-center justify-center gap-1.5 disabled:opacity-50">
                <span>{{ claiming ? 'Issuing...' : 'Claim Certificate 🎓' }}</span>
              </button>
              
              <template v-else>
                <RouterLink to="/certificate"
                  class="px-5 py-3 rounded-xl font-black text-xs uppercase tracking-wider text-white bg-cyan-600 hover:bg-cyan-500 active:scale-95 transition-all text-center">
                  View Certificate
                </RouterLink>
                <button @click="downloadPdf"
                  class="px-5 py-3 rounded-xl font-black text-xs uppercase tracking-wider text-white bg-indigo-600 hover:bg-indigo-500 active:scale-95 transition-all shadow-lg flex items-center justify-center gap-1.5">
                  <span>⬇ Download PDF</span>
                </button>
              </template>
            </template>

            <template v-else>
              <div class="text-xs font-bold opacity-60 text-center sm:text-right">
                {{ journey.progress.total_levels_count - journey.progress.completed_levels_count }} levels remaining
              </div>
            </template>
          </div>
        </div>
      </div>

      <!-- Level Progression Roadmap -->
      <div>
        <div class="flex items-center justify-between mb-4 px-1">
          <h3 class="text-lg sm:text-xl font-black text-white flex items-center gap-2">
            <span>Curriculum Progression Roadmap</span>
          </h3>
          <span class="text-xs font-bold opacity-75 text-white">
            {{ journey.progress.completed_levels_count }} / {{ journey.progress.total_levels_count }} Completed
          </span>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div v-for="level in journey.levels" :key="level.id"
               :class="[
                 'rounded-2xl p-5 border transition-all relative overflow-hidden flex flex-col justify-between',
                 level.is_completed 
                   ? (theme === 'kids' ? 'bg-[#184554]/90 border-green-500/40 text-white' : 'bg-slate-900/90 border-green-600/40 text-white')
                   : (level.is_current 
                       ? (theme === 'kids' ? 'bg-[#184554] border-cyan-400 ring-2 ring-cyan-400/40 text-white' : 'bg-slate-900 border-indigo-500 ring-2 ring-indigo-500/40 text-white')
                       : (level.is_unlocked 
                           ? (theme === 'kids' ? 'bg-[#184554]/70 border-[#29718a] text-white' : 'bg-slate-900/60 border-slate-800 text-white')
                           : (theme === 'kids' ? 'bg-[#0f2c38]/60 border-transparent text-slate-400 opacity-60' : 'bg-slate-950/60 border-slate-900 text-slate-500 opacity-50')))
               ]">
            
            <div>
              <div class="flex items-center justify-between mb-2">
                <div class="flex items-center gap-2">
                  <span class="w-7 h-7 rounded-lg text-xs font-black flex items-center justify-center"
                        :class="level.is_completed ? 'bg-green-500/20 text-green-300' : (level.is_current ? 'bg-cyan-400/20 text-cyan-300' : 'bg-white/10 text-slate-300')">
                    {{ level.order }}
                  </span>
                  <span class="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded"
                        :class="level.difficulty === 'easy' ? 'bg-green-900/30 text-green-300' : (level.difficulty === 'medium' ? 'bg-amber-900/30 text-amber-300' : 'bg-purple-900/30 text-purple-300')">
                    {{ level.difficulty }}
                  </span>
                </div>

                <!-- Status Pill -->
                <div>
                  <span v-if="level.is_completed" class="inline-flex items-center gap-1 text-[11px] font-black text-green-300">
                    <span>✓ Done</span>
                  </span>
                  <span v-else-if="level.is_current" class="inline-flex items-center gap-1 text-[11px] font-black text-cyan-300 animate-pulse">
                    <span>▶ Active</span>
                  </span>
                  <span v-else-if="level.is_unlocked" class="inline-flex items-center gap-1 text-[11px] font-bold text-slate-300">
                    <span>Unlocked</span>
                  </span>
                  <span v-else class="inline-flex items-center gap-1 text-[11px] font-bold text-slate-500">
                    <span>🔒 Locked</span>
                  </span>
                </div>
              </div>

              <h4 class="font-black text-base leading-snug mb-1">{{ level.name }}</h4>
              <p class="text-xs opacity-75 line-clamp-2 mb-4">{{ level.description }}</p>
            </div>

            <!-- Action Button -->
            <div class="pt-3 border-t border-white/10 flex items-center justify-between">
              <span class="text-[11px] font-bold opacity-70">
                {{ level.completed_lessons_count ?? 0 }} / {{ level.lessons_count ?? level.total_lessons_count ?? 0 }} Lessons
              </span>

              <RouterLink v-if="level.is_unlocked" :to="`/learn/${level.id}`"
                class="px-3 py-1.5 rounded-lg text-xs font-black uppercase tracking-wider transition-all"
                :class="level.is_completed ? 'bg-white/10 hover:bg-white/20 text-white' : 'bg-cyan-500 hover:bg-cyan-400 text-white shadow'">
                {{ level.is_completed ? 'Review' : 'Enter' }} &rarr;
              </RouterLink>
              <span v-else class="text-xs font-bold text-slate-500">
                Locked
              </span>
            </div>

          </div>
        </div>
      </div>

      <!-- Achievements Section -->
      <div v-if="journey.achievements && journey.achievements.length > 0" 
           :class="[
             'rounded-[2rem] p-6 sm:p-8 border shadow-xl',
             theme === 'kids' ? 'bg-[#184554]/70 border-[#29718a]' : 'bg-slate-900/70 border-slate-800'
           ]">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-lg sm:text-xl font-black text-white flex items-center gap-2">
            <span>🏆 Earned Badges & Milestones</span>
          </h3>
          <span class="text-xs font-bold text-amber-300">{{ journey.achievements.length }} Badges</span>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
          <div v-for="ach in journey.achievements" :key="ach.id"
               class="bg-black/20 p-3 rounded-xl border border-white/10 flex flex-col items-center text-center">
            <span class="text-2xl mb-1">🏅</span>
            <span class="font-black text-xs text-white leading-tight">{{ ach.name }}</span>
            <span class="text-[10px] opacity-70 mt-1 line-clamp-1">{{ ach.description }}</span>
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
import confetti from 'canvas-confetti'

const auth = useAuthStore()
const theme = computed(() => auth.theme)
const isTeen = computed(() => auth.ageGroup === 'teen')

const journey = ref<any>(null)
const loading = ref(true)
const claiming = ref(false)

const isCertificateReady = computed(() => {
  return Boolean(journey.value?.progress?.is_completed || journey.value?.certificate || auth.isDemo)
})

const loadJourney = async () => {
  try {
    const { data } = await api.get('/journey')
    journey.value = data
  } catch (e) {
    console.error('Failed to load journey:', e)
  } finally {
    loading.value = false
  }
}

const claimCertificate = async () => {
  if (claiming.value) return
  claiming.value = true
  try {
    const { data } = await api.post('/certificates/claim')
    journey.value.certificate = data.certificate
    confetti({ particleCount: 120, spread: 70, origin: { y: 0.6 } })
  } catch (e) {
    console.error('Failed to claim certificate:', e)
  } finally {
    claiming.value = false
  }
}

const downloadPdf = async () => {
  if (!journey.value?.certificate?.id) return
  try {
    const certId = journey.value.certificate.id
    const response = await api.get(`/certificates/${certId}/download`, {
      responseType: 'blob'
    })
    const blob = new Blob([response.data], { type: 'application/pdf' })
    const link = document.createElement('a')
    link.href = window.URL.createObjectURL(blob)
    link.download = `CodeKid-Certificate-${journey.value.certificate.certificate_id}.pdf`
    link.click()
    window.URL.revokeObjectURL(link.href)
  } catch (e) {
    console.error('Failed to download certificate PDF:', e)
  }
}

onMounted(() => {
  loadJourney()
})
</script>
