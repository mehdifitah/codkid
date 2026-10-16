import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

guide_html = """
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
"""

# Insert this before the end of the template v-if="project?.project_type === 'maze'"
end_maze_tag = "</div>\n            </div>\n        </template>"
content = content.replace(end_maze_tag, "</div>\n            </div>" + guide_html + "        </template>")

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Added How to Play guide")
