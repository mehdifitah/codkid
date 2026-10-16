import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

story_template_old = """        <!-- INTERACTIVE STORY PREVIEW -->
        <template v-else-if="project?.project_type === 'story'">
          <div class="my-auto w-full flex flex-col items-center py-4">
            <div class="w-full max-w-[450px] aspect-video bg-indigo-50 border-[6px] border-indigo-200 rounded-[2rem] shadow-2xl relative mx-auto overflow-hidden flex items-end justify-center pb-4 transition-colors duration-1000"
                 :style="{ backgroundColor: engineState?.sceneBackground === 'forest' ? '#14532d' : engineState?.sceneBackground === 'castle' ? '#475569' : '' }">
              
              <div class="absolute inset-0 flex items-center justify-center pointer-events-none opacity-20">
                <span class="text-[12rem]">{{ engineState?.sceneBackground === 'forest' ? '🌲' : engineState?.sceneBackground === 'castle' ? '🏰' : '🏠' }}</span>
              </div>

              <!-- Character -->
              <div class="relative z-20 transform transition-transform duration-500" :style="{ transform: getRotation(engineState?.direction) }">
                <div v-if="engineState?.speechMessage" class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 bg-white text-slate-800 border-2 border-slate-200 px-4 py-2 rounded-2xl shadow-xl font-bold whitespace-nowrap text-sm sm:text-lg animate-bounce">
                  {{ engineState.speechMessage }}
                  <!-- Speech bubble tail -->
                  <div class="absolute top-full left-1/2 -translate-x-1/2 -mt-1 border-4 border-transparent border-t-white"></div>
                </div>
                <span class="text-6xl sm:text-8xl drop-shadow-xl filter">🧙‍♂️</span>
              </div>
            </div>
          </div>
        </template>"""

story_template_new = """        <!-- INTERACTIVE STORY PREVIEW -->
        <template v-else-if="project?.project_type === 'story'">
          <div class="my-auto w-full flex flex-col items-center py-4">
            <div class="w-full max-w-[450px] aspect-video bg-indigo-50 border-[6px] border-indigo-200 rounded-[2rem] shadow-2xl relative mx-auto overflow-hidden flex items-end justify-center pb-4 transition-colors duration-1000"
                 :style="{ backgroundColor: engineState?.sceneBackground === 'forest' ? '#14532d' : engineState?.sceneBackground === 'castle' ? '#475569' : engineState?.sceneBackground === 'village' ? '#78350f' : '#cbd5e1' }">
              
              <div class="absolute inset-0 flex items-center justify-center pointer-events-none opacity-20">
                <span class="text-[12rem]">{{ engineState?.sceneBackground === 'forest' ? '🌲' : engineState?.sceneBackground === 'castle' ? '🏰' : engineState?.sceneBackground === 'village' ? '🏡' : '🏠' }}</span>
              </div>

              <!-- Characters -->
              <div v-for="char in engineState?.characters" :key="char.name" class="relative z-20 flex flex-col items-center mx-4 transition-all duration-500">
                <div v-if="engineState?.speechCharacter === char.name && engineState?.speechMessage" class="absolute bottom-full left-1/2 -translate-x-1/2 mb-2 bg-white text-slate-800 border-2 border-slate-200 px-4 py-2 rounded-2xl shadow-xl font-bold whitespace-nowrap text-sm sm:text-lg animate-bounce z-50">
                  {{ engineState.speechMessage }}
                  <!-- Speech bubble tail -->
                  <div class="absolute top-full left-1/2 -translate-x-1/2 -mt-1 border-4 border-transparent border-t-white"></div>
                </div>
                <span class="text-6xl sm:text-8xl drop-shadow-xl filter">{{ char.name === 'Luna' ? '🧙‍♀️' : '🧙‍♂️' }}</span>
                <span class="mt-2 font-black text-white bg-black/50 px-2 rounded-full text-xs">{{ char.name }}</span>
              </div>
              
              <!-- Choice Buttons overlay -->
              <div v-if="engineState?.activeQuestion" class="absolute inset-0 bg-black/50 z-50 flex flex-col items-center justify-center p-4">
                <h3 class="text-white font-black text-xl mb-4 text-center">{{ engineState.activeQuestion.text }}</h3>
                <div class="flex flex-col gap-3 w-full max-w-[250px]">
                  <button v-for="(opt, idx) in engineState.activeQuestion.options" :key="idx"
                          @click="answerQuestion(idx)"
                          class="w-full py-3 bg-indigo-600 hover:bg-indigo-500 text-white font-bold rounded-xl shadow-lg border-2 border-indigo-400">
                    {{ opt }}
                  </button>
                </div>
              </div>
            </div>
          </div>
        </template>"""

content = content.replace(story_template_old, story_template_new)

# Add answerQuestion to script setup
script_injection = """const answerQuestion = (index: number) => {
  const q = engineState.value.activeQuestion;
  if (!q) return;
  engine.currentState.variables[q.variable] = index + 1; // 1-indexed option
  engine.currentState.status = 'RUNNING';
  engine.currentState.activeQuestion = undefined;
  if (engine.stack.length > 0) engine.stack[engine.stack.length - 1].pc++;
  engineState.value = JSON.parse(JSON.stringify(engine.currentState));
}

let execTimeout: any = null;"""

content = content.replace("let execTimeout: any = null;", script_injection)

# Modify the Examples Bar
examples_old = """        <!-- Examples Bar (Drawing App Only) -->
        <div v-if="codingMode === 'text' && project?.project_type === 'draw'" class="flex gap-2 p-2 bg-[#1e1e1e] border-b border-slate-700 shrink-0 z-20 overflow-x-auto">
          <span class="text-xs text-slate-400 font-bold self-center whitespace-nowrap">Examples:</span>
          <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<4; i++) {\\n  move(100);\\n  turnRight(90);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Square</button>
          <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<3; i++) {\\n  move(100);\\n  turnRight(120);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Triangle</button>
          <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<5; i++) {\\n  move(100);\\n  turnRight(144);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Star</button>
        </div>"""

examples_new = """        <!-- Examples Bar -->
        <div v-if="codingMode === 'text'" class="flex gap-2 p-2 bg-[#1e1e1e] border-b border-slate-700 shrink-0 z-20 overflow-x-auto">
          <span class="text-xs text-slate-400 font-bold self-center whitespace-nowrap">Examples:</span>
          <template v-if="project?.project_type === 'draw'">
            <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<4; i++) {\\n  move(100);\\n  turnRight(90);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Square</button>
            <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<3; i++) {\\n  move(100);\\n  turnRight(120);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Triangle</button>
            <button @click="textCode = 'penDown();\\n\\nfor (int i=0; i<5; i++) {\\n  move(100);\\n  turnRight(144);\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Star</button>
          </template>
          <template v-else-if="project?.project_type === 'story'">
            <button @click="textCode = 'scene(\\'forest\\');\\nshow(\\'Luna\\');\\nsay(\\'Luna\\', \\'Welcome to my story!\\');\\nwait(2);\\nscene(\\'castle\\');\\nsay(\\'Luna\\', \\'Now we are at the castle!\\');\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">My First Story</button>
            <button @click="textCode = 'scene(\\'village\\');\\nshow(\\'Luna\\');\\n\\nint choice = ask(\\'Where should we go?\\', \\'Forest\\', \\'Castle\\');\\n\\nif (choice == 1) {\\n    scene(\\'forest\\');\\n    say(\\'Luna\\', \\'Let\\\\'s explore the trees!\\');\\n} else {\\n    scene(\\'castle\\');\\n    say(\\'Luna\\', \\'Let\\\\'s visit the castle!\\');\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Choose Your Adventure</button>
            <button @click="textCode = 'scene(\\'castle\\');\\nshow(\\'Merlin\\');\\nint key = ask(\\'Do you have the secret key?\\', \\'Yes\\', \\'No\\');\\nif (key == 1) {\\n    say(\\'Merlin\\', \\'You may enter!\\');\\n} else {\\n    say(\\'Merlin\\', \\'Go away!\\');\\n}\\n'" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">The Secret Key</button>
          </template>
        </div>"""

content = content.replace(examples_old, examples_new)

# Initial state for story
init_old = """      } else if (data.project_type === 'story') {
        textCode.value = "changeScene(\\"forest\\");\\nsay(\\"Welcome to my story!\\");\\n";"""

init_new = """      } else if (data.project_type === 'story') {
        textCode.value = "scene(\\"village\\");\\nshow(\\"Luna\\");\\n\\nint choice = ask(\\"Where should we go?\\", \\"Forest\\", \\"Castle\\");\\n\\nif (choice == 1) {\\n    scene(\\"forest\\");\\n    say(\\"Luna\\", \\"Let's explore the trees!\\");\\n} else {\\n    scene(\\"castle\\");\\n    say(\\"Luna\\", \\"Let's visit the castle!\\");\\n}\\n";"""

content = content.replace(init_old, init_new)


with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ProjectEditorView.vue updated for Story!")
