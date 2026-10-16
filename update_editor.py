import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Add codemirror imports
content = content.replace(
    "import { ExecutionEngine } from '../coding-engine/ExecutionEngine'",
    """import { ExecutionEngine } from '../coding-engine/ExecutionEngine'
import { TextParser } from '../coding-engine/TextParser'
import { Codemirror } from 'vue-codemirror'
import { cpp } from '@codemirror/lang-cpp'"""
)

# Add coding mode state and text code state
content = content.replace(
    "const activeTab = ref<'code'|'preview'>('code')",
    """const activeTab = ref<'code'|'preview'>('code')
const codingMode = ref<'blocks'|'text'>('blocks')
const textCode = ref('move();\\nturnRight();\\nmove();\\n')
const parseErrors = ref<string[]>([])
const cmExtensions = [cpp()]"""
)

# Add sub-tabs in the Code tab
code_tab_start = """      <!-- Left/Bottom: Blockly Workspace -->
      <div :class="[
        'flex-1 lg:order-1 h-full w-full relative z-0 flex-col',
        activeTab === 'code' ? 'flex' : 'hidden lg:flex',
        theme === 'kids' ? 'bg-white' : 'bg-[#1e1e1e]'
      ]">"""

new_code_tab_start = """      <!-- Left/Bottom: Workspace -->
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
"""

content = content.replace(code_tab_start, new_code_tab_start)

# Wrap Blockly in v-show and add Codemirror
blockly_wrapper = """        <!-- Blockly Div needs absolute positioning to fill available flex space reliably on mobile -->
        <div class="flex-1 relative w-full h-full">
           <div ref="blocklyDiv" class="absolute inset-0 blockly-custom-theme"></div>
        </div>"""

new_wrapper = """        <!-- Workspace Areas -->
        <div class="flex-1 relative w-full h-full">
           <!-- Blockly Area -->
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
        </div>"""

content = content.replace(blockly_wrapper, new_wrapper)

# Center Blockly function
content = content.replace(
    "const activeTool = ref<'start'|'goal'|'wall'|'erase'>('wall')",
    """const activeTool = ref<'start'|'goal'|'wall'|'erase'>('wall')

const centerBlockly = () => {
  if (workspace) {
    workspace.scrollCenter();
    workspace.zoomToFit();
  }
}"""
)

# Update handleRun to use TextParser if codingMode === 'text'
old_run = """const handleRun = async () => {
  if (!workspace) return
  const commands = BlockParser.parseWorkspace(workspace)
  
  if (commands.length === 0) {
    alert("Add some code blocks first!")
    return
  }"""

new_run = """const handleRun = async () => {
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
  }"""

content = content.replace(old_run, new_run)

# Update load logic in onMounted
old_load = """        if (json.blocks) {
            Blockly.serialization.workspaces.load(json, workspace)
        } else {
            Blockly.serialization.workspaces.load(json, workspace) 
        }"""

new_load = """        if (json.blocks) {
            Blockly.serialization.workspaces.load(json, workspace)
        }
        if (json.text_code) {
            textCode.value = json.text_code
        }
        if (json.codingMode) {
            codingMode.value = json.codingMode
        }"""

content = content.replace(old_load, new_load)

# Update saveProject
old_save = """    const json = Blockly.serialization.workspaces.save(workspace) as any
    json.codekid_world = world.value

    await api.put(`/projects/${project.value.id}`, {"""

new_save = """    const json = Blockly.serialization.workspaces.save(workspace) as any
    json.codekid_world = world.value
    json.text_code = textCode.value
    json.codingMode = codingMode.value

    await api.put(`/projects/${project.value.id}`, {"""

content = content.replace(old_save, new_save)

# Adjust Blockly injection for mobile (horizontalLayout, zoom)
old_inject = """      workspace = Blockly.inject(blocklyDiv.value, {
        toolbox: getToolboxXml(project.value.project_type || 'free'),
        grid: { spacing: 20, length: 3, colour: '#ccc', snap: true },
        trashcan: true,
        move: { scrollbars: true, drag: true, wheel: false },
      })"""

new_inject = """      const isMobile = window.innerWidth < 768;
      workspace = Blockly.inject(blocklyDiv.value, {
        toolbox: getToolboxXml(project.value.project_type || 'free'),
        horizontalLayout: isMobile,
        toolboxPosition: isMobile ? 'end' : 'start',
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
      })"""

content = content.replace(old_inject, new_inject)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated ProjectEditorView.vue with Text Mode and Responsive Blockly")
