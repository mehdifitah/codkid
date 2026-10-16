import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_tab = """        <!-- Text Errors Banner -->
        <div v-if="codingMode === 'text' && parseErrors.length > 0" class="bg-red-100 border-b border-red-200 p-2 shrink-0 z-20 max-h-32 overflow-y-auto">
          <div v-for="err in parseErrors" :key="err" class="text-xs font-bold text-red-600">{{ err }}</div>
        </div>

        <!-- Blockly Area -->"""

new_tab = """        <!-- Text Errors Banner -->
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

        <!-- Blockly Area -->"""

content = content.replace(old_tab, new_tab)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Added Example Buttons")
