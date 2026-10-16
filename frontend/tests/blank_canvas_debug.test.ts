import { describe, it, expect } from 'vitest';
import { TextParser } from '../src/coding-engine/TextParser';
import { ExecutionEngine } from '../src/coding-engine/ExecutionEngine';

describe('Blank Canvas Runtime', () => {
  it('Test D - Coin collection (Touching)', () => {
    const code = `
      int score = 0;
      move("hero", 50, 0);
      if (touching("hero", "coin1")) {
          hide("coin1");
          score += 10;
      }
      showScore(score);
    `;
    const result = TextParser.parse(code);
    expect(result.errors.length).toBe(0);

    const engine = new ExecutionEngine({ 
      width: 400, height: 300, playerStart: {x:0, y:0}, playerStartDirection: 'EAST', walls: [], obstacles: [], collectibles: [],
      objects: [
        { id: 'hero', type: 'character', x: 50, y: 100, visible: true },
        { id: 'coin1', type: 'coin', x: 100, y: 100, visible: true }
      ] 
    }, () => {
        // capture events
    });
    
    // hijack emitEvent to print
    engine.emitEvent = (t, m) => { if (t === 'CONDITION_CHECKED') console.log(m); }

    engine.loadProgram(result.commands);
    engine.currentState.status = 'RUNNING';

    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    const hero = engine.currentState.objects.find(o => o.id === 'hero');
    const coin = engine.currentState.objects.find(o => o.id === 'coin1');
    console.log("HERO X:", hero.x, "COIN X:", coin.x);
    expect(hero.x).toBe(100);
    expect(coin.visible).toBe(false);
    expect(engine.currentState.score).toBe(10);
  });
});
