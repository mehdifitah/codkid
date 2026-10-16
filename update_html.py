import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# 1. Imports
content = content.replace(
    "import { ExecutionEngine } from '../coding-engine/ExecutionEngine'",
    """import { ExecutionEngine } from '../coding-engine/ExecutionEngine'
import { TextParser } from '../coding-engine/TextParser'
import { Codemirror } from 'vue-codemirror'
import { cpp } from '@codemirror/lang-cpp'"""
)

# 2. State
content = content.replace(
    "const activeTab = ref<'code'|'preview'>('code')",
    """const activeTab = ref<'code'|'preview'>('code')
const codingMode = ref<'blocks'|'text'>('blocks')
const textCode = ref('move();\\n')
const parseErrors = ref<string[]>([])
const cmExtensions = [cpp()]"""
)

# 3. Top Tab Rename
content = content.replace(">📝 Code<", ">📝 Code Editor<")

# 4. Preview Section
start_preview = content.find("<!-- Right/Top: Output Preview (Maze/Story/Draw) -->")
end_preview = content.find("<!-- Blockly Div needs absolute positioning")
if start_preview != -1 and end_preview != -1:
    new_preview = """<!-- Right/Top: Output Preview -->
      <div :class="[
        'lg:w-[45%] lg:order-2 flex-col items-center justify-center p-2 sm:p-4 relative w-full h-full shrink-0 overflow-y-auto',
        activeTab === 'preview' ? 'flex' : 'hidden lg:flex',
        theme === 'kids' ? 'bg-gradient-to-b from-slate-100 to-slate-50 border-l-0 lg:border-l-[6px] border-slate-200' : 'bg-slate-950 border-l-0 lg:border-l border-slate-800'
      ]">
        
        <!-- MAZE BUILDER PREVIEW -->
        <template v-if="project?.project_type === 'maze'">
          <!-- Tool Selector for Maze -->
          <div class="w-full flex justify-center z-40 mb-2 sm:mb-4 shrink-0">
            <div class="bg-white/90 p-1 sm:p-2 rounded-xl sm:rounded-2xl shadow-md border border-slate-200 flex flex-wrap justify-center gap-1 sm:gap-2">
              <button @click="activeTool = 'start'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg font-bold text-xs sm:text-sm', activeTool === 'start' ? 'bg-blue-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">🤖 Start</button>
              <button @click="activeTool = 'goal'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg font-bold text-xs sm:text-sm', activeTool === 'goal' ? 'bg-green-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">🚩 Goal</button>
              <button @click="activeTool = 'wall'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg font-bold text-xs sm:text-sm', activeTool === 'wall' ? 'bg-amber-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">🧱 Wall</button>
              <button @click="activeTool = 'erase'" :class="['px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg font-bold text-xs sm:text-sm', activeTool === 'erase' ? 'bg-red-500 text-white shadow-inner' : 'bg-slate-100 text-slate-600 hover:bg-slate-200']">🧹 Erase</button>
            </div>
          </div>
          <!-- Maze Grid -->
          <div :class="[
            'grid shadow-xl relative mx-auto transition-all z-10 w-full max-w-[320px] sm:max-w-[450px]',
            theme === 'kids' ? 'gap-1 sm:gap-2 bg-white/90 p-2 sm:p-4 rounded-xl sm:rounded-[2rem] border-4 border-amber-200 shadow-amber-900/20' : 'gap-[1px] bg-slate-800 p-[1px] rounded-lg border border-slate-700 overflow-hidden'
          ]" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }">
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
                        class="absolute transition-all duration-300 z-30 drop-shadow-xl"
                        :style="{ transform: getRotation(engineState.direction) }">
                     <span v-if="theme === 'kids'" class="text-2xl sm:text-5xl filter drop-shadow-md block relative">🤖</span>
                     <span v-else class="text-teal-400 text-xl sm:text-4xl block relative">▲</span>
                   </div>
              </div>
            </div>
          </div>
        </template>

        <!-- DRAWING APP PREVIEW -->
        <template v-else-if="project?.project_type === 'draw'">
          <div class="w-full max-w-[400px] aspect-square bg-white border-[6px] border-blue-200 rounded-[2rem] shadow-2xl relative mx-auto overflow-hidden flex items-center justify-center">
            <!-- Drawn Lines -->
            <svg class="absolute inset-0 w-full h-full pointer-events-none z-10" viewBox="0 0 100 100" preserveAspectRatio="none">
              <line v-for="(line, idx) in engineState?.drawnLines" :key="idx"
                    :x1="(line.x1 / world.width) * 100 + (50 / world.width)" 
                    :y1="(line.y1 / world.height) * 100 + (50 / world.height)" 
                    :x2="(line.x2 / world.width) * 100 + (50 / world.width)" 
                    :y2="(line.y2 / world.height) * 100 + (50 / world.height)" 
                    :stroke="line.color || '#3b82f6'" stroke-width="2" stroke-linecap="round" />
            </svg>
            <!-- Turtle Cursor -->
            <div class="absolute transition-all duration-300 z-20"
                 :style="{ 
                   left: `${(engineState?.position.x / world.width) * 100 + (50 / world.width)}%`,
                   top: `${(engineState?.position.y / world.height) * 100 + (50 / world.height)}%`,
                   transform: `translate(-50%, -50%) ${getRotation(engineState?.direction)}`
                 }">
              <span class="text-2xl sm:text-4xl drop-shadow-lg">🐢</span>
            </div>
            <!-- Empty state hint -->
            <div v-if="!engineState?.drawnLines?.length" class="text-slate-300 font-bold text-center absolute bottom-4">Put the pen down and move!</div>
          </div>
        </template>

        <!-- INTERACTIVE STORY PREVIEW -->
        <template v-else-if="project?.project_type === 'story'">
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
        </template>

        <!-- BLANK CANVAS PREVIEW -->
        <template v-else>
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

      """
    
    # We replace from start of preview to the start of the workspace area
    content = content[:start_preview] + new_preview + content[end_preview:]

# 5. Workspace Section (Codemirror & Sub-tabs)
start_workspace = content.find("<!-- Blockly Div needs absolute positioning")
end_workspace = content.find("<!-- Sticky Bottom Controls -->")

if start_workspace != -1 and end_workspace != -1:
    new_workspace = """<!-- Workspace Areas -->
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
      </div>

      """
    
    # Notice we replace the original `flex-1` wrapper that contains the blockly div
    # Wait, in the original file, the wrapper was:
    # <div :class="[ 'flex-1 lg:order-1 h-full w-full relative z-0 flex-col', activeTab === 'code' ? 'flex' : 'hidden lg:flex', theme === 'kids' ? 'bg-white' : 'bg-[#1e1e1e]' ]">
    #   <!-- Blockly Div needs absolute positioning -->
    #   <div class="flex-1 relative w-full h-full"> ... </div>
    # </div>
    # So we should replace the wrapper completely!
    wrapper_start = content.rfind("<div :class=\"[", 0, start_workspace)
    content = content[:wrapper_start] + new_workspace + content[end_workspace:]

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Injected Preview and Workspace HTML")
