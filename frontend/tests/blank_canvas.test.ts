import { describe, it, expect } from 'vitest';
import { TextParser } from '../src/coding-engine/TextParser';
import { ExecutionEngine } from '../src/coding-engine/ExecutionEngine';

describe('Blank Canvas Runtime', () => {
  it('Test B - Character movement', () => {
    const code = `move("hero", 50, 0);`;
    const result = TextParser.parse(code);
    expect(result.errors.length).toBe(0);

    const mockWorld = { 
      width: 400, height: 300, 
      playerStart: {x:0, y:0}, playerStartDirection: 'EAST', 
      walls: [], obstacles: [], collectibles: [],
      objects: [{ id: 'hero', type: 'character', x: 50, y: 150, visible: true }]
    };
    const engine = new ExecutionEngine(mockWorld, () => {});
    engine.loadProgram(result.commands);
    engine.currentState.status = 'RUNNING';

    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    const hero = engine.currentState.objects.find(o => o.id === 'hero');
    expect(hero.x).toBe(100);
    expect(hero.y).toBe(150);
  });

  it('Test C - Variables and score', () => {
    const code = `
      int score = 0;
      score += 10;
      showScore(score);
    `;
    const result = TextParser.parse(code);
    expect(result.errors.length).toBe(0);

    const engine = new ExecutionEngine({ 
      width: 400, height: 300, playerStart: {x:0, y:0}, playerStartDirection: 'EAST', walls: [], obstacles: [], collectibles: [], objects: [] 
    }, () => {});
    engine.loadProgram(result.commands);
    engine.currentState.status = 'RUNNING';

    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    expect(engine.currentState.score).toBe(10);
  });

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
    }, () => {});
    engine.loadProgram(result.commands);
    engine.currentState.status = 'RUNNING';

    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    const hero = engine.currentState.objects.find(o => o.id === 'hero');
    const coin = engine.currentState.objects.find(o => o.id === 'coin1');
    expect(hero.x).toBe(100);
    expect(coin.visible).toBe(false);
    expect(engine.currentState.score).toBe(10);
  });

  it('Test E - Loop', () => {
    const code = `
      for (int i = 0; i < 4; i++) {
          move("hero", 25, 0);
      }
    `;
    const result = TextParser.parse(code);
    expect(result.errors.length).toBe(0);

    const engine = new ExecutionEngine({ 
      width: 400, height: 300, playerStart: {x:0, y:0}, playerStartDirection: 'EAST', walls: [], obstacles: [], collectibles: [],
      objects: [{ id: 'hero', type: 'character', x: 0, y: 0, visible: true }] 
    }, () => {});
    engine.loadProgram(result.commands);
    engine.currentState.status = 'RUNNING';

    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    const hero = engine.currentState.objects.find(o => o.id === 'hero');
    expect(hero.x).toBe(100); // 4 * 25
  });

  it('Test F - Step limit safeguard (1500 steps)', () => {
    const code = `
      for (int i = 0; i < 1500; i++) {
          move("hero", 1, 0);
      }
    `;
    const result = TextParser.parse(code);
    expect(result.errors.length).toBe(0);
    console.log('Parsed commands:', JSON.stringify(result.commands));

    const engine = new ExecutionEngine({ 
      width: 400, height: 300, playerStart: {x:0, y:0}, playerStartDirection: 'EAST', walls: [], obstacles: [], collectibles: [],
      objects: [{ id: 'hero', type: 'character', x: 0, y: 0, visible: true }] 
    });
    engine.loadProgram(result.commands);

    let count = 0;
    while (engine.currentState.status !== 'ERROR' && engine.currentState.status !== 'SUCCESS' && count < 2000) {
      engine.step();
      count++;
    }
    console.log('After stepping, status:', engine.currentState.status, 'step:', engine.currentState.step, 'errorMessage:', engine.currentState.errorMessage, 'friendlyError:', engine.currentState.friendlyError, 'stepsExecuted:', count);
    expect(engine.currentState.status).toBe('ERROR');
    expect(engine.currentState.step).toBe(1000);
    expect(engine.currentState.errorMessage).toBe('INFINITE_LOOP');
  });

  it('Test F - Correct compound addition assignment (+=)', () => {
    const code = `
      int x = 5;
      x += 2;
    `;
    const result = TextParser.parse(code);
    expect(result.errors.length).toBe(0);
    expect(result.commands[1].type).toBe('ADD_TO_VARIABLE');
    expect(result.commands[1].value).toBe(2);

    const engine = new ExecutionEngine({ 
      width: 400, height: 300, playerStart: {x:0, y:0}, playerStartDirection: 'EAST', walls: [], obstacles: [], collectibles: [], objects: [] 
    }, () => {});
    engine.loadProgram(result.commands);
    engine.currentState.status = 'RUNNING';

    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    expect(engine.currentState.variables['x']).toBe(7);
  });
});
