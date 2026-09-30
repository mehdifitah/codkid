const puppeteer = require('puppeteer-core');
const fs = require('fs');

(async () => {
  const browser = await puppeteer.launch({
    headless: "new",
    executablePath: "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe", // Common path
    args: ['--no-sandbox']
  });
  
  try {
    const page = await browser.newPage();
    page.on('console', msg => console.log('LOG:', msg.text()));
    
    // Auth bypass: we might need to set a mock token if auth is required
    await page.evaluateOnNewDocument(() => {
      localStorage.setItem('auth_token', 'mock_token');
      localStorage.setItem('auth_user', JSON.stringify({id: 1, name: 'Test', role: 'student'}));
      localStorage.setItem('tutorial_codelab', 'true');
    });

    await page.goto('http://127.0.0.1:3001/code-lab', {waitUntil: 'networkidle2'});

    // Wait for the UI
    await page.waitForSelector('#btn-run', { timeout: 5000 });
    
    // Switch to code editor
    // If there's a button to switch to text mode, click it. 
    // Actually, I don't know the selector. Let me just inject JS to set codeText and mode.
    
    await page.evaluate(() => {
      // Find the Vue instance or just dispatch events
      // It's easier to just find the textarea
    });
    
  } catch (e) {
    console.log(e);
  } finally {
    await browser.close();
  }
})();
