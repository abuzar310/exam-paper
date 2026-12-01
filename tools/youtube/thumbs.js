// node tools/youtube/thumbs.js OUTDIR   -> OUTDIR/<video basename>.png (then make_manifest.py turns them into tools/youtube/thumbs/*.jpg)
// was: OUTDIR/<video basename>.png (1280x720) for all 29 lessons, plus OUTDIR/contact.png
// One colour per course; huge auto-fitted name; badge "Davangere University · B.Com 3rd Sem · SEP"; lesson number; art in the lessons' own
// character-circle style (emoji in a white disc with the character's ring colour, as on the slides). Bottom-right stays
// clear for YouTube's duration stamp.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const COURSE = {
  plays:   { bg: ['#5c0d18', '#a3242f'], accent: '#ffd23f', ribbon: 'ANIMATED · FULL STORY + EXAM ANSWERS', of: 6 },
  essays:  { bg: ['#07402f', '#18805c'], accent: '#ffd23f', ribbon: 'FULL ESSAY · EXAM FORMAT', of: 6 },
  english: { bg: ['#0b2350', '#2559a6'], accent: '#ffd23f', ribbon: 'ANIMATED · SUMMARY + ANSWERS', of: 6 },
  rev:     { bg: ['#2e1259', '#6a3fa0'], accent: '#ffd23f', ribbon: 'QUICK REVISION', of: 11 },
};
// big: main words (\n = line break); sub: second line; art: [emoji, ring colour]; min: minutes chip (revision)
const S = [
  ['hindi-play-1-do-kalakar', 'plays', 1, 'दो कलाकार', 'DO KALAKAR', [['🖋️', '#6a3fa0'], ['🎨', '#c0392b']]],
  ['hindi-play-2-rajrani-sita', 'plays', 2, 'राजरानी सीता', 'RAJRANI SITA', [['👸', '#b5446e'], ['👑', '#2f3b8f']]],
  ['hindi-play-3-shivaji', 'plays', 3, 'शिवाजी का\nसच्चा स्वरूप', 'SHIVAJI', [['⚔️', '#c0392b'], ['🧕', '#6a3fa0']]],
  ['hindi-play-4-sukhi-dali', 'plays', 4, 'सूखी डाली', 'SUKHI DALI', [['👴', '#6a3fa0'], ['🌳', '#1f7a5a']]],
  ['hindi-play-5-ek-din', 'plays', 5, 'एक दिन', 'EK DIN', [['👨‍🦳', '#6a3fa0'], ['👩', '#c0392b']]],
  ['hindi-play-6-maa', 'plays', 6, 'माँ', 'MAA', [['👩', '#c0392b'], ['👩‍🦳', '#b9772e']]],
  ['hindi-essay-1-bank', 'essays', 1, 'बैंक', 'BANK ESSAY', [['🏦', '#2c5d9e']]],
  ['hindi-essay-2-kar', 'essays', 2, 'कर (TAX)', 'TAX ESSAY', [['🧾', '#b9772e']]],
  ['hindi-essay-3-bima', 'essays', 3, 'बीमा', 'INSURANCE ESSAY', [['🛡️', '#2c5d9e']]],
  ['hindi-essay-4-kutir-laghu-udyog', 'essays', 4, 'कुटीर तथा\nलघु उद्योग', 'COTTAGE INDUSTRY', [['🧺', '#b9772e']]],
  ['hindi-essay-5-nai-shiksha-niti', 'essays', 5, 'नई शिक्षा\nनीति 2020', 'NEP 2020 ESSAY', [['🎓', '#6a3fa0']]],
  ['hindi-6-anuvad-translation', 'essays', 6, 'अनुवाद', 'TRANSLATION', [['अ⇄A', '#c0392b']]],
  ['english-1-the-overcoat', 'english', 1, 'THE\nOVERCOAT', 'Nikolai Gogol', [['🧥', '#2c5d9e'], ['🪡', '#b9772e']]],
  ['english-2-kirubunkal', 'english', 2, 'KIRUBUNKAL', 'Ravikumar Neha', [['👩', '#c0392b'], ['🌑', '#2f3b8f']]],
  ['english-3-on-the-way-to-goregaon', 'english', 3, 'ON THE WAY TO\nGOREGAON', 'Dr B. R. Ambedkar', [['🚂', '#2c5d9e'], ['🐂', '#b9772e']]],
  ['english-4-letters-layout-enquiry-quotation', 'english', 4, 'BUSINESS\nLETTERS 1', 'Enquiry · Quotation', [['✉️', '#2c5d9e'], ['🧾', '#b9772e']]],
  ['english-5-letters-order-complaint-circular', 'english', 5, 'BUSINESS\nLETTERS 2', 'Order · Complaint · Circular', [['📦', '#b9772e'], ['📢', '#c0392b']]],
  ['english-6-commercial-terms', 'english', 6, 'COMMERCIAL\nTERMS', 'All 39, with memory tricks', [['🐂', '#1f7a5a'], ['🐻', '#c0392b']]],
  ['hindi-01-paper-overview', 'rev', 1, 'HINDI\nPAPER', 'What to study, what to skip', [['🎯', '#c0392b']], 2],
  ['hindi-02-do-kalakar', 'rev', 2, 'दो कलाकार', 'DO KALAKAR', [['🖋️', '#6a3fa0'], ['🎨', '#c0392b']], 3],
  ['hindi-03-rajrani-sita', 'rev', 3, 'राजरानी सीता', 'RAJRANI SITA', [['👸', '#b5446e'], ['👑', '#2f3b8f']], 3],
  ['hindi-04-shivaji', 'rev', 4, 'शिवाजी का\nसच्चा स्वरूप', 'SHIVAJI', [['⚔️', '#c0392b'], ['🧕', '#6a3fa0']], 2],
  ['hindi-05-sukhi-dali', 'rev', 5, 'सूखी डाली', 'SUKHI DALI', [['👴', '#6a3fa0'], ['🌳', '#1f7a5a']], 2],
  ['hindi-06-ek-din', 'rev', 6, 'एक दिन', 'EK DIN', [['👨‍🦳', '#6a3fa0'], ['👩', '#c0392b']], 2],
  ['hindi-07-maa', 'rev', 7, 'माँ', 'MAA', [['👩', '#c0392b'], ['👩‍🦳', '#b9772e']], 2],
  ['hindi-08-how-to-write', 'rev', 8, 'व्याख्या\nटिप्पणी', 'How to write them', [['✍️', '#2c5d9e']], 2],
  ['hindi-09-essays-kar-bima', 'rev', 9, 'कर + बीमा', 'Tax + Insurance essays', [['🧾', '#b9772e'], ['🛡️', '#2c5d9e']], 2],
  ['hindi-10-essays-bank-kutir', 'rev', 10, 'बैंक + कुटीर', 'Bank + Cottage industry', [['🏦', '#2c5d9e'], ['🧺', '#b9772e']], 2],
  ['hindi-11-anuvad-revision', 'rev', 11, 'अनुवाद\n+ TIPS', 'Last-minute revision', [['अ⇄A', '#c0392b'], ['🎯', '#1f7a5a']], 2],
];

const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
function html([base, course, n, big, sub, art, min]) {
  const c = COURSE[course];
  const ribbon = course === 'rev' ? `QUICK REVISION · ${min} MIN` : c.ribbon;
  const pos = art.length === 1 ? [[835, 150, 380]] : [[800, 112, 300], [990, 318, 260]];
  const discs = art.map(([e, ring], i) => {
    const [x, y, d] = pos[i];
    const txt = e.length > 2 && !/\p{Extended_Pictographic}/u.test(e);
    return `<div class="disc" style="left:${x}px;top:${y}px;width:${d}px;height:${d}px;border-color:${ring}">
      <span style="font-size:${txt ? d * 0.3 : d * 0.55}px;${txt ? `color:${ring};font-weight:700` : ''}">${esc(e)}</span></div>`;
  }).join('');
  return `<!doctype html><html><head><meta charset="utf-8"><style>
  *{box-sizing:border-box} body{margin:0;width:1280px;height:720px;overflow:hidden;position:relative;
   font-family:'Noto Sans','Noto Sans Devanagari','Noto Color Emoji',sans-serif;
   background:radial-gradient(circle at 78% 42%, ${c.bg[1]} 0, ${c.bg[0]} 70%)}
  .floor{position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(#0000,#00000055)}
  .rays{position:absolute;inset:0;background:repeating-linear-gradient(115deg,#ffffff08 0 40px,#0000 40px 120px)}
  .badge{position:absolute;left:44px;top:36px;background:#fff;color:#14213d;border-radius:40px;padding:8px 24px 10px;
   font-weight:700;font-size:34px;letter-spacing:.3px;box-shadow:0 6px 0 #0004}
  .badge b{color:${c.bg[1]}}
  .num{position:absolute;right:40px;top:30px;width:118px;height:118px;border-radius:50%;background:${c.accent};color:#1b1b1b;
   display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 6px 0 #0004;z-index:3}
  .num small{font-size:20px;font-weight:700;letter-spacing:1px;margin-bottom:-8px}.num span{font-size:58px;font-weight:700;line-height:1.1}
  .main{position:absolute;left:44px;top:128px;width:740px;height:420px;display:flex;flex-direction:column;justify-content:center}
  .big{color:#fff;font-weight:700;line-height:1.12;white-space:pre;align-self:flex-start;
   text-shadow:0 6px 0 #0008,0 0 2px #000a,0 0 30px #0006}
  .sub{color:${c.accent};font-weight:700;font-size:64px;line-height:1.1;margin-top:10px;text-shadow:0 4px 0 #0008;white-space:nowrap;align-self:flex-start}
  .ribbon{position:absolute;left:0;bottom:44px;background:${c.accent};color:#1b1b1b;font-weight:700;font-size:36px;
   padding:12px 34px 14px 44px;border-radius:0 40px 40px 0;box-shadow:0 6px 0 #0004;white-space:nowrap}
  .disc{position:absolute;border-radius:50%;background:#fff;border:16px solid;display:flex;align-items:center;justify-content:center;
   box-shadow:0 14px 0 #0005, 0 0 0 8px #ffffff40}
  .disc span{line-height:1}
  </style></head><body><div class="rays"></div><div class="floor"></div>
  <div class="badge">Davangere University · B.Com 3rd Sem · <b>SEP</b></div>
  <div class="num"><small>LESSON</small><span>${n}</span></div>
  ${discs}
  <div class="main"><div class="big" id="big">${esc(big)}</div><div class="sub" id="sub">${esc(sub)}</div></div>
  <div class="ribbon">${esc(ribbon)}</div>
  </body></html>`;
}

(async () => {
  const out = process.argv[2];
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  for (const spec of S) {
    await p.setContent(html(spec));
    await p.evaluate(() => document.fonts.ready.then(() => 1));
    // fit: the biggest size (up to 190 px) at which the name fits 700 x 330 px; the second line shrinks to 700 px wide
    const size = await p.evaluate(() => {
      const big = document.getElementById('big'), sub = document.getElementById('sub');
      let s = 190;
      for (; s > 60; s -= 4) { big.style.fontSize = s + 'px'; if (big.offsetWidth <= 700 && big.offsetHeight <= 330) break; }
      for (let t = 64; t > 30 && sub.offsetWidth > 700; t -= 2) sub.style.fontSize = t + 'px';
      return s;
    });
    const f = path.join(out, spec[0] + '.png');
    await p.screenshot({ path: f });
    console.log(f, 'name', size + 'px', (fs.statSync(f).size / 1e6).toFixed(2) + ' MB');
  }
  // contact sheet: all 29 at 320x180, 5 per row, with the file name under each
  const cells = S.map(([base]) => `<figure><img src="file://${path.resolve(out, base + '.png')}"><figcaption>${base}</figcaption></figure>`).join('');
  const rows = Math.ceil(S.length / 5);
  await p.setViewportSize({ width: 5 * 336 + 16, height: rows * 214 + 16 });
  const sheet = path.resolve(out, 'contact.html');   // a file page, so the file:// images load
  fs.writeFileSync(sheet, `<!doctype html><html><head><meta charset="utf-8"><style>body{margin:8px;background:#222;font:12px 'Noto Sans',sans-serif;color:#ddd;display:grid;grid-template-columns:repeat(5,328px);gap:8px}
    figure{margin:0}img{width:320px;height:180px;display:block;border:4px solid #333}figcaption{padding:3px 4px;white-space:nowrap;overflow:hidden}</style></head><body>${cells}</body></html>`);
  await p.goto('file://' + sheet, { waitUntil: 'load' });
  await p.screenshot({ path: path.join(out, 'contact.png'), fullPage: true });
  fs.unlinkSync(sheet);
  console.log('contact sheet', path.join(out, 'contact.png'));
  await b.close();
})();
