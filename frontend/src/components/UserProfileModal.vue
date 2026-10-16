<template>
  <Teleport to="body">
    <div v-if="isOpen" class="fixed inset-0 z-[200] flex items-center justify-center p-4 overflow-y-auto">
      <!-- Backdrop -->
      <div 
        class="fixed inset-0 bg-black/60 backdrop-blur-sm transition-opacity" 
        @click="$emit('close')"
      ></div>

      <!-- Modal Card -->
      <div :class="[
        'relative w-full max-w-md my-auto rounded-[2.5rem] shadow-2xl p-6 sm:p-8 transform transition-all z-10 overflow-hidden border',
        theme === 'kids' 
          ? 'bg-[#184554] text-white border-2 border-[#29718a] shadow-black/50' 
          : 'bg-slate-900 text-slate-100 border-slate-800 shadow-2xl'
      ]">
        
        <!-- Header background decoration -->
        <div :class="[
          'absolute -top-16 -right-16 w-36 h-36 rounded-full blur-2xl opacity-40 pointer-events-none',
          theme === 'kids' ? 'bg-cyan-400' : 'bg-indigo-500'
        ]"></div>

        <!-- Close button -->
        <button 
          @click="$emit('close')" 
          :class="[
            'absolute top-5 right-5 w-10 h-10 rounded-full flex items-center justify-center font-black transition-transform active:scale-90 z-20',
            theme === 'kids' 
              ? 'bg-[#22576b] hover:bg-[#2b6d85] text-cyan-200 border border-[#3b9aad]' 
              : 'bg-slate-800 hover:bg-slate-700 text-slate-300'
          ]"
          aria-label="Close"
        >
          ✕
        </button>

        <!-- Profile Top Section -->
        <div class="flex flex-col items-center text-center pt-2 pb-4">
          <!-- Avatar Circle -->
          <div class="relative mb-4">
            <div :class="[
              'w-24 h-24 rounded-full flex items-center justify-center text-4xl font-black shadow-xl ring-4',
              theme === 'kids' 
                ? 'bg-gradient-to-br from-[#c3e6ed] to-[#96cdd9] text-[#184554] ring-cyan-300/50 shadow-cyan-900/40' 
                : 'bg-gradient-to-br from-indigo-500 to-purple-600 text-white ring-indigo-400/40'
            ]">
              {{ auth.user?.name?.charAt(0).toUpperCase() || '?' }}
            </div>
            <!-- Role Badge Icon -->
            <div :class="[
              'absolute bottom-0 right-0 w-8 h-8 rounded-full flex items-center justify-center text-sm shadow-md border-2',
              theme === 'kids' ? 'bg-amber-400 border-[#184554] text-amber-950' : 'bg-indigo-400 border-slate-900 text-slate-950'
            ]">
              {{ auth.user?.role === 'admin' ? '⚡' : auth.user?.role === 'teacher' ? '🎓' : '🚀' }}
            </div>
          </div>

          <!-- Name & Email -->
          <h2 class="text-2xl font-black tracking-tight mb-1 text-white">
            {{ auth.user?.name || 'User' }}
          </h2>
          <p :class="[
            'text-xs font-semibold mb-3',
            theme === 'kids' ? 'text-cyan-200/80' : 'text-slate-400'
          ]">
            {{ auth.user?.email || '' }}
          </p>

          <!-- Badges: Role & Age Group -->
          <div class="flex flex-wrap justify-center gap-2 mb-4">
            <span :class="[
              'px-3 py-1 rounded-full text-xs font-black uppercase tracking-wider',
              theme === 'kids' ? 'bg-[#29718a] text-cyan-100 border border-[#3b9aad]' : 'bg-slate-800 text-indigo-300 border border-slate-700'
            ]">
              {{ userRoleLabel }}
            </span>
            <span :class="[
              'px-3 py-1 rounded-full text-xs font-black uppercase tracking-wider',
              theme === 'kids' ? 'bg-amber-500/20 text-amber-300 border border-amber-400/30' : 'bg-cyan-500/20 text-cyan-300 border border-cyan-400/30'
            ]">
              {{ ageGroupLabel }}
            </span>
          </div>
        </div>

        <!-- Student Learning Stats (if student) -->
        <div v-if="auth.user?.role === 'student'" :class="[
          'rounded-2xl p-4 mb-4 border',
          theme === 'kids' ? 'bg-[#133744] border-[#205264]' : 'bg-slate-800/60 border-slate-700/60'
        ]">
          <div class="text-[11px] font-black uppercase tracking-widest text-[#6ba3b8] mb-3 text-center">
            {{ t('progress') || 'Progress & Stats' }}
          </div>
          <div class="grid grid-cols-3 gap-2 text-center">
            <div class="p-2 rounded-xl bg-black/20">
              <div class="text-lg font-black text-amber-300">⚡ {{ totalXp }}</div>
              <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">{{ t('xp') || 'XP' }}</div>
            </div>
            <div class="p-2 rounded-xl bg-black/20">
              <div class="text-lg font-black text-cyan-300">📚 {{ completedLessons }}</div>
              <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">{{ t('missions') || 'Lessons' }}</div>
            </div>
            <div class="p-2 rounded-xl bg-black/20">
              <div class="text-lg font-black text-pink-300">🎯 {{ completedChallenges }}</div>
              <div class="text-[10px] font-bold text-slate-400 uppercase tracking-wider">{{ t('challenges') || 'Missions' }}</div>
            </div>
          </div>
          
          <div v-if="currentLevelTitle" class="mt-3 pt-3 border-t border-white/10 flex items-center justify-between text-xs font-bold">
            <span class="text-slate-400">{{ t('current') || 'Current' }}:</span>
            <span class="text-cyan-200">{{ currentLevelTitle }}</span>
          </div>

          <div v-if="journeyData?.progress" class="mt-2 pt-2 border-t border-white/10 flex items-center justify-between text-xs font-bold">
            <span class="text-slate-400">Roadmap Progress:</span>
            <span class="text-cyan-200">{{ journeyData.progress.completed_levels_count }} / {{ journeyData.progress.total_levels_count }} Levels ({{ journeyData.progress.percentage }}%)</span>
          </div>

          <div v-if="journeyData?.certificate" class="mt-2 text-xs font-black text-amber-300 flex items-center justify-between">
            <span>🎓 Certificate:</span>
            <span class="font-mono text-[11px]">{{ journeyData.certificate.certificate_id }}</span>
          </div>
        </div>

        <!-- Account Info Details -->
        <div :class="[
          'rounded-2xl p-4 space-y-2.5 text-xs font-bold mb-4 border',
          theme === 'kids' ? 'bg-[#133744]/60 border-[#205264]' : 'bg-slate-800/40 border-slate-700/40'
        ]">
          <div class="flex justify-between items-center">
            <span :class="theme === 'kids' ? 'text-cyan-200/70' : 'text-slate-400'">{{ t('member_since') || 'Member Since' }}</span>
            <span class="text-white">{{ memberSince }}</span>
          </div>
          <div class="flex justify-between items-center">
            <span :class="theme === 'kids' ? 'text-cyan-200/70' : 'text-slate-400'">{{ t('role') || 'Role' }}</span>
            <span class="text-white capitalize">{{ auth.user?.role }}</span>
          </div>
          <div class="flex justify-between items-center">
            <span :class="theme === 'kids' ? 'text-cyan-200/70' : 'text-slate-400'">Learning Group</span>
            <span class="text-white font-black">{{ ageGroupLabel }}</span>
          </div>
        </div>

        <!-- Journey Quick Navigation for Students -->
        <div v-if="auth.user?.role === 'student'" class="mb-4">
          <button 
            @click="goToJourney" 
            :class="[
              'w-full py-3 px-4 rounded-xl font-black text-xs uppercase tracking-wider transition-all active:scale-95 flex items-center justify-center gap-2 shadow-md',
              theme === 'kids' 
                ? 'bg-gradient-to-r from-cyan-500 to-[#3b9aad] hover:brightness-110 text-white' 
                : 'bg-indigo-600 hover:bg-indigo-500 text-white shadow-indigo-600/30'
            ]"
          >
            <span>🗺️</span>
            <span>View Learning Journey</span>
          </button>
        </div>

        <!-- Actions -->
        <div class="flex gap-3">
          <button 
            @click="$emit('close')" 
            :class="[
              'flex-1 py-3 px-4 rounded-xl font-black text-sm uppercase tracking-wider transition-all active:scale-95 text-center',
              theme === 'kids' 
                ? 'bg-[#29718a] hover:bg-[#3b9aad] text-white shadow-md' 
                : 'bg-slate-800 hover:bg-slate-700 text-slate-200'
            ]"
          >
            {{ t('close') || 'Close' }}
          </button>
          
          <button 
            @click="handleLogout" 
            :class="[
              'py-3 px-4 rounded-xl font-black text-sm uppercase tracking-wider transition-all active:scale-95 flex items-center justify-center gap-1.5',
              theme === 'kids' 
                ? 'bg-rose-500/20 hover:bg-rose-500/30 text-rose-300 border border-rose-500/30' 
                : 'bg-red-500/20 hover:bg-red-500/30 text-red-400 border border-red-500/30'
            ]"
            title="Log Out"
          >
            <span>🚪</span>
            <span>{{ t('logout') || 'Logout' }}</span>
          </button>
        </div>

      </div>
    </div>
  </Teleport>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import api from '../services/api'

const props = defineProps<{
  isOpen: boolean
}>()

const emit = defineEmits(['close'])

const auth = useAuthStore()
const router = useRouter()
const { t } = useI18n()

const theme = computed(() => auth.theme)

const progressData = ref<any>(null)
const statsData = ref<any>(null)
const currentLevel = ref<any>(null)
const journeyData = ref<any>(null)

const fetchExtraStats = async () => {
  if (auth.user?.role === 'student') {
    try {
      const [{ data: pData }, { data: jData }] = await Promise.all([
        api.get('/progress'),
        api.get('/journey')
      ])
      progressData.value = pData.progress
      statsData.value = pData.stats
      currentLevel.value = pData.current_level
      journeyData.value = jData
    } catch {
      // ignore
    }
  }
}

const goToJourney = () => {
  emit('close')
  router.push('/journey')
}

watch(() => props.isOpen, (open) => {
  if (open) {
    fetchExtraStats()
  }
})

onMounted(() => {
  if (props.isOpen) {
    fetchExtraStats()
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

const handleLogout = async () => {
  emit('close')
  await auth.logout()
  router.push('/')
}
</script>
