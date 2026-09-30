<template>
  <div :class="[
    'mb-4 px-4 py-3 rounded-2xl flex items-center shadow-sm border',
    theme === 'kids' ? 'bg-blue-50 border-blue-200' : 'bg-indigo-950/30 border-indigo-900/50'
  ]">
    <div :class="['w-10 h-10 rounded-full flex items-center justify-center font-black mr-4 shrink-0', theme === 'kids' ? 'bg-blue-200 text-blue-700' : 'bg-indigo-900 text-indigo-300']">
      🎓
    </div>
    <div>
      <h4 :class="['text-xs font-black uppercase tracking-widest', theme === 'kids' ? 'text-blue-500' : 'text-indigo-400']">You Are Learning</h4>
      <div class="flex flex-wrap gap-2 mt-1">
        <span v-for="(concept, i) in concepts" :key="i" :class="[
          'text-sm font-bold flex items-center',
          theme === 'kids' ? 'text-blue-800' : 'text-indigo-200'
        ]">
          <svg class="w-4 h-4 mr-1 text-green-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="3" d="M5 13l4 4L19 7"></path></svg>
          {{ concept }}
        </span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useAuthStore } from '../../stores/auth'

defineProps<{
  concepts: string[]
}>()

const auth = useAuthStore()
const theme = computed(() => auth.theme)
</script>
