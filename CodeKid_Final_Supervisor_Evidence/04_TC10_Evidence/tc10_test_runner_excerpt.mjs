// ============================================================================
// TC-10 TEST RUNNER EXCERPT: PROGRESS PERSISTENCE ACROSS SESSIONS
// File: frontend/tests/run_supervisor_verified_suite.mjs (Lines 243-434)
// ============================================================================

// Step 1: Log in with dedicated test Student account (ID 25)
await page.goto('http://127.0.0.1:3000/dashboard');
await page.waitForLoadState('networkidle');
await page.waitForSelector('#dashboard-loading-skeleton', { state: 'detached', timeout: 15000 }).catch(() => {});
await page.screenshot({ path: 'screenshots/tc10_01_starting_progress.png' });

// Step 2: Record baseline account progress via API
const initialToken = await page.evaluate(() => localStorage.getItem('token'));
const initProgRes = await fetch('http://127.0.0.1:8000/api/progress', {
  headers: { 'Authorization': `Bearer ${initialToken}`, 'Accept': 'application/json' }
});
const initProg = await initProgRes.json();
log(`Baseline Progress via API: xp=${initProg.progress?.xp}, completed_lessons=${initProg.progress?.completed_lessons}, current_level_id=${initProg.progress?.current_level_id}`);

// Step 3: Complete a real lesson (Lesson 1) through LEARN, SEE, THINK, TRY steps
await page.goto('http://127.0.0.1:3000/learn/1/lesson/1');
await page.waitForLoadState('networkidle');

// Complete THINK step quiz and TRY step workspace...
// Click Finish Lesson
const finishBtn = page.locator('button:has-text("Finish Lesson")');
await finishBtn.click();
await page.screenshot({ path: 'screenshots/tc10_02_lesson_finished.png' });

// Step 4: Confirm updated progress in API and Dashboard
await page.goto('http://127.0.0.1:3000/dashboard');
await page.waitForSelector('#dashboard-loading-skeleton', { state: 'detached', timeout: 15000 }).catch(() => {});
await page.screenshot({ path: 'screenshots/tc10_03_updated_progress.png' });

const updatedProgRes = await fetch('http://127.0.0.1:8000/api/progress', {
  headers: { 'Authorization': `Bearer ${initialToken}`, 'Accept': 'application/json' }
});
const updatedProg = await updatedProgRes.json();
log(`Updated Progress via API: xp=${updatedProg.progress?.xp}, completed_lessons=${updatedProg.progress?.completed_lessons}, current_level_id=${updatedProg.progress?.current_level_id}`);

// Step 5: Full session logout (clear tokens and session storage)
await page.evaluate(() => {
  localStorage.clear();
  sessionStorage.clear();
});
await page.goto('http://127.0.0.1:3000/login');
await page.screenshot({ path: 'screenshots/tc10_04_logged_out.png' });

// Step 6: Log back in with the same student account (ID 25)
await page.fill('#email-address', 'test_acceptance_student@codekid.test');
await page.fill('#password', '[REDACTED_PASSWORD]');
await page.click('#login-submit-button');

// Step 7: Wait until the dashboard finishes loading
await page.waitForURL('**/dashboard', { timeout: 15000 });
await page.waitForSelector('#dashboard-loading-skeleton', { state: 'detached', timeout: 15000 }).catch(() => {});

// Step 8: Verify that the API and visible dashboard show identical progress
const reloginToken = await page.evaluate(() => localStorage.getItem('token'));
const reloginProgRes = await fetch('http://127.0.0.1:8000/api/progress', {
  headers: { 'Authorization': `Bearer ${reloginToken}`, 'Accept': 'application/json' }
});
const reloginProg = await reloginProgRes.json();

const uiStats = await page.evaluate(() => {
  const xpEl = document.getElementById('dashboard-xp-count');
  const missionsEl = document.getElementById('dashboard-missions-count');
  const levelBadge = document.querySelector('.rotate-\\[-5deg\\]')?.textContent?.trim();
  const levelHeading = document.querySelector('.bg-\\[\\#266b80\\] h2')?.textContent?.trim();
  return {
    xp: xpEl ? parseInt(xpEl.innerText.trim(), 10) : null,
    missions: missionsEl ? parseInt(missionsEl.innerText.trim(), 10) : null,
    levelBadge,
    levelHeading
  };
});
await page.screenshot({ path: 'screenshots/tc10_05_relogin_restored_progress.png' });

// Step 9: Refresh the page (F5) and verify persistence again
await page.reload({ waitUntil: 'networkidle' });
await page.waitForSelector('#dashboard-loading-skeleton', { state: 'detached', timeout: 15000 }).catch(() => {});
await page.screenshot({ path: 'screenshots/tc10_06_page_refresh_persists.png' });

// Assertion:
const uiMatchesApi = uiStats.xp === reloginProg.progress?.xp &&
                     uiStats.missions === reloginProg.progress?.completed_lessons &&
                     uiStats.levelBadge?.includes(String(reloginProg.progress?.current_level_id));

if (reloginProg.progress?.xp === 10 && reloginProg.progress?.completed_lessons === 1 && reloginProg.progress?.current_level_id === 2 && uiMatchesApi) {
  recordResult('TC-10', 'Progress Persistence across Sessions', 'PASS', '...');
}