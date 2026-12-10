// Render HTML cards to PNG with Playwright. usage: node cards.js cards.json
// cards.json: [{ "html": "<!doctype html>...", "out": "/path/card.png", "w": 1080, "h": 1920, "transparent": true }]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const cards = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });
  for (const c of cards) {
    await page.setViewportSize({ width: c.w || 1080, height: c.h || 1920 });
    await page.setContent(c.html, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: c.out, omitBackground: !!c.transparent });
  }
  await browser.close();
})();
