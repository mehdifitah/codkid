<template>
  <div class="h-[100dvh] flex flex-col font-sans overflow-hidden" :class="theme === 'teen' ? 'bg-slate-950 text-slate-100' : 'bg-slate-50 text-slate-900'">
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
        'lg:w-[45%] lg:order-1 flex-col items-center justify-start p-2 sm:p-4 relative w-full h-full shrink-0 overflow-y-auto',
        activeTab === 'preview' ? 'flex' : 'hidden lg:flex',
        theme === 'kids' ? 'bg-gradient-to-b from-slate-100 to-slate-50 border-b lg:border-b-0 lg:border-r-[6px] border-slate-200' : 'bg-slate-950 border-l-0 lg:border-l border-slate-800'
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
              <div v-if="!engineState?.drawnLines?.length" class="text-slate-400 font-bold text-center absolute bottom-4">Put the pen down and move!</div>
            </div>
          </div>
        </template>

        <!-- INTERACTIVE STORY PREVIEW -->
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
              
              <!-- Story Completed Banner -->
              <div v-if="engineState?.status === 'SUCCESS'" class="absolute top-1/4 left-1/2 -translate-x-1/2 w-full max-w-[80%] bg-green-100 border-4 border-green-500 rounded-2xl shadow-2xl p-4 z-50 text-center animate-bounce" dir="ltr">
                <span class="text-4xl mb-2 block">🎉</span>
                <h3 class="font-black text-green-800 text-xl mb-1">Story Completed!</h3>
                <p class="text-green-700 font-bold text-sm leading-snug">You reached the end of the adventure.</p>
              </div>

              <!-- Runtime Error Indicator -->
              <div v-if="engineState?.status === 'ERROR'" class="absolute top-1/4 left-1/2 -translate-x-1/2 w-full max-w-[80%] bg-red-100 border-4 border-red-500 rounded-2xl shadow-2xl p-4 z-50 text-center" dir="ltr">
                <span class="text-4xl mb-2 block">⚠️</span>
                <h3 class="font-black text-red-800 text-lg mb-1">Runtime Error</h3>
                <p class="text-red-700 font-bold text-sm leading-snug">
                  <span v-if="engineState?.errorMessage === 'INFINITE_LOOP'" class="font-mono bg-red-200 px-1 py-0.5 rounded text-red-900 mr-1">TOO_MANY_STEPS:</span>
                  {{ engineState?.friendlyError || engineState?.errorMessage || 'Something went wrong.' }}
                </p>
                <div v-if="engineState?.activeLine" class="mt-2 text-xs text-red-500 font-bold">Line: {{ engineState.activeLine }}</div>
              </div>

              <!-- Status Indicator -->
              <div class="absolute top-3 right-3 flex items-center gap-2 bg-black/50 rounded-full px-3 py-1 z-30" dir="ltr">
                <span class="w-2.5 h-2.5 rounded-full animate-pulse" :class="engineState?.status === 'RUNNING' ? 'bg-green-400' : engineState?.status === 'WAITING' || engineState?.status === 'WAITING_FOR_INPUT' ? 'bg-amber-400' : 'bg-slate-400'"></span>
                <span class="text-white text-xs font-bold uppercase">{{ engineState?.status === 'SUCCESS' ? 'COMPLETED' : (engineState?.status || 'READY') }}</span>
              </div>
              
            </div>
          </div>
        </template>

        <!-- BLANK CANVAS PREVIEW -->
        <template v-else>
          <div class="w-full h-full flex flex-col items-center justify-start p-2 sm:p-4 relative">
            
            <!-- Stage Setup Panel -->
            <div v-if="!showStageSetup" class="absolute top-4 right-4 z-50">
               <button @click="showStageSetup = true" class="px-4 py-2 bg-indigo-600 text-white font-bold rounded-lg shadow hover:bg-indigo-500 text-sm">
                 ⚙️ Stage Setup
               </button>
            </div>
            
            <div v-if="showStageSetup" class="absolute inset-0 z-50 bg-black/50 flex items-center justify-center p-4">
               <div class="bg-white rounded-2xl w-full max-w-md max-h-[90%] overflow-y-auto shadow-2xl p-6 relative text-left">
                 <button @click="showStageSetup = false" class="absolute top-4 right-4 text-slate-400 hover:text-slate-800 text-xl font-bold">×</button>
                 <h2 class="text-2xl font-black text-slate-800 mb-6">Stage Setup</h2>
                 
                 <div class="mb-6">
                   <label class="block text-sm font-bold text-slate-700 mb-2">Background Scene</label>
                   <select v-model="engineState.sceneBackground" class="w-full p-3 border-2 border-slate-200 rounded-xl font-bold text-slate-700">
                     <option value="">Blank (White)</option>
                     <option value="grass">Grass Field</option>
                     <option value="sky">Blue Sky</option>
                     <option value="space">Deep Space</option>
                   </select>
                 </div>
                 
                 <h3 class="text-lg font-bold text-slate-800 mb-3 border-b-2 border-slate-100 pb-2">Objects</h3>
                 
                 <div v-for="(obj, idx) in engineState.objects" :key="idx" class="bg-slate-50 p-4 rounded-xl border border-slate-200 mb-3 relative">
                   <button @click="engineState.objects.splice(idx, 1)" class="absolute top-2 right-2 text-red-500 hover:text-red-700 font-bold text-xs bg-red-100 px-2 py-1 rounded">Remove</button>
                   <div class="grid grid-cols-2 gap-3 mb-3">
                     <div>
                       <label class="block text-xs font-bold text-slate-500 mb-1">ID (Name)</label>
                       <input type="text" v-model="obj.id" class="w-full p-2 border border-slate-200 rounded text-sm font-bold" />
                     </div>
                     <div>
                       <label class="block text-xs font-bold text-slate-500 mb-1">Type</label>
                       <select v-model="obj.type" class="w-full p-2 border border-slate-200 rounded text-sm font-bold">
                         <option value="character">Character</option>
                         <option value="coin">Coin</option>
                         <option value="star">Star</option>
                         <option value="goal">Goal</option>
                         <option value="decoration">Decoration</option>
                       </select>
                     </div>
                   </div>
                   <div class="grid grid-cols-2 gap-3">
                     <div>
                       <label class="block text-xs font-bold text-slate-500 mb-1">Start X (0-400)</label>
                       <input type="number" v-model.number="obj.x" class="w-full p-2 border border-slate-200 rounded text-sm font-bold" />
                     </div>
                     <div>
                       <label class="block text-xs font-bold text-slate-500 mb-1">Start Y (0-300)</label>
                       <input type="number" v-model.number="obj.y" class="w-full p-2 border border-slate-200 rounded text-sm font-bold" />
                     </div>
                   </div>
                 </div>
                 
                 <button @click="engineState.objects.push({ id: 'obj' + (engineState.objects.length + 1), type: 'character', x: 50, y: 50, visible: true })" class="w-full py-3 bg-slate-100 hover:bg-slate-200 border-2 border-dashed border-slate-300 rounded-xl font-bold text-slate-600 mb-4">
                   + Add Object
                 </button>
                 
                 <button @click="saveStageSetup" class="w-full py-4 bg-green-500 hover:bg-green-600 text-white font-black text-lg rounded-xl shadow border-b-4 border-green-700 active:translate-y-1 active:border-b-0 transition-all">
                   Save Stage
                 </button>
               </div>
            </div>

            <!-- The Stage -->
            <div class="w-full max-w-[500px] bg-white border-4 border-slate-700 rounded-xl overflow-hidden shadow-2xl relative shrink-0" style="aspect-ratio: 4/3;">
              
              <!-- Background -->
              <div class="absolute inset-0 transition-colors duration-500"
                   :style="{ backgroundColor: engineState?.sceneBackground === 'grass' ? '#4ade80' : engineState?.sceneBackground === 'sky' ? '#7dd3fc' : engineState?.sceneBackground === 'space' ? '#0f172a' : '#ffffff' }">
              </div>
              
              <!-- Score Display -->
              <div v-if="engineState?.score !== undefined" class="absolute top-4 left-4 bg-yellow-400 border-4 border-yellow-500 rounded-2xl px-4 py-2 shadow-lg z-30">
                <span class="font-black text-yellow-900 text-xl tracking-wide">SCORE: {{ engineState.score }}</span>
              </div>

              <!-- Output Box -->
              <div v-if="engineState?.speechMessage" class="absolute bottom-4 left-1/2 -translate-x-1/2 w-[90%] bg-white border-4 border-slate-800 rounded-2xl p-4 shadow-xl z-40 text-center font-bold text-lg text-slate-800 break-words">
                {{ engineState.speechMessage }}
              </div>

              <!-- Runtime Error Indicator -->
              <div v-if="engineState?.status === 'ERROR'" class="absolute top-1/4 left-1/2 -translate-x-1/2 w-full max-w-[85%] bg-red-100 border-4 border-red-500 rounded-2xl shadow-2xl p-4 z-50 text-center" dir="ltr">
                <span class="text-4xl mb-2 block">⚠️</span>
                <h3 class="font-black text-red-800 text-lg mb-1">Runtime Error</h3>
                <p class="text-red-700 font-bold text-sm leading-snug">
                  <span v-if="engineState?.errorMessage === 'INFINITE_LOOP'" class="font-mono bg-red-200 px-1 py-0.5 rounded text-red-900 mr-1">TOO_MANY_STEPS:</span>
                  {{ engineState?.friendlyError || engineState?.errorMessage || 'Something went wrong.' }}
                </p>
                <div v-if="engineState?.activeLine" class="mt-2 text-xs text-red-500 font-bold">Line: {{ engineState.activeLine }}</div>
              </div>

              <!-- Status Indicator -->
              <div class="absolute top-3 right-3 flex items-center gap-2 bg-black/50 rounded-full px-3 py-1 z-30" dir="ltr">
                <span class="w-2.5 h-2.5 rounded-full animate-pulse" :class="engineState?.status === 'RUNNING' ? 'bg-green-400' : engineState?.status === 'ERROR' ? 'bg-red-400' : 'bg-slate-400'"></span>
                <span class="text-white text-xs font-bold uppercase">{{ engineState?.status === 'SUCCESS' ? 'COMPLETED' : (engineState?.status || 'READY') }}</span>
              </div>

              <!-- Objects -->
              <div v-for="obj in engineState?.objects" :key="obj.id" 
                   v-show="obj.visible !== false"
                   class="absolute flex items-center justify-center transition-all duration-300"
                   :style="{ left: `${(obj.x / 400) * 100}%`, top: `${(obj.y / 300) * 100}%`, transform: 'translate(-50%, -50%)' }">
                   
                   <span v-if="obj.type === 'character'" class="text-6xl drop-shadow-lg filter">👾</span>
                   <span v-else-if="obj.type === 'coin'" class="text-5xl drop-shadow-md filter animate-bounce">🪙</span>
                   <span v-else-if="obj.type === 'star'" class="text-5xl drop-shadow-md filter">⭐</span>
                   <span v-else-if="obj.type === 'goal'" class="text-6xl drop-shadow-md filter">🏁</span>
                   <span v-else-if="obj.type === 'decoration'" class="text-5xl drop-shadow-md filter">🌳</span>
                   
                   <!-- Name Label -->
                   <div class="absolute -bottom-6 bg-black/60 text-white text-[10px] font-bold px-2 py-0.5 rounded-full whitespace-nowrap">
                     {{ obj.id }}
                   </div>
              </div>
            </div>

            <!-- Compact Console Output -->
            <div class="w-full max-w-[500px] mt-4 bg-slate-800 rounded-xl shadow-lg border border-slate-700 p-3 text-green-400 font-mono flex flex-col flex-1 min-h-[100px] max-h-[150px]" dir="ltr">
              <div class="flex justify-between items-center mb-2 border-b border-slate-600 pb-1">
                 <h3 class="text-slate-300 text-xs font-bold uppercase tracking-wider">Console</h3>
                 <div class="text-[10px] text-slate-500">Output Log</div>
              </div>
              <div class="flex-1 overflow-y-auto flex flex-col gap-1 text-xs">
                <div class="opacity-50">> System initialized.</div>
                <div v-if="engineState?.status === 'ERROR'" class="text-red-400 font-bold">
                  > ERROR: {{ engineState?.errorMessage === 'INFINITE_LOOP' ? 'TOO_MANY_STEPS: ' : '' }}{{ engineState?.friendlyError || engineState?.errorMessage }}
                </div>
                <div v-if="engineState?.variables">
                  <div v-for="(val, key) in engineState.variables" :key="key">VAR {{ key }}: {{ val }}</div>
                </div>
                <div v-if="engineState?.consoleOutput">
                  <div v-for="(line, idx) in engineState.consoleOutput" :key="'out'+idx">> {{ line }}</div>
                </div>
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
        'flex-1 lg:order-2 h-full w-full relative z-0 flex-col',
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
        
        <!-- Examples Bar -->
        <div v-if="codingMode === 'text'" class="flex gap-2 p-2 bg-[#1e1e1e] border-b border-slate-700 shrink-0 z-20 overflow-x-auto">
          <span class="text-xs text-slate-400 font-bold self-center whitespace-nowrap">Examples:</span>
          <template v-if="project?.project_type === 'draw'">
            <button @click="textCode = `penDown();

for (int i=0; i<4; i++) {
  move(100);
  turnRight(90);
}
`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Square</button>
            <button @click="textCode = `penDown();

for (int i=0; i<3; i++) {
  move(100);
  turnRight(120);
}
`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Triangle</button>
            <button @click="textCode = `penDown();

for (int i=0; i<5; i++) {
  move(100);
  turnRight(144);
}
`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Star</button>
          </template>
          <template v-else-if="project?.project_type === 'story'">
            <button @click="textCode = `scene('forest');
show('Luna');
say('Luna', 'Welcome to my story!');
wait(2);
scene('castle');
say('Luna', 'Now we are at the castle!');
`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">My First Story</button>
            <button @click="textCode = `scene('village');
show('Luna');

int choice = ask('Where should we go?', 'Forest', 'Castle');

if (choice == 1) {
    scene('forest');
    say('Luna', 'Let\'s explore the trees!');
} else {
    scene('castle');
    say('Luna', 'Let\'s visit the castle!');
}
`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Choose Your Adventure</button>
            <button @click="textCode = `scene('castle');
show('Merlin');
int key = ask('Do you have the secret key?', 'Yes', 'No');
if (key == 1) {
    say('Merlin', 'You may enter!');
} else {
    say('Merlin', 'Go away!');
}
`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">The Secret Key</button>
          </template>
          <template v-else-if="project?.project_type === 'free'">
            <button @click="world.objects=[{id:'hero',type:'character',x:50,y:150,visible:true}]; textCode = `move(\'hero\', 50, 0);
`; showStageSetup=false;" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Move My Character</button>
            <button @click="world.objects=[{id:'hero',type:'character',x:50,y:150,visible:true},{id:'coin1',type:'coin',x:150,y:150,visible:true}]; textCode = `int score = 0;
move(\'hero\', 100, 0);
if (touching(\'hero\', \'coin1\')) {
  hide(\'coin1\');
  score = score + 10;
}
showScore(score);
`; showStageSetup=false;" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Collect a Coin</button>
            <button @click="world.objects=[{id:'hero',type:'character',x:50,y:150,visible:true}]; textCode = `for (int i=0; i<5; i++) {
  move(\'hero\', 20, 0);
}
`; showStageSetup=false;" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Repeat Movement</button>
            <button @click="world.objects=[{id:'hero',type:'character',x:200,y:150,visible:true}]; textCode = ``; showStageSetup=false;" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Start Empty</button>
          </template>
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
           <div v-if="codingMode === 'text'" class="absolute inset-0 overflow-hidden flex flex-col bg-[#1e1e1e] text-left" dir="ltr">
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
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed, onBeforeUnmount, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'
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

const auth = useAuthStore()
const route = useRoute()
const router = useRouter()
const blocklyDiv = ref<HTMLElement | null>(null)
let workspace: Blockly.WorkspaceSvg | null = null

const project = ref<any>(null)
const saving = ref(false)
const theme = computed(() => auth.theme || 'kids')

const activeTab = ref<'code'|'preview'>('code')
const codingMode = ref<'blocks'|'text'>('blocks')
const textCode = ref('move();\n')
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
  } else if (type === 'free') {
    xml += `
    <category name="Movement" colour="230">
      <block type="codekid_move_object"></block>
    </category>
    <category name="Objects" colour="290">
      <block type="codekid_show_object"></block>
      <block type="codekid_hide_object"></block>
    </category>
    <category name="Interactions" colour="210">
      <block type="codekid_touching"></block>
    </category>
    <category name="Logic" colour="210">
      <block type="codekid_if_else"></block>
      <block type="codekid_if"></block>
    </category>
    <category name="Loops" colour="120">
      <block type="codekid_repeat"></block>
    </category>
    <category name="Output" colour="160">
      <block type="codekid_show_score"></block>
      <block type="codekid_print"></block>
    </category>
    <category name="Variables" colour="330">
      <block type="codekid_set_variable"></block>
      <block type="codekid_increment"></block>
    </category>`
  } else if (type === 'free') {
    xml += `
    <category name="Movement" colour="230">
      <block type="codekid_move_object"></block>
    </category>
    <category name="Objects" colour="290">
      <block type="codekid_show_object"></block>
      <block type="codekid_hide_object"></block>
    </category>
    <category name="Interactions" colour="210">
      <block type="codekid_touching"></block>
    </category>
    <category name="Logic" colour="210">
      <block type="codekid_if_else"></block>
      <block type="codekid_if"></block>
    </category>
    <category name="Loops" colour="120">
      <block type="codekid_repeat"></block>
    </category>
    <category name="Output" colour="160">
      <block type="codekid_show_score"></block>
      <block type="codekid_print"></block>
    </category>
    <category name="Variables" colour="330">
      <block type="codekid_set_variable"></block>
      <block type="codekid_increment"></block>
    </category>`
  } else if (type === 'story') {
    xml += `
    <category name="Characters" colour="290">
      <block type="codekid_show"></block>
      <block type="codekid_hide"></block>
      <block type="codekid_say_character"></block>
    </category>
    <category name="Scenes" colour="260">
      <block type="codekid_change_scene"></block>
      <block type="codekid_wait"></block>
    </category>
    <category name="Interaction" colour="210">
      <block type="codekid_ask"></block>
    </category>
    <category name="Logic" colour="210">
      <block type="codekid_if_else"></block>
      <block type="codekid_if"></block>
    </category>
    <category name="Variables" colour="330">
      <block type="codekid_set_variable"></block>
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
        textCode.value = "penDown();\n\nfor (int i=0; i<4; i++) {\n  move(100);\n  turnRight(90);\n}\n";
      } else if (data.project_type === 'story') {
        textCode.value = "scene(\"village\");\nshow(\"Luna\");\n\nint choice = ask(\"Where should we go?\", \"Forest\", \"Castle\");\n\nif (choice == 1) {\n    scene(\"forest\");\n    say(\"Luna\", \"Let's explore the trees!\");\n} else {\n    scene(\"castle\");\n    say(\"Luna\", \"Let's visit the castle!\");\n}\n";
      } else if (data.project_type === 'free') {
        world.value = {
          width: 400, height: 300,
          playerStart: { x: 50, y: 50 },
          playerStartDirection: 'EAST',
          target: { x: -1, y: -1 },
          obstacles: [],
          objects: [
            { id: 'hero', type: 'character', x: 50, y: 150, visible: true }
          ],
          stageBackground: ''
        };
        textCode.value = "move('hero', 50, 0);\n";
      } else {
        if (data.project_type === 'maze') {
          world.value = {
            width: 6, height: 5,
            playerStart: { x: 1, y: 1 },
            playerStartDirection: 'EAST',
            target: { x: 4, y: 1 },
            obstacles: [{x:2, y:0}, {x:2, y:2}, {x:2, y:3}, {x:3, y:2}]
          };
          textCode.value = "move();\nmove();\nmove();\n";
        } else {
          textCode.value = "move();\nturnRight();\nmove();\n";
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

      if (typeof window !== 'undefined') {
        (window as any).__codekid_workspace = workspace;
        (window as any)._codekid_workspace = workspace;
        (window as any).__codekid_engine = engine;
        (window as any)._codekid_engine = engine;
        (window as any).__codekid_Blockly = Blockly;
        (window as any).__codekid_setTextCode = (code: string) => {
          textCode.value = code;
          codingMode.value = 'text';
        };
        (window as any).__codekid_getTextCode = () => textCode.value;
        (window as any).__codekid_setCodingMode = (mode: 'blocks' | 'text') => {
          codingMode.value = mode;
        };
        (window as any).__codekid_handleRun = handleRun;
        (window as any).__codekid_handleReset = handleReset;
        (window as any).__codekid_handleStop = handleStop;
        (window as any).__codekid_saveProject = saveProject;
      }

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
  if (typeof window !== 'undefined') {
    (window as any).__codekid_workspace = null;
    (window as any)._codekid_workspace = null;
    (window as any).__codekid_engine = null;
    (window as any)._codekid_engine = null;
    (window as any).__codekid_Blockly = null;
    (window as any).__codekid_setTextCode = null;
    (window as any).__codekid_getTextCode = null;
    (window as any).__codekid_setCodingMode = null;
    (window as any).__codekid_handleRun = null;
    (window as any).__codekid_handleReset = null;
    (window as any).__codekid_handleStop = null;
    (window as any).__codekid_saveProject = null;
  }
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

const executeNext = () => {
  const delay = (typeof window !== 'undefined' && (window as any).__codekid_step_delay !== undefined)
    ? (window as any).__codekid_step_delay 
    : 300;

  if (delay === 0) {
    let count = 0;
    while ((engine.currentState.status === 'RUNNING' || engine.currentState.status === 'READY') && count < 250) {
      engine.step();
      count++;
      if (engine.currentState.status !== 'RUNNING') break;
    }
    engineState.value = JSON.parse(JSON.stringify(engine.currentState));
    if (engine.currentState.status === 'RUNNING') {
      execTimeout = setTimeout(executeNext, 0);
    }
  } else {
    engine.step();
    engineState.value = JSON.parse(JSON.stringify(engine.currentState));
    if (engineState.value.status === 'RUNNING') {
      execTimeout = setTimeout(executeNext, delay);
    }
  }
}

const answerQuestion = (index: number) => {
  const q = engineState.value.activeQuestion;
  if (!q) return;
  engine.currentState.variables[q.variable] = index + 1; // 1-indexed option
  engine.currentState.status = 'RUNNING';
  engine.currentState.activeQuestion = undefined;
  if (engine.stack.length > 0) engine.stack[engine.stack.length - 1].pc++;
  engineState.value = JSON.parse(JSON.stringify(engine.currentState));
  
  // Resume the execution loop
  if (execTimeout) clearTimeout(execTimeout);
  executeNext();
}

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
  
  if (execTimeout) clearTimeout(execTimeout);
  executeNext()
}

const handleStop = () => {
  if (execTimeout) clearTimeout(execTimeout)
  engine.currentState.status = 'READY'
  engine.currentState.activeQuestion = undefined
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}

const handleReset = () => {
  if (execTimeout) clearTimeout(execTimeout)
  engine.reset()
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}

const showStageSetup = ref(false)
const saveStageSetup = () => {
  showStageSetup.value = false
  // Copy to world so reset works
  world.value.objects = JSON.parse(JSON.stringify(engineState.value.objects))
  world.value.stageBackground = engineState.value.sceneBackground
  engine.world = world.value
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
