<template>
  <div class="p-6 space-y-8 h-full" :class="theme === 'kids' ? 'text-slate-900' : 'text-slate-100'">
    
    <!-- ============================================== -->
    <!-- KIDS THEME (Ages 7-10)                         -->
    <!-- ============================================== -->
    <template v-if="theme === 'kids'">
      <div class="flex flex-col space-y-6">
        <div class="bg-gradient-to-br from-purple-400 via-fuchsia-400 to-pink-500 rounded-[2rem] p-8 text-white shadow-[0_10px_20px_-10px_rgba(217,70,239,0.5)] border-b-[6px] border-fuchsia-600 relative overflow-hidden">
          <div class="absolute -top-10 -right-5 text-9xl opacity-20 transform -rotate-12">🧩</div>
          <h1 class="text-4xl font-black mb-2 tracking-tight drop-shadow-md">Badges & Puzzles</h1>
          <p class="font-extrabold text-purple-100 text-lg drop-shadow-sm">Choose a mission to earn a new badge!</p>
        </div>

        <!-- Filter Bubbles -->
        <div class="flex space-x-3 overflow-x-auto pb-2 scrollbar-hide">
          <button @click="filter = 'all'" :class="['shrink-0 px-6 py-3 rounded-full font-black text-lg transition-all border-b-4', filter === 'all' ? 'bg-purple-500 text-white border-purple-700 shadow-lg shadow-purple-500/30' : 'bg-white text-purple-700 border-purple-200']">All</button>
          <button @click="filter = 'easy'" :class="['shrink-0 px-6 py-3 rounded-full font-black text-lg transition-all border-b-4', filter === 'easy' ? 'bg-green-500 text-white border-green-700 shadow-lg shadow-green-500/30' : 'bg-white text-green-700 border-green-200']">Easy</button>
          <button @click="filter = 'medium'" :class="['shrink-0 px-6 py-3 rounded-full font-black text-lg transition-all border-b-4', filter === 'medium' ? 'bg-yellow-400 text-white border-yellow-600 shadow-lg shadow-yellow-500/30' : 'bg-white text-amber-700 border-amber-200']">Medium</button>
          <button @click="filter = 'hard'" :class="['shrink-0 px-6 py-3 rounded-full font-black text-lg transition-all border-b-4', filter === 'hard' ? 'bg-red-500 text-white border-red-700 shadow-lg shadow-red-500/30' : 'bg-white text-red-700 border-red-200']">Hard</button>
        </div>

        <div v-if="loading" class="text-center font-black text-purple-400 text-xl py-10">Loading Puzzles... 🚀</div>

        <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-5">
          <div v-for="challenge in filteredChallenges" :key="challenge.id" class="bg-white rounded-[2rem] p-6 shadow-xl shadow-purple-900/5 border-b-[6px] border-gray-200 relative group transform transition hover:-translate-y-1">
            <div class="absolute -top-4 -right-2 text-5xl transform rotate-12 group-hover:rotate-45 transition duration-300">
              <span v-if="challenge.difficulty === 'easy'">🟢</span>
              <span v-else-if="challenge.difficulty === 'medium'">🟡</span>
              <span v-else>🔴</span>
            </div>
            
            <h3 class="text-2xl font-black text-gray-800 mb-2 pr-10">{{ challenge.title }}</h3>
            <p class="text-sm font-medium text-gray-600 mb-6 line-clamp-2">{{ challenge.description }}</p>
            
            <div class="flex justify-between items-center mb-6">
              <span class="text-xs font-black bg-blue-100 text-blue-600 px-3 py-1.5 rounded-full uppercase tracking-wider">{{ challenge.level?.name || `Level ${challenge.level_id}` }}</span>
            </div>
            
            <RouterLink :to="`/challenges/${challenge.id}`" class="block w-full text-center px-4 py-4 bg-purple-500 text-white font-black text-lg rounded-2xl border-b-[4px] border-purple-700 hover:bg-purple-400 active:border-b-0 active:translate-y-1 transition-all shadow-lg shadow-purple-500/30">
              Start Mission
            </RouterLink>
          </div>
        </div>
      </div>
    </template>

    <!-- ============================================== -->
    <!-- TEEN THEME (Ages 11-14)                        -->
    <!-- ============================================== -->
    <template v-else>
      <div class="flex flex-col space-y-6">
        <div class="relative overflow-hidden bg-slate-900 rounded-[2rem] p-8 shadow-2xl border border-slate-800 group">
          <div class="absolute -inset-1 bg-gradient-to-r from-indigo-500 to-cyan-500 rounded-[2rem] blur opacity-20 group-hover:opacity-30 transition duration-1000"></div>
          <div class="relative z-10">
            <h1 class="text-3xl font-extrabold tracking-tighter text-white mb-1">Challenge Terminal</h1>
            <p class="text-indigo-300 font-medium tracking-wide text-sm">Select a project to evaluate your logic.</p>
          </div>
          <div class="absolute right-0 bottom-0 opacity-10 text-8xl transform translate-x-4 translate-y-4 font-mono font-black select-none pointer-events-none">
            {/}
          </div>
        </div>

        <!-- Filter Tabs -->
        <div class="flex space-x-2 bg-slate-900/50 backdrop-blur p-1.5 rounded-xl border border-slate-800 w-full max-w-md mx-auto">
          <button @click="filter = 'all'" :class="['flex-1 py-2 rounded-lg text-xs font-bold uppercase tracking-widest transition-all', filter === 'all' ? 'bg-indigo-500 text-white shadow-lg' : 'text-slate-400 hover:text-slate-200']">All</button>
          <button @click="filter = 'easy'" :class="['flex-1 py-2 rounded-lg text-xs font-bold uppercase tracking-widest transition-all', filter === 'easy' ? 'bg-emerald-500 text-white shadow-lg' : 'text-slate-400 hover:text-slate-200']">Easy</button>
          <button @click="filter = 'medium'" :class="['flex-1 py-2 rounded-lg text-xs font-bold uppercase tracking-widest transition-all', filter === 'medium' ? 'bg-yellow-500 text-white shadow-lg' : 'text-slate-400 hover:text-slate-200']">Med</button>
          <button @click="filter = 'hard'" :class="['flex-1 py-2 rounded-lg text-xs font-bold uppercase tracking-widest transition-all', filter === 'hard' ? 'bg-red-500 text-white shadow-lg' : 'text-slate-400 hover:text-slate-200']">Hard</button>
        </div>

        <div v-if="loading" class="text-center font-mono text-slate-500 text-sm py-10 animate-pulse">Fetching records...</div>

        <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div v-for="challenge in filteredChallenges" :key="challenge.id" class="bg-slate-900/60 backdrop-blur rounded-[1.5rem] p-6 border border-slate-800 shadow-xl hover:border-indigo-500/50 transition-all group flex flex-col justify-between">
            <div>
              <div class="flex justify-between items-start mb-3">
                <h3 class="text-lg font-bold text-slate-100 group-hover:text-indigo-400 transition-colors">{{ challenge.title }}</h3>
                <span :class="[
                  'text-[10px] font-bold uppercase tracking-widest px-2 py-1 rounded border',
                  challenge.difficulty === 'easy' ? 'bg-emerald-900/30 text-emerald-400 border-emerald-800' : '',
                  challenge.difficulty === 'medium' ? 'bg-yellow-900/30 text-yellow-400 border-yellow-800' : '',
                  challenge.difficulty === 'hard' ? 'bg-red-900/30 text-red-400 border-red-800' : ''
                ]">{{ challenge.difficulty }}</span>
              </div>
              <p class="text-sm font-medium text-slate-400 mb-4 line-clamp-2 leading-relaxed">{{ challenge.description }}</p>
            </div>
            
            <div class="pt-4 border-t border-slate-800 mt-auto flex items-center justify-between">
              <span class="text-xs font-bold text-slate-500">{{ challenge.level?.name || `Level ${challenge.level_id}` }}</span>
              <RouterLink :to="`/challenges/${challenge.id}`" class="px-4 py-2 bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-bold rounded-lg transition-all shadow-[0_0_15px_rgba(79,70,229,0.3)]">
                Initialize &rarr;
              </RouterLink>
            </div>
          </div>
        </div>
      </div>
    </template>

  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { RouterLink } from 'vue-router'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const theme = computed(() => auth.theme)

const challenges = ref<any[]>([])
const loading = ref(true)
const filter = ref('all')

onMounted(async () => {
  try {
    const { data } = await api.get('/challenges')
    challenges.value = data
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
})

const filteredChallenges = computed(() => {
  if (filter.value === 'all') return challenges.value
  return challenges.value.filter(c => c.difficulty === filter.value)
})
</script>
