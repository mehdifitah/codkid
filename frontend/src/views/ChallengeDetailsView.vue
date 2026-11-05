<template>
  <div class="min-h-full pb-32">
    <div v-if="loading" :class="[
      'text-center font-bold text-xl py-20',
      theme === 'kids' ? 'text-purple-400' : 'text-slate-500 font-mono text-sm animate-pulse'
    ]">
      <span v-if="theme === 'kids'">Loading Mission... 🚀</span>
      <span v-else>Fetching parameters...</span>
    </div>

    <div v-else-if="challenge" class="flex flex-col space-y-6 min-h-full">
      
      <!-- Top Bar -->
      <div class="flex items-center">
        <RouterLink to="/challenges" :class="[
          'font-bold text-sm flex items-center px-4 py-2 rounded-full transition-colors',
          theme === 'kids' ? 'text-blue-600 bg-blue-50 hover:bg-blue-100' : 'text-slate-400 bg-slate-900 border border-slate-800 hover:bg-slate-800 hover:text-white'
        ]">
          <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M15 19l-7-7 7-7"></path></svg>
          Back
        </RouterLink>
      </div>

      <!-- ============================================== -->
      <!-- KIDS THEME (Ages 7-10)                         -->
      <!-- ============================================== -->
      <template v-if="theme === 'kids'">
        <div class="bg-white rounded-[2rem] shadow-xl shadow-blue-900/5 border-b-[6px] border-gray-200 overflow-hidden flex flex-col relative">
          <!-- Decorative Top -->
          <div class="bg-gradient-to-r from-purple-400 to-fuchsia-400 h-6 w-full"></div>
          
          <div class="p-6 flex-1 flex flex-col">
            <div class="flex justify-between items-center mb-4">
              <span class="text-xs font-black uppercase px-3 py-1.5 bg-purple-100 text-purple-700 rounded-full tracking-widest">{{ challenge.difficulty }}</span>
              <span class="text-sm font-black text-gray-500 uppercase tracking-widest">{{ challenge.level?.name }}</span>
            </div>
            
            <h1 class="text-3xl font-black text-gray-800 mb-4 tracking-tight leading-tight">{{ challenge.title }}</h1>
            <p class="text-lg font-medium text-gray-600 mb-8 leading-relaxed">{{ challenge.description }}</p>

            <div class="bg-blue-50 rounded-3xl p-6 mb-8 border-4 border-blue-100 relative">
              <div class="absolute -top-5 -right-2 text-4xl transform rotate-12">🎯</div>
              <h3 class="font-black text-blue-800 mb-2 text-xl tracking-tight">Your Goal</h3>
              <p class="font-bold text-blue-600">Move the character to the target at <span class="bg-blue-200 text-blue-800 px-2 rounded-lg">X: {{ goalCoordinates?.x }}</span> and <span class="bg-blue-200 text-blue-800 px-2 rounded-lg">Y: {{ goalCoordinates?.y }}</span>.</p>
            </div>

            <div class="space-y-4 mb-8 bg-gray-50 p-6 rounded-3xl border-4 border-gray-100">
              <h3 class="font-black text-gray-800 text-xl tracking-tight">Rules</h3>
              <ul class="list-disc pl-5 font-semibold text-gray-600 space-y-2">
                <li v-if="challenge.allowed_blocks">Allowed blocks: <span class="bg-white border-2 border-gray-200 px-2 py-0.5 rounded-lg text-purple-600">{{ JSON.parse(challenge.allowed_blocks).join(', ') }}</span></li>
                <li v-if="challenge.max_blocks">Maximum <span class="text-red-500">{{ challenge.max_blocks }}</span> blocks allowed.</li>
              </ul>
            </div>
            
            <!-- Spacer to push button to bottom if needed -->
            <div class="flex-1"></div>

            <RouterLink :to="`/code-lab?challenge=${challenge.id}`" class="block w-full py-5 mt-4 bg-green-500 text-white text-center font-black text-xl rounded-2xl border-b-[6px] border-green-700 hover:bg-green-400 active:border-b-0 active:translate-y-[6px] transition-all shadow-lg shadow-green-500/30">
              🚀 Start Mission!
            </RouterLink>
          </div>
        </div>
      </template>

      <!-- ============================================== -->
      <!-- TEEN THEME (Ages 11-14)                        -->
      <!-- ============================================== -->
      <template v-else>
        <div class="bg-slate-900/60 backdrop-blur-xl rounded-[2rem] shadow-2xl border border-slate-800 overflow-hidden flex flex-col relative">
          
          <div class="p-8 flex-1 flex flex-col">
            <div class="flex items-center space-x-3 mb-6">
              <span :class="[
                'text-[10px] font-bold uppercase tracking-widest px-2.5 py-1 rounded border',
                challenge.difficulty === 'easy' ? 'bg-emerald-900/30 text-emerald-400 border-emerald-800' : '',
                challenge.difficulty === 'medium' ? 'bg-yellow-900/30 text-yellow-400 border-yellow-800' : '',
                challenge.difficulty === 'hard' ? 'bg-red-900/30 text-red-400 border-red-800' : ''
              ]">{{ challenge.difficulty }}</span>
              <span class="text-xs font-bold text-slate-500 uppercase tracking-widest">{{ challenge.level?.name }}</span>
            </div>
            
            <h1 class="text-3xl font-extrabold text-slate-100 mb-4 tracking-tight">{{ challenge.title }}</h1>
            <p class="text-sm font-medium text-slate-400 mb-8 leading-relaxed">{{ challenge.description }}</p>

            <div class="bg-slate-950/50 rounded-2xl p-6 mb-8 border border-indigo-900/50 relative overflow-hidden">
              <div class="absolute top-0 left-0 w-1 h-full bg-indigo-500"></div>
              <h3 class="font-bold text-indigo-400 mb-2 text-sm uppercase tracking-widest flex items-center">
                <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"></path></svg>
                Objective
              </h3>
              <p class="font-medium text-slate-300 text-sm">Navigate to coordinates <span class="font-mono text-indigo-300 bg-indigo-900/30 px-1.5 rounded">[{{ goalCoordinates?.x }}, {{ goalCoordinates?.y }}]</span>.</p>
            </div>

            <div class="space-y-4 mb-8 bg-slate-900 rounded-2xl p-6 border border-slate-800">
              <h3 class="font-bold text-slate-500 text-xs uppercase tracking-widest">Parameters</h3>
              <ul class="space-y-3">
                <li v-if="challenge.allowed_blocks" class="flex justify-between items-center text-sm font-medium">
                  <span class="text-slate-400">Allowed blocks:</span>
                  <span class="font-mono text-xs text-indigo-400 bg-slate-950 px-2 py-1 rounded border border-slate-800">{{ JSON.parse(challenge.allowed_blocks).join(', ') }}</span>
                </li>
                <li v-if="challenge.max_blocks" class="flex justify-between items-center text-sm font-medium border-t border-slate-800 pt-3">
                  <span class="text-slate-400">Max blocks:</span>
                  <span class="font-mono text-xs text-red-400 bg-slate-950 px-2 py-1 rounded border border-slate-800">{{ challenge.max_blocks }}</span>
                </li>
              </ul>
            </div>
            
            <div class="flex-1"></div>

            <RouterLink :to="`/code-lab?challenge=${challenge.id}`" class="block w-full py-4 mt-4 bg-indigo-600 text-white text-center font-bold text-sm rounded-xl hover:bg-indigo-500 transition-all shadow-[0_0_15px_rgba(79,70,229,0.3)] hover:shadow-[0_0_25px_rgba(79,70,229,0.5)]">
              Initialize Workspace &rarr;
            </RouterLink>
          </div>
        </div>
      </template>

    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const theme = computed(() => auth.theme)

const route = useRoute()
const challenge = ref<any>(null)
const loading = ref(true)

const goalCoordinates = computed(() => {
  if (!challenge.value?.goal) return null
  try {
    return JSON.parse(challenge.value.goal)
  } catch {
    return challenge.value.goal
  }
})

onMounted(async () => {
  try {
    const { data } = await api.get(`/challenges/${route.params.id}`)
    challenge.value = data
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
})
</script>
