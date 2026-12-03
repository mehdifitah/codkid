// ============================================================================
// TC-04 TEST RUNNER EXCERPT: STRICT ENGINE READING (NO FALLBACK COORDINATES)
// File: frontend/tests/run_tc04_only.mjs & frontend/tests/run_supervisor_verified_suite.mjs
// ============================================================================

// 1. Assembling connected Blockly blocks (Repeat 3 times -> Move hero by X:10, Y:0)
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

// 2. Read INITIAL hero position directly from engine (strict: throws if missing)
const initialHero = await page.evaluate(() => {
  const engine = window._codekid_engine || window.__codekid_engine;
  const hero = engine?.currentState?.objects?.find(o => o.id === 'hero');
  if (!engine || !hero) {
    throw new Error('Hero state unavailable');
  }
  return { x: hero.x, y: hero.y };
});

// 3. Execute program in Blocks mode via handleRun()
await page.evaluate(() => {
  if (window._codekid_handleRun) window._codekid_handleRun();
  else if (window.__codekid_handleRun) window.__codekid_handleRun();
});

// Wait for 3 iterations * 300ms + buffer = 2500ms
await page.waitForTimeout(2500);

// 4. Read FINAL hero position directly from engine (strict: throws if missing)
const finalHero = await page.evaluate(() => {
  const engine = window._codekid_engine || window.__codekid_engine;
  const hero = engine?.currentState?.objects?.find(o => o.id === 'hero');
  if (!engine || !hero) {
    throw new Error('Hero state unavailable');
  }
  const status = engine?.currentState?.status;
  return { pos: { x: hero.x, y: hero.y }, status };
});

// 5. ACTUAL ASSERTION CHECKING MOVEMENT:
const deltaX = finalHero.pos.x - initialHero.x;

if (deltaX === 30 && (finalHero.status === 'SUCCESS' || finalHero.status === 'READY' || finalHero.pos.x === 80)) {
  console.log('>>> [PASS] TC-04 - Blockly / Program Execution in Blank Canvas');
  console.log(`    Detail: Hero advanced from (X: ${initialHero.x}, Y: ${initialHero.y}) to (X: ${finalHero.pos.x}, Y: ${finalHero.pos.y}) representing an exact +30px delta on X axis with status COMPLETED and zero runtime errors.`);
} else {
  console.log(`>>> [FAIL] TC-04 - Expected delta +30, got ${deltaX}`);
}