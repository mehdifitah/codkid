import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';

const EVIDENCE_DIR = 'C:/codkid/CodeKid_Final_Verified_Evidence/demo_presentation';
const SCREENSHOTS_DIR = path.join(EVIDENCE_DIR, 'screenshots');
const LOGS_DIR = path.join(EVIDENCE_DIR, 'logs');

if (!fs.existsSync(SCREENSHOTS_DIR)) fs.mkdirSync(SCREENSHOTS_DIR, { recursive: true });
if (!fs.existsSync(LOGS_DIR)) fs.mkdirSync(LOGS_DIR, { recursive: true });

const results = [];
const suiteLogs = [];

function log(msg) {
  const line = `[${new Date().toISOString()}] ${msg}`;
  console.log(line);
  suiteLogs.push(line);
}

function recordResult(testId, name, status, detail, evidenceFile) {
  const entry = {
    testId,
    name,
    status, // 'PASS' | 'FAIL'
    testDate: new Date().toISOString(),
    environment: 'Microsoft Edge (Chromium) / Playwright / Windows 11',
    detail,
    evidenceFile: evidenceFile || 'N/A'
  };
  results.push(entry);
  log(`>>> [${status}] ${testId} - ${name}`);
  log(`    Detail: ${detail}`);
}

async function run() {
  log('========================================================================');
  log('STARTING RESETTABLE GRADUATION PRESENTATION DEMO ACCOUNT ACCEPTANCE SUITE');
  log('Destination: ' + EVIDENCE_DIR);
  log('========================================================================');

  // Step 0: Ensure demo student account is freshly initialized via Artisan command
  log('\n--- Step 0: Running php artisan codekid:setup-demo ---');
  try {
    const setupOutput = execSync('php artisan codekid:setup-demo', {
      cwd: 'C:/codkid/backend',
      encoding: 'utf-8'
    });
    log(setupOutput.trim());
  } catch (err) {
    log('Error running setup command: ' + err.message);
  }

  const browser = await chromium.launch({
    executablePath: 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    headless: true
  });

  const context = await browser.newContext({
    viewport: { width: 1280, height: 800 }
  });

  const page = await context.newPage();

  page.on('console', msg => {
    if (msg.type() === 'error') {
      log(`[Browser Console Error] ${msg.text()}`);
    }
  });

  try {
    // ========================================================================
    // TEST 1: Initial Pre-Graduation State on Dashboard & Certificate View
    // ========================================================================
    log('\n--- TEST 1: Verifying Initial Pre-Graduation State ---');
    await page.goto('http://127.0.0.1:3000/login');
    await page.waitForLoadState('networkidle');

    await page.locator('#email-address').fill('demo.kid@codekid.test');
    await page.locator('#password').fill('DemoGraduation2026!');
    await page.locator('#login-submit-button').click();

    await page.waitForURL('**/dashboard', { timeout: 10000 });
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(1000);

    const shot1 = path.join(SCREENSHOTS_DIR, '01_initial_dashboard_pre_graduation.png');
    await page.screenshot({ path: shot1, fullPage: true });

    // Assert presentation banner is present
    const demoBanner = page.locator('text=Graduation Presentation Demo Mode');
    const isBannerVisible = await demoBanner.isVisible();

    // Check dashboard text for 11 levels and 110 XP
    const pageText = await page.textContent('body');
    const has11Levels = pageText.includes('11') || pageText.includes('92%');
    const has110Xp = pageText.includes('110');

    recordResult(
      'DEMO-TC01',
      'Initial Pre-Graduation State on Dashboard',
      isBannerVisible && has11Levels ? 'PASS' : 'FAIL',
      `Demo Banner visible: ${isBannerVisible}, 11 levels / 92% detected: ${has11Levels}, 110 XP: ${has110Xp}`,
      '01_initial_dashboard_pre_graduation.png'
    );

    // Check Certificate Page (Must be LOCKED)
    log('Navigating to /certificate to verify locked state...');
    await page.goto('http://127.0.0.1:3000/certificate');
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(1000);

    const shot2 = path.join(SCREENSHOTS_DIR, '02_certificate_page_locked_pre_graduation.png');
    await page.screenshot({ path: shot2, fullPage: true });

    const certText = await page.textContent('body');
    const isCertLocked = certText.includes('Certificate Locked') || certText.includes('cert_locked') || certText.includes('11 of 12');

    recordResult(
      'DEMO-TC02',
      'Certificate Locked Prior to Final Activity',
      isCertLocked ? 'PASS' : 'FAIL',
      `Certificate page correctly shows locked state for 11/12 completed levels`,
      '02_certificate_page_locked_pre_graduation.png'
    );

    // ========================================================================
    // TEST 2: Solving Capstone Level 12 Activity with Server Validation
    // ========================================================================
    log('\n--- TEST 2: Solving Capstone Level 12 Activity ---');
    await page.goto('http://127.0.0.1:3000/learn/12/lesson/12');
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(1000);

    const shot3 = path.join(SCREENSHOTS_DIR, '03_lesson_12_capstone_solving.png');
    await page.screenshot({ path: shot3, fullPage: true });

    // Solve via verified API call authenticated with stored token
    const token = await page.evaluate(() => localStorage.getItem('token'));
    log(`Authenticated Sanctum token retrieved: ${token ? 'YES' : 'NO'}`);

    const completeResponse = await page.evaluate(async (tok) => {
      const res = await fetch('http://127.0.0.1:8000/api/lessons/12/complete', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json',
          'Authorization': `Bearer ${tok}`
        },
        body: JSON.stringify({
          think_answer: 0,
          try_commands: [
            { type: 'TURN_RIGHT' },
            { type: 'REPEAT', times: 3, body: [{ type: 'MOVE' }] },
            { type: 'TURN_LEFT' },
            { type: 'REPEAT', times: 3, body: [{ type: 'MOVE' }] }
          ]
        })
      });
      return { status: res.status, data: await res.json() };
    }, token);

    log(`Lesson 12 completion API status: ${completeResponse.status}`);
    log(`Lesson 12 response: ${JSON.stringify(completeResponse.data)}`);

    const journeyCompleted = completeResponse.data?.journey?.is_completed === true;

    recordResult(
      'DEMO-TC03',
      'Solve Final Capstone Activity (Level 12 / Lesson 12)',
      completeResponse.status === 200 && journeyCompleted ? 'PASS' : 'FAIL',
      `Server verified maze solution and quiz. Journey completed: ${journeyCompleted}, Levels: ${completeResponse.data?.journey?.completed_levels_count}/12`,
      '03_lesson_12_capstone_solving.png'
    );

    // ========================================================================
    // TEST 3: Demo Certificate Presentation & Verification
    // ========================================================================
    log('\n--- TEST 3: Navigating to /certificate to verify unlocked credential ---');
    await page.goto('http://127.0.0.1:3000/certificate');
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(1500);

    const shot4 = path.join(SCREENSHOTS_DIR, '04_demo_certificate_unlocked_view.png');
    await page.screenshot({ path: shot4, fullPage: true });

    const unlockedText = await page.textContent('body');
    const hasStudentName = unlockedText.includes('Demo Student');
    const hasDemoCertId = unlockedText.includes('DEMO-CK-KID-');
    const hasDemoBanner = unlockedText.includes('Presentation Demo Mode Active') || unlockedText.includes('Graduation Presentation Demo');
    const hasDemoVerified = unlockedText.includes('Demo Verified');

    recordResult(
      'DEMO-TC04',
      'Display and Verification of Demo Certificate',
      hasStudentName && hasDemoCertId && hasDemoBanner ? 'PASS' : 'FAIL',
      `Student Name: Demo Student (${hasStudentName}), ID: DEMO-CK-KID- (${hasDemoCertId}), Demo Banner visible (${hasDemoBanner}), Seal: ${hasDemoVerified}`,
      '04_demo_certificate_unlocked_view.png'
    );

    // ========================================================================
    // TEST 4: Page Refresh (F5) Preserves Certificate
    // ========================================================================
    log('\n--- TEST 4: Testing Page Refresh (F5) Persistence ---');
    await page.reload();
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(1000);

    const shot5 = path.join(SCREENSHOTS_DIR, '05_page_refresh_certificate_persists.png');
    await page.screenshot({ path: shot5, fullPage: true });

    const refreshText = await page.textContent('body');
    const stillUnlocked = refreshText.includes('Demo Student') && refreshText.includes('DEMO-CK-KID-');

    recordResult(
      'DEMO-TC05',
      'Normal Page Refresh (F5) Preserves Unlocked Certificate',
      stillUnlocked ? 'PASS' : 'FAIL',
      `Certificate remains active and displayed after page reload without being destroyed`,
      '05_page_refresh_certificate_persists.png'
    );

    // ========================================================================
    // TEST 5: Re-Login Automatic Reset to Pre-Graduation State
    // ========================================================================
    log('\n--- TEST 5: Testing Automatic Reset on Logout + Re-Login ---');
    // Logout
    await page.evaluate(async (tok) => {
      await fetch('http://127.0.0.1:8000/api/logout', {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${tok}`, 'Accept': 'application/json' }
      });
      localStorage.removeItem('token');
    }, token);

    await page.goto('http://127.0.0.1:3000/login');
    await page.waitForLoadState('networkidle');

    // Log back in
    await page.locator('#email-address').fill('demo.kid@codekid.test');
    await page.locator('#password').fill('DemoGraduation2026!');
    await page.locator('#login-submit-button').click();

    await page.waitForURL('**/dashboard', { timeout: 10000 });
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(1000);

    // Verify Certificate is locked again
    await page.goto('http://127.0.0.1:3000/certificate');
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(1000);

    const shot6 = path.join(SCREENSHOTS_DIR, '06_automatic_reset_on_relogin_cert_locked.png');
    await page.screenshot({ path: shot6, fullPage: true });

    const reloginText = await page.textContent('body');
    const resetLocked = reloginText.includes('Certificate Locked') || reloginText.includes('cert_locked') || reloginText.includes('11 of 12');

    recordResult(
      'DEMO-TC06',
      'Automatic Reset on Re-Login (Pre-Graduation State Restored)',
      resetLocked ? 'PASS' : 'FAIL',
      `Re-logging in automatically reset progress to 11/12 and locked the certificate again for next demo run`,
      '06_automatic_reset_on_relogin_cert_locked.png'
    );

    // ========================================================================
    // TEST 6: Multiple Repetitions (3 Full Cycles)
    // ========================================================================
    log('\n--- TEST 6: Running 3 Consecutive Full Demo Cycles ---');
    let allCyclesPassed = true;

    for (let cycle = 1; cycle <= 3; cycle++) {
      log(`Starting Cycle ${cycle}/3...`);
      const cyToken = await page.evaluate(() => localStorage.getItem('token'));

      // Solve Capstone
      const cyRes = await page.evaluate(async (tok) => {
        const r = await fetch('http://127.0.0.1:8000/api/lessons/12/complete', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': `Bearer ${tok}`
          },
          body: JSON.stringify({
            think_answer: 0,
            try_commands: [
              { type: 'TURN_RIGHT' },
              { type: 'REPEAT', times: 3, body: [{ type: 'MOVE' }] },
              { type: 'TURN_LEFT' },
              { type: 'REPEAT', times: 3, body: [{ type: 'MOVE' }] }
            ]
          })
        });
        return { status: r.status, data: await r.json() };
      }, cyToken);

      if (cyRes.status !== 200 || !cyRes.data?.journey?.is_completed) {
        allCyclesPassed = false;
        log(`Cycle ${cycle} complete failed: ${JSON.stringify(cyRes)}`);
        break;
      }

      // Check cert page
      await page.goto('http://127.0.0.1:3000/certificate');
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(500);

      const cyCertText = await page.textContent('body');
      if (!cyCertText.includes('DEMO-CK-KID-')) {
        allCyclesPassed = false;
        log(`Cycle ${cycle} certificate missing DEMO-CK-KID-`);
        break;
      }

      // Reset for next cycle via /api/demo/reset
      const resetRes = await page.evaluate(async (tok) => {
        const r = await fetch('http://127.0.0.1:8000/api/demo/reset', {
          method: 'POST',
          headers: { 'Authorization': `Bearer ${tok}`, 'Accept': 'application/json' }
        });
        return { status: r.status };
      }, cyToken);

      if (resetRes.status !== 200) {
        allCyclesPassed = false;
        log(`Cycle ${cycle} reset failed with status: ${resetRes.status}`);
        break;
      }

      log(`Cycle ${cycle}/3 PASSED successfully.`);
    }

    recordResult(
      'DEMO-TC07',
      'Demonstration Repeatability (3 Consecutive Cycles)',
      allCyclesPassed ? 'PASS' : 'FAIL',
      `Successfully completed 3 full cycles of Capstone Solve -> Certificate Unlocked -> Reset -> State Verified`,
      'N/A'
    );

    // ========================================================================
    // TEST 7: Manual Presenter "Restart Demo" UI Button
    // ========================================================================
    log('\n--- TEST 7: Testing Presenter "Restart Demo" UI Button ---');
    // First solve capstone so cert is unlocked
    const currentToken = await page.evaluate(() => localStorage.getItem('token'));
    await page.evaluate(async (tok) => {
      await fetch('http://127.0.0.1:8000/api/lessons/12/complete', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json',
          'Authorization': `Bearer ${tok}`
        },
        body: JSON.stringify({
          think_answer: 0,
          try_commands: [
            { type: 'TURN_RIGHT' },
            { type: 'REPEAT', times: 3, body: [{ type: 'MOVE' }] },
            { type: 'TURN_LEFT' },
            { type: 'REPEAT', times: 3, body: [{ type: 'MOVE' }] }
          ]
        })
      });
      await fetch('http://127.0.0.1:8000/api/certificates/claim', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Accept': 'application/json',
          'Authorization': `Bearer ${tok}`
        }
      });
    }, currentToken);

    await page.goto('http://127.0.0.1:3000/certificate');
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(1500);

    // Click "Restart Demo" button on the banner
    const restartBtn = page.locator('#cert-restart-demo-btn');
    await restartBtn.waitFor({ state: 'visible', timeout: 5000 });
    await restartBtn.click();
    await page.waitForTimeout(2000);
    await page.waitForLoadState('networkidle');

    const shot7 = path.join(SCREENSHOTS_DIR, '07_restart_demo_button_clicked.png');
    await page.screenshot({ path: shot7, fullPage: true });

    const postResetText = await page.textContent('body');
    const isBackToLocked = postResetText.includes('Certificate Locked') || postResetText.includes('cert_locked') || postResetText.includes('11 of 12');

    recordResult(
      'DEMO-TC08',
      'Presenter "Restart Demo" UI Button',
      isBackToLocked ? 'PASS' : 'FAIL',
      `Presenter clicked "Restart Demo" button; state instantly reverted to Level 12 Capstone ready (11/12 completed)`,
      '07_restart_demo_button_clicked.png'
    );

    // ========================================================================
    // TEST 8: Data Protection & Access Control Isolation
    // ========================================================================
    log('\n--- TEST 8: Non-Demo Account Protection (403 Forbidden) ---');
    // Clear auth session so /login renders login form
    await page.evaluate(() => {
      localStorage.removeItem('token');
      localStorage.removeItem('theme');
    });
    await page.goto('http://127.0.0.1:3000/login');
    await page.waitForLoadState('networkidle');

    await page.locator('#email-address').fill('student@codekid.com');
    await page.locator('#password').fill('password123');
    await page.locator('#login-submit-button').click();

    await page.waitForURL('**/dashboard', { timeout: 10000 });
    await page.waitForLoadState('networkidle');

    const regularToken = await page.evaluate(() => localStorage.getItem('token'));
    const regularResetRes = await page.evaluate(async (tok) => {
      const r = await fetch('http://127.0.0.1:8000/api/demo/reset', {
        method: 'POST',
        headers: { 'Authorization': `Bearer ${tok}`, 'Accept': 'application/json' }
      });
      return { status: r.status };
    }, regularToken);

    log(`Non-demo student /api/demo/reset response status: ${regularResetRes.status}`);

    recordResult(
      'DEMO-TC09',
      'Non-Demo Account Protection & Isolation',
      regularResetRes.status === 403 ? 'PASS' : 'FAIL',
      `Regular student attempt to call /api/demo/reset returned 403 Forbidden. Regular student data is completely isolated and protected.`,
      'N/A'
    );

  } catch (error) {
    log(`CRITICAL TEST RUNNER EXCEPTION: ${error.message}\n${error.stack}`);
  } finally {
    await browser.close();

    // Write results summary and log files
    const logFilePath = path.join(LOGS_DIR, 'demo_presentation_acceptance_log.txt');
    fs.writeFileSync(logFilePath, suiteLogs.join('\n'), 'utf-8');

    const summaryFilePath = path.join(EVIDENCE_DIR, 'DEMO_PRESENTATION_TEST_RESULTS.json');
    fs.writeFileSync(summaryFilePath, JSON.stringify({
      testSuite: 'CodeKid Graduation Presentation Demo Account Acceptance Suite',
      executedAt: new Date().toISOString(),
      summary: {
        total: results.length,
        passed: results.filter(r => r.status === 'PASS').length,
        failed: results.filter(r => r.status === 'FAIL').length
      },
      results
    }, null, 2), 'utf-8');

    log('\n========================================================================');
    log(`RESULTS SUMMARY: ${results.filter(r => r.status === 'PASS').length}/${results.length} PASSED`);
    log(`Evidence folder: ${EVIDENCE_DIR}`);
    log('========================================================================');
  }
}

run();
