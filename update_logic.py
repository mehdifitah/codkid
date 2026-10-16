import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# 6. handleRun
old_run = """const handleRun = async () => {
  if (!workspace) return
  const commands = BlockParser.parseWorkspace(workspace)
  
  if (commands.length === 0) {
    alert("Add some code blocks first!")
    return
  }"""

new_run = """const handleRun = async () => {
  parseErrors.value = []
  let commands = []

  if (codingMode.value === 'text') {
    const result = TextParser.parse(textCode.value)
    if (result.errors.length > 0) {
      parseErrors.value = result.errors
      return
    }
    commands = result.commands
  } else {
    if (!workspace) return
    commands = BlockParser.parseWorkspace(workspace)
  }
  
  if (commands.length === 0) {
    alert("Add some code first!")
    return
  }"""

content = content.replace(old_run, new_run)

# 7. centerBlockly
content = content.replace(
    "const activeTool = ref<'start'|'goal'|'wall'|'erase'>('wall')",
    """const activeTool = ref<'start'|'goal'|'wall'|'erase'>('wall')

const centerBlockly = () => {
  if (workspace) {
    workspace.scrollCenter();
    workspace.zoomToFit();
  }
}"""
)

# 8. getToolboxXml
start_tbx = content.find("const getToolboxXml = (type: string) => {")
end_tbx = content.find("return xml", start_tbx) + 12

if start_tbx != -1 and end_tbx > start_tbx:
    new_tbx = """const getToolboxXml = (type: string) => {
  let xml = `<xml xmlns="https://developers.google.com/blockly/xml" id="toolbox" style="display: none">`
  
  if (type === 'maze') {
    xml += `
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
      <block type="codekid_turn"><field name="DIRECTION">LEFT</field></block>
      <block type="codekid_turn"><field name="DIRECTION">RIGHT</field></block>
    </category>
    <category name="Loops" colour="120">
      <block type="codekid_repeat"></block>
    </category>
    <category name="Logic" colour="210">
      <block type="codekid_if"></block>
    </category>`
  } else if (type === 'draw') {
    xml += `
    <category name="Pen" colour="160">
      <block type="codekid_pen_down"></block>
      <block type="codekid_pen_up"></block>
    </category>
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
      <block type="codekid_turn"><field name="DIRECTION">LEFT</field></block>
      <block type="codekid_turn"><field name="DIRECTION">RIGHT</field></block>
    </category>
    <category name="Loops" colour="120">
      <block type="codekid_repeat"></block>
    </category>`
  } else if (type === 'story') {
    xml += `
    <category name="Story" colour="290">
      <block type="codekid_say"></block>
      <block type="codekid_change_scene"></block>
    </category>
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
      <block type="codekid_turn"><field name="DIRECTION">LEFT</field></block>
      <block type="codekid_turn"><field name="DIRECTION">RIGHT</field></block>
    </category>`
  } else if (type === 'free') {
    xml += `
    <category name="Output" colour="160">
      <block type="codekid_print"></block>
    </category>
    <category name="Variables" colour="330">
      <block type="codekid_set_variable"></block>
      <block type="codekid_increment"></block>
    </category>
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
      <block type="codekid_turn"><field name="DIRECTION">LEFT</field></block>
      <block type="codekid_turn"><field name="DIRECTION">RIGHT</field></block>
    </category>
    <category name="Loops" colour="120">
      <block type="codekid_repeat"></block>
    </category>
    <category name="Logic" colour="210">
      <block type="codekid_if"></block>
    </category>`
  } else {
    // Default fallback
    xml += `
    <category name="Movement" colour="230">
      <block type="codekid_move"></block>
    </category>`
  }
  
  xml += `</xml>`
  return xml
}"""
    content = content[:start_tbx] + new_tbx + content[end_tbx:]


# 9. saveProject
old_save = """    const json = Blockly.serialization.workspaces.save(workspace) as any
    json.codekid_world = world.value

    await api.put(`/projects/${project.value.id}`, {"""

new_save = """    const json = Blockly.serialization.workspaces.save(workspace) as any
    json.codekid_world = world.value
    json.text_code = textCode.value
    json.codingMode = codingMode.value

    await api.put(`/projects/${project.value.id}`, {"""

content = content.replace(old_save, new_save)


# 10. inject and default code
old_inject = """      if (blocklyDiv.value) {
        workspace = Blockly.inject(blocklyDiv.value, {
          toolbox: getToolboxXml(project.value.project_type || 'free'),
          grid: { spacing: 20, length: 3, colour: '#ccc', snap: true },
          trashcan: true,
          move: { scrollbars: true, drag: true, wheel: false },
        })

        if (data.blocks_data && data.blocks_data !== '{}') {
          const json = JSON.parse(data.blocks_data)
          if (json.codekid_world) {
            world.value = json.codekid_world
            engine = new ExecutionEngine(world.value)
            engineState.value = JSON.parse(JSON.stringify(engine.currentState))
          }
          if (json.blocks) {
              Blockly.serialization.workspaces.load(json, workspace)
          } else {
              Blockly.serialization.workspaces.load(json, workspace) 
          }
        } else {
          showGuide.value = true
        }"""

new_inject = """      if (blocklyDiv.value) {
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
        
        workspace = Blockly.inject(blocklyDiv.value, {
          toolbox: getToolboxXml(project.value.project_type || 'free'),
          horizontalLayout: isMobile,
          toolboxPosition: isMobile ? 'end' : 'start',
          grid: { spacing: 20, length: 3, colour: '#ccc', snap: true },
          trashcan: true,
          move: { scrollbars: true, drag: true, wheel: false },
          zoom: {
            controls: true,
            wheel: true,
            startScale: isMobile ? 0.7 : 1.0,
            maxScale: 3,
            minScale: 0.3,
            scaleSpeed: 1.2
          }
        })

        if (data.blocks_data && data.blocks_data !== '{}') {
          const json = JSON.parse(data.blocks_data)
          if (json.codekid_world) {
            world.value = json.codekid_world
            engine = new ExecutionEngine(world.value)
            engineState.value = JSON.parse(JSON.stringify(engine.currentState))
          }
          if (json.blocks) {
              Blockly.serialization.workspaces.load(json, workspace)
          }
          if (json.text_code) {
              textCode.value = json.text_code
          }
          if (json.codingMode) {
              codingMode.value = json.codingMode
          }
        } else {
          showGuide.value = true
        }"""

content = content.replace(old_inject, new_inject)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Injected Scripts")
