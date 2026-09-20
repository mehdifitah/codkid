<template>
  <div class="h-full flex flex-col overflow-hidden relative transition-colors duration-500" :class="theme === 'kids' ? 'bg-amber-50' : 'bg-slate-950'">
    
    <!-- Header -->
    <header :class="[
      'shrink-0 h-16 flex items-center justify-between px-4 z-20 pt-safe relative transition-all duration-500',
      theme === 'kids' ? 'bg-white/90 backdrop-blur-md shadow-sm border-b-4 border-amber-100' : 'bg-slate-900/90 backdrop-blur-md border-b border-slate-800'
    ]">
      <button @click="router.back()" :class="[
        'font-bold text-sm flex items-center px-3 py-1.5 rounded-full transition-colors',
        theme === 'kids' ? 'text-amber-600 bg-amber-50 hover:bg-amber-100' : 'text-slate-300 bg-slate-800 hover:bg-slate-700 hover:text-white'
      ]">
        <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M15 19l-7-7 7-7"></path></svg>
        Back
      </button>
      
      <div :class="[
        'font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',
        theme === 'kids' ? 'text-amber-800' : 'text-slate-100'
      ]">
        {{ project?.title || 'Project Editor' }}
      </div>
      
      <button @click="saveProject" :disabled="saving" :class="[
        'font-bold text-sm px-3 py-1.5 rounded-full transition-colors flex items-center',
        theme === 'kids' ? 'text-white bg-green-500 hover:bg-green-600' : 'text-white bg-teal-600 hover:bg-teal-500'
      ]">
        {{ saving ? 'Saving...' : 'Save' }}
      </button>
    </header>

    <div class="flex-1 flex flex-col overflow-hidden relative z-10">
      
      <!-- Top: Execution Area (Free Grid) -->
      <div :class="[
        'flex flex-col items-center justify-center py-6 shrink-0 shadow-inner relative transition-all duration-500',
        theme === 'kids' ? 'bg-gradient-to-b from-amber-100 to-amber-50 border-b-[6px] border-amber-200' : 'bg-slate-950 border-b border-slate-800'
      ]">
        <!-- Render Grid -->
        <div 
          :class="[
            'grid shadow-xl relative mx-auto transition-all',
            theme === 'kids' ? 'gap-1.5 bg-white p-3 rounded-3xl border-4 border-amber-200 shadow-amber-900/10' : 'gap-[1px] bg-slate-800 p-[1px] rounded-2xl border border-slate-700 shadow-black/50 overflow-hidden'
          ]"
          :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }"
        >
           <div v-for="y in world.height" :key="'row'+y" class="contents">
             <div v-for="x in world.width" :key="`cell-${x-1}-${y-1}`" 
                  :class="[
                    'flex items-center justify-center text-2xl relative transition-colors duration-300',
                    theme === 'kids' ? 'w-10 h-10 sm:w-14 sm:h-14 rounded-xl' : 'w-10 h-10 sm:w-14 sm:h-14',
                    (theme === 'kids' ? 'bg-amber-50 border-b-4 border-amber-100' : 'bg-slate-900/50')
                  ]">
                  <!-- Player -->
                  <div v-if="engineState.position.x === x-1 && engineState.position.y === y-1"
                       class="absolute transition-transform duration-300 z-10 drop-shadow-lg"
                       :style="{ transform: getRotation(engineState.direction) }">
                    <span v-if="theme === 'kids'">🎨</span>
                    <span v-else class="text-teal-400 text-3xl">▲</span>
                  </div>
             </div>
           </div>
        </div>
      </div>

      <!-- Bottom: Blockly Workspace -->
      <div :class="['flex-1 relative z-0', theme === 'kids' ? 'bg-white' : 'bg-[#1e1e1e]']">
        <div ref="blocklyDiv" class="absolute inset-0 blockly-custom-theme"></div>
      </div>

    </div>

    <!-- Sticky Bottom Controls -->
    <div :class="[
      'px-4 py-4 shrink-0 z-20 pb-safe transition-colors duration-500 relative',
      theme === 'kids' ? 'bg-white border-t-4 border-slate-100 shadow-[0_-15px_30px_-15px_rgba(0,0,0,0.1)]' : 'bg-slate-950 border-t border-slate-800 shadow-[0_-15px_30px_-15px_rgba(0,0,0,0.5)]'
    ]">
      <div class="flex space-x-4">
        <button @click="handleRun" :disabled="status === 'RUNNING'" :class="[
          'flex-1 flex items-center justify-center transition-all disabled:opacity-50 disabled:cursor-not-allowed group',
          theme === 'kids' 
            ? 'bg-amber-500 text-white py-4 rounded-3xl font-black text-xl shadow-[0_6px_0_rgb(217,119,6)] hover:shadow-[0_2px_0_rgb(217,119,6)] hover:translate-y-1 active:shadow-none active:translate-y-1.5' 
            : 'bg-teal-600 hover:bg-teal-500 text-white py-3.5 rounded-xl font-bold text-sm shadow-[0_0_15px_rgba(20,184,166,0.3)] hover:shadow-[0_0_20px_rgba(20,184,166,0.5)] border border-teal-500'
        ]">
          <span :class="['mr-2 transition-transform group-hover:scale-125', theme === 'kids' ? 'text-2xl' : 'text-lg']">▶</span>
          Execute
        </button>
        <button @click="handleReset" :class="[
          'flex-1 flex items-center justify-center transition-all disabled:opacity-50 disabled:cursor-not-allowed group',
          theme === 'kids' 
            ? 'bg-gray-200 text-gray-500 py-4 rounded-3xl font-black text-xl shadow-[0_6px_0_rgb(209,213,219)] hover:shadow-[0_2px_0_rgb(209,213,219)] hover:translate-y-1 active:shadow-none active:translate-y-1.5' 
            : 'bg-slate-800 hover:bg-slate-700 text-slate-200 py-3.5 rounded-xl font-bold text-sm shadow-md border border-slate-700'
        ]">
          Stop & Reset
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed, onBeforeUnmount } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import * as Blockly from 'blockly/core'
import 'blockly/blocks'
import * as En from 'blockly/msg/en'
import { defineBlocks } from '../coding-engine/blocks'
import { BlockParser } from '../coding-engine/BlockParser'
import { ExecutionEngine } from '../coding-engine/ExecutionEngine'
import type { World, ExecutionState } from '../coding-engine/types'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'

Blockly.setLocale(En)

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()
const theme = computed(() => auth.theme)

const blocklyDiv = ref<HTMLElement | null>(null)
let workspace: Blockly.WorkspaceSvg | null = null

const project = ref<any>(null)
const saving = ref(false)

// Free Play Grid
const world = ref<World>({
  width: 6, height: 5,
  playerStart: { x: 0, y: 0 },
  playerStartDirection: 'SOUTH',
  target: { x: -1, y: -1 }, // No specific target
  obstacles: []
})
let engine = new ExecutionEngine(world.value)
const engineState = ref<ExecutionState>(JSON.parse(JSON.stringify(engine.currentState)))
const status = computed(() => engineState.value.status)

const getRotation = (dir: string) => {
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

onMounted(async () => {
  defineBlocks()

  if (blocklyDiv.value) {
    workspace = Blockly.inject(blocklyDiv.value, {
      toolbox: `
        <xml xmlns="https://developers.google.com/blockly/xml" id="toolbox" style="display: none">
          <category name="Movement" colour="230">
            <block type="codekid_move"></block>
            <block type="codekid_turn">
              <field name="DIRECTION">LEFT</field>
            </block>
            <block type="codekid_turn">
              <field name="DIRECTION">RIGHT</field>
            </block>
          </category>
          <category name="Logic" colour="120">
            <block type="codekid_repeat"></block>
            <block type="codekid_if"></block>
          </category>
        </xml>
      `,
      grid: { spacing: 20, length: 3, colour: '#ccc', snap: true },
      trashcan: true,
      move: { scrollbars: true, drag: true, wheel: false },
    })
  }

  try {
    const { data } = await api.get(`/projects/${route.params.id}`)
    project.value = data
    if (data.blocks_data && data.blocks_data !== '{}' && workspace) {
      const json = JSON.parse(data.blocks_data)
      Blockly.serialization.workspaces.load(json, workspace)
    }
  } catch (e) {
    console.error(e)
  }
})

onBeforeUnmount(() => {
  if (workspace) workspace.dispose()
})

const handleRun = async () => {
  if (!workspace) return
  handleReset()
  
  const commands = BlockParser.parseWorkspace(workspace)
  engine.loadProgram(commands)
  
  const executeNext = () => {
    engine.step()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
    
    if (engineState.value.status === 'RUNNING') {
      setTimeout(executeNext, 300)
    }
  }
  executeNext()
}

const handleReset = () => {
  engine.reset()
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}

const saveProject = async () => {
  if (!workspace || !project.value) return
  saving.value = true
  try {
    const json = Blockly.serialization.workspaces.save(workspace)
    await api.put(`/projects/${project.value.id}`, {
      blocks_data: JSON.stringify(json)
    })
  } catch (e) {
    console.error("Save failed", e)
  }
  saving.value = false
}
</script>

<style>
.blocklyToolboxDiv {
  background-color: #f8fafc !important;
  border-right: 1px solid #e2e8f0;
}
</style>
