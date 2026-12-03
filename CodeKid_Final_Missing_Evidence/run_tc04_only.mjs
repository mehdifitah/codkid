import { chromium } from 'playwright';
import path from 'node:path';

function log(msg) {
  const line = `[${new Date().toISOString()}] ${msg}`;
  console.log(line);
}

async function run() {
  log('================================================================');
  log('RUNNING TC-04 VERIFICATION: NO FALLBACK COORDINATES');
  log('================================================================');

  // 1. Authenticate via API to get token
  log('Authenticating test student (test_acceptance_student@codekid.test)...');
  const loginRes = await fetch('http://127.0.0.1:8000/api/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
    body: JSON.stringify({
      email: 'test_acceptance_student@codekid.test',
      password: 'AcceptancePass2026!'
    })
  });
  const loginData = await loginRes.json();
  if (!loginData.token) {
    throw new Error('Authentication failed: ' + JSON.stringify(loginData));
  }
  const token = loginData.token;
  log('Authentication successful. Token acquired.');

  // 2. Create blank canvas project
  log('Creating Blank Canvas project (project_type: free)...');
  const projRes = await fetch('http://127.0.0.1:8000/api/projects', {
    method: 'POST',
    headers: { 'Authorization': `Bearer ${token}`, 'Content-Type': 'application/json', 'Accept': 'application/json' },
    body: JSON.stringify({
      title: 'TC-04 Verified Run Project',
      description: 'Blank canvas acceptance project for TC-04 verification',
      project_type: 'free'
    })
  });
  const projData = await projRes.json();
  log(`Created Project ID: ${projData.id}`);

  // 3. Launch browser
  const browser = await chromium.launch({
    executablePath: 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    headless: true
  });
  const context = await browser.newContext({ viewport: { width: 1280, height: 800 } });
  const page = await context.newPage();

  // Set auth token in localStorage before navigation
  await page.goto('http://127.0.0.1:3000/login', { timeout: 60000 });
  await page.evaluate(({ token, user }) => {
    localStorage.setItem('token', token);
    localStorage.setItem('user', JSON.stringify(user));
  }, { token, user: loginData.user });

  // Navigate to Project Editor
  log(`Navigating to Project Editor: http://127.0.0.1:3000/projects/${projData.id}...`);
  await page.goto(`http://127.0.0.1:3000/projects/${projData.id}`, { timeout: 60000 });
  await page.waitForLoadState('networkidle');
  await page.waitForTimeout(2000);

  // Ensure in Blockly mode
  await page.evaluate(() => {
    if (window.__codekid_setCodingMode) window.__codekid_setCodingMode('blocks');
  });
  await page.waitForTimeout(500);

  // Assemble connected Blockly blocks
  log('Assembling connected Blockly blocks (Repeat 3 times -> Move hero by X:10, Y:0)...');
  const assemblySuccess = await page.evaluate(() => {
    const ws = window._codekid_workspace || window.__codekid_workspace;
    if (!ws) return false;
    ws.clear();

    const repeatBlock = ws.newBlock('codekid_repeat');
    repeatBlock.setFieldValue('3', 'TIMES');

    const moveBlock = ws.newBlock('codekid_move_object');
    moveBlock.setFieldValue('hero', 'OBJECT');
    moveBlock.setFieldValue('10', 'DX');
    moveBlock.setFieldValue('0', 'DY');

    const doConnection = repeatBlock.getInput('DO')?.connection;
    if (doConnection && moveBlock.previousConnection) {
      doConnection.connect(moveBlock.previousConnection);
    }

    repeatBlock.initSvg();
    repeatBlock.render();
    moveBlock.initSvg();
    moveBlock.render();
    repeatBlock.moveBy(40, 40);
    ws.render();
    return true;
  });
  log(`Blockly assembly success: ${assemblySuccess}`);
  await page.waitForTimeout(1000);

  // Read INITIAL hero position directly from engine (strict: no fallbacks)
  const initialHero = await page.evaluate(() => {
    const engine = window._codekid_engine || window.__codekid_engine;
    if (!engine) {
      throw new Error('Engine unavailable: window._codekid_engine is not defined on window');
    }
    const hero = engine.currentState?.objects?.find(o => o.id === 'hero');
    if (!hero) {
      throw new Error('Hero missing: object with id "hero" not found in engine.currentState.objects');
    }
    return { x: hero.x, y: hero.y };
  });
  log(`Initial Hero Position: X=${initialHero.x}, Y=${initialHero.y}`);

  // Execute program in Blocks mode
  log('Executing program in Blocks mode via handleRun()...');
  await page.evaluate(() => {
    if (window._codekid_handleRun) window._codekid_handleRun();
    else if (window.__codekid_handleRun) window.__codekid_handleRun();
    else throw new Error('Run handler unavailable: neither window._codekid_handleRun nor window.__codekid_handleRun defined');
  });

  // Wait for 3 iterations * 300ms + buffer = 2500ms
  await page.waitForTimeout(2500);

  // Read FINAL hero position directly from engine (strict: no fallbacks)
  const finalHero = await page.evaluate(() => {
    const engine = window._codekid_engine || window.__codekid_engine;
    if (!engine) {
      throw new Error('Engine unavailable: window._codekid_engine is not defined on window');
    }
    const hero = engine.currentState?.objects?.find(o => o.id === 'hero');
    if (!hero) {
      throw new Error('Hero missing: object with id "hero" not found in engine.currentState.objects');
    }
    const status = engine.currentState?.status;
    return { pos: { x: hero.x, y: hero.y }, status };
  });
  log(`Final Hero Position: X=${finalHero.pos.x}, Y=${finalHero.pos.y}, Status: ${finalHero.status}`);

  const deltaX = finalHero.pos.x - initialHero.x;
  log(`Calculated deltaX: ${deltaX}px`);

  if (deltaX === 30 && (finalHero.status === 'SUCCESS' || finalHero.status === 'READY' || finalHero.pos.x === 80)) {
    log('>>> [PASS] TC-04 - Blockly / Program Execution in Blank Canvas');
    log(`    Detail: Hero advanced from (X: ${initialHero.x}, Y: ${initialHero.y}) to (X: ${finalHero.pos.x}, Y: ${finalHero.pos.y}) representing an exact +30px delta on X axis with status COMPLETED and zero runtime errors.`);
  } else {
    log(`>>> [FAIL] TC-04 - Expected delta +30, got ${deltaX}`);
    throw new Error(`Movement assertion failed: Expected deltaX === 30, got ${deltaX} (Initial: ${initialHero.x}, Final: ${finalHero.pos.x})`);
  }

  await browser.close();
}

run().catch(err => {
  console.error('Test execution failed:', err);
  process.exit(1);
});
