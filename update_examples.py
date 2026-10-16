import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_load = """      if (blocklyDiv.value) {
        const isMobile = window.innerWidth < 768;
        workspace = Blockly.inject(blocklyDiv.value, {"""

new_load = """      if (blocklyDiv.value) {
        const isMobile = window.innerWidth < 768;
        
        // Set default text code based on project type if new
        if (!data.blocks_data || data.blocks_data === '{}') {
          if (data.project_type === 'draw') {
            textCode.value = "penDown();\\nfor (int i=0; i<4; i++) {\\n  move();\\n  turnRight();\\n}\\npenUp();\\n";
          } else if (data.project_type === 'story') {
            textCode.value = "changeScene(\\"forest\\");\\nsay(\\"Welcome to my story!\\");\\n";
          } else if (data.project_type === 'free') {
            textCode.value = "int score = 0;\\nscore++;\\nprint(score);\\n";
          } else {
            textCode.value = "move();\\nturnRight();\\nmove();\\n";
          }
        }
        
        workspace = Blockly.inject(blocklyDiv.value, {"""

content = content.replace(old_load, new_load)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated examples injection")
