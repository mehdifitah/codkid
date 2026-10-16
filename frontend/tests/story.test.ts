import { describe, it, expect } from 'vitest';
import { TextParser } from '../src/coding-engine/TextParser';
import { ExecutionEngine } from '../src/coding-engine/ExecutionEngine';

describe('Story Runtime', () => {
  it('should parse and execute the ask command, wait for input, and resume on the correct branch', () => {
    const code = `
      int choice = ask("Where?", "Forest", "Castle");
      if (choice == 1) {
          scene("forest");
      } else {
          scene("castle");
      }
    `;
    const result = TextParser.parse(code);
    expect(result.errors.length).toBe(0);

    const mockWorld = { width: 5, height: 5, playerStart: {x:0, y:0}, playerStartDirection: 'NORTH', walls: [], obstacles: [], collectibles: [] };
    const engine = new ExecutionEngine(mockWorld, () => {});
    engine.loadProgram(result.commands);
    engine.currentState.status = 'RUNNING';

    // Run until it pauses at ask
    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    // It should be waiting for input
    expect(engine.currentState.status).toBe('WAITING_FOR_INPUT');
    expect(engine.currentState.activeQuestion).toBeDefined();
    expect(engine.currentState.activeQuestion.options).toEqual(['Forest', 'Castle']);

    // Provide an answer (1 = Forest)
    engine.currentState.variables[engine.currentState.activeQuestion.variable] = 1;
    engine.currentState.status = 'RUNNING';
    engine.currentState.activeQuestion = undefined;
    engine.stack[engine.stack.length - 1].pc++;

    // Resume execution
    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    // Should finish and be on forest
    expect(engine.currentState.status).toBe('SUCCESS');
    expect(engine.currentState.sceneBackground).toBe('forest');
  });

  it('should parse and execute the ask command and take the Castle branch', () => {
    const code = `
      int choice = ask("Where?", "Forest", "Castle");
      if (choice == 1) {
          scene("forest");
      } else {
          scene("castle");
      }
    `;
    const result = TextParser.parse(code);
    
    const mockWorld = { width: 5, height: 5, playerStart: {x:0, y:0}, playerStartDirection: 'NORTH', walls: [], obstacles: [], collectibles: [] };
    const engine = new ExecutionEngine(mockWorld, () => {});
    engine.loadProgram(result.commands);
    engine.currentState.status = 'RUNNING';

    // Run until ask
    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }
    
    // Select Castle (2)
    engine.currentState.variables[engine.currentState.activeQuestion.variable] = 2;
    engine.currentState.status = 'RUNNING';
    engine.currentState.activeQuestion = undefined;
    engine.stack[engine.stack.length - 1].pc++;

    // Resume
    while (engine.currentState.status === 'RUNNING') {
      engine.step();
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    expect(engine.currentState.sceneBackground).toBe('castle');
  });
});
