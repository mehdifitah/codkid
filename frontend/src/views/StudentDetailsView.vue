<template>
  <div class="p-8 max-w-6xl mx-auto space-y-6 pb-32">
    <div class="flex items-center mb-2">
      <RouterLink to="/teacher/dashboard" class="text-indigo-600 hover:text-indigo-800 text-sm font-bold flex items-center transition-colors">
        <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M15 19l-7-7 7-7"></path></svg>
        Back to Roster
      </RouterLink>
    </div>

    <div v-if="loading" class="text-center py-20 text-slate-500 font-bold animate-pulse">
      Loading student record...
    </div>

    <div v-else-if="studentData" class="space-y-6">
      <!-- Profile Header -->
      <div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200 flex items-center justify-between">
        <div class="flex items-center">
          <div class="h-16 w-16 rounded-full bg-indigo-100 text-indigo-600 flex items-center justify-center text-2xl font-black mr-4 shadow-inner">
            {{ studentData.student.name.charAt(0).toUpperCase() }}
          </div>
          <div>
            <h1 class="text-2xl font-black text-slate-900 tracking-tight">{{ studentData.student.name }}</h1>
            <p class="text-sm text-slate-500 font-medium">{{ studentData.student.email }} &bull; Registered {{ new Date(studentData.student.registered_at).toLocaleDateString() }}</p>
          </div>
        </div>
        <div class="text-right">
          <span :class="[
            'px-3 py-1.5 rounded-full text-[10px] font-black uppercase tracking-widest',
            (studentData.student.age_group === 'kid' || studentData.student.age_group === 'kids') ? 'bg-sky-100 text-sky-700' : 'bg-slate-800 text-slate-300'
          ]">
            {{ (studentData.student.age_group === 'teen' || studentData.student.age_group === 'teens') ? 'Teen' : 'Kid' }} Experience
          </span>
          <div class="mt-2 text-3xl font-black text-indigo-600">{{ studentData.progress?.xp || 0 }} <span class="text-xs text-slate-400 font-bold uppercase">XP</span></div>
        </div>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        <!-- Achievements -->
        <div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
          <h2 class="text-lg font-black text-slate-800 mb-4 flex items-center">🏆 Achievements</h2>
          <div v-if="studentData.achievements.length === 0" class="text-sm text-slate-500 italic">No achievements yet.</div>
          <ul v-else class="space-y-3">
            <li v-for="ach in studentData.achievements" :key="ach.name" class="flex justify-between items-center bg-slate-50 p-3 rounded-xl border border-slate-100">
              <span class="font-bold text-slate-700 text-sm">{{ ach.name }}</span>
              <span class="text-xs font-bold text-indigo-500">+{{ ach.points }}</span>
            </li>
          </ul>
        </div>

        <!-- Projects -->
        <div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
          <h2 class="text-lg font-black text-slate-800 mb-4 flex items-center">🎨 Projects</h2>
          <div v-if="studentData.projects.length === 0" class="text-sm text-slate-500 italic">No projects created.</div>
          <ul v-else class="space-y-3">
            <li v-for="proj in studentData.projects" :key="proj.id" class="flex justify-between items-center bg-slate-50 p-3 rounded-xl border border-slate-100">
              <span class="font-bold text-slate-700 text-sm">{{ proj.title }}</span>
              <span class="text-[10px] text-slate-400 font-medium">{{ new Date(proj.created_at).toLocaleDateString() }}</span>
            </li>
          </ul>
        </div>

        <!-- Progress Summary -->
        <div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200 flex flex-col justify-center">
          <div class="text-center mb-6">
            <div class="text-4xl font-black text-slate-900 mb-1">{{ studentData.progress?.completed_challenges || 0 }}</div>
            <div class="text-xs font-bold text-slate-500 uppercase tracking-widest">Completed Missions</div>
          </div>
          <div class="text-center">
            <div class="text-4xl font-black text-slate-900 mb-1">{{ studentData.attempts.length }}</div>
            <div class="text-xs font-bold text-slate-500 uppercase tracking-widest">Total Attempts</div>
          </div>
        </div>
      </div>

      <!-- Attempt History -->
      <div class="bg-white rounded-2xl p-6 shadow-sm border border-slate-200">
        <h2 class="text-lg font-black text-slate-800 mb-4">Execution History (Challenges)</h2>
        <div class="overflow-x-auto">
          <table class="w-full text-left">
            <thead>
              <tr class="text-xs font-bold text-slate-400 uppercase tracking-widest border-b border-slate-100">
                <th class="pb-3">Date</th>
                <th class="pb-3">Challenge</th>
                <th class="pb-3">Difficulty</th>
                <th class="pb-3">Result</th>
                <th class="pb-3">Blocks</th>
                <th class="pb-3">Steps</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-100">
              <tr v-for="attempt in studentData.attempts" :key="attempt.id" class="hover:bg-slate-50">
                <td class="py-3 text-sm text-slate-600 font-medium">{{ new Date(attempt.created_at).toLocaleString() }}</td>
                <td class="py-3 text-sm font-bold text-slate-800">{{ attempt.challenge_title }}</td>
                <td class="py-3">
                  <span class="text-[10px] font-bold uppercase tracking-widest text-slate-500 border px-2 py-0.5 rounded">{{ attempt.difficulty }}</span>
                </td>
                <td class="py-3">
                  <span v-if="attempt.success" class="text-xs font-bold text-emerald-600 bg-emerald-50 px-2 py-1 rounded border border-emerald-100">SUCCESS</span>
                  <span v-else class="text-xs font-bold text-red-600 bg-red-50 px-2 py-1 rounded border border-red-100">FAILED</span>
                </td>
                <td class="py-3 text-sm font-mono text-slate-600">{{ attempt.blocks_used }}</td>
                <td class="py-3 text-sm font-mono text-slate-600">{{ attempt.execution_steps }}</td>
              </tr>
            </tbody>
          </table>
          <div v-if="studentData.attempts.length === 0" class="py-8 text-center text-sm text-slate-500">
            No challenges attempted yet.
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import api from '../services/api'

const route = useRoute()
const studentData = ref<any>(null)
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get(`/teacher/students/${route.params.id}`)
    studentData.value = data
  } catch (e) {
    console.error("Failed to load student details", e)
  }
  loading.value = false
})
</script>
