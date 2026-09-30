const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch({headless: "new"});
  const page = await browser.newPage();
  await page.goto('http://127.0.0.1:3001/code-lab', {waitUntil: 'networkidle0'});
  const html = await page.content();
  console.log('HTML length:', html.length);
  if (html.length < 1000) console.log(html);
  else console.log(html.substring(0, 500));
  await browser.close();
})();
