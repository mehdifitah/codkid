<template>
  <div class="p-8 max-w-6xl mx-auto space-y-8">
    <header>
      <h1 class="text-3xl font-black text-neutral-900 tracking-tight">System Overview</h1>
      <p class="text-neutral-500 font-medium mt-1">High-level metrics across the CodeKid platform.</p>
    </header>

    <div v-if="loading" class="flex justify-center items-center py-20">
      <div class="animate-pulse flex space-x-2 items-center text-red-500 font-bold">
        <span>Loading metrics...</span>
      </div>
    </div>

    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      
      <div class="bg-white p-6 rounded-2xl shadow-sm border border-neutral-200">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-xs font-bold text-neutral-500 uppercase tracking-widest">Total Users</h3>
          <div class="h-8 w-8 bg-blue-100 text-blue-600 rounded-full flex items-center justify-center">👤</div>
        </div>
        <div class="text-4xl font-black text-neutral-900">{{ stats.users_count }}</div>
        <p class="text-xs font-medium text-neutral-400 mt-2">Active platform accounts</p>
      </div>

      <div class="bg-white p-6 rounded-2xl shadow-sm border border-neutral-200">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-xs font-bold text-neutral-500 uppercase tracking-widest">Students</h3>
          <div class="h-8 w-8 bg-sky-100 text-sky-600 rounded-full flex items-center justify-center">🧒</div>
        </div>
        <div class="text-4xl font-black text-neutral-900">{{ stats.students_count }}</div>
        <p class="text-xs font-bold text-sky-600 mt-2">{{ stats.kids_count }} Kids (7-10) · {{ stats.teens_count }} Teens (11-14)</p>
      </div>

      <div class="bg-white p-6 rounded-2xl shadow-sm border border-neutral-200">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-xs font-bold text-neutral-500 uppercase tracking-widest">Educators</h3>
          <div class="h-8 w-8 bg-indigo-100 text-indigo-600 rounded-full flex items-center justify-center">🧑‍🏫</div>
        </div>
        <div class="text-4xl font-black text-neutral-900">{{ stats.teachers_count }}</div>
        <p class="text-xs font-medium text-neutral-400 mt-2">Verified teachers & mentors</p>
      </div>

      <div class="bg-white p-6 rounded-2xl shadow-sm border border-neutral-200">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-xs font-bold text-neutral-500 uppercase tracking-widest">Curriculum Levels</h3>
          <div class="h-8 w-8 bg-amber-100 text-amber-600 rounded-full flex items-center justify-center">📚</div>
        </div>
        <div class="text-4xl font-black text-neutral-900">{{ stats.levels_count || 28 }}</div>
        <p class="text-xs font-bold text-amber-600 mt-2">12 Kid Levels · 16 Teen Levels</p>
      </div>

      <div class="bg-white p-6 rounded-2xl shadow-sm border border-neutral-200">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-xs font-bold text-neutral-500 uppercase tracking-widest">Lessons</h3>
          <div class="h-8 w-8 bg-emerald-100 text-emerald-600 rounded-full flex items-center justify-center">📖</div>
        </div>
        <div class="text-4xl font-black text-neutral-900">{{ stats.lessons_count || 28 }}</div>
        <p class="text-xs font-medium text-neutral-400 mt-2">Interactive coding modules</p>
      </div>

      <div class="bg-white p-6 rounded-2xl shadow-sm border border-neutral-200">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-xs font-bold text-neutral-500 uppercase tracking-widest">Challenges</h3>
          <div class="h-8 w-8 bg-purple-100 text-purple-600 rounded-full flex items-center justify-center">🎯</div>
        </div>
        <div class="text-4xl font-black text-neutral-900">{{ stats.challenges_count }}</div>
        <p class="text-xs font-medium text-neutral-400 mt-2">Easy, Medium & Hard missions</p>
      </div>

      <div class="bg-white p-6 rounded-2xl shadow-sm border border-neutral-200">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-xs font-bold text-neutral-500 uppercase tracking-widest">Projects</h3>
          <div class="h-8 w-8 bg-rose-100 text-rose-600 rounded-full flex items-center justify-center">🎨</div>
        </div>
        <div class="text-4xl font-black text-neutral-900">{{ stats.projects_count }}</div>
        <p class="text-xs font-medium text-neutral-400 mt-2">Maze, Story, Draw & Canvas</p>
      </div>

      <div class="bg-white p-6 rounded-2xl shadow-sm border border-neutral-200">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-xs font-bold text-neutral-500 uppercase tracking-widest">Achievements</h3>
          <div class="h-8 w-8 bg-yellow-100 text-yellow-600 rounded-full flex items-center justify-center">🏆</div>
        </div>
        <div class="text-4xl font-black text-neutral-900">{{ stats.achievements_count }}</div>
        <p class="text-xs font-medium text-neutral-400 mt-2">Mastery badges & milestones</p>
      </div>

    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import api from '../services/api'

const stats = ref<any>({})
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get('/admin/stats')
    stats.value = data
  } catch (e) {
    console.error("Failed to load admin stats", e)
  }
  loading.value = false
})
</script>
