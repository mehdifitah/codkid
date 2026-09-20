<template>
  <div :class="[
    'min-h-[calc(100vh-4rem)] flex flex-col',
    theme === 'kids' ? 'bg-sky-50' : 'bg-slate-900 text-slate-100'
  ]">
    <div v-if="loading" class="flex-1 flex items-center justify-center">
      <div class="w-12 h-12 border-4 border-blue-500 border-t-transparent rounded-full animate-spin"></div>
    </div>
    <div v-else-if="lesson" class="flex-1 flex flex-col max-w-4xl mx-auto w-full px-4 md:px-8 py-8">
      
      <!-- Top Navigation & Progress -->
      <div class="flex items-center justify-between mb-8">
        <RouterLink to="/learn" class="p-2 bg-slate-200 dark:bg-slate-800 rounded-full hover:bg-slate-300 dark:hover:bg-slate-700 transition">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path></svg>
        </RouterLink>
        <div class="flex-1 px-8">
          <div class="h-3 w-full bg-slate-200 dark:bg-slate-800 rounded-full overflow-hidden">
            <div class="h-full bg-blue-500 transition-all duration-500" :style="{ width: ((currentStep + 1) / steps.length) * 100 + '%' }"></div>
          </div>
          <div class="text-center mt-2 text-xs font-bold opacity-60 uppercase tracking-widest">
            Step {{ currentStep + 1 }} of {{ steps.length }}
          </div>
        </div>
        <div class="w-10"></div> <!-- Spacer -->
      </div>

      <!-- Main Content Card -->
      <div :class="[
        'flex-1 rounded-3xl p-6 md:p-10 shadow-xl border-b-[6px] flex flex-col relative overflow-hidden transition-all duration-300',
        theme === 'kids' ? 'bg-white border-blue-100' : 'bg-slate-800 border-slate-700'
      ]">
        
        <!-- TEXT STEP -->
        <div v-if="activeStep.type === 'text' || activeStep.type === 'example'" class="flex-1 flex flex-col items-center justify-center text-center max-w-2xl mx-auto w-full animate-fade-in">
          <div v-if="activeStep.type === 'example'" class="text-6xl mb-6">👀</div>
          <div v-else class="text-6xl mb-6">💡</div>
          <h2 :class="['text-3xl md:text-4xl font-black mb-6', theme === 'kids' ? 'text-slate-800' : 'text-slate-100']">
            {{ activeStep.title }}
          </h2>
          <p :class="['text-lg md:text-xl font-medium leading-relaxed', theme === 'kids' ? 'text-slate-600' : 'text-slate-300']">
            {{ activeStep.body }}
          </p>
        </div>

        <!-- MULTIPLE CHOICE -->
        <div v-else-if="activeStep.interactiveType === 'multiple_choice'" class="flex-1 flex flex-col w-full animate-fade-in">
          <h3 class="text-2xl font-black mb-8 text-center">{{ activeStep.question }}</h3>
          <div class="space-y-3 max-w-lg mx-auto w-full">
            <button v-for="(opt, idx) in activeStep.options" :key="idx"
              @click="handleAnswer(idx)"
              :class="[
                'w-full p-4 rounded-xl font-bold text-left text-lg transition border-2 flex items-center justify-between',
                theme === 'kids' ? 'bg-slate-50 hover:bg-blue-50 border-slate-200 hover:border-blue-300 text-slate-700' : 'bg-slate-900 hover:bg-slate-700 border-slate-700 hover:border-slate-500 text-slate-200',
                answeredIndex === idx && isCorrect ? 'bg-green-100 border-green-500 text-green-700' : '',
                answeredIndex === idx && !isCorrect ? 'bg-red-100 border-red-500 text-red-700' : ''
              ]">
              {{ opt }}
              <span v-if="answeredIndex === idx">{{ isCorrect ? '✅' : '❌' }}</span>
            </button>
          </div>
        </div>

        <!-- TRUE / FALSE -->
        <div v-else-if="activeStep.interactiveType === 'true_false'" class="flex-1 flex flex-col items-center justify-center w-full animate-fade-in">
          <h3 class="text-2xl md:text-3xl font-black mb-10 text-center max-w-xl">{{ activeStep.question }}</h3>
          <div class="flex gap-6 w-full max-w-sm">
            <button @click="handleAnswer(activeStep.correct === true)"
              class="flex-1 py-8 rounded-2xl bg-green-500 hover:bg-green-400 text-white font-black text-2xl shadow-lg border-b-4 border-green-700 active:translate-y-1 active:border-b-0 transition">
              TRUE
            </button>
            <button @click="handleAnswer(activeStep.correct === false)"
              class="flex-1 py-8 rounded-2xl bg-red-500 hover:bg-red-400 text-white font-black text-2xl shadow-lg border-b-4 border-red-700 active:translate-y-1 active:border-b-0 transition">
              FALSE
            </button>
          </div>
        </div>

        <!-- INSTRUCTION ORDERING -->
        <div v-else-if="activeStep.interactiveType === 'instruction_ordering'" class="flex-1 flex flex-col w-full animate-fade-in">
          <h3 class="text-xl md:text-2xl font-black mb-2 text-center">{{ activeStep.question }}</h3>
          <p class="text-center text-sm font-bold opacity-60 mb-6">Click items below to build your answer in order</p>
          
          <div class="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-3xl mx-auto w-full">
            <div>
              <h4 class="font-bold mb-3 text-slate-500 text-center uppercase text-sm">Options</h4>
              <div class="space-y-2">
                <button v-for="(opt, idx) in activeStep.options" :key="'opt'+idx"
                  v-show="!orderingSelection.includes(idx)"
                  @click="orderingSelection.push(idx); checkOrdering()"
                  class="w-full p-4 rounded-xl bg-blue-500 hover:bg-blue-400 text-white font-bold shadow transition border-b-4 border-blue-700 active:translate-y-1 active:border-b-0">
                  {{ opt }}
                </button>
              </div>
            </div>
            <div>
              <h4 class="font-bold mb-3 text-slate-500 text-center uppercase text-sm">Your Answer</h4>
              <div class="min-h-[200px] border-2 border-dashed border-slate-300 dark:border-slate-600 rounded-2xl p-2 space-y-2">
                <button v-for="(sIdx, i) in orderingSelection" :key="'sel'+i"
                  @click="orderingSelection.splice(i, 1); isCorrect = false"
                  class="w-full p-4 rounded-xl bg-green-500 hover:bg-red-500 text-white font-bold shadow transition border-b-4 border-green-700 active:translate-y-1 active:border-b-0 group flex justify-between">
                  <span>{{ i+1 }}. {{ activeStep.options[sIdx] }}</span>
                  <span class="opacity-0 group-hover:opacity-100">Remove</span>
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- VARIABLE DEMO -->
        <div v-else-if="activeStep.interactiveType === 'variable_demo'" class="flex-1 flex flex-col items-center justify-center w-full animate-fade-in">
          <h3 class="text-2xl font-black mb-8">{{ activeStep.variable }}</h3>
          <div class="text-8xl font-black mb-8 p-10 bg-slate-100 dark:bg-slate-900 rounded-[3rem] shadow-inner border-4 border-slate-200 dark:border-slate-800 tabular-nums">
            {{ variableValue }}
          </div>
          <button @click="incrementVariable" v-if="!isCorrect"
            class="px-8 py-4 bg-orange-500 hover:bg-orange-400 text-white text-xl font-black rounded-2xl shadow-lg border-b-4 border-orange-700 active:translate-y-1 active:border-b-0 transition">
            Collect / Add {{ activeStep.change }}
          </button>
          <div v-else class="text-green-500 font-black text-2xl animate-bounce">Got it!</div>
        </div>

        <!-- PREDICT OUTPUT -->
        <div v-else-if="activeStep.interactiveType === 'predict_output'" class="flex-1 flex flex-col w-full animate-fade-in">
          <h3 class="text-2xl font-black mb-6 text-center">{{ activeStep.question }}</h3>
          <div class="bg-slate-900 text-green-400 font-mono p-6 rounded-2xl mb-8 max-w-lg mx-auto w-full shadow-inner text-sm md:text-base whitespace-pre-wrap">
            {{ activeStep.code }}
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 max-w-2xl mx-auto w-full">
            <button v-for="(opt, idx) in activeStep.options" :key="idx"
              @click="handleAnswer(idx)"
              :class="['p-4 rounded-xl font-bold border-2 transition', 
                theme === 'kids' ? 'bg-white border-slate-200 hover:border-blue-400 text-slate-700' : 'bg-slate-800 border-slate-700 hover:border-slate-500 text-slate-200',
                answeredIndex === idx && isCorrect ? 'bg-green-100 border-green-500 text-green-700' : '',
                answeredIndex === idx && !isCorrect ? 'bg-red-100 border-red-500 text-red-700' : ''
              ]">
              {{ opt }}
              <span v-if="answeredIndex === idx" class="ml-2">{{ isCorrect ? '✅' : '❌' }}</span>
            </button>
          </div>
        </div>

        <!-- CODE VISUALIZER / MINI BLOCKLY / MOVEMENT DEMO (Fallback generic UI for simplicity in phase 1) -->
        <div v-else-if="['code_visualizer', 'mini_blockly', 'movement_demo'].includes(activeStep.interactiveType)" class="flex-1 flex flex-col items-center justify-center w-full animate-fade-in">
          <div class="text-6xl mb-6">🧩</div>
          <h2 class="text-3xl font-black mb-4">Interactive Challenge</h2>
          <p class="text-lg mb-8 font-medium opacity-80 text-center max-w-md">
            {{ activeStep.goal || 'Follow the instructions and explore how it works!' }}
          </p>
          <div v-if="activeStep.code" class="bg-slate-900 text-green-400 font-mono p-4 rounded-xl mb-6 max-w-lg w-full text-center">
            {{ activeStep.code }}
          </div>
          <button @click="isCorrect = true"
            class="px-8 py-4 bg-blue-500 text-white font-black rounded-2xl shadow-lg hover:bg-blue-400 active:scale-95 transition">
            Mark as Understood
          </button>
        </div>

        <!-- GAME LINK -->
        <div v-else-if="activeStep.type === 'game_link'" class="flex-1 flex flex-col items-center justify-center w-full animate-fade-in">
          <div class="text-6xl mb-6">🎮</div>
          <h2 class="text-4xl font-black mb-4">{{ activeStep.title }}</h2>
          <p class="text-xl mb-10 opacity-80 text-center max-w-lg">{{ activeStep.body }}</p>
          <RouterLink :to="activeStep.game === 'lab' ? '/student/code-lab' : `/code-games/${activeStep.game}`"
            class="px-10 py-5 bg-gradient-to-r from-purple-500 to-indigo-500 text-white text-2xl font-black rounded-[2rem] shadow-xl hover:scale-105 active:scale-95 transition">
            Launch {{ activeStep.game === 'lab' ? 'Code Lab' : 'Game' }}
          </RouterLink>
        </div>

      </div>
      
      <!-- Bottom Controls -->
      <div class="mt-8 flex justify-between items-center">
        <button @click="prevStep" :disabled="currentStep === 0"
          class="px-6 py-3 rounded-xl font-bold transition flex items-center gap-2 bg-slate-200 text-slate-600 hover:bg-slate-300 disabled:opacity-30 dark:bg-slate-800 dark:text-slate-300 dark:hover:bg-slate-700">
          <span>←</span> Back
        </button>
        
        <div class="flex-1"></div>
        
        <!-- Feedback indicator -->
        <div v-if="showFeedback" class="absolute left-1/2 -translate-x-1/2 -mt-16 bg-white dark:bg-slate-800 px-6 py-3 rounded-full shadow-2xl font-black text-lg animate-bounce border-2" :class="isCorrect ? 'text-green-500 border-green-500' : 'text-red-500 border-red-500'">
          {{ isCorrect ? 'Great Job!' : 'Try Again!' }}
        </div>

        <button v-if="currentStep < steps.length - 1" @click="nextStep" :disabled="!canProceed"
          class="px-8 py-3 rounded-xl font-black text-white transition flex items-center gap-2 disabled:opacity-50 disabled:grayscale"
          :class="canProceed ? 'bg-blue-500 hover:bg-blue-400 shadow-lg shadow-blue-500/30 active:translate-y-1' : 'bg-slate-400'">
          Next Step <span>→</span>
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
import { ref, computed, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'
import confetti from 'canvas-confetti'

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

// Interactive states
const isCorrect = ref(false)
const answeredIndex = ref(-1)
const showFeedback = ref(false)
const orderingSelection = ref<number[]>([])
const variableValue = ref(0)

// Computed flag to allow Next
const canProceed = computed(() => {
  if (activeStep.value.type === 'text' || activeStep.value.type === 'example' || activeStep.value.type === 'game_link') return true
  return isCorrect.value
})

const triggerFeedback = (correct: boolean) => {
  isCorrect.value = correct
  showFeedback.value = true
  setTimeout(() => showFeedback.value = false, 2000)
}

const handleAnswer = (idx: number | boolean) => {
  if (typeof idx === 'number') {
    answeredIndex.value = idx
    triggerFeedback(idx === activeStep.value.correct)
  } else {
    // For true/false
    triggerFeedback(idx)
  }
}

const checkOrdering = () => {
  if (orderingSelection.value.length === activeStep.value.options.length) {
    const correct = activeStep.value.correctOrder
    const isWin = orderingSelection.value.every((val, idx) => val === correct[idx])
    triggerFeedback(isWin)
  }
}

const incrementVariable = () => {
  variableValue.value += activeStep.value.change
  if (variableValue.value === (activeStep.value.initial + activeStep.value.change)) {
    isCorrect.value = true
    triggerFeedback(true)
  }
}

// Reset interactive states when step changes
watch(currentStep, () => {
  isCorrect.value = false
  answeredIndex.value = -1
  orderingSelection.value = []
  variableValue.value = activeStep.value.initial || 0
})

const nextStep = () => {
  if (canProceed.value && currentStep.value < steps.value.length - 1) {
    currentStep.value++
  }
}

const prevStep = () => {
  if (currentStep.value > 0) {
    currentStep.value--
    // Automatically allow proceeding backward
    isCorrect.value = true 
  }
}

const finishLesson = async () => {
  if (finishing.value) return
  finishing.value = true
  confetti({ particleCount: 150, spread: 80, origin: { y: 0.6 } })
  
  try {
    await api.post(`/lessons/${lesson.value.id}/complete`)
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
    if (activeStep.value.interactiveType === 'variable_demo') {
      variableValue.value = activeStep.value.initial
    }
  } catch(e) {
    console.error(e)
  } finally {
    loading.value = false
  }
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
