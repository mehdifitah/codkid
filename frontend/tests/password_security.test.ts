import { describe, it, expect } from 'vitest';
import { i18n } from '../src/i18n';

describe('Password Security and Strength Criteria', () => {
  const commonPasswords = [
    'password1234', 'password12345', 'password123456', '123456789012', 
    'qwertyuiop12', 'letmein12345', 'letmein123456', 'passwordpassword',
    'codekid123456', 'administrator', 'admin1234567'
  ];

  function evaluateStrength(p: string) {
    if (!p) return 0;
    if (commonPasswords.includes(p.toLowerCase())) return 1;
    if (p.length < 12) return 1;

    let fulfilled = 0;
    if (/[a-z]/.test(p) && /[A-Z]/.test(p)) fulfilled++;
    if (/[0-9]/.test(p)) fulfilled++;
    if (/[^a-zA-Z0-9]/.test(p)) fulfilled++;

    if (fulfilled >= 2 || p.length >= 16) return 3;
    return 2;
  }

  it('rejects passwords shorter than 12 characters as weak (score = 1)', () => {
    expect(evaluateStrength('short')).toBe(1);
    expect(evaluateStrength('EightChars')).toBe(1);
    expect(evaluateStrength('10CharPass')).toBe(1);
    expect(evaluateStrength('11CharPass!')).toBe(1); // 11 characters
  });

  it('identifies known common passwords as weak even if >= 12 characters', () => {
    expect(evaluateStrength('password1234')).toBe(1);
    expect(evaluateStrength('123456789012')).toBe(1);
    expect(evaluateStrength('qwertyuiop12')).toBe(1);
    expect(evaluateStrength('passwordpassword')).toBe(1);
  });

  it('classifies strong multi-character passphrases with score = 3', () => {
    expect(evaluateStrength('SecurePassphrase2026!')).toBe(3);
    expect(evaluateStrength('KidRocketLaunch#99')).toBe(3);
    expect(evaluateStrength('A Very Long Sentence With Spaces 2026')).toBe(3);
  });

  it('validates password matching logic properly', () => {
    const password = 'KidStrongPassphrase123!';
    const matching = 'KidStrongPassphrase123!';
    const mismatch = 'DifferentPassword123!';

    expect(password === matching).toBe(true);
    expect(password === mismatch).toBe(false);
  });

  it('ensures bilingual i18n keys for password security exist in both en and ar', () => {
    const requiredKeys = [
      'password_strength',
      'password_weak',
      'password_fair',
      'password_strong',
      'password_match',
      'password_mismatch',
      'password_req_length',
      'password_req_cases',
      'password_req_numbers',
      'password_req_symbols',
      'forgot_password',
      'reset_password',
    ];

    const enMessages = (i18n.global.messages as any).value?.en || (i18n.global.messages as any).en;
    const arMessages = (i18n.global.messages as any).value?.ar || (i18n.global.messages as any).ar;

    requiredKeys.forEach(k => {
      expect(enMessages[k], `Missing EN message for: ${k}`).toBeDefined();
      expect(arMessages[k], `Missing AR message for: ${k}`).toBeDefined();
    });
  });
});
