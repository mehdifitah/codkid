<template>
  <div class="h-full flex flex-col relative overflow-hidden" :class="theme === 'teen' ? 'bg-slate-950 text-slate-100' : 'bg-slate-50 text-slate-900'">
    <!-- Header -->
    <header class="h-16 shrink-0 flex items-center justify-between px-4 sm:px-6 relative z-20 shadow-sm border-b"
      :class="theme === 'kids' ? 'bg-white border-amber-200 border-b-4' : 'bg-slate-900 border-slate-800'">
      <div class="flex items-center gap-4">
        <RouterLink to="/learn" class="flex items-center justify-center w-10 h-10 rounded-full font-bold transition"
          :class="theme === 'kids' ? 'bg-amber-100 text-amber-700 hover:bg-amber-200' : 'bg-slate-800 text-slate-400 hover:text-white'">
          &larr;
        </RouterLink>
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full text-[10px] sm:text-xs font-black uppercase tracking-wider shadow-sm"
              :class="activeStepBadgeClass">
              {{ currentBadge }}
            </span>
            <h1 class="text-base sm:text-xl font-black truncate max-w-[180px] sm:max-w-md" :class="theme === 'kids' ? 'text-slate-900' : 'text-slate-200'">{{ lesson?.title || 'Lesson' }}</h1>
          </div>
          <p class="text-xs font-bold" :class="theme === 'kids' ? 'text-amber-600' : 'text-teal-500'">STEP {{ currentStep + 1 }} OF {{ steps.length }}</p>
        </div>
      </div>
    </header>

    <!-- Main Content -->
    <div class="flex-1 flex flex-col items-center justify-center relative z-10 overflow-hidden w-full max-w-6xl mx-auto p-3 sm:p-6">
      
      <!-- Loading State -->
      <div v-if="loading" class="text-2xl font-bold animate-pulse" :class="theme === 'kids' ? 'text-slate-900' : 'text-slate-100'">Loading Lesson...</div>
      
      <!-- Content Area -->
      <div v-else class="w-full h-full flex flex-col overflow-hidden">
        
        <!-- TEXT / EXPLANATION MODE (LEARN) -->
        <div v-if="activeStep.type === 'text'" class="flex-1 flex flex-col items-center justify-center w-full animate-fade-in text-center max-w-3xl mx-auto px-4 overflow-y-auto">
          <div class="text-5xl sm:text-6xl mb-4 sm:mb-6">📚</div>
          <h2 class="text-2xl sm:text-4xl font-black mb-4 sm:mb-6" :class="theme === 'kids' ? 'text-slate-900' : 'text-slate-100'">{{ activeStep.title }}</h2>
          <div class="text-base sm:text-xl font-semibold leading-relaxed" :class="theme === 'kids' ? 'text-slate-700' : 'text-slate-300'" v-html="activeStep.body"></div>
        </div>
        
        <!-- THINK (Multiple Choice) MODE -->
        <div v-else-if="activeStep.interactiveType === 'think'" class="flex-1 flex flex-col items-center justify-center w-full animate-fade-in text-center max-w-3xl mx-auto px-4 overflow-y-auto">
          <div class="text-5xl sm:text-6xl mb-4 sm:mb-6">🤔</div>
          <h2 class="text-xl sm:text-3xl font-black mb-6 sm:mb-8" :class="theme === 'kids' ? 'text-slate-900' : 'text-slate-100'">{{ activeStep.question }}</h2>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 sm:gap-4 w-full max-w-2xl">
            <button v-for="(opt, idx) in activeStep.options" :key="idx"
              @click="handleAnswer(idx)"
              :class="['p-4 sm:p-6 rounded-2xl font-black text-base sm:text-lg border-4 transition-all shadow-sm', 
                theme === 'kids' ? 'bg-white border-slate-300 hover:border-blue-500 text-slate-900 hover:-translate-y-1' : 'bg-slate-800 border-slate-700 hover:border-teal-500 text-slate-100 hover:-translate-y-1',
                answeredIndex === idx && isCorrect ? '!bg-green-100 !border-green-500 !text-green-800' : '',
                answeredIndex === idx && !isCorrect ? '!bg-red-100 !border-red-500 !text-red-800' : ''
              ]">
              {{ opt }}
              <span v-if="answeredIndex === idx" class="ml-2 block mt-1 text-xl sm:text-2xl">{{ isCorrect ? '✅' : '❌' }}</span>
            </button>
          </div>
        </div>

        <!-- SEE / TRY / CHECK MODE (Mini Workspace) -->
        <div v-else-if="activeStep.interactiveType === 'see' || activeStep.interactiveType === 'try' || activeStep.interactiveType === 'blocks_to_code'" 
             class="flex-1 flex flex-col lg:flex-row w-full h-full bg-white dark:bg-slate-900 rounded-3xl overflow-hidden shadow-2xl border-4 border-slate-200 dark:border-slate-800 animate-fade-in">
          
          <!-- Visual Grid Area -->
          <div class="h-[40vh] lg:h-full lg:flex-1 shrink-0 flex flex-col items-center justify-center bg-slate-100 dark:bg-slate-950 relative border-b lg:border-b-0 lg:border-r border-slate-200 dark:border-slate-800">
            <div class="absolute top-4 left-4 right-4 text-center z-10">
              <h3 class="font-black text-lg text-slate-800 dark:text-slate-200">{{ activeStep.title || 'Challenge' }}</h3>
              <p class="font-bold text-sm text-slate-600 dark:text-slate-400">{{ activeStep.goal || activeStep.body }}</p>
            </div>
            
            
            <div v-if="engineState && Object.keys(engineState.variables).length > 0" class="absolute top-16 right-4 bg-white/90 p-3 rounded-xl shadow-lg border-2 border-amber-200 z-40 text-center">
              <div v-for="(val, key) in engineState.variables" :key="key" class="font-black text-xl text-slate-800">
                <span class="text-amber-500">{{ key }}:</span> {{ val }}
              </div>
            </div>
            
            <!-- The Grid -->
            <div v-if="world"
              class="grid shadow-xl relative mt-8 transition-all"
              :class="theme === 'kids' ? 'gap-1.5 bg-white p-3 rounded-3xl border-4 border-amber-200 shadow-amber-900/10' : 'gap-[1px] bg-slate-800 p-[1px] rounded-2xl border border-slate-700'"
              :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }">
              
              <div v-for="y in world.height" :key="'row'+y" class="contents">
                <div v-for="x in world.width" :key="`cell-${x-1}-${y-1}`" 
                     class="flex items-center justify-center text-2xl relative transition-colors duration-300"
                     :class="[
                       theme === 'kids' ? 'w-10 h-10 sm:w-14 sm:h-14 rounded-xl bg-amber-50 border-b-4 border-amber-100' : 'w-10 h-10 sm:w-14 sm:h-14 bg-slate-900/50'
                     ]">
                  
                  <!-- Target Flag -->
                  <div v-if="world.target.x === x-1 && world.target.y === y-1" class="absolute inset-0 flex items-center justify-center text-3xl">🏁</div>

                  <!-- Obstacle -->
                  <div v-if="world.obstacles.find((o: any) => o.x === x-1 && o.y === y-1)" class="absolute inset-0 bg-red-500 rounded-lg flex items-center justify-center opacity-80 border-2 border-red-700">🧱</div>

                  <!-- Player -->
                  <div v-if="engineState?.position.x === x-1 && engineState?.position.y === y-1"
                       class="absolute transition-transform duration-300 z-30 drop-shadow-lg"
                       :style="{ transform: getRotation(engineState.direction) }">
                    <span v-if="theme === 'kids'">🤖</span>
                    <span v-else class="text-teal-400 text-3xl">▲</span>
                  </div>
                </div>
              </div>
            </div>
            
            <!-- Controls Overlay for SEE mode -->
            <div v-if="activeStep.interactiveType === 'see'" class="absolute bottom-4 flex justify-center w-full z-20">
              <button @click="runAutoDemo" :disabled="engineState?.status === 'RUNNING'"
                class="px-8 py-3 bg-blue-500 text-white font-black rounded-xl shadow-lg hover:bg-blue-400 active:scale-95 transition disabled:opacity-50">
                ▶ Run Demo
              </button>
            </div>
          </div>

          <!-- Blockly / Editor Area -->
          <div v-if="activeStep.interactiveType === 'try'" class="flex-1 relative flex flex-col bg-white dark:bg-[#1e1e1e]">
            <div ref="blocklyDiv" class="flex-1 blockly-custom-theme"></div>
            
            <div class="p-4 bg-slate-100 dark:bg-slate-900 border-t dark:border-slate-800 flex gap-4">
              <button @click="runUserCode" :disabled="engineState?.status === 'RUNNING'" class="flex-1 py-3 bg-green-500 text-white font-black rounded-xl shadow-lg hover:bg-green-400 active:scale-95 transition">
                ▶ Execute Code
              </button>
              <button @click="resetEngine" class="px-6 py-3 bg-slate-200 text-slate-800 dark:bg-slate-700 dark:text-slate-200 font-bold rounded-xl shadow hover:bg-slate-300 dark:hover:bg-slate-600 transition">
                Reset
              </button>
            </div>
          </div>

          <!-- Blocks to Code Split Area -->
          <div v-if="activeStep.interactiveType === 'blocks_to_code'" class="flex-[1.5] relative flex flex-col lg:flex-row bg-white dark:bg-[#1e1e1e]">
            <div class="flex-1 flex flex-col border-r dark:border-slate-700">
               <div ref="blocklyDiv" class="flex-1 blockly-custom-theme min-h-[200px]"></div>
            </div>
            <div class="flex-1 bg-slate-950 p-6 flex flex-col">
               <h3 class="text-slate-400 font-mono text-sm mb-4 border-b border-slate-800 pb-2">Generated Code (C++ / JS syntax)</h3>
               <pre class="text-teal-400 font-mono text-lg whitespace-pre-wrap flex-1 overflow-auto">{{ generatedCode }}</pre>
               <button @click="runUserCode" :disabled="engineState?.status === 'RUNNING'" class="w-full py-3 bg-green-500 text-white font-black rounded-xl shadow-lg hover:bg-green-400 active:scale-95 transition mt-4">
                 ▶ Execute Code
               </button>
            </div>
          </div>
          
        </div>

      </div>

      <!-- Bottom Controls -->
      <div class="mt-8 flex justify-between items-center w-full mt-auto shrink-0 z-20 pb-4">
        <button @click="prevStep" :disabled="currentStep === 0"
          class="px-6 py-3 rounded-xl font-bold transition flex items-center gap-2 bg-slate-200 text-slate-800 hover:bg-slate-300 disabled:opacity-30 dark:bg-slate-800 dark:text-slate-200 dark:hover:bg-slate-700">
          <span>&larr;</span> Back
        </button>
        
        <div class="flex-1"></div>
        
        <!-- Feedback indicator -->
        <div v-if="showFeedback" class="absolute left-1/2 -translate-x-1/2 -mt-16 bg-white dark:bg-slate-800 px-6 py-3 rounded-full shadow-2xl font-black text-lg animate-bounce border-4" :class="isCorrect ? 'text-green-600 border-green-500' : 'text-red-600 border-red-500'">
          {{ isCorrect ? 'Awesome Job! ✅' : 'Try Again! ❌' }}
        </div>

        <button v-if="currentStep < steps.length - 1" @click="nextStep" :disabled="!canProceed"
          class="px-8 py-3 rounded-xl font-black text-white transition flex items-center gap-2 disabled:opacity-50 disabled:grayscale"
          :class="canProceed ? 'bg-blue-500 hover:bg-blue-400 shadow-lg shadow-blue-500/30 active:translate-y-1' : 'bg-slate-400'">
          Next Step <span>&rarr;</span>
        </button>
        
        <button v-else @click="finishLesson" :disabled="finishing || !canProceed"
          class="px-8 py-3 rounded-xl font-black text-white transition flex items-center gap-2 bg-green-500 hover:bg-green-400 shadow-lg shadow-green-500/30 active:translate-y-1 disabled:opacity-50">
          <span v-if="finishing">Saving...</span>
          <span v-else>Finish Lesson ✅</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch, nextTick, onBeforeUnmount } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'
import confetti from 'canvas-confetti'

// Blockly & Engine
import * as Blockly from 'blockly/core'
import 'blockly/blocks'
import * as En from 'blockly/msg/en'
import { defineBlocks } from '../coding-engine/blocks'
import { BlockParser } from '../coding-engine/BlockParser'
import { ExecutionEngine } from '../coding-engine/ExecutionEngine'
import type { World, ExecutionState } from '../coding-engine/types'

Blockly.setLocale(En)

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()
const theme = computed(() => auth.theme)

const lesson = ref<any>(null)
const loading = ref(true)
const finishing = ref(false)

const steps = computed(() => {
  if (!lesson.value || !lesson.value.content) return []
  try {
    return typeof lesson.value.content === 'string' ? JSON.parse(lesson.value.content) : lesson.value.content
  } catch(e) {
    return []
  }
})

const currentStep = ref(0)
const activeStep = computed(() => steps.value[currentStep.value] || {})

const currentBadge = computed(() => {
  if (showFeedback.value) return 'CHECK'
  if (activeStep.value.badge) return activeStep.value.badge
  if (activeStep.value.type === 'text') return 'LEARN'
  if (activeStep.value.interactiveType === 'see') return 'SEE'
  if (activeStep.value.interactiveType === 'think') return 'THINK'
  if (activeStep.value.interactiveType === 'try' || activeStep.value.interactiveType === 'blocks_to_code') return 'TRY'
  return 'LEARN'
})

const activeStepBadgeClass = computed(() => {
  const b = currentBadge.value
  if (b === 'LEARN') return 'bg-blue-100 text-blue-700 dark:bg-blue-900/60 dark:text-blue-300'
  if (b === 'SEE') return 'bg-purple-100 text-purple-700 dark:bg-purple-900/60 dark:text-purple-300'
  if (b === 'THINK') return 'bg-amber-100 text-amber-700 dark:bg-amber-900/60 dark:text-amber-300'
  if (b === 'TRY') return 'bg-emerald-100 text-emerald-700 dark:bg-emerald-900/60 dark:text-emerald-300'
  if (b === 'CHECK') return 'bg-green-500 text-white animate-pulse'
  return 'bg-slate-200 text-slate-700 dark:bg-slate-700 dark:text-slate-300'
})

// Interaction States
const isCorrect = ref(false)
const answeredIndex = ref(-1)
const showFeedback = ref(false)
const userThinkAnswer = ref<number | null>(null)
const userTryCommands = ref<any[] | null>(null)

// Blockly & Engine States
const blocklyDiv = ref<HTMLElement | null>(null)
let workspace: Blockly.WorkspaceSvg | null = null
const world = ref<World | null>(null)
let engine: ExecutionEngine | null = null
let runTimer: ReturnType<typeof setTimeout> | null = null
const engineState = ref<ExecutionState | null>(null)
const generatedCode = ref('')

const canProceed = computed(() => {
  if (activeStep.value.type === 'text') return true
  return isCorrect.value
})

const triggerFeedback = (correct: boolean) => {
  isCorrect.value = correct
  showFeedback.value = true
  setTimeout(() => showFeedback.value = false, 2500)
}

const handleAnswer = (idx: number) => {
  answeredIndex.value = idx
  userThinkAnswer.value = idx
  triggerFeedback(idx === activeStep.value.correct)
}

// Engine Utils
const getRotation = (dir: string | undefined) => {
  if (!dir) return 'rotate(0deg)'
  if (theme.value === 'teen') {
    switch (dir) {
      case 'NORTH': return 'rotate(0deg)'
      case 'SOUTH': return 'rotate(180deg)'
      case 'EAST': return 'rotate(90deg)'
      case 'WEST': return 'rotate(-90deg)'
      default: return 'rotate(0deg)'
    }
  } else {
    switch (dir) {
      case 'NORTH': return 'rotate(-90deg)'
      case 'SOUTH': return 'rotate(90deg)'
      case 'EAST': return 'rotate(0deg)'
      case 'WEST': return 'scaleX(-1)'
      default: return 'rotate(0deg)'
    }
  }
}

const setupEngineAndBlockly = () => {
  if (workspace) {
    workspace.dispose()
    workspace = null
  }
  
  if (activeStep.value.world) {
    world.value = JSON.parse(JSON.stringify(activeStep.value.world))
    engine = new ExecutionEngine(world.value!)
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  }

  if ((activeStep.value.interactiveType === 'try' || activeStep.value.interactiveType === 'blocks_to_code') && blocklyDiv.value) {
    defineBlocks()
    
    // Build toolbox based on allowed blocks
    const allowed = activeStep.value.allowedBlocks || ['codekid_move']
    let toolboxXml = `<xml xmlns="https://developers.google.com/blockly/xml" id="toolbox" style="display: none"><category name="Blocks" colour="230">`
    allowed.forEach((b: string) => {
      toolboxXml += `<block type="${b}"></block>`
    })
    toolboxXml += `</category></xml>`

    workspace = Blockly.inject(blocklyDiv.value, {
      toolbox: toolboxXml,
      grid: { spacing: 20, length: 3, colour: '#ccc', snap: true },
      trashcan: true,
      move: { scrollbars: true, drag: true, wheel: false },
    })

    if (activeStep.value.initialBlocks) {
       Blockly.serialization.workspaces.load(Blockly.Xml.textToDom(activeStep.value.initialBlocks), workspace)
    }

    if (activeStep.value.interactiveType === 'blocks_to_code') {
      workspace.addChangeListener(() => {
         updateGeneratedCode()
      })
      updateGeneratedCode()
    }
  }
}

const updateGeneratedCode = () => {
  if (!workspace) return
  const commands = BlockParser.parseWorkspace(workspace)
  
  // Very simplistic pseudo-code generator for teen "blocks to code" lesson
  let code = ""
  let indent = 0
  const addCode = (line: string) => { code += "  ".repeat(indent) + line + "\n" }
  
  const gen = (cmds: any[]) => {
    cmds.forEach(c => {
      if (c.type === 'MOVE') addCode("move();")
      if (c.type === 'TURN_LEFT') addCode("turnLeft();")
      if (c.type === 'TURN_RIGHT') addCode("turnRight();")
      if (c.type === 'REPEAT') {
        addCode(`for (int i = 0; i < ${c.times}; i++) {`)
        indent++
        gen(c.body)
        indent--
        addCode(`}`)
      }
      if (c.type === 'IF_CLEAR') {
        addCode(`if (pathIsClear()) {`)
        indent++
        gen(c.body)
        indent--
        addCode(`}`)
      }
    })
  }
  gen(commands)
  generatedCode.value = code || "// Drag blocks to see code!"
}

const resetEngine = () => {
  if (runTimer) {
    clearTimeout(runTimer)
    runTimer = null
  }
  if (engine) {
    engine.reset()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  }
}

const runAutoDemo = () => {
  if (!engine) return
  resetEngine()
  
  // The predefined commands from JSON
  engine.loadProgram(activeStep.value.commands || [])
  
  const step = () => {
    engine!.step()
    engineState.value = JSON.parse(JSON.stringify(engine!.currentState))
    if (engineState.value.status === 'RUNNING') {
      runTimer = setTimeout(step, 400)
    } else {
      runTimer = null
      triggerFeedback(engineState.value.status === 'SUCCESS')
    }
  }
  step()
}

const runUserCode = () => {
  if (!workspace || !engine) return
  resetEngine()
  
  const commands = BlockParser.parseWorkspace(workspace)
  engine.loadProgram(commands)
  
  const step = () => {
    engine!.step()
    engineState.value = JSON.parse(JSON.stringify(engine!.currentState))
    
    if (engineState.value.status === 'RUNNING') {
      runTimer = setTimeout(step, 300)
    } else if (engineState.value.status === 'SUCCESS') {
      runTimer = null
      userTryCommands.value = commands
      triggerFeedback(true)
    } else {
      runTimer = null
      triggerFeedback(false)
    }
  }
  step()
}

// Watch step change to setup interactive
watch(currentStep, () => {
  if (runTimer) {
    clearTimeout(runTimer)
    runTimer = null
  }
  isCorrect.value = false
  answeredIndex.value = -1
  nextTick(() => {
    setupEngineAndBlockly()
  })
})

const nextStep = () => {
  if (canProceed.value && currentStep.value < steps.value.length - 1) {
    currentStep.value++
  }
}

const prevStep = () => {
  if (currentStep.value > 0) {
    currentStep.value--
    isCorrect.value = true // Previously solved
  }
}

const finishLesson = async () => {
  if (finishing.value) return
  finishing.value = true
  confetti({ particleCount: 150, spread: 80, origin: { y: 0.6 } })
  
  if (!userTryCommands.value && workspace) {
    try {
      userTryCommands.value = BlockParser.parseWorkspace(workspace)
    } catch {}
  }

  try {
    await api.post(`/lessons/${lesson.value.id}/complete`, {
      think_answer: userThinkAnswer.value,
      try_commands: userTryCommands.value
    })
    setTimeout(() => {
      router.push('/learn')
    }, 2000)
  } catch(e) {
    console.error(e)
    finishing.value = false
  }
}

onMounted(async () => {
  try {
    const { data } = await api.get(`/lessons/${route.params.lessonId}`)
    lesson.value = data
    nextTick(() => {
      setupEngineAndBlockly()
    })
  } catch(e) {
    console.error(e)
  } finally {
    loading.value = false
  }
})

onBeforeUnmount(() => {
  if (runTimer) clearTimeout(runTimer)
  if (workspace) workspace.dispose()
})
</script>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.4s ease-out forwards;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
