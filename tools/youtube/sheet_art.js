// Thumbnail art for problem videos: the slide's answer sheet (or diagram) at the end of the slide, camera reset, the
// subscribe nudge hidden. node tools/youtube/sheet_art.js <slide html> <element id, e.g. sh or d0> <out.png> [scale]
const { chromium } = require('playwright');
(async () => {
  const [html, id, out, sc] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: +(sc || 1.5) });
  await page.goto('file://' + html);
  await page.waitForFunction(() => !!window.__tl, null, { polling: 100 });
  await page.evaluate(async () => { await document.fonts.ready; window.__tl.seek(window.__tl.duration(), false);
    gsap.set('.world', { x: 0, y: 0, scale: 1 }); const s = document.querySelector('#e_sub'); if (s) s.style.display = 'none';
    document.querySelectorAll('.sln').forEach(l => { l.style.backgroundColor = 'transparent'; }); return 1; });
  const ids = id.split(',');
  const boxes = [];
  for (const i of ids) boxes.push(await page.locator('#e_' + i + ' .in').first().boundingBox());
  const x = Math.min(...boxes.map(b => b.x)), y = Math.min(...boxes.map(b => b.y));
  const r = Math.max(...boxes.map(b => b.x + b.width)), btm = Math.max(...boxes.map(b => b.y + b.height));
  await page.screenshot({ path: out, clip: { x, y, width: r - x, height: btm - y } });
  await browser.close();
})();
