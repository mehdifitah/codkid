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
          <h1 class="text-3xl font-black tracking-tight">Loop Runner</h1>
        </div>
        <p :class="theme === 'kids' ? 'text-slate-500' : 'text-slate-400'" class="ml-12 font-medium">Use loops to run laps around the track.</p>
      </div>

      <!-- Level Selector -->
      <div class="flex items-center space-x-2 overflow-x-auto pb-2 shrink-0 ltr:ml-12 rtl:mr-12 md:m-0">
        <button 
          v-for="lvl in LOOP_RUNNER_LEVELS" :key="lvl.id"
          @click="selectLevel(lvl)"
          :class="[
            'h-10 w-10 shrink-0 rounded-xl font-black flex items-center justify-center transition-all transform hover:scale-110',
            currentLevel?.id === lvl.id 
              ? (theme === 'kids' ? 'bg-orange-500 text-white shadow-lg shadow-orange-500/40' : 'bg-orange-500 text-white shadow-lg shadow-orange-500/40')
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
        <span class="mr-2">❓</span> How to Play
      </button>
    </div>
    <!-- Main Game Area -->
    <div class="flex-1 grid grid-cols-1 lg:grid-cols-12 gap-6" v-if="currentLevel">
      
      <!-- Left: Game Board -->
      <div id="loop-board" class="lg:col-span-7 flex flex-col gap-4">
        <LearningGoal :concepts="['Sequences', 'Loops', 'Optimization']" />
        <div :class="[
          'p-6 rounded-[2rem] shadow-sm flex-1 flex flex-col items-center justify-center border-b-[6px]',
          theme === 'kids' ? 'bg-sky-50 border-sky-200' : 'bg-slate-900/50 border-slate-800'
        ]">
          <div class="text-center mb-4">
            <h2 class="text-xl font-black">{{ currentLevel.title }}</h2>
            <p class="text-sm opacity-80">{{ currentLevel.description }}</p>
          </div>

          <!-- The Grid -->
          <div class="relative bg-white/50 dark:bg-slate-800/50 p-2 rounded-xl border border-slate-200 dark:border-slate-700 shadow-inner overflow-auto max-w-full">
            <div 
              class="grid gap-1"
              :style="`grid-template-columns: repeat(${currentLevel.boardWidth}, minmax(40px, 60px)); grid-template-rows: repeat(${currentLevel.boardHeight}, minmax(40px, 60px))`"
            >
              <template v-for="y in currentLevel.boardHeight" :key="'row-'+y">
                <div 
                  v-for="x in currentLevel.boardWidth" :key="'cell-'+x+'-'+y"
                  :class="[
                    'border border-slate-200 dark:border-slate-700 rounded-lg flex items-center justify-center relative w-12 h-12 sm:w-14 sm:h-14',
                    (x-1 === currentLevel.targetPosition.x && y-1 === currentLevel.targetPosition.y) ? 'bg-green-100 dark:bg-green-900/30' : 'bg-slate-50 dark:bg-slate-900'
                  ]"
                >
                  <!-- Target Flag -->
                  <div v-if="x-1 === currentLevel.targetPosition.x && y-1 === currentLevel.targetPosition.y" class="absolute opacity-30 text-2xl">
                    🏁
                  </div>

                  <!-- Collectibles -->
                  <div v-if="isCollectible(x-1, y-1) && !isCollected(x-1, y-1)" class="text-2xl animate-bounce">
                    ⭐
                  </div>

                  <!-- Player Character -->
                  <div v-if="gameState?.position.x === x-1 && gameState?.position.y === y-1" 
                    class="absolute z-10 text-3xl transition-all duration-300 transform"
                    :style="getPlayerTransform()"
                  >
                    🤖
                  </div>
                </div>
              </template>
</div>
          </div>
          
          <!-- Run Controls -->
          <div class="flex flex-wrap items-center justify-center gap-3 mt-8">
             <button id="btn-run" @click="runFull()" :disabled="gameState?.status === 'RUNNING'"
               class="px-6 py-3 bg-green-500 hover:bg-green-400 active:bg-green-600 text-white font-black rounded-xl shadow-lg shadow-green-500/30 active:translate-y-1 transition disabled:opacity-50">
               ▶ RUN
             </button>
             <button @click="step()" :disabled="gameState?.status === 'RUNNING'"
               class="px-6 py-3 bg-blue-500 hover:bg-blue-400 active:bg-blue-600 text-white font-black rounded-xl shadow-lg shadow-blue-500/30 active:translate-y-1 transition disabled:opacity-50">
               ⏭ STEP
             </button>
             <button @click="reset()"
               class="px-6 py-3 bg-slate-200 hover:bg-slate-300 dark:bg-slate-700 dark:hover:bg-slate-600 text-slate-700 dark:text-slate-200 font-black rounded-xl shadow active:translate-y-1 transition">
               🔄 RESET
             </button>
          </div>
        </div>
        
        <!-- Status Panel -->
        <div v-if="gameState?.status === 'SUCCESS'" class="p-4 bg-green-100 border-l-4 border-green-500 text-green-800 rounded-r-xl font-bold flex flex-col shadow-sm">
            <div class="flex items-center text-xl mb-2"><span class="text-2xl mr-3">🎉</span> MISSION COMPLETE</div>
            <p class="mb-2">You successfully programmed Robo to reach the flag!</p>
            <p class="text-sm opacity-80 uppercase tracking-widest mb-1">Concepts used:</p>
            <ul class="list-disc pl-5 mb-2 text-sm">
              <li>Sequencing</li>
              <li v-if="commands.some(c => c.type === 'REPEAT')">Loops & Repetition</li>
            </ul>
            <p class="text-green-700 bg-green-200 px-3 py-1 rounded-lg self-start">You just learned how to automate tasks with a program!</p>
          </div>
        <div v-if="gameState?.status === 'FAILED'" class="p-4 bg-red-100 border-l-4 border-red-500 text-red-800 rounded-r-xl font-bold flex items-center shadow-sm">
          <span class="text-2xl mr-3">💥</span> Oops, that didn't work. Check your code!
        </div>
      </div>

      <!-- Right: Programming Area -->
      <div id="loop-editor" class="lg:col-span-5 flex flex-col gap-4">
        <div :class="[
          'flex-1 rounded-[2rem] p-5 shadow-sm border-b-[6px] flex flex-col',
          theme === 'kids' ? 'bg-white border-slate-200' : 'bg-slate-800 border-slate-700'
        ]">
          <div class="flex justify-between items-center mb-4">
            <h3 class="font-black text-lg">My Program</h3>
            <button @click="clearProgram" class="text-xs font-bold text-red-500 hover:text-red-600 bg-red-50 hover:bg-red-100 dark:bg-red-900/20 dark:hover:bg-red-900/40 px-3 py-1.5 rounded-lg transition">
              CLEAR
            </button>
          </div>

          <!-- Available Commands -->
          <div class="flex flex-wrap gap-2 mb-4 p-3 bg-slate-50 dark:bg-slate-900 rounded-xl border border-slate-100 dark:border-slate-700">
            <button id="btn-move" @click="addCommand('MOVE')" class="px-3 py-2 bg-blue-500 text-white font-bold rounded-lg shadow hover:bg-blue-400 active:scale-95 transition text-sm">MOVE ⬆️</button>
            <button id="btn-left" @click="addCommand('TURN_LEFT')" class="px-3 py-2 bg-purple-500 text-white font-bold rounded-lg shadow hover:bg-purple-400 active:scale-95 transition text-sm">TURN LEFT ↩️</button>
            <button id="btn-right" @click="addCommand('TURN_RIGHT')" class="px-3 py-2 bg-purple-500 text-white font-bold rounded-lg shadow hover:bg-purple-400 active:scale-95 transition text-sm">TURN RIGHT ↪️</button>
            <button id="btn-repeat" @click="addCommand('REPEAT')" class="px-3 py-2 bg-orange-500 text-white font-bold rounded-lg shadow hover:bg-orange-400 active:scale-95 transition text-sm">REPEAT 🔄</button>
          </div>

          <!-- Command List -->
          <div class="flex-1 overflow-y-auto pr-2 space-y-2 min-h-[200px] border-2 border-dashed border-slate-200 dark:border-slate-700 rounded-xl p-3">
             <div v-if="commands.length === 0" class="text-center text-slate-400 dark:text-slate-500 font-bold mt-10">
               Click commands above to build your program
             </div>
             
             <!-- Recursive display of commands -->
             <div v-for="(cmd, index) in commands" :key="cmd.id">
                <CommandBlock :command="cmd" :activeId="gameState?.activeCommandId" :loopIterations="gameState?.loopIterations" @remove="removeCommand(index)" @update-times="updateTimes" @add-to-body="addCommandToBody" @remove-from-body="removeCommandFromBody" />
             </div>
          </div>
          
          <div class="mt-4 pt-4 border-t border-slate-100 dark:border-slate-700 flex justify-between items-center text-xs font-bold text-slate-500">
            <span>Commands: {{ getCommandCount() }} <span v-if="currentLevel.maxCommands">/ {{ currentLevel.maxCommands }}</span></span>
            <span v-if="currentLevel.maxCommands && getCommandCount() > currentLevel.maxCommands" class="text-red-500">Too many!</span>
          </div>
        </div>

        <!-- Learning Panel -->
        <div :class="[
          'rounded-2xl p-4 shadow-sm border-l-4 border-orange-500',
          theme === 'kids' ? 'bg-orange-50' : 'bg-orange-900/20'
        ]">
          <h4 class="font-black text-orange-600 dark:text-orange-400 mb-2">💡 What is a Loop?</h4>
          <p class="text-sm font-medium opacity-90 mb-2">
            Instead of writing <strong class="font-mono bg-white/50 px-1 rounded text-blue-600">MOVE</strong> many times, use <strong class="font-mono bg-white/50 px-1 rounded text-orange-600">REPEAT</strong>!
          </p>
          <div v-if="theme !== 'kids'" class="mt-2 bg-slate-900 text-green-400 p-2 rounded-lg font-mono text-xs">
            for (let i = 0; i &lt; 3; i++) {<br>
            &nbsp;&nbsp;move();<br>
            }
          </div>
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
      title="How to Play: Loop Runner"
      goal="Program Robo to navigate the path and reach the flag (🏁). Use the fewest commands possible by using loops!"
      :commands="[
        { code: 'MOVE', description: 'Moves Robo forward 1 square in the current direction.' },
        { code: 'TURN LEFT', description: 'Rotates Robo 90 degrees left.' },
        { code: 'TURN RIGHT', description: 'Rotates Robo 90 degrees right.' },
        { code: 'REPEAT (X)', description: 'A LOOP that repeats the blocks inside it X times.' }
      ]"
    />
  </div>
</template>


<script setup lang="ts">
import { ref, onMounted, computed, onUnmounted } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'
import confetti from 'canvas-confetti'
import TutorialOverlay from '../components/tutorial/TutorialOverlay.vue'
import LearningGoal from '../components/tutorial/LearningGoal.vue'
import HowToPlayModal from '../components/tutorial/HowToPlayModal.vue'

import { LOOP_RUNNER_LEVELS } from '../games/loop-runner/levels'
import type { LRLevel, LRCommand, LRCommandType, LRGameState, Direction } from '../games/loop-runner/types'
import { LoopExecutionEngine } from '../games/loop-runner/LoopExecutionEngine'
import CommandBlock from '../components/LoopRunnerCommandBlock.vue'

const auth = useAuthStore()
const theme = computed(() => auth.theme)

const currentLevel = ref<LRLevel | null>(null)
const completedLevels = ref<number[]>([])

const commands = ref<LRCommand[]>([])
const tutorialActive = ref(false)
const showHowToPlay = ref(false)
const tutorialSteps = ref([
  {
    target: '#loop-board',
    title: 'Loop Runner',
    message: 'Welcome! Your mission is to program Robo to reach the finish flag.',
    action: 'next',
    position: 'bottom'
  },
  {
    target: '#btn-move',
    title: 'Code Editor',
    message: 'Use these blocks to write your program. <br><br>Click <b>MOVE</b> to add a command.',
    action: 'wait',
    triggerEvent: 'cmd_added',
    position: 'bottom'
  },
  {
    target: '#btn-run',
    title: 'Execute Code',
    message: 'Now press <b>RUN</b> to see Robo execute your instructions!',
    action: 'wait',
    triggerEvent: 'run_clicked',
    position: 'top'
  },
  {
    target: '#loop-board',
    title: 'Great Start!',
    message: 'You ran your first code! If Robo doesn\'t reach the goal, add more blocks or use a <b>Loop</b>.',
    action: 'finish'
  }
])
const gameState = ref<LRGameState | null>(null)
let engine: LoopExecutionEngine | null = null
let runInterval: any = null

onMounted(async () => {
  const tutSeen = localStorage.getItem('tutorial_looprunner')
  if (!tutSeen) tutorialActive.value = true
  await fetchProgress()
  selectLevel(LOOP_RUNNER_LEVELS[0])
})

onUnmounted(() => {
  if (runInterval) clearInterval(runInterval)
})

const fetchProgress = async () => {
  try {
    const { data } = await api.get('/code-games/loop-runner/progress')
    completedLevels.value = data.progress.map((p: any) => p.level_id)
  } catch(e) {
    console.error(e)
  }
}

const selectLevel = (lvl: LRLevel) => {
  if (runInterval) clearInterval(runInterval)
  currentLevel.value = lvl
  clearProgram()
  reset()
}

const reset = () => {
  if (runInterval) {
    clearInterval(runInterval)
    runInterval = null
  }
  if (currentLevel.value) {
    engine = new LoopExecutionEngine(currentLevel.value, JSON.parse(JSON.stringify(commands.value)))
    gameState.value = engine.getState()
  }
}

const clearProgram = () => {
  commands.value = []
  reset()
}

const getCommandCount = (cmds = commands.value): number => {
  let count = 0
  for (const c of cmds) {
    count++
    if (c.body) {
      count += getCommandCount(c.body)
    }
  }
  return count
}

const generateId = () => Math.random().toString(36).substr(2, 9)

const addCommand = (type: LRCommandType) => {
  window.dispatchEvent(new CustomEvent('tutorial-trigger', { detail: 'cmd_added' }))
  const newCmd: LRCommand = { id: generateId(), type }
  if (type === 'REPEAT') {
    newCmd.times = 3
    newCmd.body = []
  }
  commands.value.push(newCmd)
  reset()
}

const removeCommand = (index: number) => {
  commands.value.splice(index, 1)
  reset()
}

const updateTimes = (cmdId: string, times: number) => {
  const findAndUpdate = (cmds: LRCommand[]) => {
    for (const c of cmds) {
      if (c.id === cmdId) {
        c.times = times
        return true
      }
      if (c.body && findAndUpdate(c.body)) return true
    }
    return false
  }
  findAndUpdate(commands.value)
  reset()
}

const addCommandToBody = (parentId: string, type: LRCommandType) => {
  const findAndAdd = (cmds: LRCommand[]) => {
    for (const c of cmds) {
      if (c.id === parentId && c.body) {
        const newCmd: LRCommand = { id: generateId(), type }
        if (type === 'REPEAT') {
          newCmd.times = 3
          newCmd.body = []
        }
        c.body.push(newCmd)
        return true
      }
      if (c.body && findAndAdd(c.body)) return true
    }
    return false
  }
  findAndAdd(commands.value)
  reset()
}

const removeCommandFromBody = (parentId: string, index: number) => {
  const findAndRemove = (cmds: LRCommand[]) => {
    for (const c of cmds) {
      if (c.id === parentId && c.body) {
        c.body.splice(index, 1)
        return true
      }
      if (c.body && findAndRemove(c.body)) return true
    }
    return false
  }
  findAndRemove(commands.value)
  reset()
}

const isCollectible = (x: number, y: number) => {
  return currentLevel.value?.collectibles.some(c => c.x === x && c.y === y)
}
const isCollected = (x: number, y: number) => {
  return gameState.value?.collected.some(c => c.x === x && c.y === y)
}

const getPlayerTransform = () => {
  let rot = 0
  const dir = gameState.value?.direction
  if (dir === 'UP') rot = -90
  if (dir === 'RIGHT') rot = 0
  if (dir === 'DOWN') rot = 90
  if (dir === 'LEFT') rot = 180
  return `transform: rotate(${rot}deg);`
}

const triggerWinEffect = () => {
  confetti({ particleCount: 100, spread: 70, origin: { y: 0.6 } })
}

const checkWin = async () => {
  if (gameState.value?.status === 'SUCCESS' && currentLevel.value) {
    triggerWinEffect()
    try {
      await api.post(`/code-games/loop-runner/levels/${currentLevel.value.id}/complete`, {
        commands: commands.value,
        command_count: getCommandCount(),
        items_collected: gameState.value.collected.length,
        required_items: currentLevel.value.requiredItems,
        reached_target: true
      })
      if (!completedLevels.value.includes(currentLevel.value.id)) {
        completedLevels.value.push(currentLevel.value.id)
      }
    } catch(e) {
      console.error(e)
    }
  }
}

const step = () => {
  if (!engine) reset()
  gameState.value = engine!.step()
  if (gameState.value.status === 'SUCCESS' || gameState.value.status === 'FAILED') {
    checkWin()
  }
}

const runFull = () => {
  window.dispatchEvent(new CustomEvent('tutorial-trigger', { detail: 'run_clicked' }))
  if (currentLevel.value?.maxCommands && getCommandCount() > currentLevel.value.maxCommands) {
    alert("Too many commands! Try using a loop to use fewer blocks.")
    return
  }

  reset()
  runInterval = setInterval(() => {
    if (!engine) return
    gameState.value = engine.step()
    if (gameState.value.status === 'SUCCESS' || gameState.value.status === 'FAILED') {
      clearInterval(runInterval)
      runInterval = null
      checkWin()
    }
  }, 500)
}

const finishTutorial = () => {
  tutorialActive.value = false
  localStorage.setItem('tutorial_looprunner', 'true')
}
</script>




