<template>
  <div class="h-full flex flex-col overflow-hidden relative transition-colors duration-500" :class="theme === 'kids' ? 'bg-sky-50 text-slate-900' : 'bg-slate-950 text-slate-100'">
    
    <!-- Header -->
    <header :class="[
      'shrink-0 h-14 flex items-center justify-between px-4 z-20 pt-safe relative transition-all duration-500',
      theme === 'kids' ? 'bg-white/90 backdrop-blur-md shadow-sm border-b-4 border-sky-100' : 'bg-slate-900/90 backdrop-blur-md border-b border-slate-800'
    ]">
      <button @click="router.back()" :class="[
        'font-bold text-sm flex items-center px-3 py-1.5 rounded-full transition-colors',
        theme === 'kids' ? 'text-blue-600 bg-blue-50 hover:bg-blue-100' : 'text-slate-300 bg-slate-800 hover:bg-slate-700 hover:text-white'
      ]">
        <svg class="w-4 h-4 me-1" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M15 19l-7-7 7-7"></path></svg>
        Back
      </button>
      
      <div :class="[
        'hidden md:block font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight',
        theme === 'kids' ? 'text-slate-800' : 'text-slate-100'
      ]">
        {{ $t("code_lab") }}
      </div>
      
            <div class="flex items-center gap-2">
        <button id="btn-help" @click="showHowToPlay = true" :class="[
          'font-bold text-sm px-3 py-1.5 rounded-full transition-colors flex items-center shadow-sm',
          theme === 'kids' ? 'bg-yellow-400 text-yellow-900 hover:bg-yellow-300' : 'bg-indigo-600 text-white hover:bg-indigo-500'
        ]">
          <span class="sm:mr-1">❓</span><span class="hidden sm:inline"> How to Play</span>
        </button>
        <button @click="handleReset" :class="[
          'font-bold text-sm px-3 py-1.5 rounded-full transition-colors',
          theme === 'kids' ? 'text-slate-500 bg-slate-100 hover:bg-slate-200' : 'text-slate-400 bg-slate-800 hover:bg-slate-700 hover:text-white'
        ]">
          <span class="hidden sm:inline">Reset</span><span class="sm:hidden">🔄</span>
        </button>
      </div>
    </header>

    <!-- Objective Banner -->
    <div v-if="challenge" :class="[
      'px-4 py-2 shrink-0 z-10 transition-all duration-500 shadow-sm relative flex items-center',
      theme === 'kids' ? 'bg-indigo-50 border-b-4 border-indigo-100' : 'bg-indigo-950/50 border-b border-indigo-900/50 backdrop-blur-md'
    ]">
      <span :class="['me-2 text-lg', theme === 'kids' ? '' : 'text-indigo-400']">🎯</span>
      <div>
        <h3 :class="['text-[10px] font-black uppercase tracking-widest', theme === 'kids' ? 'text-indigo-800' : 'text-indigo-400']">{{ theme === 'kids' ? $t('mission') : $t('objective') }}</h3>
        <p :class="['text-sm font-bold', theme === 'kids' ? 'text-indigo-600' : 'text-indigo-200']">{{ challenge.title }}</p>
      </div>
    </div>

    <!-- Main Workspace Area -->
    <div class="flex-1 flex flex-col-reverse md:flex-row overflow-y-auto md:overflow-hidden relative z-0">
      
      <!-- Left: Editor / Blocks -->
      <div id="codelab-editor" class="w-full flex-none min-h-[400px] md:min-h-0 md:flex-1 flex flex-col relative md:border-e border-slate-300 dark:border-slate-800">
      
        <!-- Tabs -->
        <div class="flex bg-slate-200 dark:bg-slate-900 shrink-0 border-b border-slate-300 dark:border-slate-700 p-1 space-x-1">
          <button @click="editorMode = 'blocks'" :class="[
            'flex-1 py-1.5 text-xs font-bold rounded-md transition-all',
            editorMode === 'blocks' ? (theme === 'kids' ? 'bg-white shadow text-blue-600' : 'bg-slate-700 text-white') : 'text-slate-500 hover:bg-slate-300 dark:hover:bg-slate-800'
          ]">{{ $t("blocks") }}</button>
          <button @click="editorMode = 'code'" :class="[
            'flex-1 py-1.5 text-xs font-bold rounded-md transition-all',
            editorMode === 'code' ? (theme === 'kids' ? 'bg-white shadow text-blue-600' : 'bg-slate-700 text-white') : 'text-slate-500 hover:bg-slate-300 dark:hover:bg-slate-800'
          ]">{{ $t("text_code") }}</button>
        </div>
        
        <!-- Editor Containers -->
        <div class="flex-1 relative overflow-hidden bg-white dark:bg-[#1e1e1e]">
          <div v-show="editorMode === 'blocks'" ref="blocklyDiv" class="absolute inset-0"></div>
          <div v-show="editorMode === 'code'" class="absolute inset-0 flex">
            <!-- Line Numbers -->
            <div class="w-10 bg-slate-100 dark:bg-slate-900 border-e border-slate-200 dark:border-slate-800 text-end pe-2 py-4 font-mono text-xs text-slate-400 select-none overflow-hidden" ref="lineNumbersDiv">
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
            <div v-if="activeLine > 0" class="absolute start-10 end-0 h-5 bg-blue-500/20 pointer-events-none" :style="{ top: `calc(1rem + ${(activeLine - 1) * 20}px - ${scrollTop}px)` }"></div>
          </div>
        </div>
      </div>

      <!-- Right: Game & Output (Mobile needs tabs, but we'll stack them for simplicity and let them flex) -->
        <div id="codelab-canvas" class="w-full flex-none h-auto md:flex-1 flex flex-col max-w-full md:max-w-md bg-slate-100 dark:bg-slate-950 border-b md:border-b-0 md:border-t-0 border-slate-300 dark:border-slate-800 overflow-visible md:overflow-hidden">
        
        <!-- Top: Execution Area (Game) -->
        <div class="flex-none h-auto md:h-1/2 flex flex-col shrink-0 relative bg-gradient-to-b from-sky-100 to-sky-50 dark:from-slate-900 dark:to-slate-950 border-b-4 border-sky-200 dark:border-slate-800 p-4">
          
          <div class="flex justify-between items-center mb-2">
            <div :class="['text-[10px] font-black uppercase tracking-widest px-2 py-1 rounded-full bg-white dark:bg-slate-800 text-blue-600 dark:text-indigo-400 shadow-sm']">
              <span :class="['me-1 inline-block h-2 w-2 rounded-full', statusColorClass]"></span> {{ status }}
            </div>
            <div class="text-[10px] font-bold tracking-widest uppercase text-sky-500 dark:text-slate-500">Step {{ currentStep }}</div>
          </div>

                      <!-- Grid -->
            <div class="flex-1 flex items-center justify-center min-h-0 relative max-w-full overflow-x-auto">
              <div :class="[
                'shadow-xl relative transition-all block',
                theme === 'kids' ? 'bg-sky-100/50 p-2 rounded-2xl border-4 border-sky-200 shadow-sky-900/10' : 'bg-slate-800 p-1 rounded-xl border border-slate-700 shadow-black/50 overflow-hidden'
              ]">
                <div class="relative grid" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }">
                   
                   <!-- Cells -->
                   <div v-for="y in world.height" :key="'row'+y" class="contents">
                     <div v-for="x in world.width" :key="`cell-${x-1}-${y-1}`" 
                          :class="[
                            'flex items-center justify-center text-lg sm:text-2xl transition-colors duration-300 w-7 h-7 min-[400px]:w-9 min-[400px]:h-9 lg:w-12 lg:h-12 relative border border-transparent bg-clip-padding',
                            theme === 'kids' ? 'rounded-lg' : 'rounded-sm',
                            isObstacle(x-1, y-1) 
                              ? (theme === 'kids' ? 'bg-orange-400 border-b-4 border-orange-500 shadow-inner' : 'bg-slate-900') 
                              : (theme === 'kids' ? 'bg-white border-b-4 border-sky-50 shadow-sm' : 'bg-slate-900/50')
                          ]">
                          
                          <!-- Obstacle emoji -->
                          <span v-if="isObstacle(x-1, y-1)" class="drop-shadow-md z-0">🧱</span>

                          <!-- Target -->
                          <span v-if="world.target.x === x-1 && world.target.y === y-1" class="drop-shadow-md z-0">🎯</span>
                          
                          <!-- Collectibles -->
                          <span v-if="world.collectibles && world.collectibles.some(c => c.x === x-1 && c.y === y-1)" class="drop-shadow-md text-sm z-0">⭐</span>
                     </div>
                   </div>

                   <!-- Player Overlay (Absolute positioned relative to the inner grid) -->
                   <div class="absolute transition-all duration-300 ease-in-out z-20 flex items-center justify-center pointer-events-none"
                        :style="{
                          insetInlineStart: `calc(${((bumpState?.x ?? engineState.position.x) / world.width) * 100}%)`,
                          top: `calc(${((bumpState?.y ?? engineState.position.y) / world.height) * 100}%)`,
                          width: `calc(${100 / world.width}%)`,
                          height: `calc(${100 / world.height}%)`
                        }">
                        
                        <div class="transition-transform duration-300 drop-shadow-xl text-2xl sm:text-3xl"
                             :style="{ transform: getRotation(engineState.direction) }">
                          <span v-if="theme === 'kids'">🚀</span>
                          <span v-else class="text-indigo-400">▲</span>
                        </div>

                        <!-- Ouch popup -->
                        <div v-if="status === 'ERROR' && lastError" class="absolute -top-8 bg-red-500 text-white text-[10px] px-2 py-1 rounded-lg font-bold shadow-lg whitespace-nowrap z-50 flex items-center animate-bounce">
                          Ouch! 🧱
                        </div>
                   </div>
                </div>
              </div>
            </div>
          </div>

        <!-- Middle: Variables Panel -->
        <div class="h-auto shrink-0 bg-white dark:bg-slate-900 border-b border-slate-200 dark:border-slate-800 p-2 overflow-x-auto flex space-x-4 items-center px-4">
          <div class="text-[10px] font-black uppercase text-slate-400 me-2">{{ $t("memory") }}</div>
          <div v-for="(val, key) in engineState.variables" :key="key" class="flex items-center bg-slate-100 dark:bg-slate-800 rounded px-2 py-1">
            <span class="text-xs font-mono font-bold text-slate-500 dark:text-slate-400 me-2">{{ key }}</span>
            <span class="text-xs font-mono font-black text-blue-600 dark:text-indigo-400">{{ val }}</span>
          </div>
          <div v-if="Object.keys(engineState.variables).length === 0" class="text-xs text-slate-400 italic">{{ $t("no_variables") }}</div>
        </div>

        <!-- Bottom: Terminal Output -->
        <div class="flex-none h-[180px] md:flex-1 flex flex-col bg-[#0d1117] overflow-hidden">
          <div class="bg-[#161b22] px-3 py-1 flex justify-between items-center shrink-0">
            <span class="text-[10px] font-mono font-bold text-green-400 uppercase tracking-widest">{{ $t("terminal") }}</span>
            <div class="flex items-center gap-3">
                <select v-model="executionSpeed" class="text-[10px] bg-[#0d1117] text-slate-300 border border-slate-700 rounded px-1 outline-none">
                  <option :value="800">🐢 Slow</option>
                  <option :value="400">🚶 Normal</option>
                  <option :value="150">🚀 Fast</option>
                </select>
                <button @click="terminalEvents = []" class="text-[10px] text-slate-500 hover:text-white">Clear</button>
            </div>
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
              <span class="opacity-50 select-none me-2">&gt;</span>
              <span v-if="evt.line" class="opacity-50 me-2">L{{evt.line}}</span>
              {{ evt.message }}
            </div>
            <div v-if="terminalEvents.length === 0" class="text-slate-600 italic">{{ $t("ready_execution") }}</div>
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
        <button id="btn-run" @click="handleRun" :disabled="status === 'RUNNING'" :class="[
          'flex-1 flex items-center justify-center transition-all disabled:opacity-50 group',
          theme === 'kids' 
            ? 'bg-green-500 text-white py-3 rounded-2xl font-black text-lg shadow-[0_4px_0_rgb(22,163,74)] hover:translate-y-1 active:shadow-none' 
            : 'bg-indigo-600 hover:bg-indigo-500 text-white py-3 rounded-xl font-bold text-sm shadow-[0_0_15px_rgba(79,70,229,0.3)]'
        ]">
          ▶ Run
        </button>
        <button @click="handleStep" :disabled="status === 'RUNNING' || status === 'SUCCESS'" :class="[
          'flex-1 flex items-center justify-center transition-all disabled:opacity-50 group',
          theme === 'kids' 
            ? 'bg-orange-400 text-white py-3 rounded-2xl font-black text-lg shadow-[0_4px_0_rgb(234,88,12)] hover:translate-y-1 active:shadow-none' 
            : 'bg-slate-800 hover:bg-slate-700 text-white py-3 rounded-xl font-bold text-sm border border-slate-700'
        ]">
          ⏯ Step
        </button>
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
      title="How to Play: Code Lab"
      goal="Complete the objective shown at the top by writing code! Drag blocks or type text commands to control the character."
      :commands="[
        { code: 'move()', description: 'Moves forward 1 space.' },
        { code: 'turnLeft()', description: 'Turns 90 degrees to the left.' },
        { code: 'turnRight()', description: 'Turns 90 degrees to the right.' },
        { code: 'repeat(3) { }', description: 'Repeats the code inside 3 times.' }
      ]"
    />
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
import TutorialOverlay from '../components/tutorial/TutorialOverlay.vue'
import HowToPlayModal from '../components/tutorial/HowToPlayModal.vue'

Blockly.setLocale(En)

const route = useRoute()
const router = useRouter()
const tutorialActive = ref(false)
const showHowToPlay = ref(false)
const tutorialSteps = ref([
  {
    target: '#codelab-canvas',
    title: 'Code Lab',
    message: 'Welcome to the Code Lab! This is the game world where Robo moves.',
    action: 'next',
    position: 'bottom'
  },
  {
    target: '#codelab-editor',
    title: 'The Editor',
    message: 'This is where you drag blocks to write your program.',
    action: 'next',
    position: 'top'
  },
  {
    target: '#btn-run',
    title: 'Run Program',
    message: 'Press <b>RUN</b> to send your code to Robo!',
    action: 'wait',
    triggerEvent: 'run_clicked',
    position: 'top'
  },
  {
    target: '#codelab-canvas',
    title: 'Good Luck!',
    message: 'Watch Robo go! If you need help, click the <b>How to Play</b> button at the top.',
    action: 'finish'
  }
])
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
  width: 6, height: 5,
  playerStart: { x: 0, y: 2 },
  playerStartDirection: 'EAST',
  target: { x: 5, y: 2 },
  obstacles: [{x: 0, y: 0}, {x: 0, y: 1}, {x: 0, y: 3}, {x: 0, y: 4}, {x: 1, y: 0}, {x: 1, y: 3}, {x: 1, y: 4}, {x: 2, y: 0}, {x: 2, y: 2}, {x: 2, y: 3}, {x: 2, y: 4}, {x: 3, y: 0}, {x: 3, y: 4}, {x: 4, y: 0}, {x: 4, y: 1}, {x: 4, y: 2}, {x: 4, y: 4}, {x: 5, y: 0}, {x: 5, y: 1}, {x: 5, y: 4}],
  collectibles: []
}

const MISSION_OBSTACLES: Record<number, { x: number; y: number }[]> = {
  1: [{ x: 0, y: 1 }, { x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }],
  2: [{ x: 0, y: 1 }, { x: 1, y: 2 }, { x: 3, y: 0 }, { x: 3, y: 1 }],
  3: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 2, y: 2 }],
  4: [{ x: 1, y: 0 }, { x: 2, y: 1 }, { x: 1, y: 2 }, { x: 3, y: 2 }],
  5: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 5, y: 1 }],
  6: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 1, y: 2 }, { x: 2, y: 2 }, { x: 3, y: 3 }],
  7: [{ x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 1, y: 3 }, { x: 2, y: 3 }],
  8: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 2 }, { x: 1, y: 3 }],
  9: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 2, y: 3 }, { x: 3, y: 3 }, { x: 4, y: 2 }],
  10: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 5, y: 1 }, { x: 6, y: 1 }],
  11: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 2, y: 3 }, { x: 3, y: 3 }, { x: 4, y: 3 }, { x: 5, y: 3 }, { x: 1, y: 4 }],
  12: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 5, y: 1 }, { x: 2, y: 3 }, { x: 3, y: 3 }, { x: 4, y: 3 }, { x: 5, y: 3 }, { x: 6, y: 3 }, { x: 1, y: 4 }]
}

const buildWorldFromChallenge = (data: any): World => {
  let initJson: any = { x: 0, y: 0, dir: 'EAST' }
  if (data.initial_world) {
    try {
      initJson = typeof data.initial_world === 'string' ? JSON.parse(data.initial_world) : data.initial_world
    } catch {}
  }
  let goalJson: any = { x: 3, y: 0 }
  if (data.goal) {
    try {
      goalJson = typeof data.goal === 'string' ? JSON.parse(data.goal) : data.goal
    } catch {}
  }

  const startX = Number(initJson?.x ?? 0)
  const startY = Number(initJson?.y ?? 0)
  const startDir = (initJson?.dir || initJson?.playerStartDirection || 'EAST') as World['playerStartDirection']
  const targetX = Number(goalJson?.x ?? 3)
  const targetY = Number(goalJson?.y ?? 0)

  const width = Math.max(Number(initJson?.width ?? 6), startX + 2, targetX + 1)
  const height = Math.max(Number(initJson?.height ?? 5), startY + 2, targetY + 1)

  const rawObstacles: { x: number; y: number }[] = Array.isArray(initJson?.obstacles)
    ? initJson.obstacles
    : (MISSION_OBSTACLES[Number(data.id)] || [])

  // Never place an obstacle on start, target, or outside grid bounds
  const safeObstacles = rawObstacles.filter(o =>
    o.x >= 0 && o.x < width &&
    o.y >= 0 && o.y < height &&
    !(o.x === startX && o.y === startY) &&
    !(o.x === targetX && o.y === targetY)
  )

  return {
    width,
    height,
    playerStart: { x: startX, y: startY },
    playerStartDirection: startDir,
    target: { x: targetX, y: targetY },
    obstacles: safeObstacles,
    collectibles: Array.isArray(initJson?.collectibles) ? initJson.collectibles : []
  }
}

const world = ref<World>(JSON.parse(JSON.stringify(defaultWorld)))
let engine = new ExecutionEngine(world.value)
let runTimer: ReturnType<typeof setTimeout> | null = null
const lastCommandsCount = ref(0)
const lastExecutedCommands = ref<Command[]>([])

const engineState = ref<ExecutionState>(JSON.parse(JSON.stringify(engine.currentState)))
const bumpState = ref<{x: number, y: number} | null>(null)
const executionSpeed = ref(400)
const lastError = ref<{msg: string, x: number, y: number} | null>(null)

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
  const tutSeen = localStorage.getItem('tutorial_codelab')
  if (!tutSeen) tutorialActive.value = true
  defineBlocks()

  if (route.query.challenge) {
    try {
      const { data } = await api.get(`/challenges/${route.query.challenge}`)
      challenge.value = data
      maxBlocks.value = data.max_blocks
      if (data.goal || data.initial_world) {
        world.value = buildWorldFromChallenge(data)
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
  if (runTimer) clearTimeout(runTimer)
  if (workspace) workspace.dispose()
})

const getCommands = (): Command[] => {
  if (editorMode.value === 'blocks') {
    const cmds = BlockParser.parseWorkspace(workspace!)
    lastCommandsCount.value = cmds.length
    lastExecutedCommands.value = cmds
    return cmds
  } else {
    try {
      const parsed = TextParser.parse(codeText.value)
      if (parsed.errors && parsed.errors.length > 0) {
        parsed.errors.forEach((errMsg) => {
          terminalEvents.value.push({
            id: Math.random().toString(),
            type: 'ERROR',
            message: `Parse Error: ${errMsg}`,
            timestamp: Date.now()
          })
        })
        engineState.value.status = 'ERROR'
        return []
      }
      lastCommandsCount.value = parsed.commands.length
      lastExecutedCommands.value = parsed.commands
      return parsed.commands
    } catch (e: any) {
      const linePrefix = e?.line ? ` (Line ${e.line})` : ''
      terminalEvents.value.push({
        id: Math.random().toString(),
        type: 'ERROR',
        message: `Parse Error${linePrefix}: ${e?.message || 'Invalid code syntax'}`,
        line: e?.line,
        timestamp: Date.now()
      })
      engineState.value.status = 'ERROR'
      return []
    }
  }
}

const updateEvents = () => {
    const newEvents = engine.events.slice(terminalEvents.value.length)
    if (newEvents.length > 0) {
      terminalEvents.value.push(...newEvents)
      nextTick(() => {
        if (terminalDiv.value) {
          terminalDiv.value.scrollTop = terminalDiv.value.scrollHeight
        }
      })
      
      // Check for errors to show bump and hint
      const errEvent = newEvents.find(e => e.type === 'ERROR')
      const errDetails = errEvent?.details || (errEvent as any)?.data
      if (errEvent && errDetails && typeof errDetails.targetX === 'number') {
        const { targetX, targetY } = errDetails
        lastError.value = { msg: errEvent.message, x: targetX, y: targetY }
        
        // Calculate halfway bump position for animation
        const currentX = engineState.value.position.x
        const currentY = engineState.value.position.y
        bumpState.value = {
          x: currentX + (targetX - currentX) * 0.4,
          y: currentY + (targetY - currentY) * 0.4
        }
        
        // Reset bump visually after short delay
        setTimeout(() => {
          bumpState.value = null
        }, 300)
      }
    }
  }

const handleRun = async () => {
  window.dispatchEvent(new CustomEvent('tutorial-trigger', { detail: 'run_clicked' }))
  handleReset()
  const commands = getCommands()
  if (commands.length === 0) return

  engine.loadProgram(commands)
  updateEvents()
  
  const executeNext = () => {
    engine.step()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
    updateEvents()
    
    if (engineState.value.status === 'RUNNING') {
      runTimer = setTimeout(executeNext, executionSpeed.value) // Slower for visual tracing
    } else {
      runTimer = null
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
  if (runTimer) {
    clearTimeout(runTimer)
    runTimer = null
  }
  engine = new ExecutionEngine(world.value)
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  terminalEvents.value = []
  lastError.value = null
}

const checkCompletion = async () => {
  if (engineState.value.status === 'SUCCESS' && challenge.value) {
    confetti({ particleCount: 100, spread: 70, origin: { y: 0.6 } })
    try {
      const usedUnits = editorMode.value === 'blocks'
        ? Math.max(1, blockCount.value)
        : Math.max(1, lastCommandsCount.value)
      const res = await api.post(`/challenges/${challenge.value.id}/attempts`, {
        blocks_used: usedUnits,
        execution_steps: Math.max(1, engineState.value.step),
        success: true,
        score: 100,
        commands: lastExecutedCommands.value,
        submitted_solution: editorMode.value === 'code' ? codeText.value : JSON.stringify(lastExecutedCommands.value)
      })
      if (res.data.new_achievements && res.data.new_achievements.length > 0) {
        terminalEvents.value.push({ id: 'ach', type: 'PROGRAM_COMPLETED', message: `Unlocked: ${res.data.new_achievements.map((a:any)=>a.name).join(', ')}`, timestamp: Date.now() })
      }
    } catch(e) {}
  }
}

const finishTutorial = () => {
  tutorialActive.value = false
  localStorage.setItem('tutorial_codelab', 'true')
}
</script>

<style>
.blocklyToolboxDiv { background-color: #f8fafc !important; border-right: 1px solid #e2e8f0; }
.blocklyTreeLabel { font-size: 14px !important; font-weight: 700 !important; color: #334155 !important; }
</style>




