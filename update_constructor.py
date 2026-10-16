import codecs

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

old_init = """      this.initialState = {
        position: { ...world.playerStart },
        direction: world.playerStartDirection,
        step: 0,
        status: 'READY',"""

new_init = """      
      let startAngle = 0;
      if (world.playerStartDirection === 'EAST') startAngle = 90;
      if (world.playerStartDirection === 'SOUTH') startAngle = 180;
      if (world.playerStartDirection === 'WEST') startAngle = 270;

      this.initialState = {
        position: { ...world.playerStart },
        direction: world.playerStartDirection,
        angle: startAngle,
        step: 0,
        status: 'READY',"""

content = content.replace(old_init, new_init)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated ExecutionEngine.ts constructor")
