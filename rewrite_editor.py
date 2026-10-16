import codecs

content = """<template>
  <div class="min-h-screen flex flex-col bg-slate-50 relative" :class="{'bg-slate-950': theme === 'teen'}">
    <!-- Header -->
    <header :class="[
      'h-auto min-h-[4rem] shrink-0 flex flex-wrap items-center justify-between px-2 py-2 sm:px-6 relative z-20 transition-colors',
      theme === 'kids' ? 'bg-white shadow-sm border-b-4 border-amber-200' : 'bg-slate-900 border-b border-slate-800'
    ]">
      <div class="flex items-center gap-2 sm:gap-4 mb-2 sm:mb-0">
        <RouterLink to="/projects" :class="[
          'flex items-center justify-center w-8 h-8 sm:w-10 sm:h-10 rounded-full transition-colors shrink-0',
          theme === 'kids' ? 'bg-amber-100 text-amber-700 hover:bg-amber-200' : 'bg-slate-800 text-slate-400 hover:text-white'
        ]">
          &larr;
        </RouterLink>
        <div v-if="project" class="flex flex-col">
          <input v-model="project.title" @change="saveProject" :class="[
            'font-black text-base sm:text-xl bg-transparent border-b-2 focus:outline-none w-32 sm:w-64 truncate',
            theme === 'kids' ? 'text-slate-800 border-transparent focus:border-amber-400' : 'text-slate-200 border-transparent focus:border-teal-500'
          ]" />
          <span :class="['text-[10px] sm:text-xs font-bold uppercase tracking-wider', theme === 'kids' ? 'text-amber-500' : 'text-teal-500']">
            {{ project.project_type || 'free' }}
          </span>
        </div>
      </div>
      
      <div class="flex items-center gap-2 shrink-0">
        <button @click="showGuide = true" :class="[
          'px-3 py-1.5 sm:px-4 sm:py-2 font-bold text-sm sm:text-base rounded-xl flex items-center gap-1 sm:gap-2 transition-transform active:scale-95 shadow-sm',
          theme === 'kids' ? 'bg-amber-400 text-amber-900 hover:bg-amber-300 border-b-4 border-amber-500' : 'bg-slate-700 text-white hover:bg-slate-600'
        ]">
          &#10068; <span class="hidden sm:inline">Help</span>
        </button>
        <span v-if="saveMessage" class="text-green-500 font-bold text-xs sm:text-sm hidden sm:inline">{{ saveMessage }}</span>
        <button @click="saveProject" :class="[
          'px-3 py-1.5 sm:px-4 sm:py-2 font-bold text-sm sm:text-base rounded-xl flex items-center gap-1 sm:gap-2 transition-transform active:scale-95 shadow-sm',
          theme === 'kids' ? 'bg-blue-500 text-white hover:bg-blue-600 border-b-4 border-blue-700' : 'bg-teal-600 text-white hover:bg-teal-500 border border-teal-500'
        ]">
          &#128190; <span class="hidden sm:inline">Save</span>
        </button>
      </div>
    </header>

    <!-- Main Editor Layout -->
    <div class="flex-1 flex flex-col lg:flex-row w-full mx-auto">
      
      <!-- Right/Top: Output Preview (Maze) -->
      <div :class="[
        'lg:w-[45%] lg:order-2 flex flex-col items-center p-2 sm:p-4 relative w-full shrink-0',
        theme === 'kids' ? 'bg-gradient-to-b from-amber-100 to-amber-50 border-b-[4px] lg:border-b-0 lg:border-l-[6px] border-amber-200' : 'bg-slate-950 border-b lg:border-b-0 lg:border-l border-slate-800'
      ]">
        
        <!-- Tool Selector for Maze -->
        <div v-if="project?.project_type === 'maze'" class="w-full flex justify-center z-40 mb-2 sm:mb-4">
          <div class="bg-white/90 p-1.5 sm:p-2 rounded-2xl shadow-lg border-2 border-slate-200 flex flex-wrap justify-center gap-1.5 sm:gap-2">
            <button @click="activeTool = 'start'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg sm:rounded-xl font-bold text-xs sm:text-sm', activeTool === 'start' ? 'bg-blue-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">&#129302; Start</button>
            <button @click="activeTool = 'goal'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg sm:rounded-xl font-bold text-xs sm:text-sm', activeTool === 'goal' ? 'bg-green-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">&#128681; Goal</button>
            <button @click="activeTool = 'wall'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg sm:rounded-xl font-bold text-xs sm:text-sm', activeTool === 'wall' ? 'bg-amber-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">&#129521; Wall</button>
            <button @click="activeTool = 'erase'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg sm:rounded-xl font-bold text-xs sm:text-sm', activeTool === 'erase' ? 'bg-red-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">&#129529; Erase</button>
          </div>
        </div>

        <!-- Feedback Banner -->
        <div v-if="status === 'OBSTACLE_COLLISION'" class="absolute top-20 z-50 bg-red-500 text-white px-4 py-2 sm:px-6 sm:py-3 rounded-2xl font-black text-sm sm:text-lg shadow-xl animate-bounce text-center mx-4">
          Oops! There's a wall there. Try another path.
        </div>
        <div v-if="status === 'OUT_OF_BOUNDS'" class="absolute top-20 z-50 bg-red-500 text-white px-4 py-2 sm:px-6 sm:py-3 rounded-2xl font-black text-sm sm:text-lg shadow-xl animate-bounce text-center mx-4">
          Oops! You fell off the map!
        </div>
        <div v-if="status === 'SUCCESS'" class="absolute top-20 z-50 bg-green-500 text-white px-4 py-2 sm:px-6 sm:py-3 rounded-2xl font-black text-sm sm:text-lg shadow-xl animate-bounce text-center mx-4">
          &#127881; You reached the goal!
        </div>

        <!-- Render Grid -->
        <div 
          :class="[
            'grid shadow-2xl relative mx-auto transition-all z-10 w-full max-w-[450px]',
            theme === 'kids' ? 'gap-1 sm:gap-2 bg-white/90 p-2 sm:p-4 rounded-xl sm:rounded-[2rem] border-[3px] sm:border-4 border-amber-200 shadow-amber-900/20' : 'gap-[1px] bg-slate-800 p-[1px] rounded-xl sm:rounded-2xl border border-slate-700 shadow-black/50 overflow-hidden'
          ]"
          :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }"
        >
           <div v-for="y in world.height" :key="'row'+y" class="contents">
             <div v-for="x in world.width" :key="`cell-${x-1}-${y-1}`" 
                  @click="toggleCell(x-1, y-1)"
                  :class="[
                    'flex items-center justify-center relative transition-colors duration-300 aspect-square w-full min-w-0 min-h-0',
                    theme === 'kids' ? 'rounded-md sm:rounded-xl bg-amber-50 border-b-2 sm:border-b-4 border-amber-100' : 'rounded-sm sm:rounded-lg bg-slate-900/50',
                    {'cursor-pointer hover:bg-amber-200': project?.project_type === 'maze'}
                  ]">
                  
                  <!-- Target Flag -->
                  <div v-if="world.target.x === x-1 && world.target.y === y-1" class="absolute inset-0 flex items-center justify-center text-2xl sm:text-4xl drop-shadow-md">
                    &#128681;
                  </div>
  
                  <!-- Obstacle -->
                  <div v-if="world.obstacles.find(o => o.x === x-1 && o.y === y-1)" class="absolute inset-0 bg-red-500 rounded-md sm:rounded-xl flex items-center justify-center border-2 sm:border-[3px] border-red-700">
                    <span v-if="theme === 'kids'" class="text-sm sm:text-2xl">&#129521;</span>
                  </div>

                  <!-- Player -->
                  <div v-if="engineState?.position.x === x-1 && engineState?.position.y === y-1"
                       class="absolute transition-all duration-300 z-30 drop-shadow-xl"
                       :style="{ transform: getRotation(engineState.direction) }">
                    <span v-if="theme === 'kids'" class="text-3xl sm:text-5xl filter drop-shadow-md block">&#129302;</span>
                    <span v-else class="text-teal-400 text-2xl sm:text-4xl block">\u25B2</span>
                  </div>
             </div>
           </div>
        </div>
      </div>

      <!-- Left/Bottom: Blockly Workspace -->
      <div :class="['flex-1 lg:order-1 h-[60vh] min-h-[400px] lg:h-auto w-full relative z-0 flex flex-col', theme === 'kids' ? 'bg-white' : 'bg-[#1e1e1e]']">
        <div ref="blocklyDiv" class="flex-1 blockly-custom-theme"></div>

        <!-- Sticky Bottom Controls -->
        <div :class="[
          'px-2 py-3 sm:px-4 sm:py-4 shrink-0 z-20 pb-safe transition-colors duration-500 relative',
          theme === 'kids' ? 'bg-white border-t-2 sm:border-t-4 border-slate-100 shadow-[0_-15px_30px_-15px_rgba(0,0,0,0.1)]' : 'bg-slate-950 border-t border-slate-800 shadow-[0_-15px_30px_-15px_rgba(0,0,0,0.5)]'
        ]">
          <div class="flex gap-2 sm:gap-3">
            <button @click="handleRun" :disabled="status === 'RUNNING'" :class="[
              'flex-1 text-white py-2 sm:py-3.5 rounded-lg sm:rounded-xl font-black text-base sm:text-xl transition-transform shadow-lg active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed',
              theme === 'kids' ? 'bg-green-500 hover:bg-green-400 border-b-2 sm:border-b-4 border-green-700' : 'bg-teal-500 hover:bg-teal-400 border border-teal-600'
            ]">
              &#9654; Execute
            </button>
            <button @click="handleStop" :disabled="status !== 'RUNNING'" :class="[
              'px-3 sm:px-6 transition-transform active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed',
              theme === 'kids' ? 'bg-red-500 hover:bg-red-400 text-white py-2 sm:py-3.5 rounded-lg sm:rounded-xl font-black text-sm sm:text-lg border-b-2 sm:border-b-4 border-red-700' : 'bg-red-800 hover:bg-red-700 text-red-200 py-2 sm:py-3.5 rounded-lg sm:rounded-xl font-bold shadow-md border border-red-900'
            ]">
              &#9202; Stop
            </button>
            <button @click="handleReset" :class="[
              'px-3 sm:px-6 transition-transform active:scale-95',
              theme === 'kids' ? 'bg-slate-300 hover:bg-slate-400 text-slate-700 py-2 sm:py-3.5 rounded-lg sm:rounded-xl font-black text-sm sm:text-lg border-b-2 sm:border-b-4 border-slate-400' : 'bg-slate-800 hover:bg-slate-700 text-slate-200 py-2 sm:py-3.5 rounded-lg sm:rounded-xl font-bold shadow-md border border-slate-700'
            ]">
              &#8635; Reset
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Guide / Error Overlay -->
    <div v-if="showGuide" class="fixed inset-0 bg-black/60 z-[100] flex items-center justify-center p-4">
      <div class="bg-white rounded-2xl sm:rounded-3xl max-w-md w-full p-6 sm:p-8 shadow-2xl relative max-h-screen overflow-y-auto">
        <h2 class="text-2xl sm:text-3xl font-black text-blue-600 mb-4">HOW TO BUILD A MAZE</h2>
        <ol class="space-y-2 text-base sm:text-lg font-bold text-slate-700 mb-6 sm:mb-8 list-decimal list-inside">
          <li>Create your maze using the tools.</li>
          <li>Place the robot &#129302;.</li>
          <li>Place the goal &#128681;.</li>
          <li>Drag programming blocks.</li>
          <li>Connect the blocks.</li>
          <li>Press <b>Execute</b>.</li>
          <li>Watch your robot.</li>
          <li>Fix your code if it fails.</li>
          <li>Press <b>Save</b>.</li>
        </ol>
        <button @click="showGuide = false" class="w-full py-3 sm:py-4 bg-green-500 text-white font-black text-lg sm:text-xl rounded-xl sm:rounded-2xl border-b-[3px] sm:border-b-[4px] border-green-700 hover:bg-green-400 active:border-b-0 active:translate-y-1 transition-all">
          Let's Go!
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
const saveMessage = ref('')
const saveError = ref('')
const showGuide = ref(false)

const activeTool = ref<'start'|'goal'|'wall'|'erase'>('wall')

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
let executionTimeout: any = null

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

const getToolboxXml = (type: string) => {
  let xml = `<xml xmlns="https://developers.google.com/blockly/xml" id="toolbox" style="display: none">
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
      <block type="codekid_turn"><field name="DIRECTION">LEFT</field></block>
      <block type="codekid_turn"><field name="DIRECTION">RIGHT</field></block>
    </category>
    <category name="Loops" colour="120">
      <block type="codekid_repeat"></block>
    </category>
    <category name="Logic" colour="210">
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
    
    if (blocklyDiv.value) {
      workspace = Blockly.inject(blocklyDiv.value, {
        toolbox: getToolboxXml(project.value.project_type || 'free'),
        grid: { spacing: 20, length: 3, colour: '#ccc', snap: true },
        trashcan: true,
        move: { scrollbars: true, drag: true, wheel: false },
      })

      if (data.blocks_data && data.blocks_data !== '{}') {
        const json = JSON.parse(data.blocks_data)
        if (json.codekid_world) {
          world.value = json.codekid_world
          engine = new ExecutionEngine(world.value)
          engineState.value = JSON.parse(JSON.stringify(engine.currentState))
        }
        if (json.blocks) {
            Blockly.serialization.workspaces.load(json, workspace)
        } else {
            Blockly.serialization.workspaces.load(json, workspace) 
        }
      } else {
        showGuide.value = true
      }
    }
  } catch (e) {
    console.error(e)
  }
})

onBeforeUnmount(() => {
  if (executionTimeout) clearTimeout(executionTimeout)
  if (workspace) workspace.dispose()
})

const handleRun = async () => {
  if (!workspace) return
  const commands = BlockParser.parseWorkspace(workspace)
  
  if (commands.length === 0) {
    alert("Add some code blocks first!")
    return
  }

  handleReset()
  engine.loadProgram(commands)
  
  const executeNext = () => {
    engine.step()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
    
    if (engineState.value.status === 'RUNNING') {
      executionTimeout = setTimeout(executeNext, 400)
    }
  }
  executeNext()
}

const handleStop = () => {
  if (executionTimeout) {
    clearTimeout(executionTimeout)
    executionTimeout = null
  }
  engineState.value.status = 'FAILED'
}

const handleReset = () => {
  if (executionTimeout) {
    clearTimeout(executionTimeout)
    executionTimeout = null
  }
  engine = new ExecutionEngine(world.value)
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}

const saveProject = async () => {
  if (!workspace || !project.value) return
  saveMessage.value = ''
  saveError.value = ''
  try {
    const json = Blockly.serialization.workspaces.save(workspace) as any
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

const toggleCell = (x: number, y: number) => {
  if (project.value?.project_type !== 'maze') return
  
  if (activeTool.value === 'start') {
    world.value.playerStart = { x, y }
  } else if (activeTool.value === 'goal') {
    world.value.target = { x, y }
  } else if (activeTool.value === 'wall') {
    const existingIdx = world.value.obstacles.findIndex(o => o.x === x && o.y === y)
    if (existingIdx < 0) {
      world.value.obstacles.push({ x, y })
      world.value.obstacles = [...world.value.obstacles]
    }
  } else if (activeTool.value === 'erase') {
    const existingIdx = world.value.obstacles.findIndex(o => o.x === x && o.y === y)
    if (existingIdx >= 0) {
      world.value.obstacles.splice(existingIdx, 1)
      world.value.obstacles = [...world.value.obstacles]
    }
  }
  
  engine = new ExecutionEngine(world.value)
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}
</script>

<style>
.blocklyToolboxDiv {
  background-color: #f8fafc !important;
  border-right: 1px solid #e2e8f0;
}
</style>
"""

with codecs.open("frontend/src/views/ProjectEditorView.vue", "w", "utf-8") as f:
    f.write(content)

print("Vue file rewritten completely for mobile responsiveness!")
