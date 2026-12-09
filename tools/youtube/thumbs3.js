// Problem-video thumbnails, style A (his pick, 5 Dec 2026: "classic simple, not flashy", the painted posters were
// "cringy" and the plain panel "too basic"): grid-paper background, bold title, the method highlighted, the video's own
// solved answer sheet tilted on the right with a red SOLVED stamp, and "Part N of 6".
// Art: tools/youtube/thumbs/art/<name>.png is the answer sheet cropped from the video's last frame of that problem
// (x 690-1830, y 199-905 of the 1920 x 1080 frame). Run: node tools/youtube/thumbs3.js [name-prefix ...]
const { chromium } = require('playwright');
const fs = require('node:fs');
const path = require('node:path');

const out = path.join(__dirname, 'thumbs');
const CA = 'Corporate Accounting', AS = 'Accounting Standards', BS = 'Business Statistics';
// name, subject, title (<br> for two lines), highlighted line, paper line, part, of
const thumbs = [
  ['corporate-accounting-1-underwriting', CA, 'Underwriting', 'Net liability of underwriters', 'Dec 2025 paper · 5 &amp; 10 marks', 1, 6],
  ['corporate-accounting-2-profit-prior-to-incorporation', CA, 'Profit Prior to<br>Incorporation', 'Time ratio · sales ratio', 'Dec 2025 paper · 5 &amp; 10 marks', 2, 6],
  ['corporate-accounting-3-goodwill', CA, 'Goodwill', 'Super profit · average profit', 'Dec 2025 paper · 5 marks', 3, 6],
  ['corporate-accounting-4-valuation-of-shares', CA, 'Valuation<br>of Shares', 'Net assets · yield · fair value', 'Dec 2025 paper · 5 &amp; 10 marks', 4, 6],
  ['corporate-accounting-5-final-accounts', CA, 'Final Accounts', 'P&amp;L and Balance Sheet', 'Schedule III · Dec 2025 paper', 5, 6],
  ['corporate-accounting-6-liquidation', CA, 'Liquidation', 'Remuneration · final statement', 'Dec 2025 paper + predicted', 6, 6],
  ['accounting-standards-1-inventory-and-ppe', AS, 'Inventory &amp;<br>Machinery', 'AS 2 · AS 10', 'Dec 2025 paper + college Qs', 1, 6],
  ['accounting-standards-2-investments', AS, 'Investments', 'AS 13 · shares and debentures', 'Dec 2025 paper · 10 marks', 2, 6],
  ['accounting-standards-3-borrowing-costs', AS, 'Borrowing<br>Costs', 'AS 16 · interest to capitalise', 'Dec 2025 paper · 10 marks', 3, 6],
  ['accounting-standards-4-revaluation-and-impairment', AS, 'Revaluation &amp;<br>Impairment', 'AS 10 · AS 28', 'Dec 2025 paper · 5 marks', 4, 6],
  ['accounting-standards-5-employee-benefits', AS, 'Employee<br>Benefits', 'AS 15 · gratuity · plan assets', 'Dec 2025 paper · 5 &amp; 10 marks', 5, 6],
  ['accounting-standards-6-construction-and-revenue', AS, 'Contracts &amp;<br>Revenue', 'AS 7 · AS 9', 'Dec 2025 paper · 5 &amp; 10 marks', 6, 6],
  // Business Statistics (8 Dec 2026): extra practice questions + the previous year paper; quick revisions reuse the full
  // video's sheet (8th field) and say "Quick revision" instead of "Part N of 6".
  ...[['1-mean-median-mode', 'Mean, Median<br>&amp; Mode', 'One table · three answers'],
      ['2-standard-deviation-cv', 'SD &amp; CV', 'Which is more consistent?'],
      ['3-correlation-probable-error', 'Correlation', "Karl Pearson's r · probable error"],
      ['4-regression-equations', 'Regression', 'Two equations · estimate x or y'],
      ['5-gm-hm-logs', 'GM &amp; HM', 'Using log tables'],
      ['6-tables-diagrams', 'Tables &amp;<br>Diagrams', 'Tabulation · bar diagrams']].flatMap(([n, t, s], i) => [
    ['business-statistics-' + n, BS, t, s, 'Extra practice + previous year paper', i + 1, 6],
    ['business-statistics-' + n + '-quick-revision', BS, t, s, 'Every answer in 2 minutes', 'Quick revision', 0, 'business-statistics-' + n]]),
];

// Business Statistics full videos with a Kannada audio track (his word, 9 Dec 2026: "mention in the title and thumbnail
// Kannada explanation is also there"): a green badge at the top right. The quick revisions have no Kannada track.
const KANNADA = new Set(['1-mean-median-mode', '2-standard-deviation-cv', '3-correlation-probable-error',
  '4-regression-equations', '5-gm-hm-logs', '6-tables-diagrams'].map(n => 'business-statistics-' + n));

const only = process.argv.slice(2);
const chosen = thumbs.filter(([name]) => !only.length || only.some(prefix => name.startsWith(prefix)));

function html([name, subject, title, sub, paper, part, of, artName]) {
  // Business Statistics (his call, 9 Dec 2026): the subject was too small in the chip, so it is a big banner at the top
  // instead, and the channel name moves to the bottom line.
  const big = subject === BS;
  const art = fs.readFileSync(path.join(out, 'art', (artName || name) + '.png')).toString('base64');
  return `<!doctype html><meta charset="utf-8"><style>
  *{box-sizing:border-box;margin:0}
  body{width:1280px;height:720px;overflow:hidden;font-family:Inter,'Noto Sans',sans-serif}
  main{position:relative;width:1280px;height:720px;background:#f6f1e7;
    background-image:linear-gradient(#e9e1d0 1px,transparent 1px),linear-gradient(90deg,#e9e1d0 1px,transparent 1px);background-size:40px 40px}
  .sheet{position:absolute;left:640px;top:105px;width:610px;transform:rotate(-2deg);border-radius:14px;overflow:hidden;
    box-shadow:0 30px 60px rgba(30,40,60,.35),0 0 0 6px #fff}
  .sheet img{display:block;width:100%}
  .brand{position:absolute;left:48px;top:38px;font:700 26px 'Noto Sans';color:#1f3a5f;display:flex;gap:12px;align-items:center}
  .brand i{width:30px;height:22px;border-left:13px solid #1f3a5f;border-right:13px solid #1f3a5f;transform:skewY(-6deg)}
  .left{position:absolute;left:48px;top:150px;width:560px;height:400px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:22px}
  .chip{background:#1f3a5f;color:#fff;font:800 25px Inter;letter-spacing:2px;padding:9px 16px;border-radius:6px;text-transform:uppercase}
  h1{width:530px;white-space:nowrap;font:900 112px/1.02 Inter;letter-spacing:-3px;color:#14233a;text-transform:uppercase;margin-left:-4px}
  .sub{max-width:560px;white-space:nowrap;font:800 42px Inter;color:#14233a;
    background:linear-gradient(transparent 55%,#ffd84d 55%,#ffd84d 92%,transparent 92%);padding:0 6px}
  .paper{font:700 30px 'Noto Sans';color:#5a4a32}
  .stamp{position:absolute;left:930px;top:560px;transform:rotate(-12deg);border:7px solid #c62828;color:#c62828;
    font:900 64px Inter;letter-spacing:6px;padding:2px 22px;border-radius:12px;background:rgba(255,255,255,.75)}
  .ep{position:absolute;left:48px;bottom:40px;font:800 26px Inter;color:#fff;background:#c62828;padding:10px 18px;border-radius:6px}
  .uni{position:absolute;left:250px;bottom:50px;font:700 22px 'Noto Sans';color:#1f3a5f}
  .subj{position:absolute;left:48px;top:30px;max-width:575px;white-space:nowrap;overflow:hidden;background:#1f3a5f;color:#fff;
    font:900 52px/1.15 Inter;letter-spacing:1px;padding:8px 20px;border-radius:8px;text-transform:uppercase}
  .big .left{top:135px;height:430px}
  .kn{position:absolute;right:26px;top:18px;background:#2e7d32;color:#fff;border-radius:12px;padding:8px 22px 10px;
    box-shadow:0 10px 24px rgba(20,40,20,.35),0 0 0 4px #fff;text-align:center;transform:rotate(2deg)}
  .kn b{display:block;font:800 44px/1.25 'Noto Sans Kannada','Nirmala UI',sans-serif}
  .kn span{display:block;font:800 21px Inter;letter-spacing:2px}
  </style><main${big ? ' class="big"' : ''}>
  <div class="sheet"><img src="data:image/png;base64,${art}"></div>
  ${big ? `<div class="subj">${subject}</div>` : `<div class="brand"><i></i>Easy B.Com Classes</div>`}
  <div class="left">${big ? '' : `<div class="chip">${subject}</div>`}<h1>${title}</h1><div class="sub">${sub}</div><div class="paper">${paper}</div></div>
  <div class="stamp">SOLVED</div>
  ${KANNADA.has(name) ? '<div class="kn"><b>ಕನ್ನಡ ವಿವರಣೆಯೂ ಇದೆ</b><span>KANNADA AUDIO TOO</span></div>' : ''}
  <div class="ep">${typeof part === 'string' ? part : `Part ${part} of ${of}`}</div>
  <div class="uni"${typeof part === 'string' ? ' style="left:310px"' : ''}>${big ? 'Easy B.Com Classes · Davangere University' + (typeof part === 'string' ? '' : ' · B.Com 3rd Sem') : 'Davangere University · B.Com 3rd Sem · SEP'}</div>
  </main>`;
}

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH, args: ['--force-color-profile=srgb'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
    for (const t of chosen) {
      await page.setContent(html(t));
      await page.evaluate(async () => {
        await document.fonts.ready;
        await Promise.all([...document.images].map(i => i.decode()));
        const fit = (el, max) => { let z = parseFloat(getComputedStyle(el).fontSize); while ((el.scrollWidth > el.clientWidth || el.offsetHeight > max) && z > 20) el.style.fontSize = --z + 'px'; };
        fit(document.querySelector('h1'), 240);
        fit(document.querySelector('.sub'), 80);
        const subj = document.querySelector('.subj');
        if (subj) fit(subj, 80);
      });
      const file = path.join(out, t[0] + '.jpg');
      await page.screenshot({ path: file, quality: 94 });
      console.log(file, fs.statSync(file).size);
    }
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exitCode = 1; });
