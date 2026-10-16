<template>
  <div class="p-8 max-w-6xl mx-auto space-y-8">
    <header>
      <h1 class="text-3xl font-black text-slate-900 tracking-tight">Student Roster</h1>
      <p class="text-slate-500 font-medium mt-1">Monitor learning progress and engagement across your classroom.</p>
    </header>

    <div v-if="loading" class="flex justify-center items-center py-20">
      <div class="animate-pulse flex space-x-2 items-center text-indigo-500 font-bold">
        <svg class="w-5 h-5 animate-spin" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path></svg>
        <span>Loading roster...</span>
      </div>
    </div>

    <div v-else class="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead>
            <tr class="bg-slate-50 border-b border-slate-200 text-xs font-bold text-slate-500 uppercase tracking-widest">
              <th class="p-4 pl-6">Student</th>
              <th class="p-4">Group</th>
              <th class="p-4">XP</th>
              <th class="p-4">Missions</th>
              <th class="p-4">Success Rate</th>
              <th class="p-4">Achievements</th>
              <th class="p-4">Projects</th>
              <th class="p-4 text-right pr-6">Action</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-100">
            <tr v-for="student in students" :key="student.id" class="hover:bg-slate-50 transition-colors">
              <td class="p-4 pl-6">
                <div class="font-bold text-slate-800">{{ student.name }}</div>
                <div class="text-xs text-slate-500">{{ student.email }}</div>
              </td>
              <td class="p-4">
                <span :class="[
                  'px-2.5 py-1 rounded-full text-[10px] font-bold uppercase tracking-widest',
                  (student.age_group === 'kid' || student.age_group === 'kids') ? 'bg-sky-100 text-sky-700' : 'bg-slate-800 text-slate-300'
                ]">
                  {{ (student.age_group === 'teen' || student.age_group === 'teens') ? 'Teen' : 'Kid' }}
                </span>
              </td>
              <td class="p-4 font-mono font-bold text-indigo-600">{{ student.progress?.xp || 0 }}</td>
              <td class="p-4 text-sm font-medium text-slate-600">{{ student.progress?.completed_challenges || 0 }}</td>
              <td class="p-4">
                <div class="flex items-center">
                  <div class="w-full bg-slate-200 rounded-full h-2 mr-2 max-w-[60px]">
                    <div class="bg-emerald-500 h-2 rounded-full" :style="{ width: calculateSuccessRate(student) + '%' }"></div>
                  </div>
                  <span class="text-xs font-bold text-slate-600">{{ calculateSuccessRate(student) }}%</span>
                </div>
              </td>
              <td class="p-4 text-sm font-medium text-slate-600">🏆 {{ student.achievements_count || 0 }}</td>
              <td class="p-4 text-sm font-medium text-slate-600">🎨 {{ student.projects_count || 0 }}</td>
              <td class="p-4 text-right pr-6">
                <RouterLink :to="`/teacher/students/${student.id}`" class="inline-flex items-center justify-center px-4 py-2 bg-white border border-slate-300 rounded-lg text-xs font-bold text-slate-700 hover:bg-slate-50 hover:text-indigo-600 hover:border-indigo-300 transition-all shadow-sm">
                  View Report
                </RouterLink>
              </td>
            </tr>
          </tbody>
        </table>
        
        <div v-if="students.length === 0" class="p-12 text-center text-slate-500 font-medium">
          No students are currently registered in the platform.
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import api from '../services/api'

const students = ref<any[]>([])
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get('/teacher/students')
    students.value = data
  } catch (e) {
    console.error("Failed to load students", e)
  }
  loading.value = false
})

const calculateSuccessRate = (student: any) => {
  if (!student.total_attempts) return 0
  return Math.round((student.successful_attempts / student.total_attempts) * 100)
}
</script>
