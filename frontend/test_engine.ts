import { ExecutionEngine } from './src/coding-engine/ExecutionEngine';
import { TextParser } from './src/coding-engine/TextParser';
import { World } from './src/coding-engine/types';

function runTest(name, code) {
  console.log(`\n=== TEST: ${name} ===`);
  const parser = new TextParser();
  let commands;
  try {
    commands = parser.parse(code);
  } catch (e) {
    console.error("Parse error:", e);
    return;
  }
  
  const world = {
    width: 5, height: 5,
    playerStart: { x: 0, y: 0 },
    playerStartDirection: 'SOUTH',
    obstacles: [], collectibles: []
  };
  
  const engine = new ExecutionEngine(world);
  engine.loadProgram(commands);
  
  let steps = 0;
  while (true) {
    if (engine.currentState.step === 0) {
       engine.currentState.status = 'RUNNING';
    }
    const rec = engine.step();
    steps++;
    if (!rec) break;
    if (steps > 50) {
      console.log("INFINITE LOOP");
      break;
    }
  }
  
  for (const evt of engine.events) {
    console.log(`[L${evt.line || '-'}] ${evt.type}: ${evt.message}`);
  }
  
  console.log("Final State:", engine.currentState.status);
  console.log("Final Position:", engine.currentState.position);
  console.log("Final Variables:", engine.currentState.variables);
}

runTest("repeat + MOVE", "repeat(3) { move() }");
runTest("repeat + INCREMENT", "score = 0\nrepeat(3) { score++ }");
runTest("repeat + TURN_LEFT + MOVE", "repeat(3) { turnLeft()\nmove() }");
runTest("combined", "score = 0\nrepeat(3) {\nturnLeft()\nmove()\nscore++\n}");
