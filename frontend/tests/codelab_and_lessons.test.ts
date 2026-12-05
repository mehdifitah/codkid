import { describe, it, expect, beforeEach } from 'vitest';
import { TextParser } from '../src/coding-engine/TextParser';
import { ExecutionEngine } from '../src/coding-engine/ExecutionEngine';
import { LocalBackend } from '../src/services/localBackend';
import curriculumRaw from '../src/services/curriculumData.json';
import type { World } from '../src/coding-engine/types';

describe('Code Lab TextParser & Mission Execution', () => {
  it('parses and executes default Mission 1 text code (repeat + score++) with zero errors', () => {
    const code = `score = 0

repeat(3) {
  move()
  score++
}
`;
    const parsed = TextParser.parse(code);
    expect(parsed.errors).toEqual([]);
    expect(parsed.commands.length).toBe(2);

    const mission1World: World = {
      width: 6,
      height: 5,
      playerStart: { x: 0, y: 0 },
      playerStartDirection: 'EAST',
      target: { x: 3, y: 0 },
      obstacles: [{ x: 0, y: 1 }, { x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }],
      collectibles: []
    };

    const engine = new ExecutionEngine(mission1World);
    engine.loadProgram(parsed.commands);

    let guard = 0;
    while (engine.currentState.status !== 'SUCCESS' && engine.currentState.status !== 'ERROR' && engine.currentState.status !== 'FAILED' && guard < 100) {
      engine.step();
      guard++;
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    expect(engine.currentState.position).toEqual({ x: 3, y: 0 });
    expect(engine.currentState.variables.score).toBe(3);
  });

  it('accurately executes += and -= variable operators (x = 5; x += 2 => 7)', () => {
    const code = `x = 5;
x += 2;
`;
    const parsed = TextParser.parse(code);
    expect(parsed.errors).toEqual([]);

    const engine = new ExecutionEngine({
      width: 5,
      height: 5,
      playerStart: { x: 0, y: 0 },
      playerStartDirection: 'EAST',
      target: { x: -1, y: -1 },
      obstacles: [],
      collectibles: []
    });
    engine.loadProgram(parsed.commands);

    let guard = 0;
    while (engine.currentState.status !== 'SUCCESS' && engine.currentState.status !== 'ERROR' && guard < 20) {
      engine.step();
      guard++;
    }
    expect(engine.currentState.status).toBe('SUCCESS');
    expect(engine.currentState.variables.x).toBe(7);

    // Also test -=
    const parsedSub = TextParser.parse('x = 5\nx += 2\nx -= 3\n');
    expect(parsedSub.errors).toEqual([]);
    engine.loadProgram(parsedSub.commands);
    guard = 0;
    while (engine.currentState.status !== 'SUCCESS' && engine.currentState.status !== 'ERROR' && guard < 20) {
      engine.step();
      guard++;
    }
    expect(engine.currentState.variables.x).toBe(4);
  });

  it('solves Mission 10 (goal x:7, y:2) cleanly on dynamically sized grid', () => {
    const mission10 = (curriculumRaw.challenges as any[]).find(c => c.id === 10);
    expect(mission10).toBeDefined();

    const init = JSON.parse(mission10.initial_world);
    const goal = JSON.parse(mission10.goal);
    const width = Math.max(6, init.x + 2, goal.x + 1);
    const height = Math.max(5, init.y + 2, goal.y + 1);

    expect(goal.x).toBeLessThan(width);
    expect(goal.y).toBeLessThan(height);

    const parsed = TextParser.parse(`
repeat(7) {
  move()
}
turnRight()
repeat(2) {
  move()
}
`);
    expect(parsed.errors).toEqual([]);

    const engine = new ExecutionEngine({
      width,
      height,
      playerStart: { x: init.x, y: init.y },
      playerStartDirection: init.dir,
      target: { x: goal.x, y: goal.y },
      obstacles: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 5, y: 1 }, { x: 6, y: 1 }],
      collectibles: []
    });
    engine.loadProgram(parsed.commands);

    let guard = 0;
    while (engine.currentState.status !== 'SUCCESS' && engine.currentState.status !== 'ERROR' && engine.currentState.status !== 'FAILED' && guard < 100) {
      engine.step();
      guard++;
    }

    expect(engine.currentState.status).toBe('SUCCESS');
    expect(engine.currentState.position).toEqual({ x: 7, y: 2 });
  });
});

describe('Interactive Lesson SEE Demos', () => {
  it('verifies every lesson SEE demo including Final Lesson (The Grand Solution) succeeds without colliding', () => {
    let demoCount = 0;

    for (const level of curriculumRaw.levels as any[]) {
      for (const lesson of level.lessons || []) {
        const steps = JSON.parse(lesson.content);
        for (const step of steps) {
          if (step.interactiveType === 'see' && step.world && step.commands) {
            demoCount++;
            const engine = new ExecutionEngine(JSON.parse(JSON.stringify(step.world)));
            engine.loadProgram(step.commands);

            let guard = 0;
            while (
              engine.currentState.status !== 'SUCCESS' &&
              engine.currentState.status !== 'ERROR' &&
              engine.currentState.status !== 'FAILED' &&
              guard < 200
            ) {
              engine.step();
              guard++;
            }

            expect(
              engine.currentState.status,
              `Lesson "${lesson.title}" step "${step.title}" failed with ${engine.currentState.errorMessage || engine.currentState.status}`
            ).toBe('SUCCESS');
          }
        }
      }
    }

    expect(demoCount).toBeGreaterThanOrEqual(25);
  });
});

describe('LocalBackend Journey & Demo Account Full Completion', () => {
  beforeEach(() => {
    const store: Record<string, string> = {};
    globalThis.localStorage = {
      getItem: (k: string) => store[k] ?? null,
      setItem: (k: string, v: string) => { store[k] = String(v); },
      removeItem: (k: string) => { delete store[k]; },
      clear: () => { Object.keys(store).forEach(k => delete store[k]); }
    } as any;
  });

  it('returns complete JourneyView schema and 100% completed demo account (levels, lessons, challenges, games, projects, certificate)', () => {
    const loginRes = LocalBackend.handleRequest('post', '/login', {
      email: 'demo.kid@codekid.test',
      password: 'DemoGraduation2026!'
    });
    expect(loginRes?.status).toBe(200);
    localStorage.setItem('token', loginRes!.data.token);

    const journeyRes = LocalBackend.handleRequest('get', '/journey');
    expect(journeyRes?.status).toBe(200);
    const j = journeyRes!.data;

    // Required JourneyView fields (prevents blank screen crash)
    expect(j.path_info?.expected_duration).toBeTruthy();
    expect(j.path_info?.title).toBeTruthy();
    expect(j.student?.xp).toBeGreaterThan(0);
    expect(j.current_level?.name).toBeTruthy();
    expect(j.levels.length).toBe(12);
    expect(j.levels[0].lessons_count).toBeGreaterThan(0);

    // 100% completion assertions
    expect(j.progress.completed_levels_count).toBe(12);
    expect(j.progress.total_levels_count).toBe(12);
    expect(j.progress.percentage).toBe(100);
    expect(j.progress.is_completed).toBe(true);
    expect(j.certificate?.certificate_id).toContain('DEMO-CK-KID-');
    expect(j.achievements.length).toBeGreaterThan(0);

    // All 4 project types present
    const projRes = LocalBackend.handleRequest('get', '/projects');
    expect(projRes?.status).toBe(200);
    expect(projRes!.data.length).toBe(4);
    const types = projRes!.data.map((p: any) => p.project_type);
    expect(types).toEqual(expect.arrayContaining(['maze', 'story', 'drawing', 'free']));

    // All 3 code games 5/5 completed with backend-compatible `progress` array
    for (const key of ['cube-counter', 'loop-runner', 'if-gate']) {
      const gRes = LocalBackend.handleRequest('get', `/code-games/${key}/progress`);
      expect(gRes?.status).toBe(200);
      expect(Array.isArray(gRes!.data.progress)).toBe(true);
      expect(gRes!.data.progress.length).toBe(5);
    }

    // All 12 challenges completed
    const progRes = LocalBackend.handleRequest('get', '/progress');
    expect(progRes?.status).toBe(200);
    expect(progRes!.data.stats.completed_lessons).toBe(12);
    expect(progRes!.data.stats.completed_challenges).toBe(12);
  });

  it('strictly enforces password verification for admin.owner@codekid.com and blocks students from admin endpoints', () => {
    // Wrong password rejected
    const badRes = LocalBackend.handleRequest('post', '/login', {
      email: 'admin.owner@codekid.com',
      password: 'any-wrong-password'
    });
    expect(badRes?.status).toBe(422);

    // Student account cannot access admin endpoints
    const studentRes = LocalBackend.handleRequest('post', '/login', {
      email: 'demo.kid@codekid.test',
      password: 'DemoGraduation2026!'
    });
    expect(studentRes?.status).toBe(200);
    localStorage.setItem('token', studentRes!.data.token);
    expect(LocalBackend.handleRequest('get', '/admin/stats')?.status).toBe(403);
    expect(LocalBackend.handleRequest('get', '/admin/users')?.status).toBe(403);
    expect(LocalBackend.handleRequest('get', '/admin/journeys')?.status).toBe(403);
  });

  it('verifies challenges deterministically and blocks duplicate XP farming in standalone app mode', () => {
    const loginRes = LocalBackend.handleRequest('post', '/login', {
      email: 'student@codekid.com',
      password: 'password123'
    });
    expect(loginRes?.status).toBe(200);
    localStorage.setItem('token', loginRes!.data.token);

    // 1. Spoofed success with empty/missing commands rejected
    const spoofed = LocalBackend.handleRequest('post', '/challenges/1/attempts', {
      blocks_used: 1,
      execution_steps: 1,
      success: true,
      commands: []
    });
    expect(spoofed?.status).toBe(422);

    // 2. Wrong commands (only 1 move, does not reach goal x=3) rejected
    const wrong = LocalBackend.handleRequest('post', '/challenges/1/attempts', {
      blocks_used: 1,
      execution_steps: 1,
      success: true,
      commands: [{ type: 'MOVE' }]
    });
    expect(wrong?.status).toBe(422);

    // 3. Valid Mission 1 solution accepted and awards +50 XP
    const validCmds = [{ type: 'REPEAT', times: 3, body: [{ type: 'MOVE' }] }];
    const first = LocalBackend.handleRequest('post', '/challenges/1/attempts', {
      blocks_used: 2,
      execution_steps: 3,
      commands: validCmds
    });
    expect(first?.status).toBe(201);
    expect(first?.data.xp_awarded).toBe(50);

    // 4. Re-submitting same challenge awards 0 XP (no XP duplication)
    const second = LocalBackend.handleRequest('post', '/challenges/1/attempts', {
      blocks_used: 2,
      execution_steps: 3,
      commands: validCmds
    });
    expect(second?.status).toBe(201);
    expect(second?.data.xp_awarded).toBe(0);

    const prog = LocalBackend.handleRequest('get', '/progress');
    expect(prog?.data.stats.xp).toBe(50);
    expect(prog?.data.stats.completed_challenges).toBe(1);
  });

  it('verifies Code Games deterministically in standalone app mode', () => {
    const loginRes = LocalBackend.handleRequest('post', '/login', {
      email: 'student@codekid.com',
      password: 'password123'
    });
    expect(loginRes?.status).toBe(200);
    localStorage.setItem('token', loginRes!.data.token);

    // Cube Counter Level 2 requires startX=0 -> targetX=3 (3x INCREMENT)
    const fakeCube = LocalBackend.handleRequest('post', '/code-games/cube-counter/levels/2/complete', {
      commands: [{ type: 'INCREMENT' }],
      command_count: 1
    });
    expect(fakeCube?.status).toBe(422);

    const realCube = LocalBackend.handleRequest('post', '/code-games/cube-counter/levels/2/complete', {
      commands: [{ type: 'INCREMENT' }, { type: 'INCREMENT' }, { type: 'INCREMENT' }],
      command_count: 1 // spoofed lower count must be ignored in favor of verified count 3
    });
    expect(realCube?.status).toBe(200);
    expect(realCube?.data.verified_command_count).toBe(3);

    // Loop Runner Level 1: repeat(3) { MOVE }
    const fakeLoop = LocalBackend.handleRequest('post', '/code-games/loop-runner/levels/1/complete', {
      commands: [{ type: 'MOVE' }]
    });
    expect(fakeLoop?.status).toBe(422);

    const realLoop = LocalBackend.handleRequest('post', '/code-games/loop-runner/levels/1/complete', {
      commands: [{ type: 'REPEAT', times: 3, body: [{ type: 'MOVE' }] }]
    });
    expect(realLoop?.status).toBe(200);

    // If Gate Level 1: 2x MOVE
    const realGate = LocalBackend.handleRequest('post', '/code-games/if-gate/levels/1/complete', {
      commands: [{ type: 'MOVE' }, { type: 'MOVE' }]
    });
    expect(realGate?.status).toBe(200);
  });

  it('validates lesson completion payloads and prevents duplicate XP in standalone app mode', () => {
    const loginRes = LocalBackend.handleRequest('post', '/login', {
      email: 'student@codekid.com',
      password: 'password123'
    });
    expect(loginRes?.status).toBe(200);
    localStorage.setItem('token', loginRes!.data.token);

    const firstLevel = (curriculumRaw.levels as any[]).find(l => l.age_group === 'kid');
    const firstLesson = firstLevel.lessons[0];
    const steps = JSON.parse(firstLesson.content);
    const thinkStep = steps.find((s: any) => s.interactiveType === 'think');
    const tryStep = steps.find((s: any) => s.interactiveType === 'try' || s.interactiveType === 'blocks_to_code');

    // Reject empty/unanswered completion payload
    const badLesson = LocalBackend.handleRequest('post', `/lessons/${firstLesson.id}/complete`, {});
    if (thinkStep || tryStep) {
      expect(badLesson?.status).toBe(422);
    }

    // Solve cleanly using valid think answer + valid try commands (move forward to target)
    const targetX = tryStep?.world?.target?.x ?? 2;
    const startX = tryStep?.world?.playerStart?.x ?? 0;
    const moves = Array.from({ length: Math.max(1, targetX - startX) }, () => ({ type: 'MOVE' }));
    const goodLesson = LocalBackend.handleRequest('post', `/lessons/${firstLesson.id}/complete`, {
      think_answer: thinkStep?.correct ?? 0,
      try_commands: moves
    });
    expect(goodLesson?.status).toBe(200);
    expect(goodLesson?.data.xp_awarded).toBe(20);

    // Repeat completion awards 0 XP
    const repeatLesson = LocalBackend.handleRequest('post', `/lessons/${firstLesson.id}/complete`, {
      think_answer: thinkStep?.correct ?? 0,
      try_commands: moves
    });
    expect(repeatLesson?.status).toBe(200);
    expect(repeatLesson?.data.xp_awarded).toBe(0);
  });
});
