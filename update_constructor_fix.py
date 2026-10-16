import codecs

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

content = content.replace("\r\n", "\n")

old_init = """    constructor(world: World) {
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
      sceneBackground: 'day'
    };
    this.currentState = JSON.parse(JSON.stringify(this.initialState));
  }"""

new_init = """    constructor(world: World) {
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

content = content.replace(old_init, new_init)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ExecutionEngine constructor fixed!")
