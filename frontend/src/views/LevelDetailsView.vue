<template>
  <div v-if="loading" class="text-gray-500">Loading level details...</div>
  <div v-else-if="level" class="space-y-6">
    <!-- Header -->
    <div class="bg-gradient-to-r from-blue-500 to-indigo-600 rounded-2xl p-8 text-white shadow-lg flex justify-between items-center">
      <div>
        <RouterLink to="/learn" class="text-blue-200 hover:text-white text-sm font-medium mb-2 inline-block">← Back to Paths</RouterLink>
        <h1 class="text-3xl font-bold">{{ level.name }}</h1>
        <p class="text-blue-100 mt-2">{{ level.description }}</p>
      </div>
    </div>

    <!-- Lessons -->
    <h2 class="text-2xl font-bold text-gray-800 mt-8 mb-4">Lessons</h2>
    <div class="space-y-4">
      <div v-for="(lesson, index) in level.lessons" :key="lesson.id" class="bg-white border border-gray-200 rounded-xl p-6 flex justify-between items-center hover:shadow-md transition">
        <div class="flex items-center">
          <div class="h-12 w-12 rounded-full bg-blue-100 text-blue-600 flex items-center justify-center font-bold text-xl mr-6">
            {{ index + 1 }}
          </div>
          <div>
            <h3 class="text-xl font-bold text-gray-800">{{ lesson.title }}</h3>
            <p class="text-gray-500">{{ lesson.description }}</p>
          </div>
        </div>
        <div class="flex items-center space-x-4">
          <span class="text-sm text-gray-400">{{ lesson.estimated_duration }} mins</span>
          <RouterLink :to="`/learn/${level.id}/lesson/${lesson.id}`" class="px-6 py-2 bg-blue-600 text-white font-medium rounded-lg hover:bg-blue-700 transition">
            Start Lesson
          </RouterLink>
        </div>
      </div>
    </div>

    <!-- Challenges -->
    <h2 class="text-2xl font-bold text-gray-800 mt-8 mb-4" v-if="level.challenges?.length">Challenges</h2>
    <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6" v-if="level.challenges?.length">
      <div v-for="challenge in level.challenges" :key="challenge.id" class="bg-white border border-gray-200 rounded-xl p-6 hover:border-purple-300 transition">
        <div class="flex justify-between items-start mb-4">
          <h3 class="font-bold text-gray-800">{{ challenge.title }}</h3>
          <span class="text-xs font-bold uppercase px-2 py-1 bg-purple-100 text-purple-700 rounded">{{ challenge.difficulty }}</span>
        </div>
        <p class="text-sm text-gray-500 mb-6">{{ challenge.description }}</p>
        <RouterLink :to="`/challenges/${challenge.id}`" class="block w-full text-center px-4 py-2 bg-purple-50 text-purple-700 font-medium rounded-lg hover:bg-purple-100 transition">
          Solve Challenge
        </RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import api from '../services/api'

const route = useRoute()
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
