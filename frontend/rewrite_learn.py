import os

learn_view = r"""<template>
  <div :class="[
    'px-4 py-8 max-w-7xl mx-auto min-h-screen',
    theme === 'kids' ? 'bg-sky-50' : 'bg-slate-900 text-slate-100'
  ]">
    <div class="mb-10 text-center">
      <h1 :class="['text-4xl font-black mb-3 tracking-tight', theme === 'kids' ? 'text-blue-600' : 'text-slate-100']">
        {{ $t('learning_path') || 'Learning Path' }}
      </h1>
      <p :class="['text-lg font-medium', theme === 'kids' ? 'text-slate-500' : 'text-slate-400']">
        {{ $t('follow_levels') || 'Follow the levels to master coding!' }}
      </p>
      
      <div class="mt-4 inline-flex items-center px-4 py-2 rounded-full font-bold text-sm bg-white dark:bg-slate-800 shadow">
        ⭐ Completed: {{ completedIds.length }} / 15
      </div>
    </div>

    <div v-if="loading" class="flex justify-center p-12">
      <div class="w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
    </div>

    <div v-else class="space-y-12">
      <div v-for="(level, idx) in levels" :key="level.id" class="relative">
        
        <!-- Level Header -->
        <div :class="[
          'flex flex-col md:flex-row justify-between items-center p-6 rounded-t-3xl border-b-4',
          theme === 'kids' ? 'bg-white border-blue-100' : 'bg-slate-800 border-slate-700'
        ]">
          <div class="flex items-center gap-4 mb-4 md:mb-0">
            <div :class="[
              'w-16 h-16 rounded-2xl flex items-center justify-center text-3xl font-black shadow-inner',
              idx === 0 ? 'bg-green-100 text-green-500' : (idx === 1 ? 'bg-orange-100 text-orange-500' : 'bg-purple-100 text-purple-500')
            ]">{{ idx + 1 }}</div>
            <div>
              <h2 :class="['text-2xl font-black', theme === 'kids' ? 'text-slate-800' : 'text-slate-100']">{{ level.name }}</h2>
              <p :class="['text-sm font-medium', theme === 'kids' ? 'text-slate-500' : 'text-slate-400']">{{ level.description }}</p>
            </div>
          </div>
          
          <div class="flex flex-col items-end">
            <span class="text-sm font-bold mb-1 opacity-70">Progress</span>
            <div class="flex gap-1">
              <div v-for="l in level.lessons" :key="'dot-'+l.id" 
                :class="['w-4 h-4 rounded-full', isCompleted(l.id) ? 'bg-green-500' : (theme === 'kids' ? 'bg-slate-200' : 'bg-slate-700')]">
              </div>
            </div>
            <span class="text-xs font-bold mt-1">{{ getLevelProgress(level) }} / {{ level.lessons.length }} Completed</span>
          </div>
        </div>
        
        <!-- Lessons Grid -->
        <div :class="[
          'grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 p-6 rounded-b-3xl border-x border-b shadow-sm',
          theme === 'kids' ? 'bg-white/60 border-blue-50' : 'bg-slate-800/50 border-slate-700/50'
        ]">
          <div v-for="(lesson, lIdx) in level.lessons" :key="lesson.id"
            :class="[
              'relative overflow-hidden rounded-2xl p-5 border-2 transition-all duration-300 flex flex-col',
              isCompleted(lesson.id) 
                ? (theme === 'kids' ? 'bg-green-50 border-green-200' : 'bg-green-900/20 border-green-800')
                : (theme === 'kids' ? 'bg-white border-slate-100 hover:-translate-y-1 hover:shadow-lg' : 'bg-slate-800 border-slate-700 hover:-translate-y-1 hover:shadow-lg')
            ]"
          >
            <!-- Checkmark Watermark -->
            <div v-if="isCompleted(lesson.id)" class="absolute -right-4 -bottom-4 text-7xl opacity-10">✅</div>

            <div class="flex justify-between items-start mb-3">
              <span :class="['text-xs font-black px-2 py-1 rounded', theme==='kids'?'bg-blue-100 text-blue-700':'bg-slate-700 text-slate-300']">
                Lesson {{ lIdx + 1 }}
              </span>
              <span class="text-xs font-bold opacity-60 flex items-center gap-1">⏱️ {{ lesson.estimated_duration }} min</span>
            </div>
            
            <h3 :class="['font-black text-lg mb-2 leading-tight', theme==='kids'?'text-slate-800':'text-slate-100']">
              {{ lesson.title }}
            </h3>
            
            <p :class="['text-sm mb-6 flex-1', theme==='kids'?'text-slate-500 font-medium':'text-slate-400']">
              {{ lesson.description }}
            </p>
            
            <RouterLink :to="`/learn/lesson/${lesson.id}`" 
              :class="[
                'w-full py-3 rounded-xl font-black text-center text-sm transition-transform active:scale-95',
                isCompleted(lesson.id)
                  ? (theme === 'kids' ? 'bg-green-100 text-green-700 hover:bg-green-200' : 'bg-green-900/50 text-green-400 hover:bg-green-800/50')
                  : 'bg-blue-500 text-white hover:bg-blue-400 shadow-md shadow-blue-500/20'
              ]">
              {{ isCompleted(lesson.id) ? 'Review Lesson' : 'Start Lesson' }}
            </RouterLink>
          </div>
        </div>

      </div>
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

const levels = ref<any[]>([])
const completedIds = ref<number[]>([])
const loading = ref(true)

const isCompleted = (id: number) => completedIds.value.includes(id)
const getLevelProgress = (level: any) => level.lessons.filter((l:any) => isCompleted(l.id)).length

onMounted(async () => {
  try {
    const [{ data: levelsData }, { data: progData }] = await Promise.all([
      api.get('/levels'),
      api.get('/progress')
    ])
    levels.value = levelsData
    completedIds.value = progData.progress?.completed_lesson_ids || []
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
})
</script>
"""

with open('src/views/LearnView.vue', 'w', encoding='utf-8') as f:
    f.write(learn_view)

