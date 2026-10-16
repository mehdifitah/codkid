import codecs

filepath = "frontend/src/coding-engine/ExecutionEngine.ts"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Modify constructor to set angle
old_constructor = """  constructor(world: World) {
    this.world = JSON.parse(JSON.stringify(world));
    this.currentState = {
      position: { ...this.world.playerStart },
      direction: this.world.playerStartDirection,"""

new_constructor = """  constructor(world: World) {
    this.world = JSON.parse(JSON.stringify(world));
    let startAngle = 0;
    if (this.world.playerStartDirection === 'EAST') startAngle = 90;
    if (this.world.playerStartDirection === 'SOUTH') startAngle = 180;
    if (this.world.playerStartDirection === 'WEST') startAngle = 270;
    
    this.currentState = {
      position: { ...this.world.playerStart },
      direction: this.world.playerStartDirection,
      angle: startAngle,"""
content = content.replace(old_constructor, new_constructor)


# Replace moveForward
old_move = """  private moveForward() {
    let oldX = this.currentState.position.x;
    let oldY = this.currentState.position.y;
    let { x, y } = this.currentState.position;
    switch (this.currentState.direction) {
      case 'NORTH': y -= 1; break;
      case 'SOUTH': y += 1; break;
      case 'EAST': x += 1; break;
      case 'WEST': x -= 1; break;
    }

    if (x < 0 || x >= this.world.width || y < 0 || y >= this.world.height) {
      this.fail('Moved out of bounds', 'OUT_OF_BOUNDS', { targetX: x, targetY: y });
      return;
    }

    if (this.world.obstacles.some(o => o.x === x && o.y === y)) {
      this.fail('Hit an obstacle', 'OBSTACLE_COLLISION', { targetX: x, targetY: y });
      return;
    }

    this.currentState.position = { x, y };
    if (this.currentState.penDown) {
      if (!this.currentState.drawnLines) this.currentState.drawnLines = [];
      this.currentState.drawnLines.push({ x1: oldX, y1: oldY, x2: x, y2: y, color: '#3b82f6' });
    }
  }"""

new_move = """  private moveForward(distance: number = 1) {
    let oldX = this.currentState.position.x;
    let oldY = this.currentState.position.y;
    let x = oldX;
    let y = oldY;
    
    // If we are in grid mode (width <= 20), do grid movement
    if (this.world.width <= 20 && distance === 1) {
      switch (this.currentState.direction) {
        case 'NORTH': y -= 1; break;
        case 'SOUTH': y += 1; break;
        case 'EAST': x += 1; break;
        case 'WEST': x -= 1; break;
      }
      
      if (x < 0 || x >= this.world.width || y < 0 || y >= this.world.height) {
        this.fail('Moved out of bounds', 'OUT_OF_BOUNDS', { targetX: x, targetY: y });
        return;
      }

      if (this.world.obstacles.some(o => o.x === x && o.y === y)) {
        this.fail('Hit an obstacle', 'OBSTACLE_COLLISION', { targetX: x, targetY: y });
        return;
      }
    } else {
      // Vector movement (Drawing mode)
      const currentAngle = this.currentState.angle || 0;
      // Convert angle to radians. 0 is North (up), 90 is East (right)
      const rad = (currentAngle - 90) * (Math.PI / 180);
      x += Math.cos(rad) * distance;
      y += Math.sin(rad) * distance;
      
      // Clamp to boundaries
      x = Math.max(0, Math.min(this.world.width, x));
      y = Math.max(0, Math.min(this.world.height, y));
    }

    this.currentState.position = { x, y };
    if (this.currentState.penDown) {
      if (!this.currentState.drawnLines) this.currentState.drawnLines = [];
      this.currentState.drawnLines.push({ x1: oldX, y1: oldY, x2: x, y2: y, color: '#3b82f6' });
    }
  }"""
content = content.replace(old_move, new_move)


# Replace turnLeft and turnRight
old_turn = """  private turnLeft() {
    const dirs: Direction[] = ['NORTH', 'WEST', 'SOUTH', 'EAST'];
    const idx = dirs.indexOf(this.currentState.direction);
    this.currentState.direction = dirs[(idx + 1) % 4];
  }

  private turnRight() {
    const dirs: Direction[] = ['NORTH', 'EAST', 'SOUTH', 'WEST'];
    const idx = dirs.indexOf(this.currentState.direction);
    this.currentState.direction = dirs[(idx + 1) % 4];
  }"""

new_turn = """  private turnLeft(angle: number = 90) {
    if (this.world.width <= 20 && angle === 90) {
      const dirs: Direction[] = ['NORTH', 'WEST', 'SOUTH', 'EAST'];
      const idx = dirs.indexOf(this.currentState.direction);
      this.currentState.direction = dirs[(idx + 1) % 4];
    }
    this.currentState.angle = ((this.currentState.angle || 0) - angle + 360) % 360;
  }

  private turnRight(angle: number = 90) {
    if (this.world.width <= 20 && angle === 90) {
      const dirs: Direction[] = ['NORTH', 'EAST', 'SOUTH', 'WEST'];
      const idx = dirs.indexOf(this.currentState.direction);
      this.currentState.direction = dirs[(idx + 1) % 4];
    }
    this.currentState.angle = ((this.currentState.angle || 0) + angle) % 360;
  }"""
content = content.replace(old_turn, new_turn)

# Update executeCommand calls
content = content.replace("this.moveForward();", "this.moveForward(command.distance || 1);")
content = content.replace("this.turnLeft();", "this.turnLeft(command.angle || 90);")
content = content.replace("this.turnRight();", "this.turnRight(command.angle || 90);")

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Updated ExecutionEngine.ts for drawing")

# Also add angle? to types.ts
filepath_types = "frontend/src/coding-engine/types.ts"
with codecs.open(filepath_types, "r", "utf-8") as f:
    types = f.read()
    
types = types.replace("activeLine?: number;", "activeLine?: number;\n  angle?: number;")
with codecs.open(filepath_types, "w", "utf-8") as f:
    f.write(types)
