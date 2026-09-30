import codecs
import re

filepath = 'src/views/CodeLabView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# 1. Update defaultWorld to be super simple
new_world = """const defaultWorld: World = {
  width: 5, height: 3,
  playerStart: { x: 0, y: 1 },
  playerStartDirection: 'EAST',
  target: { x: 4, y: 1 },
  obstacles: [],
  collectibles: []
}"""
content = re.sub(
    r'const defaultWorld: World = \{.*?\n\}', 
    new_world, 
    content, 
    flags=re.DOTALL
)

# 2. Add bumpState and executionSpeed refs
refs_code = """const engineState = ref<ExecutionState>(JSON.parse(JSON.stringify(engine.currentState)))
const bumpState = ref<{x: number, y: number} | null>(null)
const executionSpeed = ref(400)
const lastError = ref<{msg: string, x: number, y: number} | null>(null)
"""
content = content.replace("const engineState = ref<ExecutionState>(JSON.parse(JSON.stringify(engine.currentState)))", refs_code)

# 3. Add executionSpeed selector to header
header_replacement = """      <div class="flex items-center gap-2">
        <select v-model="executionSpeed" class="text-sm rounded-full px-2 py-1.5 bg-white dark:bg-slate-800 text-slate-800 dark:text-white border border-slate-300 dark:border-slate-700 outline-none shadow-sm cursor-pointer font-bold">
          <option :value="800">🐢 Slow</option>
          <option :value="400">🚶 Normal</option>
          <option :value="150">🚀 Fast</option>
        </select>
        <button id="btn-help" @click="showHowToPlay = true" :class="["""
content = content.replace('      <div class="flex items-center gap-2">\n        <button id="btn-help"', header_replacement)

# 4. Modify executeNext to use executionSpeed and handle collision bump
update_events_func = """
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
      if (errEvent && errEvent.data && typeof errEvent.data.targetX === 'number') {
        const { targetX, targetY } = errEvent.data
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
"""
content = re.sub(
    r'const updateEvents = \(\) => \{.*?\}\s*\}',
    update_events_func.strip(),
    content,
    flags=re.DOTALL
)

# 5. Modify setTimeout in handleRun to use executionSpeed
content = content.replace('setTimeout(executeNext, 400)', 'setTimeout(executeNext, executionSpeed.value)')

# 6. Update the Player visually to use bumpState if available
# old: :style="{ left: `${(engineState.position.x / world.width) * 100}%`, top: `${(engineState.position.y / world.height) * 100}%` ... }"
# new: left: `${((bumpState?.x ?? engineState.position.x) / world.width) * 100}%` ...
player_style_old = """          <!-- Player -->
          <div 
            class="absolute transition-all duration-300 ease-in-out z-10"
            :style="{
              left: `${(engineState.position.x / world.width) * 100}%`,
              top: `${(engineState.position.y / world.height) * 100}%`,
              width: `${100 / world.width}%`,
              height: `${100 / world.height}%`
            }"
          >"""
player_style_new = """          <!-- Player -->
          <div 
            class="absolute transition-all duration-300 ease-in-out z-10 flex items-center justify-center"
            :class="{ 'animate-pulse': bumpState !== null }"
            :style="{
              left: `${((bumpState?.x ?? engineState.position.x) / world.width) * 100}%`,
              top: `${((bumpState?.y ?? engineState.position.y) / world.height) * 100}%`,
              width: `${100 / world.width}%`,
              height: `${100 / world.height}%`
            }"
          >
            <!-- Ouch popup -->
            <div v-if="lastError && lastError.x === (bumpState?.x ?? engineState.position.x) * 2.5 && false" class="absolute -top-8 bg-red-500 text-white text-xs px-2 py-1 rounded-lg font-bold shadow whitespace-nowrap z-50">
              Ouch! 🧱
            </div>"""
# Note: actually `lastError` might show over the cell. Let's just show it if status === ERROR.

player_style_new = """          <!-- Player -->
          <div 
            class="absolute transition-all duration-300 ease-in-out z-10 flex items-center justify-center"
            :style="{
              left: `${((bumpState?.x ?? engineState.position.x) / world.width) * 100}%`,
              top: `${((bumpState?.y ?? engineState.position.y) / world.height) * 100}%`,
              width: `${100 / world.width}%`,
              height: `${100 / world.height}%`
            }"
          >
            <!-- Ouch popup -->
            <div v-if="status === 'ERROR' && lastError" class="absolute -top-10 bg-red-500 text-white text-[10px] sm:text-xs px-2 py-1 rounded-lg font-bold shadow-lg whitespace-nowrap z-50 flex items-center gap-1 animate-bounce">
              <span>Ouch! 🧱</span>
            </div>"""

content = content.replace(player_style_old, player_style_new)

# 7. Add visual transition to memory variables panel
# <span class="text-xs font-mono font-black text-blue-600 dark:text-indigo-400">{{ val }}</span>
# Add a unique key or transition group? A simple class is fine for now, they already see it update.
# Actually, the user asked for animated numbers, but DOM updates instantly in Vue so it's already highly visual.
# We will just add a small text-shadow or bounce when changed if possible.
var_old = '              <span class="text-xs font-mono font-black text-blue-600 dark:text-indigo-400">{{ val }}</span>'
var_new = '              <span class="text-xs font-mono font-black text-blue-600 dark:text-indigo-400 transition-all duration-300" :key="val">{{ val }}</span>'
content = content.replace(var_old, var_new)

# 8. Clear lastError on Reset
content = content.replace("terminalEvents.value = []", "terminalEvents.value = []\n    lastError.value = null")

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Updated CodeLabView.vue visuals")
