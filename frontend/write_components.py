import os

lrContent = r"""<template>
  <div :class="[
    'p-2 rounded-lg border-2 mb-2',
    command.type === 'REPEAT' ? 'bg-orange-50 border-orange-200 dark:bg-orange-900/20 dark:border-orange-800' : 'bg-white border-slate-200 dark:bg-slate-800 dark:border-slate-700',
    isActive ? 'ring-2 ring-blue-500 shadow-md transform scale-[1.02] transition-all' : ''
  ]">
    
    <div class="flex justify-between items-center">
      <div class="flex items-center space-x-2">
        <span v-if="command.type === 'MOVE'" class="font-bold text-blue-600">MOVE ⬆️</span>
        <span v-if="command.type === 'TURN_LEFT'" class="font-bold text-purple-600">TURN LEFT ↩️</span>
        <span v-if="command.type === 'TURN_RIGHT'" class="font-bold text-purple-600">TURN RIGHT ↪️</span>
        <span v-if="command.type === 'REPEAT'" class="font-bold text-orange-600 flex items-center">
          REPEAT 🔄
          <input type="number" :value="command.times" @change="updateTimes" class="ml-2 w-12 text-center p-1 rounded border border-orange-300 text-sm font-black text-slate-800" min="1" max="10" />
          <span class="ml-1">TIMES</span>
        </span>
      </div>

      <!-- Iteration indicator for REPEAT -->
      <div v-if="command.type === 'REPEAT' && isActiveLoop" class="bg-orange-500 text-white text-xs font-black px-2 py-1 rounded-full animate-pulse">
        Loop {{ currentIteration }} / {{ command.times }}
      </div>

      <button @click="emit('remove')" class="text-slate-400 hover:text-red-500 transition">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
      </button>
    </div>

    <!-- Body for REPEAT -->
    <div v-if="command.type === 'REPEAT'" class="mt-3 ml-4 pl-4 border-l-4 border-orange-200 dark:border-orange-800">
      <div v-for="(child, index) in command.body" :key="child.id">
         <LoopRunnerCommandBlock 
           :command="child" 
           :activeId="activeId" 
           :loopIterations="loopIterations"
           @remove="emit('remove-from-body', command.id, index)"
           @update-times="(id, times) => emit('update-times', id, times)"
           @add-to-body="(parentId, type) => emit('add-to-body', parentId, type)"
           @remove-from-body="(parentId, idx) => emit('remove-from-body', parentId, idx)"
         />
      </div>

      <!-- Controls to add to body -->
      <div class="flex space-x-1 mt-2">
        <button @click="emit('add-to-body', command.id, 'MOVE')" class="px-2 py-1 bg-blue-100 text-blue-700 text-xs font-bold rounded hover:bg-blue-200 transition">+ MOVE</button>
        <button @click="emit('add-to-body', command.id, 'TURN_LEFT')" class="px-2 py-1 bg-purple-100 text-purple-700 text-xs font-bold rounded hover:bg-purple-200 transition">+ LEFT</button>
        <button @click="emit('add-to-body', command.id, 'TURN_RIGHT')" class="px-2 py-1 bg-purple-100 text-purple-700 text-xs font-bold rounded hover:bg-purple-200 transition">+ RIGHT</button>
      </div>
    </div>
  </div>
</template>

<script lang="ts">
export default {
  name: 'LoopRunnerCommandBlock'
}
</script>

<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps({
  command: { type: Object, required: true },
  activeId: { type: String, default: null },
  loopIterations: { type: Object, default: () => ({}) }
})

const emit = defineEmits(['remove', 'update-times', 'add-to-body', 'remove-from-body'])

const isActive = computed(() => props.command.id === props.activeId)
const isActiveLoop = computed(() => props.command.type === 'REPEAT' && props.loopIterations[props.command.id])
const currentIteration = computed(() => props.loopIterations[props.command.id] || 0)

const updateTimes = (e: any) => {
  const val = parseInt(e.target.value) || 1
  emit('update-times', props.command.id, val)
}
</script>
"""

igContent = r"""<template>
  <div :class="[
    'p-2 rounded-lg border-2 mb-2',
    isIfCommand ? 'bg-indigo-50 border-indigo-200 dark:bg-indigo-900/20 dark:border-indigo-800' : 'bg-white border-slate-200 dark:bg-slate-800 dark:border-slate-700',
    isActive ? 'ring-2 ring-blue-500 shadow-md transform scale-[1.02] transition-all' : ''
  ]">
    
    <div class="flex justify-between items-center">
      <div class="flex items-center space-x-2">
        <span v-if="command.type === 'MOVE'" class="font-bold text-blue-600">MOVE ⬆️</span>
        <span v-if="command.type === 'TURN_LEFT'" class="font-bold text-purple-600">TURN LEFT ↩️</span>
        <span v-if="command.type === 'TURN_RIGHT'" class="font-bold text-purple-600">TURN RIGHT ↪️</span>
        
        <span v-if="command.type === 'IF_CLEAR'" class="font-bold text-indigo-600 flex items-center">
          IF PATH CLEAR 🛣️
        </span>
        <span v-if="command.type === 'IF_GATE_OPEN'" class="font-bold text-indigo-600 flex items-center">
          IF GATE OPEN 🚪
        </span>
      </div>

      <!-- Condition Evaluation Indicator -->
      <div v-if="isIfCommand && hasBeenEvaluated" 
        :class="[
          'text-white text-xs font-black px-2 py-1 rounded-full animate-pulse',
          evaluatedConditions[command.id] ? 'bg-green-500' : 'bg-red-500'
        ]">
        {{ evaluatedConditions[command.id] ? 'TRUE' : 'FALSE' }}
      </div>

      <button @click="emit('remove')" class="text-slate-400 hover:text-red-500 transition">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
      </button>
    </div>

    <!-- Body for IF -->
    <div v-if="isIfCommand" class="mt-3 ml-4 pl-4 border-l-4 border-indigo-200 dark:border-indigo-800">
      <div v-for="(child, index) in command.body" :key="child.id">
         <IfGateCommandBlock 
           :command="child" 
           :activeId="activeId" 
           :evaluatedConditions="evaluatedConditions"
           @remove="emit('remove-from-body', command.id, index)"
           @add-to-body="(parentId, type) => emit('add-to-body', parentId, type)"
           @remove-from-body="(parentId, idx) => emit('remove-from-body', parentId, idx)"
         />
      </div>

      <!-- Controls to add to body -->
      <div class="flex space-x-1 mt-2">
        <button @click="emit('add-to-body', command.id, 'MOVE')" class="px-2 py-1 bg-blue-100 text-blue-700 text-xs font-bold rounded hover:bg-blue-200 transition">+ MOVE</button>
        <button @click="emit('add-to-body', command.id, 'TURN_LEFT')" class="px-2 py-1 bg-purple-100 text-purple-700 text-xs font-bold rounded hover:bg-purple-200 transition">+ LEFT</button>
        <button @click="emit('add-to-body', command.id, 'TURN_RIGHT')" class="px-2 py-1 bg-purple-100 text-purple-700 text-xs font-bold rounded hover:bg-purple-200 transition">+ RIGHT</button>
      </div>
    </div>
  </div>
</template>

<script lang="ts">
export default {
  name: 'IfGateCommandBlock'
}
</script>

<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps({
  command: { type: Object, required: true },
  activeId: { type: String, default: null },
  evaluatedConditions: { type: Object, default: () => ({}) }
})

const emit = defineEmits(['remove', 'add-to-body', 'remove-from-body'])

const isActive = computed(() => props.command.id === props.activeId)
const isIfCommand = computed(() => props.command.type === 'IF_CLEAR' || props.command.type === 'IF_GATE_OPEN')
const hasBeenEvaluated = computed(() => props.command.id in props.evaluatedConditions)

</script>
"""

with open("src/components/LoopRunnerCommandBlock.vue", "w", encoding="utf-8") as f:
    f.write(lrContent)

with open("src/components/IfGateCommandBlock.vue", "w", encoding="utf-8") as f:
    f.write(igContent)

