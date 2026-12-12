// Accounting Standards thumbnails: the subject's own look (his call, 10 Dec 2026: "I don't want similar" to the
// Business Statistics / Corporate Accounting grid-paper style). Deep green ledger, gold seals with the AS numbers,
// a serif title and a white answer card. Green Kannada badge at the top right (his word, 12 Dec 2026: the videos
// have a Kannada audio track, as the Business Statistics ones do). 1280x720 JPG, named after each video file.
//   node tools/youtube/thumbs_as.js [outDir]      (default tools/youtube/thumbs)
const { chromium } = require('playwright');
const path = require('path');

const OUT = process.argv[2] || path.join(__dirname, 'thumbs');
const V = [
  { file: 'accounting-standards-1-inventory-revaluation-impairment', part: 1, seals: ['2', '10', '28'],
    title: 'Inventory, Revaluation<br>&amp; Impairment', sub: 'Q5 · Q6 · Q7 · 5 marks each',
    ans: [['Q5', 'Rs. 10,80,000'], ['Q6', '2,250 / 1,800 lakhs'], ['Q7', 'No impairment loss']] },
  { file: 'accounting-standards-2-employee-benefits', part: 2, seals: ['15'],
    title: 'Employee<br>Benefits', sub: 'Plan assets · Gratuity (PUC)',
    ans: [['Q8', 'Rs. 2,60,000'], ['Q13', '4,41,000 … 7,77,771']] },
  { file: 'accounting-standards-3-revenue-construction-contracts', part: 3, seals: ['9', '7'],
    title: 'Revenue &amp;<br>Construction Contracts', sub: 'Meghana Ltd · Yodha Ltd',
    ans: [['Q9', 'Revenue Rs. 10,41,000'], ['Q14', 'Loss Rs. 17,50,000']] },
  { file: 'accounting-standards-4-investments', part: 4, seals: ['13'],
    title: 'Investments', sub: 'Bonus shares · Investment account',
    ans: [['Q11', 'Balance Rs. 82,000'], ['', 'Profit on sale Rs. 3,100']] },
  { file: 'accounting-standards-5-borrowing-costs', part: 5, seals: ['16'],
    title: 'Borrowing<br>Costs', sub: 'Interest to capitalise',
    ans: [['Q12', 'Capitalise Rs. 84,950'], ['', 'Building Rs. 13,84,950']] },
];

// where the seals sit (left, top, size) for one, two or three standards
const LAYOUT = {
  1: [[850, 140, 360]],
  2: [[800, 135, 290], [985, 320, 290]],
  3: [[790, 128, 250], [1005, 182, 250], [880, 385, 250]],
};

function seal(n, size, id) {
  const big = n.length > 1 ? 104 : 124;
  return `<svg width="${size}" height="${size}" viewBox="0 0 300 300">
  <defs>
    <linearGradient id="g${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7e29a"/><stop offset=".5" stop-color="#e0b04a"/><stop offset="1" stop-color="#b9862a"/></linearGradient>
    <path id="top${id}" d="M33,150 A117,117 0 0,1 267,150"/>
    <path id="bot${id}" d="M21,150 A129,129 0 0,0 279,150"/>
  </defs>
  <circle cx="150" cy="150" r="148" fill="url(#g${id})"/>
  <circle cx="150" cy="150" r="137" fill="#0b4434"/>
  <circle cx="150" cy="150" r="99" fill="#0e5240" stroke="url(#g${id})" stroke-width="3"/>
  <text font-family="Inter" font-weight="800" font-size="18" letter-spacing="3.4" fill="#f1d27a" text-anchor="middle">
    <textPath href="#top${id}" startOffset="50%">ACCOUNTING STANDARD</textPath></text>
  <text font-family="Inter" font-weight="800" font-size="18" letter-spacing="3.4" fill="#f1d27a" text-anchor="middle">
    <textPath href="#bot${id}" startOffset="50%">★ Q.P. 54323 ★</textPath></text>
  <text x="150" y="122" text-anchor="middle" font-family="Inter" font-weight="900" font-size="38" letter-spacing="3" fill="#f1d27a">AS</text>
  <text x="150" y="${n.length > 1 ? 212 : 222}" text-anchor="middle" font-family="Noto Serif" font-weight="700" font-size="${big}" fill="#ffffff">${n}</text>
</svg>`;
}

function html(v) {
  const seals = LAYOUT[v.seals.length].map(([x, y, s], i) =>
    `<div class="seal" style="left:${x}px;top:${y}px">${seal(v.seals[i], s, i)}</div>`).join('');
  const rows = v.ans.map(([q, a]) => `<div class="row"><span class="q">${q}</span><span class="a">${a}</span><span class="tick">✓</span></div>`).join('');
  const long = v.title.length > 30;
  return `<!doctype html><html><head><meta charset="utf-8"><style>
  *{margin:0;padding:0;box-sizing:border-box}
  body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:Inter,'Noto Sans',sans-serif;
    background:
      repeating-linear-gradient(90deg, transparent 0 127px, rgba(241,210,122,.07) 127px 128px),
      repeating-linear-gradient(0deg, transparent 0 47px, rgba(255,255,255,.035) 47px 48px),
      radial-gradient(circle at 78% 46%, #157257 0%, #0c4b3a 38%, #072d23 100%)}
  .margin{position:absolute;left:34px;top:0;bottom:0;width:6px;border-left:2px solid rgba(232,90,90,.55);border-right:2px solid rgba(232,90,90,.55)}
  .brand{position:absolute;left:62px;top:30px;font-weight:700;font-size:21px;letter-spacing:4px;color:#e9d9a6}
  .brand b{display:inline-block;width:14px;height:14px;background:#e0b04a;margin-right:10px;border-radius:3px}
  .subject{position:absolute;left:62px;top:70px;padding:8px 20px 9px;border-radius:10px;font-weight:900;font-size:31px;letter-spacing:2.5px;
    color:#08372b;background:linear-gradient(180deg,#f7e29a,#e0b04a);box-shadow:0 6px 16px rgba(0,0,0,.35)}
  .title{position:absolute;left:62px;top:150px;width:${long ? 760 : 700}px;font-family:'Noto Serif',serif;font-weight:700;
    font-size:${long ? 70 : 92}px;line-height:1.02;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.45)}
  .sub{position:absolute;left:64px;font-weight:800;font-size:31px;color:#9ff0cf;letter-spacing:.3px}
  .card{position:absolute;left:62px;bottom:96px;background:#fffdf6;border-radius:18px;padding:14px 24px 16px 22px;
    box-shadow:0 14px 34px rgba(0,0,0,.45);border-left:10px solid #e0b04a}
  .card .lab{font-weight:900;font-size:16px;letter-spacing:3px;color:#b9862a;margin-bottom:6px}
  .row{display:flex;align-items:center;gap:14px;font-size:${v.ans.length > 2 ? 30 : 34}px;line-height:1.28;color:#0b4434;font-weight:800}
  .q{min-width:${v.ans.some(([q]) => q.length > 2) ? 62 : 46}px;color:#b9862a;font-weight:900}
  .tick{display:inline-flex;align-items:center;justify-content:center;width:1.05em;height:1.05em;border-radius:50%;
    background:#1c9b6b;color:#fff;font-size:.62em;font-weight:900}
  .seal{position:absolute;filter:drop-shadow(0 14px 22px rgba(0,0,0,.5))}
  .foot{position:absolute;left:0;right:0;bottom:0;height:68px;background:rgba(3,22,17,.55);display:flex;align-items:center;gap:22px;padding:0 34px 0 62px}
  .part{font-weight:900;font-size:24px;color:#08372b;background:linear-gradient(180deg,#f7e29a,#e0b04a);padding:6px 16px;border-radius:9px}
  .info{font-weight:700;font-size:21px;color:#e9e4cf}
  .kn{position:absolute;right:26px;top:16px;background:#fffdf6;color:#0b4434;border-radius:12px;padding:6px 20px 8px;
    box-shadow:0 10px 24px rgba(0,0,0,.45),0 0 0 4px #e0b04a;text-align:center;transform:rotate(2deg);z-index:5}
  .kn b{display:block;font:800 40px/1.25 'Noto Sans Kannada','Nirmala UI',sans-serif}
  .kn span{display:block;font:900 19px Inter;letter-spacing:2px;color:#b9862a}
  .solved{margin-left:auto;font-weight:900;font-size:24px;letter-spacing:2px;color:#9ff0cf}
</style></head><body>
  <div class="margin"></div>
  <div class="brand"><b></b>EASY B.COM CLASSES</div>
  <div class="subject">ACCOUNTING STANDARDS</div>
  <div class="title" id="t">${v.title}</div>
  <div class="sub" id="s">${v.sub}</div>
  ${seals}
  <div class="kn"><b>ಕನ್ನಡ ವಿವರಣೆಯೂ ಇದೆ</b><span>KANNADA AUDIO TOO</span></div>
  <div class="card"><div class="lab">ANSWERS</div>${rows}</div>
  <div class="foot"><span class="part">Part ${v.part} of 5</span><span class="info">Previous year paper Q.P. 54323 · Davangere University · B.Com 3rd Sem</span><span class="solved">✓ SOLVED</span></div>
</body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  for (const v of V) {
    await page.setContent(html(v));
    await page.evaluate(async () => {
      await document.fonts.ready;
      const t = document.getElementById('t').getBoundingClientRect();  // the subtitle sits under the title's last line
      document.getElementById('s').style.top = (t.bottom + 14) + 'px';
      return 1;
    });
    // nothing may overlap the answer card or run off the page
    const bad = await page.evaluate(() => {
      const r = s => document.querySelector(s).getBoundingClientRect();
      const out = [], card = r('.card'), sub = r('#s'), foot = r('.foot');
      if (sub.bottom > card.top - 8) out.push(`subtitle overlaps the card by ${Math.round(sub.bottom - card.top + 8)}px`);
      if (card.right > 790) out.push(`card too wide (${Math.round(card.right)}px)`);
      if (card.bottom > foot.top) out.push('card runs into the footer');
      for (const e of document.querySelectorAll('.seal')) { const b = e.getBoundingClientRect(); if (b.right > 1280 || b.bottom > foot.top + 4) out.push('seal off the page'); }
      const rg = document.createRange(); rg.selectNodeContents(document.getElementById('t'));
      const right = Math.max(...[...rg.getClientRects()].map(x => x.right));
      const seals = Math.min(...[...document.querySelectorAll('.seal')].map(e => e.getBoundingClientRect().left));
      if (right > seals - 10) out.push(`title text runs under the seals (${Math.round(right)}px)`);
      return out;
    });
    if (bad.length) console.log(`WARN ${v.file}: ${bad.join('; ')}`);
    const f = path.join(OUT, v.file + '.jpg');
    await page.screenshot({ path: f, type: 'jpeg', quality: 92 });
    console.log(f);
  }
  await browser.close();
})();
