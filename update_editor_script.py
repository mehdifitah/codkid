import codecs

content = """<template>
  <div class="h-screen flex flex-col bg-slate-50 relative overflow-hidden" :class="{'bg-slate-950': theme === 'teen'}">
    <!-- Header -->
    <header :class="[
      'h-16 shrink-0 flex items-center justify-between px-4 sm:px-6 relative z-20 transition-colors',
      theme === 'kids' ? 'bg-white shadow-sm border-b-4 border-amber-200' : 'bg-slate-900 border-b border-slate-800'
    ]">
      <div class="flex items-center gap-4">
        <RouterLink to="/projects" :class="[
          'flex items-center justify-center w-10 h-10 rounded-full transition-colors',
          theme === 'kids' ? 'bg-amber-100 text-amber-700 hover:bg-amber-200' : 'bg-slate-800 text-slate-400 hover:text-white'
        ]">
          &larr;
        </RouterLink>
        <div v-if="project" class="flex flex-col">
          <input v-model="project.title" @change="saveProject" :class="[
            'font-black text-xl bg-transparent border-b-2 focus:outline-none w-64',
            theme === 'kids' ? 'text-slate-800 border-transparent focus:border-amber-400' : 'text-slate-200 border-transparent focus:border-teal-500'
          ]" />
          <span :class="['text-xs font-bold uppercase tracking-wider', theme === 'kids' ? 'text-amber-500' : 'text-teal-500']">
            {{ project.project_type || 'free' }}
          </span>
        </div>
      </div>
      
      <div class="flex items-center gap-3">
        <span v-if="saveMessage" class="text-green-500 font-bold mr-2 text-sm">{{ saveMessage }}</span>
        <span v-if="saveError" class="text-red-500 font-bold mr-2 text-sm">{{ saveError }}</span>
        <button @click="saveProject" :class="[
          'px-4 py-2 font-bold rounded-xl flex items-center gap-2 transition-transform active:scale-95 shadow-sm',
          theme === 'kids' ? 'bg-blue-500 text-white hover:bg-blue-600 border-b-4 border-blue-700' : 'bg-teal-600 text-white hover:bg-teal-500 border border-teal-500'
        ]">
          &#128190; Save
        </button>
      </div>
    </header>

    <!-- Main Editor Layout -->
    <div class="flex-1 flex flex-col lg:flex-row relative z-10 overflow-hidden">
      <!-- Right/Top: Output Preview -->
      <div :class="[
        'h-[40vh] lg:h-full lg:w-[45%] shrink-0 flex items-center justify-center p-4 relative',
        theme === 'kids' ? 'bg-gradient-to-b from-amber-100 to-amber-50 border-b-[6px] lg:border-b-0 lg:border-l-[6px] border-amber-200' : 'bg-slate-950 border-b lg:border-b-0 lg:border-l border-slate-800'
      ]">
        
        <!-- Scene Background (Story Mode) -->
        <div v-if="project?.project_type === 'story'" class="absolute inset-0 z-0 transition-colors duration-1000"
             :class="{
               'bg-blue-300': engineState.sceneBackground === 'day',
               'bg-indigo-900': engineState.sceneBackground === 'night',
               'bg-green-800': engineState.sceneBackground === 'forest',
               'bg-black': engineState.sceneBackground === 'space'
             }">
        </div>

        <!-- Render Grid -->
        <div 
          :class="[
            'grid shadow-xl relative mx-auto transition-all z-10',
            theme === 'kids' ? 'gap-1.5 bg-white/90 p-3 rounded-3xl border-4 border-amber-200 shadow-amber-900/10' : 'gap-[1px] bg-slate-800 p-[1px] rounded-2xl border border-slate-700 shadow-black/50 overflow-hidden'
          ]"
          :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }"
        >
          <!-- Drawing Canvas (Draw Mode) -->
          <svg v-if="project?.project_type === 'draw'" class="absolute inset-0 pointer-events-none z-20" style="width: 100%; height: 100%;">
            <line v-for="(line, idx) in engineState.drawnLines" :key="idx"
                  :x1="`${(line.x1 + 0.5) * (100 / world.width)}%`"
                  :y1="`${(line.y1 + 0.5) * (100 / world.height)}%`"
                  :x2="`${(line.x2 + 0.5) * (100 / world.width)}%`"
                  :y2="`${(line.y2 + 0.5) * (100 / world.height)}%`"
                  :stroke="line.color || '#3b82f6'" stroke-width="6" stroke-linecap="round" />
          </svg>

           <div v-for="y in world.height" :key="'row'+y" class="contents">
             <div v-for="x in world.width" :key="`cell-${x-1}-${y-1}`" 
                  @click="toggleCell(x-1, y-1, $event)"
                  :class="[
                    'flex items-center justify-center text-2xl relative transition-colors duration-300',
                    theme === 'kids' ? 'w-10 h-10 sm:w-14 sm:h-14 rounded-xl' : 'w-10 h-10 sm:w-14 sm:h-14',
                    (theme === 'kids' ? 'bg-amber-50 border-b-4 border-amber-100' : 'bg-slate-900/50'),
                    {'cursor-pointer hover:bg-amber-200': project?.project_type === 'maze'}
                  ]">
                  
                  <!-- Target Flag (Maze Mode) -->
                  <div v-if="world.target.x === x-1 && world.target.y === y-1" class="absolute inset-0 flex items-center justify-center text-3xl">
                    🏁
                  </div>

                  <!-- Obstacle (Maze Mode) -->
                  <div v-if="world.obstacles.find(o => o.x === x-1 && o.y === y-1)" class="absolute inset-0 bg-red-500 rounded-lg flex items-center justify-center opacity-80 border-2 border-red-700">
                    <span v-if="theme === 'kids'">🧱</span>
                  </div>

                  <!-- Player -->
                  <div v-if="engineState.position.x === x-1 && engineState.position.y === y-1"
                       class="absolute transition-transform duration-300 z-30 drop-shadow-lg"
                       :style="{ transform: getRotation(engineState.direction) }">
                    <span v-if="theme === 'kids'">🤖</span>
                    <span v-else class="text-teal-400 text-3xl">▲</span>

                    <!-- Speech Bubble (Story Mode) -->
                    <div v-if="project?.project_type === 'story' && engineState.speechMessage" 
                         class="absolute -top-14 left-1/2 -translate-x-1/2 bg-white text-slate-800 font-bold px-3 py-1.5 rounded-xl shadow-lg border-2 border-slate-200 text-sm whitespace-nowrap z-50">
                      {{ engineState.speechMessage }}
                      <div class="absolute -bottom-2 left-1/2 -translate-x-1/2 w-0 h-0 border-l-[6px] border-r-[6px] border-t-[8px] border-l-transparent border-r-transparent border-t-white"></div>
                    </div>
                  </div>
             </div>
           </div>
        </div>

        <!-- Story Mode Legend -->
        <div v-if="project?.project_type === 'maze'" class="absolute bottom-4 right-4 bg-white/80 p-2 rounded-xl text-xs font-bold text-slate-600 shadow border border-slate-200 z-40">
          Click to place wall<br>
          Shift+Click for flag<br>
          Ctrl+Click for robot
        </div>
      </div>

      <!-- Left/Bottom: Blockly Workspace -->
      <div :class="['flex-1 relative z-0 flex flex-col', theme === 'kids' ? 'bg-white' : 'bg-[#1e1e1e]']">
        <div ref="blocklyDiv" class="flex-1 blockly-custom-theme"></div>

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
    </div>

    <!-- First Time Guide -->
    <div v-if="showGuide" class="fixed inset-0 bg-black/60 z-[100] flex items-center justify-center p-4">
      <div class="bg-white rounded-3xl max-w-md w-full p-8 shadow-2xl relative">
        <h2 class="text-3xl font-black text-blue-600 mb-4">Welcome to Your Project!</h2>
        <ol class="space-y-3 text-lg font-bold text-slate-700 mb-8 list-decimal list-inside">
          <li>Drag blocks into the workspace.</li>
          <li>Connect the blocks together.</li>
          <li>Press <b>Execute</b> to run.</li>
          <li>Watch your project come alive!</li>
          <li>Fix your code if needed.</li>
          <li>Press <b>Save</b> to keep your work.</li>
        </ol>
        <button @click="showGuide = false" class="w-full py-4 bg-green-500 text-white font-black text-xl rounded-2xl border-b-[4px] border-green-700 hover:bg-green-400 active:border-b-0 active:translate-y-1 transition-all">
          Let's Go!
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed, onBeforeUnmount, nextTick } from 'vue'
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
const saveMessage = ref('')
const saveError = ref('')
const showGuide = ref(false)

// Project Grid
const world = ref<World>({
  width: 6, height: 5,
  playerStart: { x: 0, y: 0 },
  playerStartDirection: 'EAST',
  target: { x: -1, y: -1 },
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

// Generate toolbox based on project type
const getToolboxXml = (type: string) => {
  let xml = `<xml xmlns="https://developers.google.com/blockly/xml" id="toolbox" style="display: none">
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
      <block type="codekid_turn"><field name="DIRECTION">LEFT</field></block>
      <block type="codekid_turn"><field name="DIRECTION">RIGHT</field></block>
    </category>
    <category name="Logic" colour="120">
      <block type="codekid_repeat"></block>
      <block type="codekid_if"></block>
    </category>`
    
  if (type === 'draw' || type === 'free') {
    xml += `
    <category name="Drawing" colour="160">
      <block type="codekid_pen_down"></block>
      <block type="codekid_pen_up"></block>
    </category>`
  }
  
  if (type === 'story' || type === 'free') {
    xml += `
    <category name="Story" colour="290">
      <block type="codekid_say"></block>
      <block type="codekid_change_scene"></block>
    </category>`
  }
  
  xml += `</xml>`
  return xml
}

onMounted(async () => {
  defineBlocks()

  try {
    const { data } = await api.get(`/projects/${route.params.id}`)
    project.value = data
    
    // Parse custom maze world if we stored it in blocks_data (or we can just use empty)
    // Actually we will save the maze layout as a block comment or special variable in json?
    // For simplicity, we can serialize the world state inside blocks_data if we want, but let's stick to standard Blockly save for now.
    
    if (blocklyDiv.value) {
      workspace = Blockly.inject(blocklyDiv.value, {
        toolbox: getToolboxXml(project.value.project_type || 'free'),
        grid: { spacing: 20, length: 3, colour: '#ccc', snap: true },
        trashcan: true,
        move: { scrollbars: true, drag: true, wheel: false },
      })

      if (data.blocks_data && data.blocks_data !== '{}') {
        const json = JSON.parse(data.blocks_data)
        // If there's a custom world state injected in the json object:
        if (json.codekid_world) {
          world.value = json.codekid_world
          engine = new ExecutionEngine(world.value)
          engineState.value = JSON.parse(JSON.stringify(engine.currentState))
        }
        if (json.blocks) {
            Blockly.serialization.workspaces.load(json, workspace)
        } else {
            Blockly.serialization.workspaces.load(json, workspace) // fallback if old format
        }
      } else {
        // First time
        showGuide.value = true
      }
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
  handleReset() // Reset before run
  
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
  saveMessage.value = ''
  saveError.value = ''
  try {
    const json = Blockly.serialization.workspaces.save(workspace) as any
    // Also save custom world state if it's a maze!
    json.codekid_world = world.value

    await api.put(`/projects/${project.value.id}`, {
      title: project.value.title,
      blocks_data: JSON.stringify(json)
    })
    saveMessage.value = 'Project saved!'
    setTimeout(() => saveMessage.value = '', 3000)
  } catch (e) {
    saveError.value = 'Your project could not be saved.'
    setTimeout(() => saveError.value = '', 3000)
  }
}

// Map clicking
const toggleCell = (x: number, y: number, event: MouseEvent) => {
  if (project.value?.project_type !== 'maze') return
  
  handleReset()
  
  if (event.shiftKey) {
    world.value.target = { x, y }
  } else if (event.ctrlKey || event.metaKey) {
    world.value.playerStart = { x, y }
    engine = new ExecutionEngine(world.value)
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  } else {
    // Toggle obstacle
    const existingIdx = world.value.obstacles.findIndex(o => o.x === x && o.y === y)
    if (existingIdx >= 0) {
      world.value.obstacles.splice(existingIdx, 1)
    } else {
      world.value.obstacles.push({ x, y })
    }
  }
}
</script>

<style>
.blocklyToolboxDiv {
  background-color: #f8fafc !important;
  border-right: 1px solid #e2e8f0;
}
</style>
"""

with codecs.open('frontend/src/views/ProjectEditorView.vue', 'w', 'utf-8') as f:
    f.write(content)
print("Updated ProjectEditorView.vue!")
