import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Fix the examples
start_idx = content.find("<!-- Examples Bar -->")
end_idx = content.find("<!-- Blockly Area -->")

if start_idx != -1 and end_idx != -1:
    examples = """<!-- Examples Bar -->
        <div v-if="codingMode === 'text'" class="flex gap-2 p-2 bg-[#1e1e1e] border-b border-slate-700 shrink-0 z-20 overflow-x-auto">
          <span class="text-xs text-slate-400 font-bold self-center whitespace-nowrap">Examples:</span>
          <template v-if="project?.project_type === 'draw'">
            <button @click="textCode = `penDown();\n\nfor (int i=0; i<4; i++) {\n  move(100);\n  turnRight(90);\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Square</button>
            <button @click="textCode = `penDown();\n\nfor (int i=0; i<3; i++) {\n  move(100);\n  turnRight(120);\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Triangle</button>
            <button @click="textCode = `penDown();\n\nfor (int i=0; i<5; i++) {\n  move(100);\n  turnRight(144);\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Draw a Star</button>
          </template>
          <template v-else-if="project?.project_type === 'story'">
            <button @click="textCode = `scene('forest');\nshow('Luna');\nsay('Luna', 'Welcome to my story!');\nwait(2);\nscene('castle');\nsay('Luna', 'Now we are at the castle!');\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">My First Story</button>
            <button @click="textCode = `scene('village');\nshow('Luna');\n\nint choice = ask('Where should we go?', 'Forest', 'Castle');\n\nif (choice == 1) {\n    scene('forest');\n    say('Luna', 'Let\\'s explore the trees!');\n} else {\n    scene('castle');\n    say('Luna', 'Let\\'s visit the castle!');\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Choose Your Adventure</button>
            <button @click="textCode = `scene('castle');\nshow('Merlin');\nint key = ask('Do you have the secret key?', 'Yes', 'No');\nif (key == 1) {\n    say('Merlin', 'You may enter!');\n} else {\n    say('Merlin', 'Go away!');\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">The Secret Key</button>
          </template>
        </div>
        """
    content = content[:start_idx] + examples + content[end_idx:]
    
    with codecs.open(filepath, "w", "utf-8") as f:
        f.write(content)
    print("Fixed Vue example templates.")
