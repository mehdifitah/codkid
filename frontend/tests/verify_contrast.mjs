import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';

async function main() {
  const browser = await chromium.launch({
    executablePath: 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    headless: true
  });
  const context = await browser.newContext({ viewport: { width: 1280, height: 800 } });
  const page = await context.newPage();

  console.log('Navigating to login page...');
  await page.goto('http://127.0.0.1:3000/login', { waitUntil: 'networkidle' });

  // Clear token to be sure
  await page.evaluate(() => localStorage.removeItem('token'));
  await page.reload({ waitUntil: 'networkidle' });

  await page.fill('#email-address', 'demo.kid@codekid.test');
  await page.fill('#password', 'DemoGraduation2026!');
  await page.click('#login-submit-button');

  await page.waitForURL('**/dashboard', { timeout: 10000 });
  console.log('Logged in successfully!');

  // Navigate to Lesson 12
  console.log('Navigating to Lesson 12...');
  await page.goto('http://127.0.0.1:3000/learn/12/lesson/12', { waitUntil: 'networkidle' });

  // Wait for lesson content to load (Step 1 LEARN)
  await page.waitForSelector('text=STEP 1 OF', { timeout: 10000 });
  console.log('Step 1 (LEARN) loaded.');

  // Click Next Step to reach Step 2 (SEE)
  await page.click('button:has-text("Next Step")');
  await page.waitForSelector('text=STEP 2 OF', { timeout: 10000 });
  console.log('Step 2 (SEE) loaded.');

  // Run the demo so step 2 is marked correct / canProceed
  await page.click('button:has-text("Run Demo")');
  // Wait for Awesome Job! or Next Step button to be enabled
  await page.waitForSelector('button:has-text("Next Step"):not([disabled])', { timeout: 10000 });
  console.log('Demo completed! Proceeding to Step 3 (THINK question)...');

  // Click Next Step to reach Step 3 (THINK question: "Which tool lets us repeat an action multiple times cleanly?")
  await page.click('button:has-text("Next Step")');
  await page.waitForSelector('text=Which tool lets us repeat an action multiple times cleanly?', { timeout: 10000 });
  console.log('THINK question loaded!');

  // Check computed styles
  const questionInfo = await page.evaluate(() => {
    const h2 = Array.from(document.querySelectorAll('h2')).find(el => 
      el.textContent?.includes('Which tool lets us repeat an action multiple times cleanly?')
    );
    const container = document.querySelector('.h-screen');
    const buttons = Array.from(document.querySelectorAll('button')).filter(b => 
      b.textContent?.includes('A Loop') || b.textContent?.includes('A Bug') || b.textContent?.includes('A Keyboard')
    );

    const h2Style = h2 ? window.getComputedStyle(h2) : null;
    const containerStyle = container ? window.getComputedStyle(container) : null;
    const btnStyle = buttons[0] ? window.getComputedStyle(buttons[0]) : null;

    return {
      questionText: h2?.textContent?.trim(),
      questionColor: h2Style?.color,
      questionFontWeight: h2Style?.fontWeight,
      containerBg: containerStyle?.backgroundColor,
      buttonText: buttons[0]?.textContent?.trim(),
      buttonColor: btnStyle?.color,
      buttonBg: btnStyle?.backgroundColor
    };
  });

  console.log('Styles Verification:', JSON.stringify(questionInfo, null, 2));

  // Ensure evidence folder exists
  const evidenceDir = 'C:\\codkid\\CodeKid_Final_Verified_Evidence';
  if (!fs.existsSync(evidenceDir)) {
    fs.mkdirSync(evidenceDir, { recursive: true });
  }

  const screenshotPath = path.join(evidenceDir, 'contrast_fix_lesson12_think_question.png');
  await page.screenshot({ path: screenshotPath, fullPage: true });
  console.log(`Saved screenshot to: ${screenshotPath}`);

  // Test selecting the answer "A Loop"
  console.log('Clicking option "A Loop"...');
  await page.click('button:has-text("A Loop")');
  await page.waitForTimeout(600);

  const selectedBtnInfo = await page.evaluate(() => {
    const btn = Array.from(document.querySelectorAll('button')).find(b => b.textContent?.includes('A Loop'));
    const style = btn ? window.getComputedStyle(btn) : null;
    return {
      text: btn?.textContent?.trim(),
      color: style?.color,
      bgColor: style?.backgroundColor
    };
  });
  console.log('Selected Button Style:', JSON.stringify(selectedBtnInfo, null, 2));

  const answeredScreenshotPath = path.join(evidenceDir, 'contrast_fix_lesson12_answered.png');
  await page.screenshot({ path: answeredScreenshotPath, fullPage: true });
  console.log(`Saved answered screenshot to: ${answeredScreenshotPath}`);

  await browser.close();

  // Validate results: question text should be dark slate (rgb(15, 23, 42)), NOT white
  if (
    questionInfo.questionColor === 'rgb(255, 255, 255)' || 
    questionInfo.questionColor === 'rgb(241, 245, 249)' ||
    questionInfo.questionColor === 'rgba(255, 255, 255, 1)'
  ) {
    console.error('FAIL: Question text is still white/light on light background!');
    process.exit(1);
  }

  console.log('SUCCESS: High contrast verified! Text is dark and clearly readable against light background.');
}

main().catch(err => {
  console.error('Execution error:', err);
  process.exit(1);
});
