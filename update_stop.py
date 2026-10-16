import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()
content = content.replace("\r\n", "\n")

old_stop = """const handleStop = () => {
  if (execTimeout) clearTimeout(execTimeout)
  engine.currentState.status = 'READY'
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}"""

new_stop = """const handleStop = () => {
  if (execTimeout) clearTimeout(execTimeout)
  engine.currentState.status = 'READY'
  engine.currentState.activeQuestion = undefined
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
}"""

content = content.replace(old_stop, new_stop)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)
