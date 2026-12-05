<template>
  <div :class="[
    'px-4 md:px-6 py-6 w-full max-w-7xl mx-auto h-full overflow-y-auto flex flex-col pb-safe',
    theme === 'kids' ? 'text-slate-800' : 'text-slate-100'
  ]">
    
    <!-- Top Header & Level Selector -->
    <div class="flex flex-col md:flex-row md:items-center justify-between mb-6 gap-4">
      <div>
        <div class="flex items-center space-x-3 mb-1">
          <RouterLink to="/code-games" class="p-2 bg-slate-200 dark:bg-slate-800 rounded-full hover:bg-slate-300 dark:hover:bg-slate-700 transition">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path></svg>
          </RouterLink>
          <h1 class="text-3xl font-black tracking-tight">Cube Counter</h1>
        </div>
        <p :class="theme === 'kids' ? 'text-slate-500' : 'text-slate-400'" class="ml-12 font-medium">Change the variable to move the cube to the target.</p>
      </div>

      <!-- Level Selector -->
      <div class="flex items-center space-x-2 overflow-x-auto pb-2 shrink-0 ltr:ml-12 rtl:mr-12 md:m-0">
        <button 
          v-for="lvl in CUBE_LEVELS" :key="lvl.id"
          @click="selectLevel(lvl)"
          :class="[
            'h-10 w-10 shrink-0 rounded-xl font-black flex items-center justify-center transition-all transform hover:scale-110',
            currentLevel?.id === lvl.id 
              ? (theme === 'kids' ? 'bg-blue-600 text-white shadow-lg shadow-blue-500/40' : 'bg-indigo-500 text-white shadow-lg shadow-indigo-500/40')
              : (completedLevels.includes(lvl.id)
                  ? (theme === 'kids' ? 'bg-green-100 text-green-700 border-2 border-green-500' : 'bg-emerald-900/50 text-emerald-400 border border-emerald-500')
                  : (theme === 'kids' ? 'bg-white border-2 border-slate-200 text-slate-600' : 'bg-slate-800 border border-slate-700 text-slate-400'))
          ]"
        >
          {{ lvl.id }}
        </button>
      </div>
      <!-- Help Button -->
      <button id="btn-help" @click="showHowToPlay = true" class="ml-auto flex items-center px-4 py-2 bg-yellow-400 text-yellow-900 font-black rounded-full hover:bg-yellow-300 transition shadow">
        <span class="mr-2"></span> How to Play
      </button>
    </div>

    <!-- Main Game Area -->
    <div class="flex-1 grid grid-cols-1 lg:grid-cols-12 gap-6" v-if="currentLevel">
      
      <!-- Left: Game World -->
        <div id="cube-board" class="lg:col-span-8 flex flex-col gap-6">
          <LearningGoal :concepts="['Variables', 'Changing Values']" />
        
        <!-- Level Info -->
        <div :class="[
          'rounded-3xl p-6 shadow-sm border',
          theme === 'kids' ? 'bg-white border-slate-200' : 'bg-slate-900 border-slate-800'
        ]">
          <div class="flex justify-between items-start mb-2">
            <h2 class="text-xl font-black">Level {{ currentLevel.id }}: {{ currentLevel.title }}</h2>
          </div>
          <p class="font-medium" :class="theme === 'kids' ? 'text-slate-500' : 'text-slate-400'">
            {{ currentLevel.description }}
          </p>
        </div>

        <!-- The Track / Grid -->
        <div :class="[
          'flex-1 rounded-3xl p-6 md:p-10 border shadow-inner relative flex flex-col items-center justify-center overflow-hidden',
          theme === 'kids' ? 'bg-blue-50/50 border-blue-100' : 'bg-slate-950 border-slate-800'
        ]">
          
          <!-- Explicit Educational Display -->
          <div class="absolute top-6 left-6 right-6 flex justify-between items-start pointer-events-none">
            <div :class="[
              'px-6 py-3 rounded-2xl font-mono text-2xl font-black shadow-lg border-2',
              theme === 'kids' ? 'bg-white text-blue-700 border-blue-200' : 'bg-slate-900 text-indigo-400 border-indigo-900/50'
            ]">
              x = {{ state.x }}
            </div>

            <!-- Active command highlight -->
            <div v-if="state.status === 'RUNNING' && state.currentStep >= 0" :class="[
              'px-6 py-3 rounded-2xl font-mono text-xl font-bold shadow-lg animate-pulse',
              commands[state.currentStep]?.type === 'INCREMENT' ? 'bg-green-100 text-green-700 border-2 border-green-200' : 'bg-red-100 text-red-700 border-2 border-red-200'
            ]">
              {{ commands[state.currentStep]?.type === 'INCREMENT' ? 'x++ (increase by 1)' : 'x-- (decrease by 1)' }}
            </div>
          </div>

          <!-- The Cells -->
          <div class="flex items-center w-full max-w-4xl mt-12 overflow-x-auto py-8 px-4 no-scrollbar">
            <div class="flex space-x-2 md:space-x-4 mx-auto relative rtl:space-x-reverse">
              
              <div v-for="cellX in trackCells" :key="cellX" 
                class="relative h-20 w-20 md:h-24 md:w-24 shrink-0 rounded-2xl border-4 flex flex-col items-center justify-end pb-2 transition-all"
                :class="[
                  cellX === currentLevel.targetX 
                    ? (theme === 'kids' ? 'border-yellow-400 bg-yellow-50' : 'border-emerald-500 bg-emerald-900/20')
                    : (theme === 'kids' ? 'border-slate-200 bg-white' : 'border-slate-800 bg-slate-900')
                ]"
              >
                <!-- Target Indicator -->
                <div v-if="cellX === currentLevel.targetX" class="absolute top-2 text-2xl animate-bounce">
                  
                </div>
                <!-- Number Label -->
                <span class="font-black text-lg opacity-30">{{ cellX }}</span>

                <!-- The Cube (absolute positioned within the row, but for simplicity, render it in the cell if it matches) -->
                <div v-if="state.cubePosition === cellX" 
                  class="absolute inset-0 m-auto h-12 w-12 md:h-16 md:w-16 rounded-xl shadow-xl flex items-center justify-center transform transition-transform duration-300"
                  :class="[
                    theme === 'kids' ? 'bg-blue-500 text-white' : 'bg-indigo-500 text-white shadow-indigo-500/50'
                  ]"
                >
                  <span class="text-2xl">🧊</span>
                </div>
              </div>

            </div>
          </div>

          <!-- Result Message overlay -->
          <div v-if="state.status === 'SUCCESS' || state.status === 'FAILED'" 
            class="absolute bottom-6 left-6 right-6 p-4 rounded-2xl text-center font-bold text-lg shadow-xl border-2 z-10 animate-fade-in"
            :class="[
              state.status === 'SUCCESS' 
                ? (theme === 'kids' ? 'bg-green-100 text-green-800 border-green-300' : 'bg-emerald-900/80 text-emerald-300 border-emerald-500/50 backdrop-blur-sm')
                : (theme === 'kids' ? 'bg-red-100 text-red-800 border-red-300' : 'bg-rose-900/80 text-rose-300 border-rose-500/50 backdrop-blur-sm')
            ]"
          >
            <div v-if="state.status === 'SUCCESS'">
              🎉 Great job! You reached x = {{ currentLevel.targetX }}.
              <button v-if="currentLevel.id < 5" @click="nextLevel" class="ml-4 underline">Next Level ➔</button>
            </div>
            <div v-else>
              Not quite. Final value is x = {{ state.x }}, but target is x = {{ currentLevel.targetX }}.
              <button @click="resetState" class="ml-4 underline">Try Again</button>
            </div>
          </div>

        </div>
      </div>

      <!-- Right: Programming Panel -->
      <div id="cube-editor" class="lg:col-span-4 flex flex-col gap-6">
        
        <!-- Controls -->
        <div :class="[
          'rounded-3xl p-6 border shadow-sm flex flex-col h-full',
          theme === 'kids' ? 'bg-white border-slate-200' : 'bg-slate-900 border-slate-800'
        ]">
          <h3 class="text-lg font-black mb-4 uppercase tracking-widest opacity-50">Program</h3>
          
          <!-- Add Blocks -->
          <div class="grid grid-cols-2 gap-3 mb-6">
            <button id="btn-inc" @click="addCommand('INCREMENT')" 
              class="py-4 rounded-2xl font-mono text-xl font-black shadow-md hover:-translate-y-1 active:translate-y-0 transition-all border-b-4"
              :class="theme === 'kids' ? 'bg-green-500 text-white border-green-700' : 'bg-slate-800 text-emerald-400 border-slate-700 hover:border-emerald-500'"
            >
              x++
            </button>
            <button id="btn-dec" @click="addCommand('DECREMENT')" 
              class="py-4 rounded-2xl font-mono text-xl font-black shadow-md hover:-translate-y-1 active:translate-y-0 transition-all border-b-4"
              :class="theme === 'kids' ? 'bg-red-500 text-white border-red-700' : 'bg-slate-800 text-rose-400 border-slate-700 hover:border-rose-500'"
            >
              x--
            </button>
          </div>

          <!-- Program List -->
          <div class="flex-1 bg-slate-50 dark:bg-slate-950 rounded-2xl p-4 border border-slate-100 dark:border-slate-800 overflow-y-auto mb-6 min-h-[200px]">
            <div v-if="commands.length === 0" class="h-full flex items-center justify-center text-slate-400 font-medium italic text-center text-sm">
              Click buttons above to build your program.
            </div>
            
            <div class="space-y-2">
              <div v-for="(cmd, i) in commands" :key="cmd.id" 
                class="flex items-center justify-between px-4 py-3 rounded-xl font-mono font-bold shadow-sm border transition-colors"
                :class="[
                  state.currentStep === i && state.status === 'RUNNING' 
                    ? (theme === 'kids' ? 'bg-yellow-100 border-yellow-300 shadow-yellow-500/20' : 'bg-indigo-900/50 border-indigo-500 shadow-indigo-500/20 text-indigo-300')
                    : (theme === 'kids' ? 'bg-white border-slate-200' : 'bg-slate-900 border-slate-800')
                ]"
              >
                <div class="flex items-center space-x-3">
                  <span class="text-xs opacity-40 w-4">{{ i + 1 }}</span>
                  <span :class="cmd.type === 'INCREMENT' ? 'text-green-600 dark:text-emerald-400' : 'text-red-600 dark:text-rose-400'">
                    {{ cmd.type === 'INCREMENT' ? 'x++;' : 'x--;' }}
                  </span>
                </div>
                <button @click="removeCommand(i)" class="text-slate-400 hover:text-red-500 p-1" :disabled="state.status === 'RUNNING'">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
                </button>
              </div>
            </div>
          </div>

          <!-- Execution Controls -->
          <div class="grid grid-cols-3 gap-2">
            <button id="btn-run" @click="runAll" :disabled="state.status === 'RUNNING' || commands.length === 0"
              class="col-span-3 py-4 rounded-2xl font-black text-white text-lg uppercase tracking-widest shadow-lg transition-transform active:scale-95 disabled:opacity-50 disabled:active:scale-100"
              :class="theme === 'kids' ? 'bg-blue-600 shadow-blue-600/30' : 'bg-indigo-600 shadow-indigo-600/30'"
            >
              ▶ Run
            </button>
            <button id="btn-step" @click="step" :disabled="commands.length === 0 || state.status === 'SUCCESS' || state.status === 'FAILED'"
              class="col-span-2 py-3 rounded-2xl font-bold uppercase tracking-widest transition-transform active:scale-95 disabled:opacity-50"
              :class="theme === 'kids' ? 'bg-slate-200 text-slate-700 hover:bg-slate-300' : 'bg-slate-800 text-slate-300 hover:bg-slate-700'"
            >
              Step
            </button>
            <button id="btn-reset" @click="handleReset"
              class="col-span-1 py-3 rounded-2xl font-bold uppercase tracking-widest transition-transform active:scale-95 text-red-500"
              :class="theme === 'kids' ? 'bg-red-50 hover:bg-red-100' : 'bg-rose-900/20 hover:bg-rose-900/40'"
            >
              Reset
            </button>
          </div>
          <button @click="clearCommands" :disabled="state.status === 'RUNNING'" class="mt-4 text-xs font-bold text-slate-400 uppercase tracking-widest hover:text-slate-600 dark:hover:text-slate-200 w-full text-center disabled:opacity-50">
            Clear Program
          </button>

        </div>

      </div>
    </div>
    <TutorialOverlay 
      :active="tutorialActive"
      :steps="tutorialSteps"
      @complete="finishTutorial"
      @skip="finishTutorial"
    />
    <HowToPlayModal 
      :isOpen="showHowToPlay"
      @close="showHowToPlay = false"
      title="How to Play: Cube Counter"
      goal="Learn how a <b>variable</b> changes its value! Move the cube to match the target <b>x</b> position."
      :commands="[{ code: 'x++', description: 'Adds 1 to x, moving the cube forward.' }, { code: 'x--', description: 'Subtracts 1 from x, moving the cube backward.' }]"
    />
    <TutorialOverlay 
      :active="tutorialActive"
      :steps="tutorialSteps"
      @complete="finishTutorial"
      @skip="finishTutorial"
    />
    <HowToPlayModal 
      :isOpen="showHowToPlay"
      @close="showHowToPlay = false"
      title="How to Play: Cube Counter"
      goal="Learn how a <b>variable</b> changes its value! Move the cube to match the target <b>x</b> position."
      :commands="[{ code: 'x++', description: 'Adds 1 to x, moving the cube forward.' }, { code: 'x--', description: 'Subtracts 1 from x, moving the cube backward.' }]"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'
import { CUBE_LEVELS } from '../games/cube-counter/levels'
import { useCubeEngine } from '../games/cube-counter/CubeExecutionEngine'
import type { CubeLevel } from '../games/cube-counter/types'
import confetti from 'canvas-confetti'
import TutorialOverlay from '../components/tutorial/TutorialOverlay.vue'
import LearningGoal from '../components/tutorial/LearningGoal.vue'
import HowToPlayModal from '../components/tutorial/HowToPlayModal.vue'

const auth = useAuthStore()
const theme = computed(() => auth.theme)

const completedLevels = ref<number[]>([])
const tutorialActive = ref(false)
const showHowToPlay = ref(false)
const tutorialSteps = ref([
  {
    target: '#cube-board',
    title: 'Cube Counter',
    message: 'Welcome! Your mission is to learn how a <b>variable</b> changes.',
    action: 'next',
    position: 'bottom'
  },
  {
    target: '#cube-board',
    title: 'The Variable',
    message: 'See <b>x = 0</b>? <br><br><b>x</b> is a variable that remembers the cube\'s position.',
    action: 'next',
    position: 'bottom'
  },
  {
    target: '#btn-inc',
    title: 'Change the Variable',
    message: '<b>x++</b> adds 1 to x.<br><br>Click the <b>x++</b> button now!',
    action: 'wait',
    triggerEvent: 'cmd_inc',
    position: 'top'
  },
  {
    target: '#btn-run',
    title: 'Run Program',
    message: 'Now press <b>Run</b> to execute your code!',
    action: 'wait',
    triggerEvent: 'run_clicked',
    position: 'top'
  },
  {
    target: '#cube-board',
    title: 'Success!',
    message: 'The cube moved! You just changed a variable.<br><br>If you need to move it back, you can use <b>x--</b>.',
    action: 'next',
    position: 'bottom'
  },
  {
    target: '#btn-reset',
    title: 'Reset',
    message: 'Press <b>Reset</b> to clear the board and try the real mission.',
    action: 'wait',
    triggerEvent: 'reset_clicked',
    position: 'top'
  },
  {
    target: '#cube-editor',
    title: 'Your Turn',
    message: 'Now add enough <b>x++</b> commands to make x reach the target! Good luck!',
    action: 'finish'
  }
])


const {
  state,
  currentLevel,
  commands,
  loadLevel,
  resetState,
  addCommand,
  removeCommand,
  clearCommands,
  runAll,
  step
} = useCubeEngine()

const trackCells = computed(() => {
  if (!currentLevel.value) return []
  const cells = []
  for (let i = currentLevel.value.minX; i <= currentLevel.value.maxX; i++) {
    cells.push(i)
  }
  return cells
})

const handleReset = () => {
  resetState()
}

const selectLevel = (lvl: CubeLevel) => {
  loadLevel(lvl)
}

const nextLevel = () => {
  if (!currentLevel.value) return
  const next = CUBE_LEVELS.find(l => l.id === currentLevel.value!.id + 1)
  if (next) selectLevel(next)
}

const loadProgress = async () => {
  try {
    const { data } = await api.get('/code-games/cube-counter/progress')
    completedLevels.value = data.progress.map((p: any) => p.level_id)
  } catch(e) {
    console.error("Could not load progress", e)
  }
}

const saveProgress = async () => {
  if (!currentLevel.value) return
  try {
    await api.post(`/code-games/cube-counter/levels/${currentLevel.value.id}/complete`, {
      commands: commands.value,
      final_x: state.x,
      target_x: currentLevel.value.targetX,
      command_count: commands.value.length
    })
    if (!completedLevels.value.includes(currentLevel.value.id)) {
      completedLevels.value.push(currentLevel.value.id)
    }
  } catch(e) {
    console.error("Could not save progress", e)
  }
}

const triggerWinEffect = () => {
  // Fire confetti
  const duration = 2500
  const animationEnd = Date.now() + duration
  const defaults = { startVelocity: 30, spread: 360, ticks: 60, zIndex: 100 }

  const randomInRange = (min: number, max: number) => Math.random() * (max - min) + min

  const interval: any = setInterval(function() {
    const timeLeft = animationEnd - Date.now()

    if (timeLeft <= 0) {
      return clearInterval(interval)
    }

    const particleCount = 50 * (timeLeft / duration)
    confetti({
      ...defaults, particleCount,
      origin: { x: randomInRange(0.1, 0.3), y: Math.random() - 0.2 }
    })
    confetti({
      ...defaults, particleCount,
      origin: { x: randomInRange(0.7, 0.9), y: Math.random() - 0.2 }
    })
  }, 250)
}

watch(() => state.status, (newStatus) => {
  if (newStatus === 'SUCCESS') {
    triggerWinEffect()
    saveProgress()
  }
})

onMounted(() => {
  loadProgress()
  loadLevel(CUBE_LEVELS[0])
})

function finishTutorial() {
  tutorialActive.value = false
  localStorage.setItem('tutorial_cubecounter', 'true')
}
</script>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.3s ease-out;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
.no-scrollbar::-webkit-scrollbar {
  display: none;
}
.no-scrollbar {
  -ms-overflow-style: none;
  scrollbar-width: none;
}
</style>





