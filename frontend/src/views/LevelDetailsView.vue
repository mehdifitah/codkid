<template>
  <div v-if="loading" class="flex justify-center p-12">
    <div class="w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
  </div>
  <div v-else-if="level" class="space-y-6 max-w-5xl mx-auto p-4 sm:p-6" :class="theme === 'teen' ? 'text-slate-100' : 'text-slate-900'">
    <!-- Header -->
    <div :class="[
      'rounded-3xl p-6 sm:p-8 shadow-lg flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4',
      theme === 'kids' ? 'bg-gradient-to-r from-amber-400 to-orange-500 text-white' : 'bg-gradient-to-r from-indigo-900 to-slate-900 border border-slate-800 text-slate-100'
    ]">
      <div>
        <RouterLink to="/learn" class="text-sm font-bold mb-2 inline-flex items-center gap-1 opacity-90 hover:opacity-100 text-white">
          &larr; Back to Paths
        </RouterLink>
        <div class="flex items-center gap-3 flex-wrap mt-1">
          <span class="text-xs font-black uppercase px-2.5 py-0.5 rounded-full bg-black/20 text-white">
            {{ level.difficulty }}
          </span>
          <h1 class="text-2xl sm:text-3xl font-black text-white">{{ level.name }}</h1>
        </div>
        <p class="text-sm sm:text-base opacity-90 mt-2 text-white">{{ level.description }}</p>
      </div>
    </div>

    <!-- Lessons -->
    <h2 class="text-2xl font-black mt-8 mb-4" :class="theme === 'kids' ? 'text-slate-900' : 'text-slate-100'">Lessons</h2>
    <div class="space-y-4">
      <div v-for="(lesson, index) in level.lessons" :key="lesson.id" 
        :class="[
          'rounded-2xl p-4 sm:p-6 flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 transition hover:shadow-md border-2',
          theme === 'kids' ? 'bg-white border-slate-100 text-slate-900' : 'bg-slate-800 border-slate-700 text-slate-100'
        ]">
        <div class="flex items-start sm:items-center gap-4">
          <div :class="[
            'h-12 w-12 rounded-2xl flex items-center justify-center font-black text-xl shrink-0 shadow-inner',
            theme === 'kids' ? 'bg-blue-100 text-blue-600' : 'bg-indigo-950 text-indigo-400 border border-indigo-800'
          ]">
            {{ index + 1 }}
          </div>
          <div>
            <h3 class="text-lg sm:text-xl font-black" :class="theme === 'kids' ? 'text-slate-900' : 'text-slate-100'">{{ lesson.title }}</h3>
            <p class="text-sm" :class="theme === 'kids' ? 'text-slate-600' : 'text-slate-400'">{{ lesson.description }}</p>
          </div>
        </div>
        <div class="flex items-center justify-between sm:justify-end w-full sm:w-auto gap-4">
          <span class="text-xs font-bold" :class="theme === 'kids' ? 'text-slate-500' : 'text-slate-400'">⏱️ {{ lesson.estimated_duration }} min</span>
          <RouterLink :to="`/learn/${level.id}/lesson/${lesson.id}`" 
            class="px-5 py-2.5 bg-blue-500 text-white font-black text-sm rounded-xl hover:bg-blue-400 transition shadow">
            Start Lesson
          </RouterLink>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'

const route = useRoute()
const auth = useAuthStore()
const theme = computed(() => auth.theme)
const level = ref<any>(null)
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get(`/levels/${route.params.levelId}`)
    level.value = data
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
})
</script>
