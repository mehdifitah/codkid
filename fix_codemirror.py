import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Replace the current blockly div section with the split view
old_html = """        <!-- Blockly Div needs absolute positioning to fill available flex space reliably on mobile -->
        <div class="flex-1 relative w-full h-full">
           <div ref="blocklyDiv" class="absolute inset-0 blockly-custom-theme" dir="ltr"></div>
        </div>"""

new_html = """        <!-- Workspace Areas -->
        <div class="flex-1 relative w-full h-full overflow-hidden">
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

if old_html in content:
    content = content.replace(old_html, new_html)
    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)
    print("Successfully injected Codemirror area!")
else:
    print("Could not find the target HTML to replace!")
