<template>
  <div class="px-6 py-8 max-w-7xl mx-auto min-h-[calc(100vh-8rem)]">
    <!-- Header -->
    <div class="mb-8">
      <h1 :class="[
        'text-4xl font-black mb-2 tracking-tight',
        theme === 'kids' ? 'text-blue-600' : 'text-slate-100'
      ]">{{ $t('games') }}</h1>
      <p :class="[
        'text-lg font-medium',
        theme === 'kids' ? 'text-slate-500' : 'text-slate-400'
      ]">{{ $t('play_games') }}</p>
    </div>

    <!-- Games Grid -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      
      <!-- Cube Counter -->
      <RouterLink to="/code-games/cube-counter" :class="[
        'relative overflow-hidden rounded-[2rem] p-6 border shadow-xl hover:-translate-y-2 transition-all duration-300 group flex flex-col',
        theme === 'kids' ? 'bg-white border-blue-100 shadow-blue-500/10' : 'bg-slate-900 border-slate-700 shadow-black/50'
      ]">
        <div class="absolute -top-12 -right-12 w-40 h-40 bg-blue-500 rounded-full opacity-10 group-hover:scale-150 transition-transform duration-700"></div>
        <div class="flex items-center justify-between mb-4 relative z-10">
          <div class="h-16 w-16 bg-blue-100 text-blue-600 rounded-2xl flex items-center justify-center text-4xl shadow-inner">
            🧊
          </div>
          <span class="px-3 py-1 bg-green-100 text-green-700 text-xs font-black uppercase tracking-widest rounded-full">{{ $t('available') }}</span>
        </div>
        <h2 :class="[
          'text-2xl font-black mb-2 relative z-10',
          theme === 'kids' ? 'text-slate-800' : 'text-slate-100'
        ]">{{ $t('cube_counter') }}</h2>
        <p :class="[
          'text-sm font-medium leading-relaxed relative z-10 mb-6 flex-1',
          theme === 'kids' ? 'text-slate-500' : 'text-slate-400'
        ]">{{ $t('cube_counter_desc') }}</p>
        
        <!-- Progress -->
        <div class="relative z-10 mt-auto pt-4 border-t border-slate-100 dark:border-slate-800">
          <div class="flex justify-between text-xs font-bold mb-1" :class="theme === 'kids' ? 'text-slate-600' : 'text-slate-400'">
            <span>{{ $t('progress') }}</span>
            <span>{{ progress }} / 5 {{ $t('levels') }}</span>
          </div>
          <div class="h-2 w-full bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
            <div class="h-full bg-blue-500 rounded-full transition-all duration-1000" :style="`width: ${(progress / 5) * 100}%`"></div>
          </div>
        </div>
      </RouterLink>

      <!-- Loop Runner -->
      <RouterLink to="/code-games/loop-runner" :class="[
        'relative overflow-hidden rounded-[2rem] p-6 border shadow-xl hover:-translate-y-2 transition-all duration-300 group flex flex-col',
        theme === 'kids' ? 'bg-white border-blue-100 shadow-blue-500/10' : 'bg-slate-900 border-slate-700 shadow-black/50'
      ]">
        <div class="absolute -top-12 -right-12 w-40 h-40 bg-orange-500 rounded-full opacity-10 group-hover:scale-150 transition-transform duration-700"></div>
        <div class="flex items-center justify-between mb-4 relative z-10">
          <div class="h-16 w-16 bg-orange-100 text-orange-600 rounded-2xl flex items-center justify-center text-4xl shadow-inner">
            🔄</div>
          <span class="px-3 py-1 bg-green-100 text-green-700 text-xs font-black uppercase tracking-widest rounded-full">{{ $t('available') }}</span>
        </div>
        <h2 :class="[
          'text-2xl font-black mb-2 relative z-10',
          theme === 'kids' ? 'text-slate-800' : 'text-slate-100'
        ]">Loop Runner</h2>
        <p :class="[
          'text-sm font-medium leading-relaxed relative z-10 mb-6 flex-1',
          theme === 'kids' ? 'text-slate-500' : 'text-slate-400'
        ]">Use loops to repeat actions, run the track, and collect items efficiently.</p>
        
        <!-- Progress -->
        <div class="relative z-10 mt-auto pt-4 border-t border-slate-100 dark:border-slate-800">
          <div class="flex justify-between text-xs font-bold mb-1" :class="theme === 'kids' ? 'text-slate-600' : 'text-slate-400'">
            <span>{{ $t('progress') }}</span>
            <span>{{ loopProgress }} / 5 {{ $t('levels') }}</span>
          </div>
          <div class="h-2 w-full bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
            <div class="h-full bg-orange-500 rounded-full transition-all duration-1000" :style="`width: ${(loopProgress / 5) * 100}%`"></div>
          </div>
        </div>
      </RouterLink>

      <!-- If Gate -->
      <RouterLink to="/code-games/if-gate" :class="[
        'relative overflow-hidden rounded-[2rem] p-6 border shadow-xl hover:-translate-y-2 transition-all duration-300 group flex flex-col',
        theme === 'kids' ? 'bg-white border-blue-100 shadow-blue-500/10' : 'bg-slate-900 border-slate-700 shadow-black/50'
      ]">
        <div class="absolute -top-12 -right-12 w-40 h-40 bg-indigo-500 rounded-full opacity-10 group-hover:scale-150 transition-transform duration-700"></div>
        <div class="flex items-center justify-between mb-4 relative z-10">
          <div class="h-16 w-16 bg-indigo-100 text-indigo-600 rounded-2xl flex items-center justify-center text-4xl shadow-inner">
            🚪</div>
          <span class="px-3 py-1 bg-green-100 text-green-700 text-xs font-black uppercase tracking-widest rounded-full">{{ $t('available') }}</span>
        </div>
        <h2 :class="[
          'text-2xl font-black mb-2 relative z-10',
          theme === 'kids' ? 'text-slate-800' : 'text-slate-100'
        ]">If Gate</h2>
        <p :class="[
          'text-sm font-medium leading-relaxed relative z-10 mb-6 flex-1',
          theme === 'kids' ? 'text-slate-500' : 'text-slate-400'
        ]">Use conditions to open the right gates, avoid traps, and reach the target.</p>
        
        <!-- Progress -->
        <div class="relative z-10 mt-auto pt-4 border-t border-slate-100 dark:border-slate-800">
          <div class="flex justify-between text-xs font-bold mb-1" :class="theme === 'kids' ? 'text-slate-600' : 'text-slate-400'">
            <span>{{ $t('progress') }}</span>
            <span>{{ ifProgress }} / 5 {{ $t('levels') }}</span>
          </div>
          <div class="h-2 w-full bg-slate-100 dark:bg-slate-800 rounded-full overflow-hidden">
            <div class="h-full bg-indigo-500 rounded-full transition-all duration-1000" :style="`width: ${(ifProgress / 5) * 100}%`"></div>
          </div>
        </div>
      </RouterLink>

    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'

const auth = useAuthStore()
const theme = computed(() => auth.theme)
const progress = ref(0)
const loopProgress = ref(0)
const ifProgress = ref(0)

onMounted(async () => {
  try {
    const [{ data: p1 }, { data: p2 }, { data: p3 }] = await Promise.all([
      api.get('/code-games/cube-counter/progress'),
      api.get('/code-games/loop-runner/progress'),
      api.get('/code-games/if-gate/progress')
    ])
    progress.value = p1.progress.length
    loopProgress.value = p2.progress.length
    ifProgress.value = p3.progress.length
  } catch(e) {
    console.error("Could not load progress", e)
  }
})
</script>
