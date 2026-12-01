// Screenshots each slide at the listed times by seeking its paused GSAP timeline (window.__tl).
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const shots = JSON.parse(fs.readFileSync(process.argv[2]));
  const w = +process.argv[3], h = +process.argv[4], scale = +(process.argv[5] || 1);  // 1.5 turns 1280x720 into 1920x1080
  const resumeAfter = +(process.env.RESUME_AFTER || 0);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: scale });
  for (const s of shots) {
    fs.mkdirSync(s.dir, { recursive: true });
    await page.goto('file://' + s.html);
    // evaluate calls return plain values only: handing back the timeline object hangs serialisation
    await page.waitForFunction(() => !!window.__tl, null, { polling: 100 });
    await page.evaluate(async () => { await document.fonts.ready; return 1; });
    for (let i = 0; i < s.times.length; i++) {
      // RESUME_AFTER=<unix time>: keep frames captured after that moment (a render cut short by a restart)
      const f = `${s.dir}/${String(i).padStart(5, '0')}.jpg`;
      if (resumeAfter && fs.existsSync(f)) { const st = fs.statSync(f); if (st.mtimeMs / 1000 > resumeAfter && st.size > 10000) continue; }
      await page.evaluate(t => { window.__tl.seek(t, false); return 1; }, s.times[i]);
      await page.screenshot({ path: `${s.dir}/${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 90 });
    }
    const warn = await page.evaluate(() => {
      const w = [], r = e => e.getBoundingClientRect();
      const m = document.querySelector('.main');
      if (m && m.scrollHeight > m.clientHeight + 2) w.push(`text runs ${m.scrollHeight - m.clientHeight}px past the bottom`);
      document.querySelectorAll('.bubble').forEach(b => { if (r(b).bottom > 240) w.push(`bubble more than 2 lines: ${b.innerText.slice(0, 40)}`); });
      document.querySelectorAll('.note').forEach(b => { if (r(b).width > 1180) w.push(`note too wide: ${b.innerText.slice(0, 40)}`); });
      document.querySelectorAll('.chip:not(.fly)').forEach(b => { if (r(b).bottom > 648) w.push(`object chip below the stage: ${b.innerText}`); });
      return w;
    });
    for (const x of warn) console.log(`WARN ${s.html.split('/').pop()}: ${x}`);
  }
  await browser.close();
})();
