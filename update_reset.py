import codecs
import re

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_reset = """  public reset() {
    this.currentState = {
      position: { ...this.world.playerStart },
      direction: this.world.playerStartDirection,
      step: 0,
      status: 'READY',
      variables: {},
      collectiblesCollected: 0,
    };
    this.stack = [];
    this.emitEvent('PROGRAM_STARTED', 'Program reset');
  }"""

new_reset = """  public reset() {
    this.currentState = {
      position: { ...this.world.playerStart },
      direction: this.world.playerStartDirection,
      step: 0,
      status: 'READY',
      variables: {},
      collectiblesCollected: 0,
      characters: [],
      sceneBackground: '',
      speechMessage: '',
      speechCharacter: '',
      activeQuestion: undefined,
      resumeTime: 0
    };
    this.stack = [];
    this.emitEvent('PROGRAM_STARTED', 'Program reset');
  }"""

content = content.replace(old_reset, new_reset)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ExecutionEngine.ts reset() updated!")
