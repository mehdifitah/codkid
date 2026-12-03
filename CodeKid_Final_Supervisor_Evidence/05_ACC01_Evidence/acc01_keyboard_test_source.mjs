// ============================================================================
// ACC-01 KEYBOARD NAVIGATION & ACCESSIBILITY TEST SUITE
// File: frontend/tests/run_supervisor_verified_suite.mjs (Lines 75-241)
// Standards: WCAG 2.1 AA / Section 508 Automated Scan + Interactive Verification
// ============================================================================

// 1.1 Login Page (English) axe-core scan
await page.goto('http://127.0.0.1:3000/login');
await page.waitForLoadState('networkidle');
const loginAxeEn = await new AxeBuilder({ page }).analyze();

// 1.2 Login Page (Arabic) axe-core scan
const langSelect = page.locator('#login-language-select');
await langSelect.selectOption('ar');
await page.waitForTimeout(500);
const loginAxeAr = await new AxeBuilder({ page }).analyze();

// Switch back to English for interactive keyboard test
await langSelect.selectOption('en');
await page.waitForTimeout(500);

// 1.3 Interactive Keyboard Navigation Walkthrough & Focus Ring Verification
// Initial focus on language dropdown
await page.focus('#login-language-select');
const active0 = await page.evaluate(() => document.activeElement?.id); // 'login-language-select'

// Tab 1 -> Email
await page.keyboard.press('Tab');
const active1 = await page.evaluate(() => document.activeElement?.id); // 'email-address'

// Tab 2 -> Password
await page.keyboard.press('Tab');
const active2 = await page.evaluate(() => document.activeElement?.id); // 'password'

// Tab 3 -> Forgot Password Link
await page.keyboard.press('Tab');
const active3 = await page.evaluate(() => document.activeElement?.id); // 'forgot-password-link'

// Tab 4 -> Submit Button
await page.keyboard.press('Tab');
const active4 = await page.evaluate(() => document.activeElement?.id); // 'login-submit-button'

// Tab 5 -> Register Link
await page.keyboard.press('Tab');
const active5 = await page.evaluate(() => document.activeElement?.id); // 'create-account-link'

// Shift+Tab back to Email & Password to test Enter-key submission
await page.keyboard.down('Shift');
await page.keyboard.press('Tab');
await page.keyboard.press('Tab');
await page.keyboard.press('Tab');
await page.keyboard.press('Tab');
await page.keyboard.up('Shift');
const backActive = await page.evaluate(() => document.activeElement?.id); // 'email-address'

// Enter-key form submission
await page.fill('#email-address', 'test_acceptance_student@codekid.test');
await page.fill('#password', '[REDACTED_PASSWORD]');
await page.keyboard.press('Enter');
await page.waitForURL('**/dashboard', { timeout: 10000 });
await page.waitForSelector('#dashboard-loading-skeleton', { state: 'detached', timeout: 15000 }).catch(() => {});

// 1.4 Dashboard Page (English) axe-core scan
const dashAxeEn = await new AxeBuilder({ page }).analyze();

// 1.5 Dashboard Page (Arabic) axe-core scan
const studentLangSelect = page.locator('#student-language-select');
await studentLangSelect.selectOption('ar');
await page.waitForTimeout(500);
const dashAxeAr = await new AxeBuilder({ page }).analyze();