<template>
  <div class="p-6 space-y-8 h-full pb-32" :class="theme === 'kids' ? 'text-slate-900' : 'text-slate-100'">
    <!-- ============================================== -->
    <!-- KIDS THEME (Ages 7-10)                         -->
    <!-- ============================================== -->
    <template v-if="theme === 'kids'">
      <div class="bg-gradient-to-br from-teal-400 to-emerald-500 rounded-[2rem] p-8 text-white shadow-xl shadow-emerald-500/30 border-b-[6px] border-emerald-600 relative overflow-hidden mb-8">
        <div class="absolute -top-10 -right-5 text-9xl opacity-20 transform rotate-12">🎨</div>
        <h1 class="text-4xl font-black mb-2 tracking-tight drop-shadow-md">My Projects</h1>
        <p class="font-extrabold text-teal-100 text-lg drop-shadow-sm">Build your own games and apps!</p>
      </div>

      <div class="mb-8">
        <h2 class="text-2xl font-black text-gray-800 mb-4">Start Something New</h2>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
          <div v-for="template in templates" :key="template.id" class="bg-white rounded-[2rem] p-6 shadow-xl shadow-teal-900/5 border-b-[6px] border-gray-200 group">
            <div class="text-5xl mb-4 transform group-hover:scale-110 transition">{{ template.icon }}</div>
            <h3 class="text-xl font-black text-gray-800">{{ template.title }}</h3>
            <p class="text-sm font-medium text-gray-600 mb-4">{{ template.description }}</p>
            <button @click="createProject(template)" class="w-full py-4 bg-teal-500 text-white font-black text-lg rounded-2xl border-b-[4px] border-teal-700 hover:bg-teal-400 active:border-b-0 active:translate-y-1 transition-all shadow-lg shadow-teal-500/30">
              Create Project
            </button>
          </div>
        </div>
      </div>

      <div>
                <div v-if="errorMsg" class="mb-4 p-4 bg-red-100 text-red-700 font-bold rounded-2xl border-2 border-red-200">
          {{ errorMsg }}
        </div>
        <h2 class="text-2xl font-black text-gray-800 mb-4">My Saved Projects</h2>
        <div v-if="loading" class="text-teal-500 font-bold">Loading...</div>
        <div v-else-if="myProjects.length === 0" class="text-gray-500 font-bold bg-gray-50 p-6 rounded-3xl border-4 border-dashed border-gray-200 text-center">
          You haven't made any projects yet.
        </div>
        <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-5">
          <div v-for="proj in myProjects" :key="proj.id" class="bg-amber-100 rounded-[2rem] p-6 shadow-xl shadow-amber-900/5 border-b-[6px] border-amber-200">
            <h3 class="text-xl font-black text-amber-900">{{ proj.title }}</h3>
            <p class="text-sm font-bold text-amber-700 mb-4">{{ proj.description || 'Custom Project' }} ({{ proj.project_type || 'free' }})</p>
            <div class="flex gap-2">
              <RouterLink :to="`/projects/${proj.id}`" class="block text-center flex-1 py-3 bg-amber-500 text-white font-black rounded-xl border-b-[4px] border-amber-700 hover:bg-amber-400 active:border-b-0 active:translate-y-1 transition-all">
                Open
              </RouterLink>
              <button @click="deleteProject(proj.id)" class="py-3 px-4 bg-red-500 text-white font-black rounded-xl border-b-[4px] border-red-700 hover:bg-red-400 active:border-b-0 active:translate-y-1 transition-all">
                Delete
              </button>
            </div>
          </div>
        </div>
      </div>
    </template>

    <!-- ============================================== -->
    <!-- TEEN THEME (Ages 11-14)                        -->
    <!-- ============================================== -->
    <template v-else>
      <div class="relative overflow-hidden bg-slate-900 rounded-[2rem] p-8 shadow-2xl border border-slate-800 group mb-8">
        <div class="absolute -inset-1 bg-gradient-to-r from-teal-500 to-emerald-500 rounded-[2rem] blur opacity-20 group-hover:opacity-30 transition duration-1000"></div>
        <div class="relative z-10">
          <h1 class="text-3xl font-extrabold tracking-tighter text-white mb-1">Project Workspace</h1>
          <p class="text-teal-300 font-medium tracking-wide text-sm">Develop custom applications from templates.</p>
        </div>
      </div>

      <div class="mb-10">
        <h2 class="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">Initialize Template</h2>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div v-for="template in templates" :key="template.id" class="bg-slate-900/60 backdrop-blur rounded-[1.5rem] p-6 border border-slate-800 hover:border-teal-500/50 transition-all flex flex-col h-full">
            <h3 class="text-lg font-bold text-slate-100 mb-2 flex items-center">
              <span class="mr-2">{{ template.icon }}</span> {{ template.title }}
            </h3>
            <p class="text-sm font-medium text-slate-400 mb-6 flex-1">{{ template.description }}</p>
            <button @click="createProject(template)" class="w-full py-2.5 bg-teal-600 hover:bg-teal-500 text-white font-bold text-sm rounded-lg transition-all shadow-[0_0_15px_rgba(20,184,166,0.3)] hover:shadow-[0_0_25px_rgba(20,184,166,0.5)]">
              Build &rarr;
            </button>
          </div>
        </div>
      </div>

      <div>
                <div v-if="errorMsg" class="mb-4 p-4 bg-red-900/50 text-red-400 font-bold rounded-xl border border-red-800/50">
          {{ errorMsg }}
        </div>
        <h2 class="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">My Repositories</h2>
        <div v-if="loading" class="text-slate-500 text-sm font-mono animate-pulse">Fetching repositories...</div>
        <div v-else-if="myProjects.length === 0" class="text-slate-600 text-sm font-medium p-6 border border-dashed border-slate-700 rounded-xl text-center">
          No projects found.
        </div>
        <div v-else class="space-y-3">
          <div v-for="proj in myProjects" :key="proj.id" class="flex justify-between items-center bg-slate-900 p-4 rounded-xl border border-slate-800">
            <div>
              <h3 class="text-md font-bold text-slate-200">{{ proj.title }}</h3>
              <p class="text-xs text-slate-500">{{ proj.description || 'Custom Build' }}</p>
            </div>
            <div class="flex gap-2">
              <RouterLink :to="`/projects/${proj.id}`" class="px-3 sm:px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-bold rounded-lg border border-slate-700 transition text-center flex-1">
                Open Workspace
              </RouterLink>
              <button @click="deleteProject(proj.id)" class="px-3 sm:px-4 py-2 bg-red-900/50 hover:bg-red-800 text-red-300 text-xs font-bold rounded-lg border border-red-900/50 transition">
                Delete
              </button>
            </div>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter, RouterLink } from 'vue-router'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const theme = computed(() => auth.theme)
const router = useRouter()

const myProjects = ref<any[]>([])
const loading = ref(true)
const errorMsg = ref('')

const templates = [
  { id: 'maze', title: 'Maze Builder', description: 'Design your own complex maze using blocks.', icon: '🧩' },
  { id: 'draw', title: 'Drawing App', description: 'Program the character to draw shapes.', icon: '🎨' },
  { id: 'story', title: 'Interactive Story', description: 'Create a path-based interactive adventure.', icon: '📖' },
  { id: 'free', title: 'Blank Canvas', description: 'Start completely from scratch.', icon: '✨' }
]

onMounted(async () => {
  await fetchProjects()
})

const fetchProjects = async () => {
  loading.value = true
  try {
    const { data } = await api.get('/projects')
    myProjects.value = data
  } catch(e) {}
  loading.value = false
}

const createProject = async (template: any) => {
  try {
    errorMsg.value = ''
    const { data } = await api.post('/projects', {
      title: template.title,
      description: template.description,
      project_type: template.id
    })
    router.push(`/projects/${data.id}`)
  } catch (e) {
    console.error("Failed to create project", e)
    errorMsg.value = "Could not create your project. Please try again."
  }
}
const deleteProject = async (id: number) => {
  if (!confirm('Are you sure you want to delete this project?')) return
  try {
    await api.delete(`/projects/${id}`)
    myProjects.value = myProjects.value.filter(p => p.id !== id)
  } catch(e) {
    errorMsg.value = "Could not delete the project."
  }
}

</script>
