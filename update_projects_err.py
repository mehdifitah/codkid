import codecs
import re

filepath = 'frontend/src/views/ProjectsView.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

new_error = """      console.error("Failed to create project", e)
      let detailedError = "Could not create your project. Please try again."
      if (e.response) {
         detailedError += ` (Status: ${e.response.status})`
         if (e.response.data) {
             detailedError += ` Data: ${JSON.stringify(e.response.data)}`
         }
      }
      errorMsg.value = detailedError"""

content = content.replace("""      console.error("Failed to create project", e)
      errorMsg.value = "Could not create your project. Please try again." """, new_error)

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Updated ProjectsView.vue error logging!")
