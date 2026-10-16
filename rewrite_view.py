import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
content = """<template>
  <div class="h-[100dvh] flex flex-col bg-slate-50 font-sans overflow-hidden">
    <!-- Navbar / Header -->
    <header :class="[
      'flex items-center justify-between p-2 sm:p-4 shrink-0 z-30 shadow-md relative',
      theme === 'kids' ? 'bg-white border-b-2 border-slate-200' : 'bg-slate-900 border-b border-slate-800'
    ]">
      <button @click="router.push('/projects')" :class="[
        'font-bold text-sm flex items-center px-3 py-1.5 rounded-full transition-colors',
        theme === 'kids' ? 'text-amber-600 bg-amber-50 hover:bg-amber-100' : 'text-slate-300 bg-slate-800 hover:bg-slate-700 hover:text-white'
      ]">
        Back
      </button>
      
      <div :class="[
        'font-black text-lg absolute left-1/2 transform -translate-x-1/2 tracking-tight whitespace-nowrap overflow-hidden text-ellipsis max-w-[50%]',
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

    <div class="flex-1 overflow-hidden flex flex-col lg:flex-row relative">
      
      <!-- Mobile Tab Switcher (Visible only on mobile) -->
      <div class="lg:hidden w-full flex border-b border-slate-200 bg-white shrink-0 z-20 shadow-sm relative">
        <button @click="activeTab = 'code'" :class="[
          'flex-1 py-3 font-bold text-sm text-center relative transition-colors',
          activeTab === 'code' ? 'text-blue-600' : 'text-slate-500 hover:bg-slate-50'
        ]">
          Code
          <div v-if="activeTab === 'code'" class="absolute bottom-0 left-0 right-0 h-1 bg-blue-600 rounded-t-full"></div>
        </button>
        <button @click="activeTab = 'preview'" :class="[
          'flex-1 py-3 font-bold text-sm text-center relative transition-colors',
          activeTab === 'preview' ? 'text-purple-600' : 'text-slate-500 hover:bg-slate-50'
        ]">
          Preview
          <div v-if="activeTab === 'preview'" class="absolute bottom-0 left-0 right-0 h-1 bg-purple-600 rounded-t-full"></div>
        </button>
      </div>

      <!-- Right/Top: Output Preview (Maze/Story/Draw/Free) -->
      <div :class="[
        'lg:w-[45%] lg:order-2 flex-col items-center justify-start p-2 sm:p-4 relative w-full h-full shrink-0 overflow-y-auto',
        activeTab === 'preview' ? 'flex' : 'hidden lg:flex',
        theme === 'kids' ? 'bg-gradient-to-b from-slate-100 to-slate-50 border-l-0 lg:border-l-[6px] border-slate-200' : 'bg-slate-950 border-l-0 lg:border-l border-slate-800'
      ]">
        
        <!-- MAZE BUILDER PREVIEW -->
        <template v-if="project?.project_type === 'maze'">
          <div class="my-auto w-full flex flex-col items-center py-4">
            <!-- Tool Selector for Maze -->
            <div class="w-full flex justify-center z-40 mb-2 sm:mb-4 shrink-0">
              <div class="bg-white/90 p-1 sm:p-2 rounded-xl sm:rounded-2xl shadow-md border border-slate-200 flex flex-wrap justify-center gap-1 sm:gap-2">
                <button @click="activeTool = 'start'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg font-bold text-xs sm:text-sm', activeTool === 'start' ? 'bg-blue-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">🤖 Start</button>
                <button @click="activeTool = 'goal'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg font-bold text-xs sm:text-sm', activeTool === 'goal' ? 'bg-green-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">🚩 Goal</button>
                <button @click="activeTool = 'wall'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg font-bold text-xs sm:text-sm', activeTool === 'wall' ? 'bg-amber-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">🧱 Wall</button>
                <button @click="activeTool = 'erase'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg font-bold text-xs sm:text-sm', activeTool === 'erase' ? 'bg-red-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">🧹 Erase</button>
              </div>
            </div>
            <!-- Maze Grid wrapper for overflow -->
            <div class="w-full overflow-x-auto overflow-y-hidden flex justify-center py-4 px-2">
              <div :class="[
                'grid shadow-xl relative transition-all z-10 w-full max-w-[450px] shrink-0',
                theme === 'kids' ? 'gap-1 sm:gap-2 bg-white/90 p-2 sm:p-4 rounded-xl sm:rounded-[2rem] border-4 border-amber-200 shadow-amber-900/20' : 'gap-[1px] bg-slate-800 p-[1px] rounded-lg border border-slate-700 overflow-hidden'
              ]" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(40px, 1fr))` }">
                <div v-for="y in world.height" :key="'row'+y" class="contents">
                  <div v-for="x in world.width" :key="`cell-${x-1}-${y-1}`" 
                       @click="toggleCell(x-1, y-1)"
                       :class="[
                         'flex items-center justify-center relative transition-colors duration-300 aspect-square w-full min-w-0 min-h-0 cursor-pointer hover:bg-amber-200',
                         theme === 'kids' ? 'rounded-md bg-amber-50 border-b-2 sm:border-b-4 border-amber-100' : 'rounded-sm bg-slate-900/50'
                       ]">
                       <div v-if="world.target.x === x-1 && world.target.y === y-1" class="absolute inset-0 flex items-center justify-center text-xl sm:text-4xl drop-shadow-md">🚩</div>
                       <div v-if="world.obstacles.find(o => o.x === x-1 && o.y === y-1)" class="absolute inset-0 bg-red-500 rounded-md flex items-center justify-center border-2 border-red-700">
                         <span v-if="theme === 'kids'" class="text-xs sm:text-2xl">🧱</span>
                       </div>
                       <div v-if="engineState?.position.x === x-1 && engineState?.position.y === y-1"
                            class="absolute inset-0 flex items-center justify-center transition-all duration-300 z-30 drop-shadow-xl"
                            :style="{ transform: getRotation(engineState.direction) }">
                         <span v-if="theme === 'kids'" class="text-2xl sm:text-5xl filter drop-shadow-md block relative">🤖</span>
                         <span v-else class="text-teal-400 text-xl sm:text-4xl block relative">▲</span>
                       </div>
                  </div>
                </div>
              </div>
            </div>
            <!-- How to Play Guide -->
            <div class="mt-6 bg-blue-50 border-2 border-blue-200 rounded-2xl p-4 w-full max-w-[450px]">
              <h3 class="font-black text-blue-800 text-lg mb-2">📖 How to Play</h3>
              <ol class="list-decimal list-inside text-sm text-blue-900 space-y-1 font-medium">
                <li>Create your maze using the map tools.</li>
                <li>Place the robot (Start) and the flag (Goal).</li>
                <li>Switch to <b>Code</b> mode.</li>
                <li>Add blocks or write C++ commands.</li>
                <li>Press <b>Execute</b>.</li>
                <li>Watch the robot navigate the maze!</li>
                <li>Fix mistakes and save your project.</li>
              </ol>
            </div>
          </div>
        </template>

        <!-- DRAWING APP PREVIEW -->
        <template v-else-if="project?.project_type === 'draw'">
          <div class="my-auto w-full flex flex-col items-center py-4">
            <div class="w-full max-w-[400px] aspect-square bg-white border-[6px] border-blue-200 rounded-[2rem] shadow-2xl relative mx-auto overflow-hidden flex items-center justify-center">
              <!-- Drawn Lines -->
              <svg class="absolute inset-0 w-full h-full pointer-events-none z-10" viewBox="0 0 100 100" preserveAspectRatio="none">
                <line v-for="(line, idx) in engineState?.drawnLines" :key="idx"
                      :x1="(line.x1 / world.width) * 100" 
                      :y1="(line.y1 / world.height) * 100" 
                      :x2="(line.x2 / world.width) * 100" 
                      :y2="(line.y2 / world.height) * 100" 
                      :stroke="line.color || '#3b82f6'" stroke-width="1" stroke-linecap="round" />
              </svg>
              <!-- Turtle Cursor -->
              <div class="absolute inset-0 flex items-center justify-center transition-all duration-300 z-20"
                   :style="{ 
                     left: `${(engineState?.position.x / world.width) * 100}%`,
                     top: `${(engineState?.position.y / world.height) * 100}%`,
                     transform: `translate(-50%, -50%) rotate(${(engineState?.angle || 0)}deg)`
                   }">
                <span class="text-2xl sm:text-4xl drop-shadow-lg">🐢</span>
              </div>
              <!-- Empty state hint -->
              <div v-if="!engineState?.drawnLines?.length" class="text-slate-300 font-bold text-center absolute bottom-4">Put the pen down and move!</div>
            </div>
          </div>
        </template>

        <!-- INTERACTIVE STORY PREVIEW -->
        <template v-else-if="project?.project_type === 'story'">
          <div class="my-auto w-full flex flex-col items-center py-4">
            <div class="w-full max-w-[450px] aspect-video bg-indigo-50 border-[6px] border-indigo-200 rounded-[2rem] shadow-2xl relative mx-auto overflow-hidden flex items-end justify-center pb-4 transition-colors duration-1000"
                 :style="{ backgroundColor: engineState?.sceneBackground === 'forest' ? '#14532d' : engineState?.sceneBackground === 'castle' ? '#475569' : '' }">
              
              <div class="absolute inset-0 flex items-center justify-center pointer-events-none opacity-20">
                <span class="text-[12rem]">{{ engineState?.sceneBackground === 'forest' ? '🌲' : engineState?.sceneBackground === 'castle' ? '🏰' : '🏠' }}</span>
              </div>

              <!-- Character -->
              <div class="relative z-20 transform transition-transform duration-500" :style="{ transform: getRotation(engineState?.direction) }">
                <div v-if="engineState?.speechMessage" class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 bg-white text-slate-800 border-2 border-slate-200 px-4 py-2 rounded-2xl shadow-xl font-bold whitespace-nowrap text-sm sm:text-lg animate-bounce">
                  {{ engineState.speechMessage }}
                  <!-- Speech bubble tail -->
                  <div class="absolute top-full left-1/2 -translate-x-1/2 -mt-1 border-4 border-transparent border-t-white"></div>
                </div>
                <span class="text-6xl sm:text-8xl drop-shadow-xl filter">🧙‍♂️</span>
              </div>
            </div>
          </div>
        </template>

        <!-- BLANK CANVAS PREVIEW -->
        <template v-else>
          <div class="my-auto w-full flex flex-col items-center py-4">
            <div class="w-full max-w-[450px] aspect-square bg-slate-800 rounded-[2rem] shadow-2xl border-4 border-slate-700 relative mx-auto overflow-hidden p-6 text-green-400 font-mono flex flex-col">
              <h3 class="text-white text-xl mb-4 border-b border-slate-600 pb-2">Console Output</h3>
              <div class="flex-1 overflow-y-auto flex flex-col gap-2">
                <div class="opacity-50">> System initialized.</div>
                <div v-if="engineState?.variables">
                  <div v-for="(val, key) in engineState.variables" :key="key">VAR {{ key }}: {{ val }}</div>
                </div>
                <div v-if="engineState?.consoleOutput">
                  <div v-for="(line, idx) in engineState.consoleOutput" :key="'out'+idx">> {{ line }}</div>
                </div>
                <div class="mt-auto opacity-50 text-xs">Waiting for commands...</div>
              </div>
              <!-- Little robot -->
              <div class="absolute bottom-4 right-4 transition-all duration-300" :style="{ transform: getRotation(engineState?.direction) }">
                 <span class="text-4xl filter drop-shadow-md grayscale opacity-50">🤖</span>
              </div>
            </div>
          </div>
        </template>

        <!-- Global Feedback Banners -->
        <div v-if="status === 'OBSTACLE_COLLISION'" class="absolute top-10 z-50 bg-red-500 text-white px-4 py-2 rounded-2xl font-black text-sm shadow-xl animate-bounce text-center mx-4">
          Oops! There's a wall there.
        </div>
        <div v-if="status === 'OUT_OF_BOUNDS'" class="absolute top-10 z-50 bg-red-500 text-white px-4 py-2 rounded-2xl font-black text-sm shadow-xl animate-bounce text-center mx-4">
          Oops! You fell off the map!
        </div>
        <div v-if="status === 'SUCCESS' && project?.project_type === 'maze'" class="absolute top-10 z-50 bg-green-500 text-white px-4 py-2 rounded-2xl font-black text-sm shadow-xl animate-bounce text-center mx-4">
          🎉 You reached the goal!
        </div>
      </div>

      <!-- Workspace Areas -->
      <div :class="[
        'flex-1 lg:order-1 h-full w-full relative z-0 flex-col',
        activeTab === 'code' ? 'flex' : 'hidden lg:flex',
        theme === 'kids' ? 'bg-white' : 'bg-[#1e1e1e]'
      ]">
        
        <!-- Blocks / Write Code Sub-tabs -->
        <div class="flex border-b border-slate-200 bg-slate-100 p-1 shrink-0 z-20">
          <button @click="codingMode = 'blocks'" :class="['flex-1 py-2 text-sm font-bold rounded transition', codingMode === 'blocks' ? 'bg-white shadow text-blue-600' : 'text-slate-500 hover:bg-slate-200']">Blocks</button>
          <button @click="codingMode = 'text'" :class="['flex-1 py-2 text-sm font-bold rounded transition', codingMode === 'text' ? 'bg-white shadow text-purple-600' : 'text-slate-500 hover:bg-slate-200']">Write Code</button>
        </div>

        <!-- Text Errors Banner -->
        <div v-if="codingMode === 'text' && parseErrors.length > 0" class="bg-red-100 border-b border-red-200 p-2 shrink-0 z-20 max-h-32 overflow-y-auto">
          <div v-for="err in parseErrors" :key="err" class="text-xs font-bold text-red-600">{{ err }}</div>
        </div>
        
        <!-- Examples Bar (Drawing App Only) -->
        <div v-if="codingMode === 'text' && project?.project_type === 'draw'" class="flex gap-2 p-2 bg-[#1e1e1e] border-b border-slate-700 shrink-0 z-20 overflow-x-auto">
          <span class="text-xs text-slate-400 font-bold self-center whitespace-nowrap">Examples:</span>
          <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<4; i++) {\\n  move(100);\\n  turnRight(90);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Square</button>
          <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<3; i++) {\\n  move(100);\\n  turnRight(120);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Triangle</button>
          <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<5; i++) {\\n  move(100);\\n  turnRight(144);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Star</button>
        </div>

        <!-- Blockly Area -->
        <div class="flex-1 relative w-full h-full overflow-hidden">
           <div v-show="codingMode === 'blocks'" class="absolute inset-0">
             <div ref="blocklyDiv" class="absolute inset-0 blockly-custom-theme" dir="ltr"></div>
             <!-- Center Workspace Button -->
             <button @click="centerBlockly" class="absolute bottom-4 right-4 bg-white/90 p-2 rounded-full shadow-lg border border-slate-200 z-50 text-xl hover:bg-slate-100">
               🎯
             </button>
           </div>
           
           <!-- Text Code Area -->
           <div v-if="codingMode === 'text'" class="absolute inset-0 overflow-hidden flex flex-col bg-[#1e1e1e] text-left">
              <Codemirror
                v-model="textCode"
                :extensions="cmExtensions"
                :style="{ height: '100%', fontSize: '14px', textAlign: 'left' }"
                :autofocus="true"
                :indent-with-tab="true"
                :tab-size="4"
              />
           </div>
        </div>

        <!-- Sticky Bottom Controls -->
        <div :class="[
          'flex gap-2 sm:gap-4 p-2 sm:p-4 shrink-0 z-30 shadow-[0_-4px_6px_-1px_rgba(0,0,0,0.05)] relative',
          theme === 'kids' ? 'bg-white border-t-2 border-slate-200' : 'bg-slate-900 border-t border-slate-800'
        ]">
          <button @click="handleRun" :disabled="status === 'RUNNING'" :class="[
            'flex-1 flex items-center justify-center transition-all disabled:opacity-50 disabled:cursor-not-allowed group',
            theme === 'kids' 
              ? 'bg-blue-500 text-white py-4 rounded-3xl font-black text-xl shadow-[0_6px_0_rgb(37,99,235)] hover:bg-blue-400 hover:shadow-[0_2px_0_rgb(37,99,235)] hover:translate-y-1 active:shadow-none active:translate-y-1.5' 
              : 'bg-teal-600 hover:bg-teal-500 text-white py-3.5 rounded-xl font-bold text-sm shadow-md'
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
</template>

<script setup lang="ts">
import { ref, onMounted, computed, onBeforeUnmount, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../services/api'
import * as Blockly from 'blockly/core'
import 'blockly/blocks'
import * as En from 'blockly/msg/en'
import { BlockParser } from '../coding-engine/BlockParser'
import { defineBlocks } from '../coding-engine/blocks'
import { ExecutionEngine } from '../coding-engine/ExecutionEngine'
import { TextParser } from '../coding-engine/TextParser'
import { Codemirror } from 'vue-codemirror'
import { cpp } from '@codemirror/lang-cpp'
import type { World, ExecutionState } from '../coding-engine/types'

Blockly.setLocale(En)

const route = useRoute()
const router = useRouter()
const blocklyDiv = ref<HTMLElement | null>(null)
let workspace: Blockly.WorkspaceSvg | null = null

const project = ref<any>(null)
const saving = ref(false)
const theme = ref(localStorage.getItem('theme') || 'kids')

const activeTab = ref<'code'|'preview'>('code')
const codingMode = ref<'blocks'|'text'>('blocks')
const textCode = ref('move();\\n')
const parseErrors = ref<string[]>([])
const cmExtensions = [cpp()]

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

const activeTool = ref<'start'|'goal'|'wall'|'erase'>('wall')

const centerBlockly = () => {
  if (workspace) {
    workspace.scrollCenter();
    workspace.zoomToFit();
  }
}

const getToolboxXml = (type: string) => {
  let xml = `<xml xmlns="https://developers.google.com/blockly/xml" id="toolbox" style="display: none">`
  
  if (type === 'maze') {
    xml += `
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
      <block type="codekid_if_else"></block>
    </category>`
  } else if (type === 'draw') {
    xml += `
    <category name="Pen" colour="160">
      <block type="codekid_pen_down"></block>
      <block type="codekid_pen_up"></block>
    </category>
    <category name="Movement" colour="230">
      <block type="codekid_draw_move"></block>
      <block type="codekid_draw_turn"><field name="DIRECTION">LEFT</field></block>
      <block type="codekid_draw_turn"><field name="DIRECTION">RIGHT</field></block>
    </category>
    <category name="Loops" colour="120">
      <block type="codekid_repeat"></block>
    </category>`
  } else if (type === 'story') {
    xml += `
    <category name="Story" colour="290">
      <block type="codekid_say"></block>
      <block type="codekid_change_scene"></block>
    </category>
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
      <block type="codekid_turn"><field name="DIRECTION">LEFT</field></block>
      <block type="codekid_turn"><field name="DIRECTION">RIGHT</field></block>
    </category>`
  } else if (type === 'free') {
    xml += `
    <category name="Output" colour="160">
      <block type="codekid_print"></block>
    </category>
    <category name="Variables" colour="330">
      <block type="codekid_set_variable"></block>
      <block type="codekid_increment"></block>
    </category>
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
  } else {
    // Default fallback
    xml += `
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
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
    
    // Set appropriate world default based on project type if new
    if (!data.blocks_data || data.blocks_data === '{}') {
      if (data.project_type === 'draw') {
        world.value = {
          width: 400, height: 400,
          playerStart: { x: 200, y: 200 },
          playerStartDirection: 'NORTH',
          target: { x: -1, y: -1 },
          obstacles: []
        };
        textCode.value = "penDown();\\n\\nfor (int i=0; i<4; i++) {\\n  move(100);\\n  turnRight(90);\\n}\\n";
      } else if (data.project_type === 'story') {
        textCode.value = "changeScene(\\"forest\\");\\nsay(\\"Welcome to my story!\\");\\n";
      } else if (data.project_type === 'free') {
        textCode.value = "int score = 0;\\nscore++;\\nprint(score);\\n";
      } else {
        if (data.project_type === 'maze') {
          world.value = {
            width: 6, height: 5,
            playerStart: { x: 1, y: 1 },
            playerStartDirection: 'EAST',
            target: { x: 4, y: 1 },
            obstacles: [{x:2, y:0}, {x:2, y:2}, {x:2, y:3}, {x:3, y:2}]
          };
          textCode.value = "move();\\nmove();\\nmove();\\n";
        } else {
          textCode.value = "move();\\nturnRight();\\nmove();\\n";
        }
      }
    }

    if (data.blocks_data && data.blocks_data !== '{}') {
      const json = JSON.parse(data.blocks_data)
      if (json.codekid_world) {
        world.value = json.codekid_world
      }
    }

    engine = new ExecutionEngine(world.value)
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))

    await nextTick()
    
    if (blocklyDiv.value) {
      const isMobile = window.innerWidth < 768;
      workspace = Blockly.inject(blocklyDiv.value, {
        toolbox: getToolboxXml(project.value.project_type || 'free'),
        horizontalLayout: isMobile,
        toolboxPosition: isMobile ? 'end' : 'start',
        theme: 'codekid_theme',
        grid: { spacing: 20, length: 3, colour: '#ccc', snap: true },
        trashcan: true,
        move: { scrollbars: true, drag: true, wheel: false },
        zoom: {
          controls: true,
          wheel: true,
          startScale: isMobile ? 0.7 : 1.0,
          maxScale: 3,
          minScale: 0.3,
          scaleSpeed: 1.2
        }
      })

      if (data.blocks_data && data.blocks_data !== '{}') {
        const json = JSON.parse(data.blocks_data)
        if (json.blocks) {
          Blockly.serialization.workspaces.load(json, workspace)
        }
        if (json.text_code) {
          textCode.value = json.text_code
        }
        if (json.codingMode) {
          codingMode.value = json.codingMode
        }
      }
    }
    
  } catch (error) {
    console.error('Failed to load project', error)
  }
})

onBeforeUnmount(() => {
  if (workspace) {
    workspace.dispose()
  }
})

const getRotation = (dir: string) => {
  if (project.value?.project_type === 'draw') return '';
  switch (dir) {
    case 'NORTH': return 'rotate(0deg)';
    case 'EAST': return 'rotate(90deg)';
    case 'SOUTH': return 'rotate(180deg)';
    case 'WEST': return 'rotate(270deg)';
    default: return 'rotate(0deg)';
  }
}

const toggleCell = (x: number, y: number) => {
  if (project.value?.project_type !== 'maze') return;

  if (activeTool.value === 'start') {
    if (world.value.target.x === x && world.value.target.y === y) return;
    world.value.obstacles = world.value.obstacles.filter(o => o.x !== x || o.y !== y)
    world.value.playerStart = { x, y }
    engine = new ExecutionEngine(world.value)
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  } else if (activeTool.value === 'goal') {
    if (world.value.playerStart.x === x && world.value.playerStart.y === y) return;
    world.value.obstacles = world.value.obstacles.filter(o => o.x !== x || o.y !== y)
    world.value.target = { x, y }
  } else if (activeTool.value === 'wall') {
    if (world.value.playerStart.x === x && world.value.playerStart.y === y) return;
    if (world.value.target.x === x && world.value.target.y === y) return;
    if (!world.value.obstacles.find(o => o.x === x && o.y === y)) {
      world.value.obstacles.push({ x, y })
    }
  } else if (activeTool.value === 'erase') {
    world.value.obstacles = world.value.obstacles.filter(o => o.x !== x || o.y !== y)
    if (world.value.target.x === x && world.value.target.y === y) {
      world.value.target = { x: -1, y: -1 }
    }
  }
}

let execTimeout: any = null;

const handleRun = async () => {
  handleReset()
  parseErrors.value = []
  let commands = []

  if (codingMode.value === 'text') {
    const result = TextParser.parse(textCode.value)
    if (result.errors.length > 0) {
      parseErrors.value = result.errors
      return
    }
    commands = result.commands
  } else {
    if (!workspace) return
    commands = BlockParser.parseWorkspace(workspace)
  }
  
  if (commands.length === 0) {
    alert("Add some code first!")
    return
  }
  
  if (window.innerWidth < 768) {
    activeTab.value = 'preview'
  }
  
  engine.loadProgram(commands)
  
  const executeNext = () => {
    engine.step()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
    
    if (engineState.value.status === 'RUNNING') {
      execTimeout = setTimeout(executeNext, 300)
    }
  }
  executeNext()
}

const handleReset = () => {
  if (execTimeout) clearTimeout(execTimeout)
  engine.reset()
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}

const saveProject = async () => {
  if (!workspace || !project.value) return
  saving.value = true
  try {
    const json = Blockly.serialization.workspaces.save(workspace) as any
    json.codekid_world = world.value
    json.text_code = textCode.value
    json.codingMode = codingMode.value

    await api.put(`/projects/${project.value.id}`, {
      blocks_data: JSON.stringify(json)
    })
  } catch (error) {
    console.error('Failed to save project', error)
  } finally {
    saving.value = false
  }
}
</script>
"""

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Rewritten ProjectEditorView.vue completely.")
