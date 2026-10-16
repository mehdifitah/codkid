<template>
  <div class="p-4 sm:p-6 space-y-6 sm:space-y-8 min-h-full max-w-lg mx-auto pb-32">
    <!-- Header / Back -->
    <div class="flex items-center justify-between">
      <RouterLink 
        to="/dashboard" 
        :class="[
          'px-4 py-2 rounded-full font-black text-sm flex items-center gap-1.5 transition-all active:scale-95 shadow-md',
          theme === 'kids' 
            ? 'bg-[#184554] text-cyan-200 border border-[#265e70] hover:bg-[#20586b]' 
            : 'bg-slate-900 text-slate-300 border border-slate-800 hover:bg-slate-800'
        ]"
      >
        <span>&larr;</span>
        <span>{{ t('back') || 'Back' }}</span>
      </RouterLink>

      <span :class="[
        'text-sm font-black uppercase tracking-wider',
        theme === 'kids' ? 'text-cyan-200' : 'text-slate-400'
      ]">
        {{ t('profile_info') || 'Profile Information' }}
      </span>
    </div>

    <!-- Main Profile Card -->
    <div :class="[
      'rounded-[2.5rem] p-6 sm:p-8 text-white shadow-2xl relative overflow-hidden border',
      theme === 'kids' 
        ? 'bg-gradient-to-br from-[#184554] to-[#0e2a33] border-[#29718a] shadow-black/40' 
        : 'bg-slate-900 border-slate-800 shadow-2xl'
    ]">
      <!-- Top Glow -->
      <div :class="[
        'absolute -top-12 -right-12 w-40 h-40 rounded-full blur-3xl opacity-30 pointer-events-none',
        theme === 'kids' ? 'bg-cyan-400' : 'bg-indigo-500'
      ]"></div>

      <!-- Avatar & Name -->
      <div class="flex flex-col items-center text-center relative z-10 pt-2 pb-4">
        <div class="relative mb-4">
          <div :class="[
            'w-28 h-28 rounded-full flex items-center justify-center text-5xl font-black shadow-xl ring-4',
            theme === 'kids' 
              ? 'bg-gradient-to-br from-[#c3e6ed] to-[#96cdd9] text-[#184554] ring-cyan-300/50 shadow-cyan-900/40' 
              : 'bg-gradient-to-br from-indigo-500 to-purple-600 text-white ring-indigo-400/40'
          ]">
            {{ auth.user?.name?.charAt(0).toUpperCase() || '?' }}
          </div>
          <div :class="[
            'absolute bottom-0 right-0 w-9 h-9 rounded-full flex items-center justify-center text-base shadow-md border-2',
            theme === 'kids' ? 'bg-amber-400 border-[#184554] text-amber-950' : 'bg-indigo-400 border-slate-900 text-slate-950'
          ]">
            {{ auth.user?.role === 'admin' ? '⚡' : auth.user?.role === 'teacher' ? '🎓' : '🚀' }}
          </div>
        </div>

        <h1 class="text-3xl font-black tracking-tight mb-1 text-white">
          {{ auth.user?.name || 'User' }}
        </h1>
        <p :class="[
          'text-sm font-semibold mb-4',
          theme === 'kids' ? 'text-cyan-200/80' : 'text-slate-400'
        ]">
          {{ auth.user?.email || '' }}
        </p>

        <!-- Badges -->
        <div class="flex flex-wrap justify-center gap-2 mb-2">
          <span :class="[
            'px-3.5 py-1 rounded-full text-xs font-black uppercase tracking-wider',
            theme === 'kids' ? 'bg-[#29718a] text-cyan-100 border border-[#3b9aad]' : 'bg-slate-800 text-indigo-300 border border-slate-700'
          ]">
            {{ userRoleLabel }}
          </span>
          <span :class="[
            'px-3.5 py-1 rounded-full text-xs font-black uppercase tracking-wider',
            theme === 'kids' ? 'bg-amber-500/20 text-amber-300 border border-amber-400/30' : 'bg-cyan-500/20 text-cyan-300 border border-cyan-400/30'
          ]">
            {{ ageGroupLabel }}
          </span>
        </div>
      </div>

      <!-- Stats Grid (Students) -->
      <div v-if="auth.user?.role === 'student'" :class="[
        'rounded-3xl p-5 mb-5 border relative z-10',
        theme === 'kids' ? 'bg-[#133744] border-[#205264]' : 'bg-slate-800/60 border-slate-700/60'
      ]">
        <div class="text-xs font-black uppercase tracking-widest text-[#6ba3b8] mb-3 text-center">
          {{ t('progress') || 'Progress & Achievements' }}
        </div>
        <div class="grid grid-cols-3 gap-3 text-center">
          <div class="p-3 rounded-2xl bg-black/20">
            <div class="text-xl sm:text-2xl font-black text-amber-300">⚡ {{ totalXp }}</div>
            <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mt-1">{{ t('xp') || 'XP' }}</div>
          </div>
          <div class="p-3 rounded-2xl bg-black/20">
            <div class="text-xl sm:text-2xl font-black text-cyan-300">📚 {{ completedLessons }}</div>
            <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mt-1">{{ t('missions') || 'Lessons' }}</div>
          </div>
          <div class="p-3 rounded-2xl bg-black/20">
            <div class="text-xl sm:text-2xl font-black text-pink-300">🎯 {{ completedChallenges }}</div>
            <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider mt-1">{{ t('challenges') || 'Missions' }}</div>
          </div>
        </div>

        <div v-if="currentLevelTitle" class="mt-4 pt-3 border-t border-white/10 flex items-center justify-between text-xs font-bold">
          <span class="text-slate-400">{{ t('current') || 'Current Module' }}:</span>
          <span class="text-cyan-200">{{ currentLevelTitle }}</span>
        </div>

        <div v-if="journeyData?.progress" class="mt-3 pt-3 border-t border-white/10 flex items-center justify-between text-xs font-bold">
          <span class="text-slate-400">Roadmap Progress:</span>
          <span class="text-cyan-200">{{ journeyData.progress.completed_levels_count }} / {{ journeyData.progress.total_levels_count }} Levels ({{ journeyData.progress.percentage }}%)</span>
        </div>

        <div v-if="journeyData?.certificate" class="mt-2 text-xs font-black text-amber-300 flex items-center justify-between">
          <span>🎓 Verified Certificate:</span>
          <span class="font-mono text-[11px]">{{ journeyData.certificate.certificate_id }}</span>
        </div>
      </div>

      <!-- Account Details -->
      <div :class="[
        'rounded-3xl p-5 space-y-3 text-xs sm:text-sm font-bold mb-6 border relative z-10',
        theme === 'kids' ? 'bg-[#133744]/70 border-[#205264]' : 'bg-slate-800/40 border-slate-700/40'
      ]">
        <div class="flex justify-between items-center">
          <span :class="theme === 'kids' ? 'text-cyan-200/70' : 'text-slate-400'">{{ t('name') || 'Full Name' }}</span>
          <span class="text-white">{{ auth.user?.name }}</span>
        </div>
        <div class="flex justify-between items-center">
          <span :class="theme === 'kids' ? 'text-cyan-200/70' : 'text-slate-400'">{{ t('email') || 'Email Address' }}</span>
          <span class="text-white">{{ auth.user?.email }}</span>
        </div>
        <div class="flex justify-between items-center">
          <span :class="theme === 'kids' ? 'text-cyan-200/70' : 'text-slate-400'">{{ t('member_since') || 'Member Since' }}</span>
          <span class="text-white">{{ memberSince }}</span>
        </div>
        <div class="flex justify-between items-center">
          <span :class="theme === 'kids' ? 'text-cyan-200/70' : 'text-slate-400'">{{ t('role') || 'Account Role' }}</span>
          <span class="text-white capitalize">{{ auth.user?.role }}</span>
        </div>
        <div class="flex justify-between items-center">
          <span :class="theme === 'kids' ? 'text-cyan-200/70' : 'text-slate-400'">Learning Group</span>
          <span class="text-white font-black">{{ ageGroupLabel }}</span>
        </div>
      </div>

      <!-- Actions -->
      <div class="flex flex-col sm:flex-row gap-3 relative z-10">
        <RouterLink 
          to="/journey"
          :class="[
            'py-3.5 px-4 rounded-2xl font-black text-xs uppercase tracking-wider transition-all active:scale-95 text-center shadow-lg flex items-center justify-center gap-2',
            theme === 'kids' 
              ? 'bg-gradient-to-r from-cyan-500 to-[#3b9aad] text-white hover:brightness-110 shadow-cyan-950/40' 
              : 'bg-indigo-600 hover:bg-indigo-500 text-white shadow-indigo-600/30'
          ]"
        >
          <span>🗺️</span>
          <span>View Journey</span>
        </RouterLink>

        <RouterLink 
          to="/dashboard"
          :class="[
            'flex-1 py-3.5 px-4 rounded-2xl font-black text-xs uppercase tracking-wider transition-all active:scale-95 text-center shadow-lg',
            theme === 'kids' 
              ? 'bg-[#29718a] hover:bg-[#3b9aad] text-white shadow-cyan-950/40' 
              : 'bg-slate-800 hover:bg-slate-700 text-slate-200'
          ]"
        >
          {{ t('dashboard') || 'Go to Dashboard' }}
        </RouterLink>

        <button 
          @click="logout" 
          :class="[
            'py-3.5 px-5 rounded-2xl font-black text-xs uppercase tracking-wider transition-all active:scale-95 flex items-center justify-center gap-1.5 shadow-lg',
            theme === 'kids' 
              ? 'bg-rose-500/20 hover:bg-rose-500/30 text-rose-300 border border-rose-500/30' 
              : 'bg-red-500/20 hover:bg-red-500/30 text-red-400 border border-red-500/30'
          ]"
        >
          <span>🚪</span>
          <span>{{ t('logout') || 'Logout' }}</span>
        </button>
      </div>

    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import api from '../services/api'

const auth = useAuthStore()
const router = useRouter()
const { t } = useI18n()

const theme = computed(() => auth.theme)

const progressData = ref<any>(null)
const currentLevel = ref<any>(null)
const journeyData = ref<any>(null)

onMounted(async () => {
  if (auth.user?.role === 'student') {
    try {
      const [{ data: pData }, { data: jData }] = await Promise.all([
        api.get('/progress'),
        api.get('/journey')
      ])
      progressData.value = pData.progress
      currentLevel.value = pData.current_level
      journeyData.value = jData
    } catch {
      // ignore
    }
  }
})

const totalXp = computed(() => {
  return progressData.value?.xp ?? auth.user?.progress?.xp ?? 0
})

const completedLessons = computed(() => {
  return progressData.value?.completed_lessons ?? auth.user?.progress?.completed_lessons ?? 0
})

const completedChallenges = computed(() => {
  return progressData.value?.completed_challenges ?? auth.user?.progress?.completed_challenges ?? 0
})

const currentLevelTitle = computed(() => {
  return currentLevel.value?.name ? t(currentLevel.value.name) : null
})

const memberSince = computed(() => {
  if (!auth.user?.created_at) return 'Recently'
  try {
    return new Date(auth.user.created_at).toLocaleDateString(undefined, {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    })
  } catch {
    return 'Recently'
  }
})

const userRoleLabel = computed(() => {
  switch (auth.user?.role) {
    case 'admin': return t('admin') || 'Admin'
    case 'teacher': return t('teacher') || 'Educator'
    default: return t('student') || 'Student'
  }
})

const ageGroupLabel = computed(() => {
  const g = auth.user?.age_group
  if (g === 'kid' || g === 'kids') {
    return 'Kid (7–10)'
  }
  if (g === 'teen' || g === 'teens') {
    return 'Teen (11–14)'
  }
  return 'Not set'
})

const logout = async () => {
  await auth.logout()
  router.push('/')
}
</script>
