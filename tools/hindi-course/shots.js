const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const specs = JSON.parse(fs.readFileSync(process.argv[2]));
  const w = +process.argv[3], h = +process.argv[4];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  for (const s of specs) {
    await page.goto('file://' + s.html);
    await page.waitForTimeout(80);
    await page.screenshot({ path: s.png });
  }
  await browser.close();
})();
