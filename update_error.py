import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Add ERROR banner for generic runtime errors
error_banner_old = """              <!-- Status Indicator -->
              <div class="absolute top-3 right-3 flex items-center gap-2 bg-black/50 rounded-full px-3 py-1 z-30" dir="ltr">"""

error_banner_new = """              <!-- Runtime Error Indicator -->
              <div v-if="engineState?.status === 'ERROR'" class="absolute top-1/4 left-1/2 -translate-x-1/2 w-full max-w-[80%] bg-red-100 border-4 border-red-500 rounded-2xl shadow-2xl p-4 z-50 text-center" dir="ltr">
                <span class="text-4xl mb-2 block">⚠️</span>
                <h3 class="font-black text-red-800 text-lg mb-1">Runtime Error</h3>
                <p class="text-red-700 font-bold text-sm leading-snug">{{ engineState?.friendlyError || engineState?.errorMessage || 'Something went wrong.' }}</p>
                <div v-if="engineState?.activeLine" class="mt-2 text-xs text-red-500 font-bold">Line: {{ engineState.activeLine }}</div>
              </div>

              <!-- Status Indicator -->
              <div class="absolute top-3 right-3 flex items-center gap-2 bg-black/50 rounded-full px-3 py-1 z-30" dir="ltr">"""

content = content.replace(error_banner_old, error_banner_new)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Added detailed Error banner to ProjectEditorView.vue")
