import { describe, it, expect, beforeEach } from 'vitest';

const store: Record<string, string> = {};
const mockStorage = {
  getItem: (key: string) => store[key] ?? null,
  setItem: (key: string, value: string) => { store[key] = String(value); },
  removeItem: (key: string) => { delete store[key]; },
  clear: () => { Object.keys(store).forEach(k => delete store[k]); }
};
globalThis.localStorage = mockStorage as any;

import { isStandaloneMode } from '../src/services/api';
import { LocalBackend } from '../src/services/localBackend';

describe('Authentication & Client Security Guards', () => {
  beforeEach(() => {
    localStorage.clear();
  });

  it('never enables standalone offline mode in a web browser even if localStorage is tampered', () => {
    localStorage.setItem('codekid_standalone_mode', 'true');
    expect(isStandaloneMode()).toBe(false);
  });

  it('rejects wrong password for an existing account in LocalBackend', () => {
    const res = LocalBackend.handleRequest('post', '/login', {
      email: 'demo.kid@codekid.test',
      password: 'any-wrong-password'
    });
    expect(res?.status).toBe(422);
    expect(res?.data?.token).toBeUndefined();
  });

  it('rejects unknown email addresses and never auto-creates accounts on login', () => {
    const res = LocalBackend.handleRequest('post', '/login', {
      email: 'attacker@evil.test',
      password: 'DemoGraduation2026!'
    });
    expect(res?.status).toBe(422);
    expect(res?.data?.token).toBeUndefined();
  });

  it('denies offline admin login and blocks admin/teacher endpoints with 403', () => {
    const loginRes = LocalBackend.handleRequest('post', '/login', {
      email: 'admin@codekid.com',
      password: 'password'
    });
    expect(loginRes?.status).toBe(422);

    // Even after logging in as a student, admin and teacher endpoints must fail
    const studentLogin = LocalBackend.handleRequest('post', '/login', {
      email: 'demo.kid@codekid.test',
      password: 'DemoGraduation2026!'
    });
    expect(studentLogin?.status).toBe(200);
    localStorage.setItem('token', studentLogin!.data.token);

    expect(LocalBackend.handleRequest('get', '/admin/users')?.status).toBe(403);
    expect(LocalBackend.handleRequest('get', '/teacher/students')?.status).toBe(403);
  });

  it('returns 401 on /me when unauthenticated instead of defaulting to a demo user', () => {
    const res = LocalBackend.handleRequest('get', '/me');
    expect(res?.status).toBe(401);
  });
});
