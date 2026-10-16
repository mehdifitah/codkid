import codecs
import re

filepath = 'frontend/src/views/LessonDetailsView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

variables_ui = """
            <div v-if="engineState && Object.keys(engineState.variables).length > 0" class="absolute top-16 right-4 bg-white/90 p-3 rounded-xl shadow-lg border-2 border-amber-200 z-40 text-center">
              <div v-for="(val, key) in engineState.variables" :key="key" class="font-black text-xl text-slate-800">
                <span class="text-amber-500">{{ key }}:</span> {{ val }}
              </div>
            </div>
            
            <!-- The Grid -->"""

content = content.replace("<!-- The Grid -->", variables_ui)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)

print("Added variables UI!")
