// Screenshots each slide at the listed times by seeking its paused GSAP timeline (window.__tl).
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const shots = JSON.parse(fs.readFileSync(process.argv[2]));
  const w = +process.argv[3], h = +process.argv[4];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  for (const s of shots) {
    fs.mkdirSync(s.dir, { recursive: true });
    await page.goto('file://' + s.html);
    // evaluate calls return plain values only: handing back the timeline object hangs serialisation
    await page.waitForFunction(() => !!window.__tl, null, { polling: 100 });
    await page.evaluate(async () => { await document.fonts.ready; return 1; });
    for (let i = 0; i < s.times.length; i++) {
      await page.evaluate(t => { window.__tl.seek(t, false); return 1; }, s.times[i]);
      await page.screenshot({ path: `${s.dir}/${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 90 });
    }
  }
  await browser.close();
})();
