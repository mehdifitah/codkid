import codecs
import re

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

new_preview = """        <!-- BLANK CANVAS PREVIEW -->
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

              <!-- Status Indicator -->
              <div class="absolute top-3 right-3 flex items-center gap-2 bg-black/50 rounded-full px-3 py-1 z-30" dir="ltr">
                <span class="w-2.5 h-2.5 rounded-full animate-pulse" :class="engineState?.status === 'RUNNING' ? 'bg-green-400' : 'bg-slate-400'"></span>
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
                <div v-if="engineState?.variables">
                  <div v-for="(val, key) in engineState.variables" :key="key">VAR {{ key }}: {{ val }}</div>
                </div>
                <div v-if="engineState?.consoleOutput">
                  <div v-for="(line, idx) in engineState.consoleOutput" :key="'out'+idx">> {{ line }}</div>
                </div>
              </div>
            </div>

          </div>
        </template>"""

content = re.sub(
    r"        <!-- BLANK CANVAS PREVIEW -->\n        <template v-else>.*?</template>",
    new_preview,
    content,
    flags=re.DOTALL
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ProjectEditorView.vue Blank Canvas preview successfully inserted")
