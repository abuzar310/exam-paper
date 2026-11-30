const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const specs = JSON.parse(fs.readFileSync(process.argv[2]));
 const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
 for (const s of specs) { await p.goto('file://' + s.html);
   const bot = await p.evaluate(() => document.querySelector('.main').getBoundingClientRect().bottom);
   if (bot > 690) console.log('OVERFLOW', Math.round(bot), s.html.split('/work/')[1]); }
 await b.close(); })();
