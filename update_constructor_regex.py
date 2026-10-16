import codecs
import re

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

new_init = """  constructor(world: World) {
    this.world = world;
    this.initialState = {
      position: { ...world.playerStart },
      direction: world.playerStartDirection,
      step: 0,
      status: 'READY',
      variables: {},
      collectiblesCollected: 0,
      penDown: false,
      drawnLines: [],
      speechMessage: '',
      sceneBackground: world.stageBackground || 'day',
      characters: [],
      activeQuestion: undefined,
      resumeTime: 0,
      objects: world.objects ? JSON.parse(JSON.stringify(world.objects)) : [],
      score: 0
    };
    this.currentState = JSON.parse(JSON.stringify(this.initialState));
  }"""

content = re.sub(
    r"  constructor\(world: World\) \{.*?\n  \}",
    new_init,
    content,
    flags=re.DOTALL
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Regex update done")
