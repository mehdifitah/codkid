import codecs
import re

filepath = 'frontend/src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# Replace the Grid block
new_grid = """            <!-- Grid -->
            <div class="flex-1 flex items-center justify-center min-h-0 relative">
              <div :class="[
                'shadow-xl relative transition-all block',
                theme === 'kids' ? 'bg-sky-100/50 p-2 rounded-2xl border-4 border-sky-200 shadow-sky-900/10' : 'bg-slate-800 p-1 rounded-xl border border-slate-700 shadow-black/50 overflow-hidden'
              ]">
                <div class="relative grid gap-1" :style="{ gridTemplateColumns: `repeat(${world.width}, minmax(0, 1fr))` }">
                   
                   <!-- Cells -->
                   <div v-for="y in world.height" :key="'row'+y" class="contents">
                     <div v-for="x in world.width" :key="`cell-${x-1}-${y-1}`" 
                          :class="[
                            'flex items-center justify-center text-xl sm:text-2xl transition-colors duration-300 w-8 h-8 sm:w-12 sm:h-12 relative',
                            theme === 'kids' ? 'rounded-lg' : 'rounded-sm',
                            isObstacle(x-1, y-1) 
                              ? (theme === 'kids' ? 'bg-orange-400 border-b-4 border-orange-500 shadow-inner' : 'bg-slate-900') 
                              : (theme === 'kids' ? 'bg-white border-b-4 border-sky-50 shadow-sm' : 'bg-slate-900/50')
                          ]">
                          
                          <!-- Target -->
                          <span v-if="world.target.x === x-1 && world.target.y === y-1" class="drop-shadow-md z-0">\U0001F3AF</span>
                          
                          <!-- Collectibles -->
                          <span v-if="world.collectibles && world.collectibles.some(c => c.x === x-1 && c.y === y-1)" class="drop-shadow-md text-sm z-0">\U00002B50</span>
                     </div>
                   </div>

                   <!-- Player Overlay (Absolute positioned relative to the inner grid) -->
                   <div class="absolute transition-all duration-300 ease-in-out z-20 flex items-center justify-center pointer-events-none"
                        :style="{
                          left: `calc(${((bumpState?.x ?? engineState.position.x) / world.width) * 100}%)`,
                          top: `calc(${((bumpState?.y ?? engineState.position.y) / world.height) * 100}%)`,
                          width: `calc(${100 / world.width}%)`,
                          height: `calc(${100 / world.height}%)`
                        }">
                        
                        <div class="transition-transform duration-300 drop-shadow-xl text-2xl sm:text-3xl"
                             :style="{ transform: getRotation(engineState.direction) }">
                          <span v-if="theme === 'kids'">\U0001F680</span>
                          <span v-else class="text-indigo-400">\U000025B2</span>
                        </div>

                        <!-- Ouch popup -->
                        <div v-if="status === 'ERROR' && lastError" class="absolute -top-8 bg-red-500 text-white text-[10px] px-2 py-1 rounded-lg font-bold shadow-lg whitespace-nowrap z-50 flex items-center animate-bounce">
                          Ouch! \U0001F9F1
                        </div>
                   </div>
                </div>
              </div>
            </div>"""

content = re.sub(
    r'<!-- Grid -->.*?</div>\s*</div>\s*</div>\s*</div>',
    new_grid,
    content,
    flags=re.DOTALL
)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Updated grid")
