import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_canvas = """            <div class="flex-1 overflow-y-auto flex flex-col gap-2">
              <div class="opacity-50">> System initialized.</div>
              <div v-if="engineState?.variables">
                <div v-for="(val, key) in engineState.variables" :key="key">> {{ key }}: {{ val }}</div>
              </div>
              <div class="mt-auto opacity-50 text-xs">Waiting for commands...</div>
            </div>"""

new_canvas = """            <div class="flex-1 overflow-y-auto flex flex-col gap-2">
              <div class="opacity-50">> System initialized.</div>
              <div v-if="engineState?.variables">
                <div v-for="(val, key) in engineState.variables" :key="key">VAR {{ key }}: {{ val }}</div>
              </div>
              <div v-if="engineState?.consoleOutput">
                <div v-for="(line, idx) in engineState.consoleOutput" :key="'out'+idx">> {{ line }}</div>
              </div>
              <div class="mt-auto opacity-50 text-xs">Waiting for commands...</div>
            </div>"""

content = content.replace(old_canvas, new_canvas)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated Blank Canvas preview rendering")
