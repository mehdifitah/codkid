import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# 1. Left Preview / Right Editor
content = content.replace("'lg:w-[45%] lg:order-2", "'lg:w-[45%] lg:order-1")
content = content.replace("border-l-0 lg:border-l-[6px]", "border-b lg:border-b-0 lg:border-r-[6px]")
content = content.replace("'flex-1 lg:order-1 h-full", "'flex-1 lg:order-2 h-full")

# 2. dir="ltr" for text editor
content = content.replace(
    """<div v-if="codingMode === 'text'" class="absolute inset-0 overflow-hidden flex flex-col bg-[#1e1e1e] text-left">""",
    """<div v-if="codingMode === 'text'" class="absolute inset-0 overflow-hidden flex flex-col bg-[#1e1e1e] text-left" dir="ltr">"""
)

# 3. Separate Execute, Stop, Reset buttons
old_buttons = """        <!-- Sticky Bottom Controls -->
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
        </div>"""

new_buttons = """        <!-- Sticky Bottom Controls -->
        <div :class="[
          'flex gap-2 p-2 sm:p-4 shrink-0 z-30 shadow-[0_-4px_6px_-1px_rgba(0,0,0,0.05)] relative',
          theme === 'kids' ? 'bg-white border-t-2 border-slate-200' : 'bg-slate-900 border-t border-slate-800'
        ]">
          <button @click="handleRun" :disabled="status === 'RUNNING'" :class="[
            'flex-[2] flex items-center justify-center transition-all disabled:opacity-50 disabled:cursor-not-allowed group',
            theme === 'kids' 
              ? 'bg-green-500 text-white py-3 sm:py-4 rounded-2xl sm:rounded-3xl font-black text-base sm:text-xl shadow-[0_6px_0_rgb(22,163,74)] hover:bg-green-400 hover:shadow-[0_2px_0_rgb(22,163,74)] hover:translate-y-1 active:shadow-none active:translate-y-1.5' 
              : 'bg-teal-600 hover:bg-teal-500 text-white py-3.5 rounded-xl font-bold text-sm shadow-md'
          ]">
            <span :class="['mr-2 transition-transform group-hover:scale-125', theme === 'kids' ? 'text-xl sm:text-2xl' : 'text-lg']">▶</span>
            Execute
          </button>
          
          <button @click="handleStop" :disabled="status !== 'RUNNING' && status !== 'WAITING_FOR_INPUT' && status !== 'WAITING'" :class="[
            'flex-1 flex items-center justify-center transition-all disabled:opacity-50 disabled:cursor-not-allowed group',
            theme === 'kids' 
              ? 'bg-red-500 text-white py-3 sm:py-4 rounded-2xl sm:rounded-3xl font-black text-sm sm:text-xl shadow-[0_6px_0_rgb(220,38,38)] hover:bg-red-400 hover:shadow-[0_2px_0_rgb(220,38,38)] hover:translate-y-1 active:shadow-none active:translate-y-1.5' 
              : 'bg-slate-800 hover:bg-slate-700 text-red-400 py-3.5 rounded-xl font-bold text-sm shadow-md border border-slate-700'
          ]">
            ⏹ Stop
          </button>

          <button @click="handleReset" :class="[
            'flex-1 flex items-center justify-center transition-all disabled:opacity-50 disabled:cursor-not-allowed group',
            theme === 'kids' 
              ? 'bg-slate-200 text-slate-600 py-3 sm:py-4 rounded-2xl sm:rounded-3xl font-black text-sm sm:text-xl shadow-[0_6px_0_rgb(148,163,184)] hover:shadow-[0_2px_0_rgb(148,163,184)] hover:translate-y-1 active:shadow-none active:translate-y-1.5' 
              : 'bg-slate-800 hover:bg-slate-700 text-slate-200 py-3.5 rounded-xl font-bold text-sm shadow-md border border-slate-700'
          ]">
            ↺ Reset
          </button>
        </div>"""

content = content.replace(old_buttons, new_buttons)

# 4. Interactive Story Template Rewrite
old_story = """        <!-- INTERACTIVE STORY PREVIEW -->
        <template v-else-if="project?.project_type === 'story'">
          <div class="my-auto w-full flex flex-col items-center py-4">
            <div class="w-full max-w-[450px] aspect-video bg-indigo-50 border-[6px] border-indigo-200 rounded-[2rem] shadow-2xl relative mx-auto overflow-hidden flex items-end justify-center pb-4 transition-colors duration-1000"
                 :style="{ backgroundColor: engineState?.sceneBackground === 'forest' ? '#14532d' : engineState?.sceneBackground === 'castle' ? '#475569' : engineState?.sceneBackground === 'village' ? '#78350f' : '#cbd5e1' }">
              
              <div class="absolute inset-0 flex items-center justify-center pointer-events-none opacity-20">
                <span class="text-[12rem]">{{ engineState?.sceneBackground === 'forest' ? '🌲' : engineState?.sceneBackground === 'castle' ? '🏰' : engineState?.sceneBackground === 'village' ? '🏡' : '🏠' }}</span>
              </div>

              <!-- Characters -->
              <div v-for="char in engineState?.characters" :key="char.name" class="relative z-20 flex flex-col items-center mx-4 transition-all duration-500">
                <div v-if="engineState?.speechCharacter === char.name && engineState?.speechMessage" class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 bg-white text-slate-800 border-2 border-slate-200 px-4 py-2 rounded-2xl shadow-xl font-bold whitespace-nowrap text-sm sm:text-lg animate-bounce z-50">
                  {{ engineState.speechMessage }}
                  <!-- Speech bubble tail -->
                  <div class="absolute top-full left-1/2 -translate-x-1/2 -mt-1 border-4 border-transparent border-t-white"></div>
                </div>
                <span class="text-6xl sm:text-8xl drop-shadow-xl filter">{{ char.name === 'Luna' ? '🧙‍♀️' : '🧙‍♂️' }}</span>
                <span class="mt-2 font-black text-white bg-black/50 px-2 rounded-full text-xs">{{ char.name }}</span>
              </div>
              
              <!-- Choice Buttons overlay -->
              <div v-if="engineState?.activeQuestion" class="absolute inset-0 bg-black/50 z-50 flex flex-col items-center justify-center p-4">
                <h3 class="text-white font-black text-xl mb-4 text-center">{{ engineState.activeQuestion.text }}</h3>
                <div class="flex flex-col gap-3 w-full max-w-[250px]">
                  <button v-for="(opt, idx) in engineState.activeQuestion.options" :key="idx"
                          @click="answerQuestion(idx)"
                          class="w-full py-3 bg-indigo-600 hover:bg-indigo-500 text-white font-bold rounded-xl shadow-lg border-2 border-indigo-400">
                    {{ opt }}
                  </button>
                </div>
              </div>
            </div>
          </div>
        </template>"""

new_story = """        <!-- INTERACTIVE STORY PREVIEW -->
        <template v-else-if="project?.project_type === 'story'">
          <div class="w-full h-full flex flex-col items-center justify-center p-2 sm:p-4">
            <div class="w-full max-w-[500px] bg-slate-900 border-4 border-slate-700 rounded-xl overflow-hidden shadow-2xl flex flex-col relative" style="aspect-ratio: 4/3;">
              
              <!-- Story Stage Background -->
              <div class="flex-1 relative transition-colors duration-1000 overflow-hidden"
                   :style="{ backgroundColor: engineState?.sceneBackground === 'forest' ? '#14532d' : engineState?.sceneBackground === 'castle' ? '#334155' : engineState?.sceneBackground === 'village' ? '#78350f' : '#0f172a' }">
                
                <!-- Background Decoration -->
                <div class="absolute inset-0 flex items-center justify-center pointer-events-none opacity-30 select-none">
                  <span class="text-[12rem]">{{ engineState?.sceneBackground === 'forest' ? '🌲' : engineState?.sceneBackground === 'castle' ? '🏰' : engineState?.sceneBackground === 'village' ? '🏡' : '' }}</span>
                </div>

                <!-- Characters -->
                <div class="absolute inset-0 flex items-end justify-center pb-4">
                  <div v-for="char in engineState?.characters" :key="char.name" class="relative z-20 flex flex-col items-center mx-6 transition-all duration-500">
                    <span class="text-7xl sm:text-8xl drop-shadow-2xl filter">{{ char.name === 'Luna' ? '🧙‍♀️' : char.name === 'Merlin' ? '🧙‍♂️' : '👤' }}</span>
                  </div>
                </div>
              </div>

              <!-- Dialogue / Visual Novel Panel -->
              <div class="h-1/3 bg-white border-t-4 border-slate-200 relative shrink-0 p-4 flex flex-col" dir="ltr">
                <template v-if="engineState?.speechMessage">
                  <!-- Name plate -->
                  <div class="absolute -top-4 left-4 bg-indigo-600 text-white px-4 py-1 rounded-full font-black text-sm shadow-md border-2 border-white">
                    {{ engineState.speechCharacter || '???' }}
                  </div>
                  <!-- Message text -->
                  <div class="mt-2 text-slate-800 font-bold text-base sm:text-lg leading-snug overflow-y-auto w-full break-words">
                    {{ engineState.speechMessage }}
                  </div>
                </template>
                <template v-else-if="engineState?.status === 'WAITING_FOR_INPUT' || engineState?.status === 'RUNNING' || engineState?.status === 'WAITING'">
                  <div class="w-full h-full flex items-center justify-center opacity-50 text-slate-400 font-bold italic">
                    ...
                  </div>
                </template>
                <template v-else>
                  <div class="w-full h-full flex items-center justify-center opacity-50 text-slate-400 font-bold italic">
                    Story not playing
                  </div>
                </template>
              </div>

              <!-- Choice Buttons Overlay -->
              <div v-if="engineState?.activeQuestion" class="absolute inset-0 bg-black/60 z-50 flex flex-col items-center justify-center p-6 backdrop-blur-sm" dir="ltr">
                <div class="bg-white p-6 rounded-2xl shadow-2xl w-full max-w-[350px] border-4 border-indigo-300">
                  <h3 class="text-slate-800 font-black text-xl mb-6 text-center leading-tight">{{ engineState.activeQuestion.text }}</h3>
                  <div class="flex flex-col gap-3 w-full">
                    <button v-for="(opt, idx) in engineState.activeQuestion.options" :key="idx"
                            @click="answerQuestion(idx)"
                            class="w-full py-4 bg-indigo-50 text-indigo-700 hover:bg-indigo-600 hover:text-white font-black text-lg rounded-xl shadow-sm border-2 border-indigo-200 hover:border-indigo-600 transition-colors">
                      {{ opt }}
                    </button>
                  </div>
                </div>
              </div>
              
              <!-- Status Indicator -->
              <div class="absolute top-3 right-3 flex items-center gap-2 bg-black/50 rounded-full px-3 py-1 z-30" dir="ltr">
                <span class="w-2.5 h-2.5 rounded-full animate-pulse" :class="engineState?.status === 'RUNNING' ? 'bg-green-400' : engineState?.status === 'WAITING' || engineState?.status === 'WAITING_FOR_INPUT' ? 'bg-amber-400' : 'bg-slate-400'"></span>
                <span class="text-white text-xs font-bold uppercase">{{ engineState?.status || 'READY' }}</span>
              </div>
              
            </div>
          </div>
        </template>"""

content = content.replace(old_story, new_story)

# 5. Add handleStop handler
stop_logic = """const handleStop = () => {
  if (execTimeout) clearTimeout(execTimeout)
  engine.currentState.status = 'READY'
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}

const handleReset = () => {"""

content = content.replace("const handleReset = () => {", stop_logic)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ProjectEditorView.vue completely updated with new Layout and Story Stage!")
