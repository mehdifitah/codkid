import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# We need to extract the Preview pane and replace it.
# The preview pane is everything inside this div:
# <div :class="['lg:w-[45%] lg:order-2 flex-col items-center justify-center p-2 sm:p-4 relative w-full h-full shrink-0 overflow-y-auto' ...]"
# up to the start of "<!-- Workspace Areas -->"

start_str = "<!-- Right/Top: Output Preview (Maze/Story/Draw) -->"
end_str = "<!-- Workspace Areas -->"

if start_str in content and end_str in content:
    start_idx = content.find(start_str)
    end_idx = content.find(end_str)
    
    new_preview_section = """<!-- Right/Top: Output Preview -->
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
                <div v-for="(val, key) in engineState.variables" :key="key">> {{ key }}: {{ val }}</div>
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
    
    content = content[:start_idx] + new_preview_section + content[end_idx:]
    
    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)
    print("Successfully replaced Preview Section!")
else:
    print("Could not find start or end strings!")
