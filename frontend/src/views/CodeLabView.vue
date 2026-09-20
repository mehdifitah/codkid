<template>
  <div class="h-full flex flex-col overflow-hidden relative transition-colors duration-500" :class="theme === 'kids' ? 'bg-sky-50' : 'bg-slate-950'">
    
    <!-- Header -->
    <header :class="[
      'shrink-0 h-14 flex items-center justify-between px-4 z-20 pt-safe relative transition-all duration-500',
      theme === 'kids' ? 'bg-white/90 backdrop-blur-md shadow-sm border-b-4 border-sky-100' : 'bg-slate-900/90 backdrop-blur-md border-b border-slate-800'
    ]">
      <button @click="router.back()" :class="[
        'font-bold text-sm flex items-center px-3 py-1.5 rounded-full transition-colors',
        theme === 'kids' ? 'text-blue-600 bg-blue-50 hover:bg-blue-100' : 'text-slate-300 bg-slate-800 hover:bg-slate-700 hover:text-white'
      ]">
        <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M15 19l-7-7 7-7"></path></svg>
        Back
      </button>
      
      <div :class="[
        'font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',
        theme === 'kids' ? 'text-slate-800' : 'text-slate-100'
      ]">
        Code Lab
      </div>
      
      <button @click="handleReset" :class="[
        'font-bold text-sm px-3 py-1.5 rounded-full transition-colors',
        theme === 'kids' ? 'text-slate-500 bg-slate-100 hover:bg-slate-200' : 'text-slate-400 bg-slate-800 hover:bg-slate-700 hover:text-white'
      ]">
        Reset
      </button>
    </header>

    <!-- Objective Banner -->
    <div v-if="challenge" :class="[
      'px-4 py-2 shrink-0 z-10 transition-all duration-500 shadow-sm relative flex items-center',
      theme === 'kids' ? 'bg-indigo-50 border-b-4 border-indigo-100' : 'bg-indigo-950/50 border-b border-indigo-900/50 backdrop-blur-md'
    ]">
      <span :class="['mr-2 text-lg', theme === 'kids' ? '' : 'text-indigo-400']">ðŸŽ¯</span>
      <div>
        <h3 :class="['text-[10px] font-black uppercase tracking-widest', theme === 'kids' ? 'text-indigo-800' : 'text-indigo-400']">{{ theme === 'kids' ? 'Mission' : 'Objective' }}</h3>
        <p :class="['text-sm font-bold', theme === 'kids' ? 'text-indigo-600' : 'text-indigo-200']">{{ challenge.title }}</p>
      </div>
    </div>

    <!-- Main Workspace Area -->
    <div class="flex-1 flex flex-col md:flex-row overflow-hidden relative z-0">
      
      <!-- Left: Editor / Blocks -->
      <div class="flex-1 flex flex-col relative md:border-r border-slate-300 dark:border-slate-800">
        <!-- Tabs -->
        <div class="flex bg-slate-200 dark:bg-slate-900 shrink-0 border-b border-slate-300 dark:border-slate-700 p-1 space-x-1">
          <button @click="editorMode = 'blocks'" :class="[
            'flex-1 py-1.5 text-xs font-bold rounded-md transition-all',
            editorMode === 'blocks' ? (theme === 'kids' ? 'bg-white shadow text-blue-600' : 'bg-slate-700 text-white') : 'text-slate-500 hover:bg-slate-300 dark:hover:bg-slate-800'
          ]">Blocks</button>
          <button @click="editorMode = 'code'" :class="[
            'flex-1 py-1.5 text-xs font-bold rounded-md transition-all',
            editorMode === 'code' ? (theme === 'kids' ? 'bg-white shadow text-blue-600' : 'bg-slate-700 text-white') : 'text-slate-500 hover:bg-slate-300 dark:hover:bg-slate-800'
          ]">Text Code</button>
        </div>
        
        <!-- Editor Containers -->
        <div class="flex-1 relative overflow-hidden bg-white dark:bg-[#1e1e1e]">
          <div v-show="editorMode === 'blocks'" ref="blocklyDiv" class="absolute inset-0"></div>
          <div v-show="editorMode === 'code'" class="absolute inset-0 flex">
            <!-- Line Numbers -->
            <div class="w-10 bg-slate-100 dark:bg-slate-900 border-r border-slate-200 dark:border-slate-800 text-right pr-2 py-4 font-mono text-xs text-slate-400 select-none overflow-hidden" ref="lineNumbersDiv">
              <div v-for="line in codeLines" :key="line" :class="{'text-blue-500 font-bold': activeLine === line}">{{ line }}</div>
            </div>
            <!-- Textarea -->
            <textarea 
              v-model="codeText" 
              @scroll="syncScroll" 
              @keydown.tab.prevent="insertTab"
              class="flex-1 bg-transparent resize-none outline-none font-mono text-sm p-4 text-slate-800 dark:text-slate-200 whitespace-pre" 
              spellcheck="false"
            ></textarea>
            <!-- Highlight overlay for active line -->
            <div v-if="activeLine > 0" class="absolute left-10 right-0 h-5 bg-blue-500/20 pointer-events-none" :style="{ top: `calc(1rem + ${(activeLine - 1) * 20}px - ${scrollTop}px)` }"></div>
          </div>
        </div>
      </div>

      <!-- Right: Game & Output (Mobile needs tabs, but we'll stack them for simplicity and let them flex) -->
      <div class="flex-1 flex flex-col max-w-full md:max-w-md bg-slate-100 dark:bg-slate-950 border-t md:border-t-0 border-slate-300 dark:border-slate-800">
        
        <!-- Top: Execution Area (Game) -->
        <div class="h-1/2 flex flex-col shrink-0 relative bg-gradient-to-b from-sky-100 to-sky-50 dark:from-slate-900 dark:to-slate-950 border-b-4 border-sky-200 dark:border-slate-800 p-4">
          
          <div class="flex justify-between items-center mb-2">
            <div :class="['text-[10px] font-black uppercase tracking-widest px-2 py-1 rounded-full bg-white dark:bg-slate-800 text-blue-600 dark:text-indigo-400 shadow-sm']">
              <span :class="['mr-1 inline-block h-2 w-2 rounded-full', statusColorClass]"></span> {{ status }}
            </div>
            <div class="text-[10px] font-bold tracking-widest uppercase text-sky-500 dark:text-slate-500">Step {{ currentStep }}</div>
          </div>

          <!-- Grid -->
          <div class="flex-1 flex items-center justify-center min-h-0">
            <div :class="[
              'grid shadow-xl relative transition-all',
              theme === 'kids' ? 'gap-1 bg-white p-2 rounded-2xl border-4 border-sky-200 shadow-sky-900/10' : 'gap-[1px] bg-slate-800 p-[1px] rounded-xl border border-slate-700 shadow-black/50 overflow-hidden'
            ]" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }">
               <div v-for="y in world.height" :key="'row'+y" class="contents">
                 <div v-for="x in world.width" :key="`cell-${x-1}-${y-1}`" 
                      :class="[
                        'flex items-center justify-center text-xl relative transition-colors duration-300 w-8 h-8 sm:w-12 sm:h-12',
                        theme === 'kids' ? 'rounded-lg' : '',
                        isObstacle(x-1, y-1) 
                          ? (theme === 'kids' ? 'bg-orange-400 border-b-4 border-orange-500' : 'bg-slate-900') 
                          : (theme === 'kids' ? 'bg-sky-50 border-b-4 border-sky-100' : 'bg-slate-900/50')
                      ]">
                      
                      <!-- Target -->
                      <span v-if="world.target.x === x-1 && world.target.y === y-1" class="drop-shadow-md">ðŸŽ¯</span>
                      
                      <!-- Collectibles -->
                      <span v-if="world.collectibles && world.collectibles.some(c => c.x === x-1 && c.y === y-1)" class="drop-shadow-md text-sm">â­</span>

                      <!-- Player -->
                      <div v-if="engineState.position.x === x-1 && engineState.position.y === y-1"
                           class="absolute transition-transform duration-300 z-10 drop-shadow-lg"
                           :style="{ transform: getRotation(engineState.direction) }">
                        <span v-if="theme === 'kids'">ðŸš€</span>
                        <span v-else class="text-indigo-400">â–²</span>
                      </div>
                 </div>
               </div>
            </div>
          </div>

        </div>

        <!-- Middle: Variables Panel -->
        <div class="h-auto shrink-0 bg-white dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800 p-2 overflow-x-auto flex space-x-4 items-center px-4">
          <div class="text-[10px] font-black uppercase text-slate-400 mr-2">Memory</div>
          <div v-for="(val, key) in engineState.variables" :key="key" class="flex items-center bg-slate-100 dark:bg-slate-800 rounded px-2 py-1">
            <span class="text-xs font-mono font-bold text-slate-500 dark:text-slate-400 mr-2">{{ key }}</span>
            <span class="text-xs font-mono font-black text-blue-600 dark:text-indigo-400">{{ val }}</span>
          </div>
          <div v-if="Object.keys(engineState.variables).length === 0" class="text-xs text-slate-400 italic">No variables</div>
        </div>

        <!-- Bottom: Terminal Output -->
        <div class="flex-1 flex flex-col bg-[#0d1117] overflow-hidden">
          <div class="bg-[#161b22] px-3 py-1 flex justify-between items-center shrink-0">
            <span class="text-[10px] font-mono font-bold text-green-400 uppercase tracking-widest">CodeKid Terminal</span>
            <button @click="terminalEvents = []" class="text-[10px] text-slate-500 hover:text-white">Clear</button>
          </div>
          <div class="flex-1 p-3 overflow-y-auto font-mono text-xs space-y-1" ref="terminalDiv">
            <div v-for="evt in terminalEvents" :key="evt.id" :class="[
              'break-words',
              evt.type === 'ERROR' ? 'text-red-400' : 
              evt.type === 'PROGRAM_COMPLETED' ? 'text-yellow-300 font-bold' : 
              evt.type === 'LOOP_ITERATION' ? 'text-purple-400' :
              evt.type === 'VARIABLE_CHANGED' ? 'text-blue-400' :
              evt.type === 'CONDITION_CHECKED' ? 'text-orange-300' : 'text-slate-300'
            ]">
              <span class="opacity-50 select-none mr-2">&gt;</span>
              <span v-if="evt.line" class="opacity-50 mr-2">L{{evt.line}}</span>
              {{ evt.message }}
            </div>
            <div v-if="terminalEvents.length === 0" class="text-slate-600 italic">Ready for execution...</div>
          </div>
        </div>

      </div>

    </div>

    <!-- Sticky Bottom Controls -->
    <div :class="[
      'px-4 py-3 shrink-0 z-20 pb-safe transition-colors duration-500 relative',
      theme === 'kids' ? 'bg-white border-t-4 border-slate-100 shadow-xl' : 'bg-slate-950 border-t border-slate-800'
    ]">
      <div class="flex space-x-4">
        <button @click="handleRun" :disabled="status === 'RUNNING'" :class="[
          'flex-1 flex items-center justify-center transition-all disabled:opacity-50 group',
          theme === 'kids' 
            ? 'bg-green-500 text-white py-3 rounded-2xl font-black text-lg shadow-[0_4px_0_rgb(22,163,74)] hover:translate-y-1 active:shadow-none' 
            : 'bg-indigo-600 hover:bg-indigo-500 text-white py-3 rounded-xl font-bold text-sm shadow-[0_0_15px_rgba(79,70,229,0.3)]'
        ]">
          â–¶ Run
        </button>
        <button @click="handleStep" :disabled="status === 'RUNNING' || status === 'SUCCESS'" :class="[
          'flex-1 flex items-center justify-center transition-all disabled:opacity-50 group',
          theme === 'kids' 
            ? 'bg-orange-400 text-white py-3 rounded-2xl font-black text-lg shadow-[0_4px_0_rgb(234,88,12)] hover:translate-y-1 active:shadow-none' 
            : 'bg-slate-800 hover:bg-slate-700 text-white py-3 rounded-xl font-bold text-sm border border-slate-700'
        ]">
          â¯ Step
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onBeforeUnmount, nextTick, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import * as Blockly from 'blockly/core'
import * as En from 'blockly/msg/en'
import { defineBlocks } from '../coding-engine/blocks'
import { BlockParser } from '../coding-engine/BlockParser'
import { ExecutionEngine } from '../coding-engine/ExecutionEngine'
import { TextParser } from '../coding-engine/TextParser'
import type { World, ExecutionState, CodeKidEvent, Command } from '../coding-engine/types'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'
import confetti from 'canvas-confetti'

Blockly.setLocale(En)

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()
const theme = computed(() => auth.theme)

const editorMode = ref<'blocks' | 'code'>('blocks')
const blocklyDiv = ref<HTMLElement | null>(null)
let workspace: Blockly.WorkspaceSvg | null = null

const codeText = ref("score = 0\n\nrepeat(3) {\n  move()\n  score++\n}\n")
const activeLine = computed(() => engineState.value.activeLine || 0)
const codeLines = computed(() => codeText.value.split('\n').length || 1)
const scrollTop = ref(0)
const terminalDiv = ref<HTMLElement | null>(null)

const syncScroll = (e: any) => {
  scrollTop.value = e.target.scrollTop
}
const insertTab = (e: any) => {
  const start = e.target.selectionStart;
  const end = e.target.selectionEnd;
  codeText.value = codeText.value.substring(0, start) + "  " + codeText.value.substring(end);
  nextTick(() => { e.target.selectionStart = e.target.selectionEnd = start + 2 })
}

const challenge = ref<any>(null)
const blockCount = ref(0)
const maxBlocks = ref<number | null>(null)

const defaultWorld: World = {
  width: 5, height: 4,
  playerStart: { x: 0, y: 1 },
  playerStartDirection: 'EAST',
  target: { x: 4, y: 1 },
  obstacles: [ { x: 1, y: 0 }, { x: 1, y: 1 }, { x: 3, y: 1 }, { x: 3, y: 2 } ],
  collectibles: []
}

const world = ref<World>(defaultWorld)
let engine = new ExecutionEngine(world.value)

const engineState = ref<ExecutionState>(JSON.parse(JSON.stringify(engine.currentState)))
const terminalEvents = ref<CodeKidEvent[]>([])
const status = computed(() => engineState.value.status)
const currentStep = computed(() => engineState.value.step)

const statusColorClass = computed(() => {
  if (status.value === 'READY') return 'bg-blue-500'
  if (status.value === 'RUNNING') return 'bg-yellow-400'
  if (status.value === 'SUCCESS') return 'bg-green-500'
  return 'bg-red-500'
})

const isObstacle = (x: number, y: number) => world.value.obstacles.some(o => o.x === x && o.y === y)
const getRotation = (dir: string) => {
  if (theme.value === 'teen') {
    switch (dir) { case 'NORTH': return 'rotate(0deg)'; case 'SOUTH': return 'rotate(180deg)'; case 'EAST': return 'rotate(90deg)'; case 'WEST': return 'rotate(-90deg)'; default: return 'rotate(0deg)' }
  } else {
    switch (dir) { case 'NORTH': return 'rotate(-90deg)'; case 'SOUTH': return 'rotate(90deg)'; case 'EAST': return 'rotate(0deg)'; case 'WEST': return 'scaleX(-1)'; default: return 'rotate(0deg)' }
  }
}

onMounted(async () => {
  defineBlocks()

  if (route.query.challenge) {
    try {
      const { data } = await api.get(`/challenges/${route.query.challenge}`)
      challenge.value = data
      maxBlocks.value = data.max_blocks
      if (data.goal) {
        let goalJson = typeof data.goal === 'string' ? JSON.parse(data.goal) : data.goal
        world.value.target = { x: goalJson.x, y: goalJson.y }
        engine = new ExecutionEngine(world.value)
        engineState.value = JSON.parse(JSON.stringify(engine.currentState))
      }
    } catch (e) {}
  }

  if (blocklyDiv.value) {
    workspace = Blockly.inject(blocklyDiv.value, {
      toolbox: `
        <xml xmlns="https://developers.google.com/blockly/xml" id="toolbox" style="display: none">
          <category name="Movement" colour="230">
            <block type="codekid_move"></block>
            <block type="codekid_turn"><field name="DIRECTION">LEFT</field></block>
            <block type="codekid_turn"><field name="DIRECTION">RIGHT</field></block>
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

    workspace.addChangeListener(() => {
      if (workspace) blockCount.value = workspace.getAllBlocks(false).length
    })
  }
})

onBeforeUnmount(() => {
  if (workspace) workspace.dispose()
})

const getCommands = (): Command[] => {
  if (editorMode.value === 'blocks') {
    return BlockParser.parseWorkspace(workspace!)
  } else {
    const parser = new TextParser()
    try {
      return parser.parse(codeText.value)
    } catch(e: any) {
      terminalEvents.value.push({ id: Math.random().toString(), type: 'ERROR', message: `Parse Error (Line ${e.line}): ${e.message}`, line: e.line, timestamp: Date.now() })
      engineState.value.status = 'ERROR'
      return []
    }
  }
}

const updateEvents = () => {
  terminalEvents.value = [...engine.events]
  if (terminalDiv.value) {
    nextTick(() => { terminalDiv.value!.scrollTop = terminalDiv.value!.scrollHeight })
  }
}

const handleRun = async () => {
  handleReset()
  const commands = getCommands()
  if (commands.length === 0) return

  engine.loadProgram(commands)
  engineState.value.status = 'RUNNING'
  updateEvents()
  
  const executeNext = () => {
    engine.step()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
    updateEvents()
    
    if (engineState.value.status === 'RUNNING') {
      setTimeout(executeNext, 400) // Slower for visual tracing
    } else {
      checkCompletion()
    }
  }
  executeNext()
}

const handleStep = () => {
  if (engineState.value.status === 'READY') {
    const commands = getCommands()
    if (commands.length === 0) return
    engine.loadProgram(commands)
  }

  engine.step()
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  updateEvents()
  
  checkCompletion()
}

const handleReset = () => {
  engine = new ExecutionEngine(world.value)
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  terminalEvents.value = []
}

const checkCompletion = async () => {
  if (engineState.value.status === 'SUCCESS' && challenge.value) {
    confetti({ particleCount: 100, spread: 70, origin: { y: 0.6 } })
    try {
      const res = await api.post(`/challenges/${challenge.value.id}/attempts`, {
        blocks_used: blockCount.value,
        execution_steps: engineState.value.step,
        success: true,
        score: 100,
        submitted_solution: editorMode.value === 'code' ? codeText.value : JSON.stringify(getCommands())
      })
      if (res.data.new_achievements && res.data.new_achievements.length > 0) {
        terminalEvents.value.push({ id: 'ach', type: 'PROGRAM_COMPLETED', message: `Unlocked: ${res.data.new_achievements.map((a:any)=>a.name).join(', ')}`, timestamp: Date.now() })
      }
    } catch(e) {}
  }
}
</script>

<style>
.blocklyToolboxDiv { background-color: #f8fafc !important; border-right: 1px solid #e2e8f0; }
.blocklyTreeLabel { font-size: 14px !important; font-weight: 700 !important; color: #334155 !important; }
</style>
