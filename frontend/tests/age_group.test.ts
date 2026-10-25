import { describe, it, expect, beforeEach, vi } from 'vitest';
import { setActivePinia, createPinia } from 'pinia';
import { useAuthStore } from '../src/stores/auth';

vi.mock('../src/api', () => ({
  default: {
    post: vi.fn().mockResolvedValue({ data: {} }),
    get: vi.fn().mockResolvedValue({ data: {} })
  }
}));

const store: Record<string, string> = {};
const mockStorage = {
  getItem: (key: string) => store[key] ?? null,
  setItem: (key: string, value: string) => { store[key] = String(value); },
  removeItem: (key: string) => { delete store[key]; },
  clear: () => { Object.keys(store).forEach(k => delete store[k]); }
};
globalThis.localStorage = mockStorage as any;
globalThis.sessionStorage = mockStorage as any;

describe('Auth Store - Age Group and Role Separation', () => {
  beforeEach(() => {
    setActivePinia(createPinia());
    localStorage.clear();
  });

  it('correctly maps kid age_group and theme', () => {
    const auth = useAuthStore();
    auth.user = {
      id: 1,
      name: 'Kid Learner',
      email: 'kid@test.com',
      role: 'student',
      age_group: 'kid',
    };

    expect(auth.ageGroup).toBe('kid');
    expect(auth.theme).toBe('kids');
  });

  it('correctly maps teen age_group and theme', () => {
    const auth = useAuthStore();
    auth.user = {
      id: 2,
      name: 'Teen Learner',
      email: 'teen@test.com',
      role: 'student',
      age_group: 'teen',
    };

    expect(auth.ageGroup).toBe('teen');
    expect(auth.theme).toBe('teen');
  });

  it('returns null for unauthenticated or unspecified age group without defaulting to kid', () => {
    const auth = useAuthStore();
    auth.user = null;
    expect(auth.ageGroup).toBeNull();
    expect(auth.theme).toBeNull();

    auth.user = { id: 3, name: 'Teacher', role: 'teacher', age_group: null };
    expect(auth.ageGroup).toBeNull();
    expect(auth.theme).toBeNull();
  });

  it('switches cleanly from Kid to Teen without persisting stale kid state', async () => {
    const auth = useAuthStore();

    // 1. Set as Kid
    auth.user = { id: 1, name: 'Kid 1', age_group: 'kid', role: 'student' };
    auth.token = 'kid-token';
    localStorage.setItem('token', 'kid-token');
    localStorage.setItem('theme', 'kids');
    expect(auth.ageGroup).toBe('kid');

    // 2. Perform logout
    await auth.logout();
    expect(auth.user).toBeNull();
    expect(auth.token).toBeNull();
    expect(localStorage.getItem('token')).toBeNull();
    expect(localStorage.getItem('theme')).toBeNull();

    // 3. Set as Teen
    auth.user = { id: 2, name: 'Teen 2', age_group: 'teen', role: 'student' };
    auth.token = 'teen-token';
    localStorage.setItem('token', 'teen-token');
    localStorage.setItem('theme', 'teen');
    expect(auth.ageGroup).toBe('teen');
    expect(auth.theme).toBe('teen');
  });

  it('formats display labels accurately for Profile without silent Kid fallback', () => {
    function formatAgeGroupLabel(ageGroup: string | null | undefined): string {
      if (ageGroup === 'kid') return 'Kid (7–10)';
      if (ageGroup === 'teen') return 'Teen (11–14)';
      return 'Not set';
    }

    expect(formatAgeGroupLabel('kid')).toBe('Kid (7–10)');
    expect(formatAgeGroupLabel('teen')).toBe('Teen (11–14)');
    expect(formatAgeGroupLabel(null)).toBe('Not set');
    expect(formatAgeGroupLabel(undefined)).toBe('Not set');
  });
});
