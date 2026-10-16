import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_toolbox = """  } else if (type === 'story') {
    xml += `
    <category name="Characters" colour="290">"""

new_toolbox = """  } else if (type === 'free') {
    xml += `
    <category name="Movement" colour="230">
      <block type="codekid_move_object"></block>
    </category>
    <category name="Objects" colour="290">
      <block type="codekid_show_object"></block>
      <block type="codekid_hide_object"></block>
    </category>
    <category name="Interactions" colour="210">
      <block type="codekid_touching"></block>
    </category>
    <category name="Logic" colour="210">
      <block type="codekid_if_else"></block>
      <block type="codekid_if"></block>
    </category>
    <category name="Loops" colour="120">
      <block type="codekid_repeat"></block>
    </category>
    <category name="Output" colour="160">
      <block type="codekid_show_score"></block>
      <block type="codekid_print"></block>
    </category>
    <category name="Variables" colour="330">
      <block type="codekid_set_variable"></block>
      <block type="codekid_increment"></block>
    </category>`
  } else if (type === 'story') {
    xml += `
    <category name="Characters" colour="290">"""

content = content.replace(old_toolbox, new_toolbox)

# Examples Bar
old_examples = """          <template v-else-if="project?.project_type === 'story'">
            <button @click="textCode = `scene('forest');\nshow('Luna');\nsay('Luna', 'Welcome to my story!');\nwait(2);\nscene('castle');\nsay('Luna', 'Now we are at the castle!');\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">My First Story</button>
            <button @click="textCode = `scene('village');\nshow('Luna');\n\nint choice = ask('Where should we go?', 'Forest', 'Castle');\n\nif (choice == 1) {\n    scene('forest');\n    say('Luna', 'Let\\'s explore the trees!');\n} else {\n    scene('castle');\n    say('Luna', 'Let\\'s visit the castle!');\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Choose Your Adventure</button>
            <button @click="textCode = `scene('castle');\nshow('Merlin');\nint key = ask('Do you have the secret key?', 'Yes', 'No');\nif (key == 1) {\n    say('Merlin', 'You may enter!');\n} else {\n    say('Merlin', 'Go away!');\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">The Secret Key</button>
          </template>
        </div>"""

new_examples = """          <template v-else-if="project?.project_type === 'story'">
            <button @click="textCode = `scene('forest');\nshow('Luna');\nsay('Luna', 'Welcome to my story!');\nwait(2);\nscene('castle');\nsay('Luna', 'Now we are at the castle!');\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">My First Story</button>
            <button @click="textCode = `scene('village');\nshow('Luna');\n\nint choice = ask('Where should we go?', 'Forest', 'Castle');\n\nif (choice == 1) {\n    scene('forest');\n    say('Luna', 'Let\\'s explore the trees!');\n} else {\n    scene('castle');\n    say('Luna', 'Let\\'s visit the castle!');\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Choose Your Adventure</button>
            <button @click="textCode = `scene('castle');\nshow('Merlin');\nint key = ask('Do you have the secret key?', 'Yes', 'No');\nif (key == 1) {\n    say('Merlin', 'You may enter!');\n} else {\n    say('Merlin', 'Go away!');\n}\n`" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">The Secret Key</button>
          </template>
          <template v-else-if="project?.project_type === 'free'">
            <button @click="world.objects=[{id:'hero',type:'character',x:50,y:150,visible:true}]; textCode = `move(\\'hero\\', 50, 0);\n`; showStageSetup=false;" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Move My Character</button>
            <button @click="world.objects=[{id:'hero',type:'character',x:50,y:150,visible:true},{id:'coin1',type:'coin',x:150,y:150,visible:true}]; textCode = `int score = 0;\nmove(\\'hero\\', 100, 0);\nif (touching(\\'hero\\', \\'coin1\\')) {\n  hide(\\'coin1\\');\n  score = score + 10;\n}\nshowScore(score);\n`; showStageSetup=false;" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Collect a Coin</button>
            <button @click="world.objects=[{id:'hero',type:'character',x:50,y:150,visible:true}]; textCode = `for (int i=0; i<5; i++) {\n  move(\\'hero\\', 20, 0);\n}\n`; showStageSetup=false;" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Repeat Movement</button>
            <button @click="world.objects=[{id:'hero',type:'character',x:200,y:150,visible:true}]; textCode = ``; showStageSetup=false;" class="px-2 py-1 bg-slate-700 hover:bg-slate-600 text-slate-200 text-xs rounded font-bold whitespace-nowrap">Start Empty</button>
          </template>
        </div>"""

content = content.replace(old_examples, new_examples)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ProjectEditorView.vue toolbox and examples for Blank Canvas updated")
