<template>
  <Teleport to="body">
    <div v-if="isOpen" class="fixed inset-0 z-[200] flex items-center justify-center p-4">
      <div class="absolute inset-0 bg-black/60 backdrop-blur-sm" @click="$emit('close')"></div>
      
      <div :class="[
        'relative w-full max-w-2xl max-h-[90vh] overflow-y-auto rounded-3xl shadow-2xl p-6 md:p-8 transform transition-all',
        theme === 'kids' ? 'bg-white text-slate-800 border-b-[8px] border-blue-200' : 'bg-slate-900 text-slate-100 border border-slate-700'
      ]">
        <button @click="$emit('close')" :class="[
          'absolute top-4 right-4 w-10 h-10 rounded-full flex items-center justify-center font-black transition-colors',
          theme === 'kids' ? 'bg-slate-100 hover:bg-slate-200 text-slate-500' : 'bg-slate-800 hover:bg-slate-700 text-slate-400'
        ]">✕</button>

        <h2 :class="['text-3xl font-black mb-6', theme === 'kids' ? 'text-blue-600' : 'text-indigo-400']">
          {{ title }}
        </h2>

        <!-- Goal Section -->
        <div class="mb-8">
          <h3 :class="['text-lg font-black uppercase tracking-widest mb-3 flex items-center', theme === 'kids' ? 'text-orange-500' : 'text-orange-400']">
            <span class="mr-2 text-2xl">🎯</span> Your Goal
          </h3>
          <p class="font-bold text-lg" :class="theme === 'kids' ? 'text-slate-600' : 'text-slate-300'" v-html="goal"></p>
        </div>

        <!-- Commands Section -->
        <div class="mb-8">
          <h3 :class="['text-lg font-black uppercase tracking-widest mb-3 flex items-center', theme === 'kids' ? 'text-green-500' : 'text-emerald-400']">
            <span class="mr-2 text-2xl">💻</span> Commands
          </h3>
          <div class="space-y-3">
            <div v-for="(cmd, idx) in commands" :key="idx" :class="[
              'p-4 rounded-2xl flex flex-col sm:flex-row sm:items-center gap-3',
              theme === 'kids' ? 'bg-slate-50 border-2 border-slate-100' : 'bg-slate-800 border border-slate-700'
            ]">
              <code :class="[
                'px-3 py-1.5 rounded-lg font-mono font-bold text-sm shrink-0',
                theme === 'kids' ? 'bg-blue-100 text-blue-700' : 'bg-slate-950 text-indigo-400'
              ]">{{ cmd.code }}</code>
              <span class="font-medium" :class="theme === 'kids' ? 'text-slate-600' : 'text-slate-300'">{{ cmd.description }}</span>
            </div>
          </div>
        </div>

        <!-- Controls Section -->
        <div class="mb-8">
          <h3 :class="['text-lg font-black uppercase tracking-widest mb-3 flex items-center', theme === 'kids' ? 'text-purple-500' : 'text-purple-400']">
            <span class="mr-2 text-2xl">🎮</span> Controls
          </h3>
          <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <div :class="['p-4 rounded-2xl text-center', theme === 'kids' ? 'bg-blue-50 text-blue-800' : 'bg-indigo-900/30 text-indigo-200']">
              <div class="font-black mb-1">▶ RUN</div>
              <div class="text-sm font-medium opacity-80">Runs your whole program</div>
            </div>
            <div :class="['p-4 rounded-2xl text-center', theme === 'kids' ? 'bg-slate-100 text-slate-700' : 'bg-slate-800 text-slate-300']">
              <div class="font-black mb-1">⏭ STEP</div>
              <div class="text-sm font-medium opacity-80">Runs one instruction</div>
            </div>
            <div :class="['p-4 rounded-2xl text-center', theme === 'kids' ? 'bg-red-50 text-red-700' : 'bg-rose-900/30 text-rose-200']">
              <div class="font-black mb-1">↻ RESET</div>
              <div class="text-sm font-medium opacity-80">Starts game again</div>
            </div>
          </div>
        </div>

        <!-- Action -->
        <button @click="$emit('close')" :class="[
          'w-full py-4 rounded-2xl font-black text-white text-xl shadow-lg transition-transform active:scale-95 uppercase tracking-widest',
          theme === 'kids' ? 'bg-green-500 shadow-green-500/30 hover:bg-green-400 border-b-4 border-green-700 active:border-b-0 active:translate-y-[4px]' : 'bg-indigo-600 shadow-indigo-600/30 hover:bg-indigo-500'
        ]">
          Got it! Let's Code
        </button>
      </div>
    </div>
  </Teleport>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useAuthStore } from '../../stores/auth'

defineProps<{
  isOpen: boolean
  title: string
  goal: string
  commands: Array<{ code: string, description: string }>
}>()

defineEmits(['close'])

const auth = useAuthStore()
const theme = computed(() => auth.theme)
</script>
