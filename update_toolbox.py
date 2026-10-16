import codecs
import re

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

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
  } else if (type === 'story') {"""

content = re.sub(
    r"  \} else if \(type === 'story'\) \{",
    new_toolbox,
    content
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Toolbox injected")
