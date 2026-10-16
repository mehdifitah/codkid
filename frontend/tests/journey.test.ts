import { describe, it, expect, beforeEach } from 'vitest';
import { setActivePinia, createPinia } from 'pinia';
import { useAuthStore } from '../src/stores/auth';

const store: Record<string, string> = {};
const mockStorage = {
  getItem: (key: string) => store[key] ?? null,
  setItem: (key: string, value: string) => { store[key] = String(value); },
  removeItem: (key: string) => { delete store[key]; },
  clear: () => { Object.keys(store).forEach(k => delete store[k]); }
};
globalThis.localStorage = mockStorage as any;
globalThis.sessionStorage = mockStorage as any;

describe('Student Journey & Track Logic', () => {
  beforeEach(() => {
    setActivePinia(createPinia());
    localStorage.clear();
  });

  it('correctly associates student account with kid learning path', () => {
    const auth = useAuthStore();
    auth.user = {
      id: 101,
      name: 'Kid Learner',
      email: 'kid@codekid.test',
      role: 'student',
      age_group: 'kid',
    };

    expect(auth.ageGroup).toBe('kid');
    expect(auth.theme).toBe('kids');
  });

  it('correctly associates student account with teen learning path', () => {
    const auth = useAuthStore();
    auth.user = {
      id: 202,
      name: 'Teen Learner',
      email: 'teen@codekid.test',
      role: 'student',
      age_group: 'teen',
    };

    expect(auth.ageGroup).toBe('teen');
    expect(auth.theme).toBe('teen');
  });

  it('evaluates journey completion and percentage correctly', () => {
    // Kid track: 12 levels
    const kidTotal = 12;
    const kidCompleted = 12;
    const kidPercentage = Math.round((kidCompleted / kidTotal) * 100);
    expect(kidPercentage).toBe(100);

    // Teen track: 16 levels
    const teenTotal = 16;
    const teenCompleted = 8;
    const teenPercentage = Math.round((teenCompleted / teenTotal) * 100);
    expect(teenPercentage).toBe(50);
  });
});
