import codecs

filepath = 'frontend/src/views/ProjectsView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# ADD project_type to the API POST
content = content.replace("""    const { data } = await api.post('/projects', {
      title: template.title,
      description: template.description
    })""", """    errorMsg.value = ''
    const { data } = await api.post('/projects', {
      title: template.title,
      description: template.description,
      project_type: template.id
    })""")

# ADD Error Handling to Create Project
content = content.replace("""    console.error("Failed to create project")
  }""", """    console.error("Failed to create project", e)
    errorMsg.value = "Could not create your project. Please try again."
  }""")

# ADD Error/Success message ref and logic
content = content.replace("const loading = ref(true)", "const loading = ref(true)\nconst errorMsg = ref('')")

# ADD Delete logic
delete_logic = """const deleteProject = async (id: number) => {
  if (!confirm('Are you sure you want to delete this project?')) return
  try {
    await api.delete(`/projects/${id}`)
    myProjects.value = myProjects.value.filter(p => p.id !== id)
  } catch(e) {
    errorMsg.value = "Could not delete the project."
  }
}
"""
content = content.replace("</script>", delete_logic + "\n</script>")

# ADD Error message visual to Kids Theme (above "My Saved Projects")
kids_error = """        <div v-if="errorMsg" class="mb-4 p-4 bg-red-100 text-red-700 font-bold rounded-2xl border-2 border-red-200">
          {{ errorMsg }}
        </div>
        <h2 class="text-2xl font-black text-gray-800 mb-4">My Saved Projects</h2>"""
content = content.replace('<h2 class="text-2xl font-black text-gray-800 mb-4">My Saved Projects</h2>', kids_error)

# ADD Error message visual to Teen Theme
teen_error = """        <div v-if="errorMsg" class="mb-4 p-4 bg-red-900/50 text-red-400 font-bold rounded-xl border border-red-800/50">
          {{ errorMsg }}
        </div>
        <h2 class="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">My Repositories</h2>"""
content = content.replace('<h2 class="text-sm font-bold text-slate-500 uppercase tracking-widest mb-4">My Repositories</h2>', teen_error)

# Update Kids Project Card Buttons
kids_card = """            <h3 class="text-xl font-black text-amber-900">{{ proj.title }}</h3>
            <p class="text-sm font-bold text-amber-700 mb-4">{{ proj.description || 'Custom Project' }} ({{ proj.project_type || 'free' }})</p>
            <div class="flex gap-2">
              <RouterLink :to="`/projects/${proj.id}`" class="block text-center flex-1 py-3 bg-amber-500 text-white font-black rounded-xl border-b-[4px] border-amber-700 hover:bg-amber-400 active:border-b-0 active:translate-y-1 transition-all">
                Open
              </RouterLink>
              <button @click="deleteProject(proj.id)" class="py-3 px-4 bg-red-500 text-white font-black rounded-xl border-b-[4px] border-red-700 hover:bg-red-400 active:border-b-0 active:translate-y-1 transition-all">
                Delete
              </button>
            </div>"""
content = content.replace("""            <h3 class="text-xl font-black text-amber-900">{{ proj.title }}</h3>
            <p class="text-sm font-bold text-amber-700 mb-4">{{ proj.description || 'Custom Project' }}</p>
            <RouterLink :to="`/projects/${proj.id}`" class="block text-center w-full py-3 bg-amber-500 text-white font-black rounded-xl border-b-[4px] border-amber-700 hover:bg-amber-400 active:border-b-0 active:translate-y-1 transition-all">
              Open
            </RouterLink>""", kids_card)

# Update Teen Project Card Buttons
teen_card = """              <div>
                <h3 class="text-md font-bold text-slate-200">{{ proj.title }}</h3>
                <p class="text-xs text-slate-500">{{ proj.description || 'Custom Build' }} [{{ proj.project_type || 'free' }}]</p>
              </div>
              <div class="flex gap-2">
                <RouterLink :to="`/projects/${proj.id}`" class="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-bold rounded-lg border border-slate-700 transition">
                  Open
                </RouterLink>
                <button @click="deleteProject(proj.id)" class="px-4 py-2 bg-red-900/30 hover:bg-red-900/50 text-red-400 text-xs font-bold rounded-lg border border-red-900/50 transition">
                  Delete
                </button>
              </div>"""
content = content.replace("""              <div>
                <h3 class="text-md font-bold text-slate-200">{{ proj.title }}</h3>
                <p class="text-xs text-slate-500">{{ proj.description || 'Custom Build' }}</p>
              </div>
              <RouterLink :to="`/projects/${proj.id}`" class="px-4 py-2 bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-bold rounded-lg border border-slate-700 transition">
                Open Workspace
              </RouterLink>""", teen_card)


with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Updated ProjectsView.vue!")
