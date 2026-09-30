<template>
  <Teleport to="body">
    <div v-if="active" class="fixed inset-0 z-[100] pointer-events-none">
      
      <!-- Spotlight -->
      <div v-if="targetRect"
           class="absolute transition-all duration-500 ease-in-out border-4 border-yellow-400/50 rounded-xl"
           :style="{
             top: targetRect.top + 'px',
             left: targetRect.left + 'px',
             width: targetRect.width + 'px',
             height: targetRect.height + 'px',
             boxShadow: '0 0 0 9999px rgba(0,0,0,0.65)'
           }">
      </div>
      <!-- Fallback backdrop if no target -->
      <div v-else class="absolute inset-0 bg-black/65"></div>

      <!-- Tooltip -->
      <div class="absolute transition-all duration-500 ease-in-out pointer-events-auto p-4"
           :style="tooltipStyle">
        <div :class="[
           'p-5 sm:p-6 rounded-3xl shadow-2xl relative max-w-[320px] mx-auto',
           theme === 'kids' ? 'bg-white border-4 border-blue-500 text-slate-700' : 'bg-slate-900 border border-slate-700 text-slate-200'
         ]">
           <div :class="[
             'absolute -top-5 -left-5 w-10 h-10 sm:w-12 sm:h-12 rounded-full flex items-center justify-center text-xl sm:text-2xl animate-bounce shadow-lg',
             theme === 'kids' ? 'bg-yellow-400' : 'bg-indigo-600'
           ]">
             {{ theme === 'kids' ? '🤖' : '💡' }}
           </div>
           
           <h3 :class="[
             'font-black mb-2 text-lg sm:text-xl uppercase tracking-widest',
             theme === 'kids' ? 'text-blue-600' : 'text-indigo-400'
           ]">
             {{ currentStep?.title || 'Tutorial' }}
           </h3>
           
           <p class="font-bold text-base sm:text-lg leading-snug mb-4" v-html="currentStep?.message"></p>
           
           <div class="flex justify-end mt-4">
             <button v-if="currentStep?.action === 'next'" @click="next" :class="[
               'px-4 sm:px-6 py-2 sm:py-3 font-black text-white rounded-xl active:scale-95 transition-transform uppercase tracking-widest text-sm',
               theme === 'kids' ? 'bg-green-500 shadow-[0_4px_0_#15803d]' : 'bg-indigo-600 hover:bg-indigo-500'
             ]">
               {{ stepIndex === steps.length - 1 ? 'Finish' : 'Next' }}
             </button>
             <button v-else-if="currentStep?.action === 'finish'" @click="finish" :class="[
               'px-4 sm:px-6 py-2 sm:py-3 font-black text-white rounded-xl active:scale-95 transition-transform uppercase tracking-widest text-sm',
               theme === 'kids' ? 'bg-green-500 shadow-[0_4px_0_#15803d]' : 'bg-indigo-600 hover:bg-indigo-500'
             ]">
               Finish
             </button>
             
             <div v-else class="text-xs sm:text-sm font-bold uppercase tracking-widest animate-pulse flex items-center"
                  :class="theme === 'kids' ? 'text-orange-500' : 'text-indigo-400'">
               Waiting for you <span class="ml-2 loading-dots">...</span>
             </div>
           </div>
           
           <button @click="skip" class="absolute -top-3 -right-3 w-8 h-8 rounded-full bg-red-500 text-white font-black shadow flex items-center justify-center hover:scale-110 transition">
            ×
           </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted, onUnmounted, nextTick } from 'vue'
import { useAuthStore } from '../../stores/auth'

const props = defineProps<{
  active: boolean
  steps: Array<{
    target?: string
    title?: string
    message: string
    action: 'next' | 'wait' | 'finish'
    position?: 'top' | 'bottom' | 'center'
    triggerEvent?: string
  }>
}>()

const emit = defineEmits(['complete', 'skip'])

const auth = useAuthStore()
const theme = computed(() => auth.theme)

const stepIndex = ref(0)
const targetRect = ref<DOMRect | null>(null)

const currentStep = computed(() => props.steps[stepIndex.value])

const updateTarget = async () => {
  if (!props.active || !currentStep.value) return
  await nextTick()
  if (currentStep.value.target) {
    const el = document.querySelector(currentStep.value.target)
    if (el) {
      targetRect.value = el.getBoundingClientRect()
      // Optional: scroll into view
      el.scrollIntoView({ behavior: 'smooth', block: 'center' })
    } else {
      targetRect.value = null
    }
  } else {
    targetRect.value = null
  }
}

watch([() => props.active, stepIndex], updateTarget)

// Recalculate on resize/scroll
const handleUpdate = () => {
  if (props.active) updateTarget()
}

onMounted(() => {
  window.addEventListener('resize', handleUpdate)
  window.addEventListener('scroll', handleUpdate, true)
  // Global event listener for 'wait' triggers
  window.addEventListener('tutorial-trigger', (e: any) => {
    if (props.active && currentStep.value?.action === 'wait' && currentStep.value.triggerEvent === e.detail) {
      next()
    }
  })
})

onUnmounted(() => {
  window.removeEventListener('resize', handleUpdate)
  window.removeEventListener('scroll', handleUpdate, true)
})

const tooltipStyle = computed(() => {
  if (!targetRect.value || currentStep.value?.position === 'center') {
    return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%', padding: '0 16px', display: 'flex', justifyContent: 'center' }
  }
  const rect = targetRect.value
  const pos = currentStep.value?.position || 'bottom'
  
  if (pos === 'top') {
    let b = window.innerHeight - rect.top + 20
    if (b > window.innerHeight - 150) {
      return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%', padding: '0 16px', display: 'flex', justifyContent: 'center' }
    }
    return { bottom: `${b}px`, left: '0', width: '100%', display: 'flex', justifyContent: 'center', padding: '0 16px' }
  } else {
    let t = rect.bottom + 20
    if (t > window.innerHeight - 200) {
      return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%', padding: '0 16px', display: 'flex', justifyContent: 'center' }
    }
    return { top: `${t}px`, left: '0', width: '100%', display: 'flex', justifyContent: 'center', padding: '0 16px' }
  }
})

const next = () => {
  if (stepIndex.value < props.steps.length - 1) {
    stepIndex.value++
  } else {
    finish()
  }
}

const finish = () => {
  emit('complete')
  stepIndex.value = 0
}

const skip = () => {
  emit('skip')
  stepIndex.value = 0
}
</script>

<style scoped>
.loading-dots {
  display: inline-block;
  overflow: hidden;
  vertical-align: bottom;
  animation: dots 1.5s linear infinite;
  width: 0px;
}
@keyframes dots {
  0% { width: 0px; content: ''; }
  33% { width: 5px; content: '.'; }
  66% { width: 10px; content: '..'; }
  100% { width: 15px; content: '...'; }
}
</style>
