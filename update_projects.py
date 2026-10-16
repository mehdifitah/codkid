import codecs

filepath = "frontend/src/views/ProjectsView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Add a Delete button for the Teen theme projects
old_teen_proj = """            <RouterLink :to="`/projects/${proj.id}`" class="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-bold rounded-lg border border-slate-700 transition">
              Open Workspace
            </RouterLink>
          </div>"""

new_teen_proj = """            <div class="flex gap-2">
              <RouterLink :to="`/projects/${proj.id}`" class="px-3 sm:px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-bold rounded-lg border border-slate-700 transition text-center flex-1">
                Open Workspace
              </RouterLink>
              <button @click="deleteProject(proj.id)" class="px-3 sm:px-4 py-2 bg-red-900/50 hover:bg-red-800 text-red-300 text-xs font-bold rounded-lg border border-red-900/50 transition">
                Delete
              </button>
            </div>
          </div>"""

content = content.replace(old_teen_proj, new_teen_proj)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Added Delete button for teens in ProjectsView")
