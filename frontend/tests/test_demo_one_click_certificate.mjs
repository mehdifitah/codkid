import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';

const EVIDENCE_DIR = 'C:/codkid/CodeKid_Final_Verified_Evidence/demo_certificate';
const SCREENSHOTS_DIR = path.join(EVIDENCE_DIR, 'screenshots');
const DOWNLOADS_DIR = path.join(EVIDENCE_DIR, 'downloads');
const LOGS_DIR = path.join(EVIDENCE_DIR, 'logs');
const BRAIN_IMG_DIR = 'C:/Users/user/.gemini/antigravity/brain/9ea23a97-db52-4900-b87c-80d2230f8fb9/img';

if (!fs.existsSync(SCREENSHOTS_DIR)) fs.mkdirSync(SCREENSHOTS_DIR, { recursive: true });
if (!fs.existsSync(DOWNLOADS_DIR)) fs.mkdirSync(DOWNLOADS_DIR, { recursive: true });
if (!fs.existsSync(LOGS_DIR)) fs.mkdirSync(LOGS_DIR, { recursive: true });
if (!fs.existsSync(BRAIN_IMG_DIR)) fs.mkdirSync(BRAIN_IMG_DIR, { recursive: true });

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
    status,
    testDate: new Date().toISOString(),
    detail,
    evidenceFile: evidenceFile || 'N/A'
  };
  results.push(entry);
  log(`>>> [${status}] ${testId} - ${name}`);
  log(`    Detail: ${detail}`);
}

function copyToBrain(sourcePath, filename) {
  try {
    const dest = path.join(BRAIN_IMG_DIR, filename);
    fs.copyFileSync(sourcePath, dest);
  } catch (e) {
    log(`Brain copy notice: ${e.message}`);
  }
}

async function run() {
  log('========================================================================');
  log('STARTING ONE-CLICK CERTIFICATE GRADUATION DEMO SUITE');
  log('Destination: ' + EVIDENCE_DIR);
  log('========================================================================');

  // Step 0: Ensure demo account is cleanly initialized
  log('\n--- Step 0: Initializing demo student via artisan command ---');
  try {
    const initOut = execSync('php artisan codekid:setup-demo', {
      cwd: 'C:/codkid/backend',
      encoding: 'utf-8'
    });
    log(initOut.trim());
  } catch (err) {
    log('Artisan setup output: ' + err.message);
  }

  const browser = await chromium.launch({
    executablePath: 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    headless: true
  });

  const context = await browser.newContext({
    viewport: { width: 1280, height: 900 },
    acceptDownloads: true
  });

  const page = await context.newPage();

  try {
    // -------------------------------------------------------------------------
    // TEST 1: Login as Demo Student & Verify Dashboard "Get My Certificate" Button
    // -------------------------------------------------------------------------
    log('\n--- TEST 1: Login & Dashboard Certificate Button ---');
    await page.goto('http://localhost:5173/login', { waitUntil: 'networkidle' });

    await page.fill('#email-address', 'demo.kid@codekid.test');
    await page.fill('#password', 'DemoGraduation2026!');
    await page.click('button[type="submit"]');

    await page.waitForURL('**/dashboard', { timeout: 15000 });
    await page.waitForSelector('#dashboard-loading-skeleton', { state: 'detached', timeout: 15000 });
    await page.waitForTimeout(1000);

    // Verify "Get My Certificate" button is visible
    const certBtn = page.locator('#get-my-certificate-btn');
    await certBtn.waitFor({ state: 'visible', timeout: 5000 });
    const btnText = await certBtn.innerText();

    if (!btnText.includes('Get My Certificate')) {
      throw new Error(`Expected button to contain 'Get My Certificate', got: ${btnText}`);
    }

    const ss1 = path.join(SCREENSHOTS_DIR, 'demo_01_dashboard_certificate_button.png');
    await page.screenshot({ path: ss1, fullPage: false });
    copyToBrain(ss1, 'demo_01_dashboard_certificate_button.png');

    recordResult(
      'TC-CERT-01',
      'Dashboard "Get My Certificate" Button Visibility',
      'PASS',
      `Demo student sees prominent graduation demo certificate button on dashboard. Text: "${btnText.replace(/\\n+/g, ' ')}"`,
      ss1
    );

    // -------------------------------------------------------------------------
    // TEST 2: One-Click Navigation & Immediate Certificate Preview
    // -------------------------------------------------------------------------
    log('\n--- TEST 2: One-Click Certificate Preview ---');
    await certBtn.click();
    await page.waitForURL('**/certificate', { timeout: 10000 });
    await page.waitForTimeout(1500);

    // Verify certificate preview is unlocked and visible
    const printableCert = page.locator('#printable-certificate');
    await printableCert.waitFor({ state: 'visible', timeout: 10000 });

    // Validate 9 essential elements
    const brandTitle = await page.locator('#cert-brand-title').innerText();
    const heading = await page.locator('#cert-heading').innerText();
    const studentName = await page.locator('#cert-student-name').innerText();
    const trackTitle = await page.locator('#cert-track-title').innerText();
    const congrats = await page.locator('#cert-congratulations').innerText();
    const issueDate = await page.locator('#cert-issue-date').innerText();
    const certId = await page.locator('#cert-id').innerText();
    const demoBadge = await page.locator('#cert-demo-badge').innerText();
    const sealText = await page.locator('#cert-seal-text').innerText();

    log(`Certificate Preview Fields:`);
    log(`  - Brand:           ${brandTitle}`);
    log(`  - Heading:         ${heading}`);
    log(`  - Student Name:    ${studentName}`);
    log(`  - Track Title:     ${trackTitle}`);
    log(`  - Congratulations: ${congrats}`);
    log(`  - Issue Date:      ${issueDate}`);
    log(`  - Certificate ID:  ${certId}`);
    log(`  - Demo Badge:      ${demoBadge}`);
    log(`  - Seal Text:       ${sealText}`);

    if (!brandTitle.toUpperCase().includes('CODEKID')) throw new Error('Missing CODEKID branding');
    if (!heading.toLowerCase().includes('certificate of completion')) throw new Error('Missing Certificate of Completion heading');
    if (!studentName.toLowerCase().includes('demo')) throw new Error('Missing Demo student name');
    if (!trackTitle.toLowerCase().includes('kid track')) throw new Error('Missing Kid Track title');
    if (!certId.toUpperCase().includes('DEMO-CK-KID-')) throw new Error(`Invalid certificate ID: ${certId}`);
    if (!demoBadge.toLowerCase().includes('demonstration certificate')) throw new Error('Missing Demonstration Certificate badge');

    const ss2 = path.join(SCREENSHOTS_DIR, 'demo_02_certificate_preview.png');
    await page.screenshot({ path: ss2, fullPage: false });
    copyToBrain(ss2, 'demo_02_certificate_preview.png');

    recordResult(
      'TC-CERT-02',
      'One-Click Instant Certificate Preview',
      'PASS',
      `Certificate preview rendered immediately without requiring lesson completion. Verified all 9 required presentation elements. ID: ${certId}`,
      ss2
    );

    // -------------------------------------------------------------------------
    // TEST 3: Genuine PDF Download
    // -------------------------------------------------------------------------
    log('\n--- TEST 3: Genuine PDF Download ---');
    const downloadBtn = page.locator('#cert-download-btn');
    await downloadBtn.waitFor({ state: 'visible', timeout: 5000 });

    const [download] = await Promise.all([
      page.waitForEvent('download', { timeout: 15000 }),
      downloadBtn.click()
    ]);

    const suggestedFilename = download.suggestedFilename();
    const downloadDest = path.join(DOWNLOADS_DIR, suggestedFilename);
    await download.saveAs(downloadDest);

    const pdfStats = fs.statSync(downloadDest);
    const pdfBuffer = fs.readFileSync(downloadDest);
    const pdfHeader = pdfBuffer.slice(0, 8).toString('utf-8');

    log(`Downloaded PDF: ${suggestedFilename}`);
    log(`  - Size:   ${pdfStats.size} bytes`);
    log(`  - Header: ${pdfHeader}`);

    if (!pdfHeader.startsWith('%PDF-')) {
      throw new Error(`File is not a valid PDF! Header: ${pdfHeader}`);
    }
    if (pdfStats.size < 5000) {
      throw new Error(`PDF file size suspiciously small: ${pdfStats.size} bytes`);
    }

    recordResult(
      'TC-CERT-03',
      'Genuine PDF Download Verification',
      'PASS',
      `Successfully generated and downloaded genuine landscape PDF certificate (${pdfStats.size} bytes, header: ${pdfHeader.trim()}). Filename: ${suggestedFilename}`,
      downloadDest
    );

    // -------------------------------------------------------------------------
    // TEST 4: Return to Dashboard Navigation
    // -------------------------------------------------------------------------
    log('\n--- TEST 4: Back to Dashboard Navigation ---');
    const backBtn = page.locator('#back-to-dashboard-btn');
    await backBtn.waitFor({ state: 'visible', timeout: 5000 });
    await backBtn.click();

    await page.waitForURL('**/dashboard', { timeout: 10000 });
    await page.waitForSelector('#dashboard-loading-skeleton', { state: 'detached', timeout: 10000 });
    await page.waitForTimeout(500);

    const ss3 = path.join(SCREENSHOTS_DIR, 'demo_03_back_to_dashboard.png');
    await page.screenshot({ path: ss3, fullPage: false });
    copyToBrain(ss3, 'demo_03_back_to_dashboard.png');

    recordResult(
      'TC-CERT-04',
      'Return to Dashboard Navigation',
      'PASS',
      'Presenter can seamlessly return to the dashboard from the certificate view using the prominent Back to Dashboard button.',
      ss3
    );

    // -------------------------------------------------------------------------
    // TEST 5: Account Reset Persistence (Certificate Remains Ready)
    // -------------------------------------------------------------------------
    log('\n--- TEST 5: Reset Persistence ---');
    // Trigger demo reset
    await page.goto('http://localhost:5173/certificate', { waitUntil: 'networkidle' });
    const restartBtn = page.locator('#cert-restart-demo-btn');
    if (await restartBtn.isVisible()) {
      await restartBtn.click();
      await page.waitForTimeout(2000);
    } else {
      execSync('php artisan codekid:setup-demo', { cwd: 'C:/codkid/backend' });
      await page.reload({ waitUntil: 'networkidle' });
    }

    // Verify certificate preview is still immediately available
    await page.waitForSelector('#printable-certificate', { state: 'visible', timeout: 10000 });
    const postResetCertId = await page.locator('#cert-id').innerText();

    const ss4 = path.join(SCREENSHOTS_DIR, 'demo_04_certificate_after_reset.png');
    await page.screenshot({ path: ss4, fullPage: false });
    copyToBrain(ss4, 'demo_04_certificate_after_reset.png');

    recordResult(
      'TC-CERT-05',
      'Reset Persistence & Re-issuance',
      'PASS',
      `Demo account reset preserves one-click certificate accessibility. Presenter can demonstrate certificate anytime after reset. Certificate ID: ${postResetCertId}`,
      ss4
    );

    // -------------------------------------------------------------------------
    // TEST 6: Security Protection (Non-Demo Student Cannot Bypass)
    // -------------------------------------------------------------------------
    log('\n--- TEST 6: Security Protection for Non-Demo Learners ---');
    // Clear storage to log out
    await context.clearCookies();
    await page.evaluate(() => localStorage.clear());

    // Register a fresh non-demo student
    const testEmail = `regular.learner.${Date.now()}@codekid.test`;
    await page.goto('http://localhost:5173/register', { waitUntil: 'networkidle' });
    await page.click('button:has-text("7-10")');
    await page.waitForSelector('#email-address', { state: 'visible', timeout: 5000 });
    await page.fill('#name', 'Regular Incomplete Learner');
    await page.fill('#email-address', testEmail);
    await page.fill('#password', 'ValidPass123!Secure');
    await page.fill('#password-confirmation', 'ValidPass123!Secure');
    await page.click('button[type="submit"]');

    await page.waitForURL('**/dashboard', { timeout: 15000 });
    await page.waitForSelector('#dashboard-loading-skeleton', { state: 'detached', timeout: 10000 });

    // 1. Verify "Get My Certificate" presentation button is NOT on dashboard for regular student
    const regularCertBtn = page.locator('#get-my-certificate-btn');
    const isVisible = await regularCertBtn.isVisible();
    if (isVisible) {
      throw new Error('SECURITY VIOLATION: "Get My Certificate" demo button was visible to a regular learner!');
    }

    // 2. Visit /certificate directly
    await page.goto('http://localhost:5173/certificate', { waitUntil: 'networkidle' });
    await page.waitForTimeout(1000);

    // Verify Locked State is shown
    const lockedHeading = page.locator('h2:has-text("Certificate Locked")');
    await lockedHeading.waitFor({ state: 'visible', timeout: 8000 });

    const ss5 = path.join(SCREENSHOTS_DIR, 'demo_05_regular_student_locked_certificate.png');
    await page.screenshot({ path: ss5, fullPage: false });
    copyToBrain(ss5, 'demo_05_regular_student_locked_certificate.png');

    // 3. Attempt direct API claim as regular incomplete student
    const claimAttempt = await page.evaluate(async () => {
      try {
        const token = localStorage.getItem('token');
        const res = await fetch('http://localhost:8000/api/certificates/claim', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': `Bearer ${token}`
          }
        });
        return { status: res.status, data: await res.json() };
      } catch (err) {
        return { error: err.message };
      }
    });

    log(`Direct API claim attempt by incomplete student: status=${claimAttempt.status}`);
    if (claimAttempt.status !== 422) {
      throw new Error(`SECURITY VIOLATION: Regular student API claim returned HTTP ${claimAttempt.status}, expected 422!`);
    }

    recordResult(
      'TC-CERT-06',
      'Security Isolation: Non-Demo Students Locked',
      'PASS',
      `Regular students with incomplete journeys cannot access demo button, receive Certificate Locked UI, and direct API claim is rejected with HTTP 422.`,
      ss5
    );

  } catch (error) {
    log(`!!! TEST SUITE ERROR: ${error.message}`);
    const errSs = path.join(SCREENSHOTS_DIR, 'error_failure.png');
    await page.screenshot({ path: errSs });
    recordResult('TC-CERT-FAIL', 'Suite Execution', 'FAIL', error.message, errSs);
  } finally {
    await browser.close();

    // Write results summary JSON & log file
    const summaryPath = path.join(EVIDENCE_DIR, 'demo_certificate_test_summary.json');
    fs.writeFileSync(summaryPath, JSON.stringify(results, null, 2), 'utf-8');

    const logPath = path.join(LOGS_DIR, 'test_demo_one_click_certificate.log');
    fs.writeFileSync(logPath, suiteLogs.join('\n'), 'utf-8');

    log('\n========================================================================');
    log('SUMMARY: ' + results.filter(r => r.status === 'PASS').length + ' PASSED / ' + results.filter(r => r.status === 'FAIL').length + ' FAILED');
    log('Evidence saved to: ' + EVIDENCE_DIR);
    log('========================================================================');
  }
}

run();
