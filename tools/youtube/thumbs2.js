// Run with node tools/youtube/thumbs2.js. Install Playwright, Chromium,
// Noto Sans and Noto Sans Devanagari first. Set CHROMIUM_PATH for system Chromium.
const { chromium } = require('playwright');
const fs = require('node:fs');
const path = require('node:path');

const out = path.join(__dirname, 'thumbs');
const palettes = {
  plays: ['Hindi Plays', '#74282b', '#ffab8f'],
  essays: ['Hindi Essays', '#134e41', '#abdf9a'],
  english: ['English Literature', '#203f69', '#a5d5f1'],
  revision: ['Quick Revision', '#4f3064', '#ecc2ff'],
  accounts: ['Corporate Accounting', '#2e3a46', '#f0c987']
};

const plays = [
  ['do-kalakar', 'दो कलाकार', 'Do Kalakar'],
  ['rajrani-sita', 'राजरानी सीता', 'Rajrani Sita'],
  ['shivaji', 'शिवाजी का<br>सच्चा स्वरूप', 'Shivaji'],
  ['sukhi-dali', 'सूखी डाली', 'Sukhi Dali'],
  ['ek-din', 'एक दिन', 'Ek Din'],
  ['maa', 'माँ', 'Maa']
];

// Each row gives the art/JPG basename, series, headline, subtitle and optional duration.
// The English full-story thumbnails are his own designs (tools/youtube/thumbs/*-full-story.jpg, 4 Dec 2026):
// they are not drawn here, so a re-run never overwrites them.
const lessons = [
  ...plays.map(([slug, title, sub], i) => [`hindi-play-${i + 1}-${slug}`, 'plays', title, sub]),
  ['hindi-essay-1-bank', 'essays', 'बैंक', 'Bank Essay'],
  ['hindi-essay-2-kar', 'essays', 'कर', 'Tax Essay'],
  ['hindi-essay-3-bima', 'essays', 'बीमा', 'Insurance Essay'],
  ['hindi-essay-4-kutir-laghu-udyog', 'essays', 'कुटीर तथा<br>लघु उद्योग', 'Cottage &amp; Small Industries'],
  ['hindi-essay-5-nai-shiksha-niti', 'essays', 'नई शिक्षा<br>नीति 2020', 'Education Policy'],
  ['hindi-6-anuvad-translation', 'essays', 'अनुवाद', 'Hindi ⇄ English'],
  ['english-1-the-overcoat', 'english', 'The<br>Overcoat', 'Nikolai Gogol'],
  ['english-2-kirubunkal', 'english', 'Kirubunkal', 'Ravikumar Neha'],
  ['english-3-on-the-way-to-goregaon', 'english', 'Way to<br>Goregaon', 'B. R. Ambedkar'],
  ['english-4-business-letters-6-types', 'english', 'Business<br>Letters', 'All 6 types · written out'],
  ['english-6-commercial-terms', 'english', 'Commercial<br>Terms', '39 flashcards'],
  ['hindi-01-paper-overview', 'revision', 'हिंदी प्रश्नपत्र', 'Hindi Paper Overview', 2],
  ...plays.map(([slug, title, sub], i) => [`hindi-0${i + 2}-${slug}`, 'revision', title, sub, i < 2 ? 3 : 2]),
  ['hindi-08-how-to-write', 'revision', 'व्याख्या और<br>टिप्पणी', 'Exam Writing · 10-Mark Summary', 2],
  ['hindi-09-essays-kar-bima', 'revision', 'कर और बीमा', 'Tax &amp; Insurance', 2],
  ['hindi-10-essays-bank-kutir', 'revision', 'बैंक और<br>कुटीर उद्योग', 'Bank &amp; Cottage Industry', 2],
  ['hindi-11-anuvad-revision', 'revision', 'अनुवाद अभ्यास', 'Translation &amp; Exam Tips', 2],
  // Corporate Accounting problem videos (5 Dec 2026): classic look, art from tools/youtube/corporate-accounting-thumbnail-prompts.md.
  ['corporate-accounting-1-underwriting', 'accounts', 'Underwriting', 'Net liability · firm underwriting'],
  ['corporate-accounting-2-profit-prior-to-incorporation', 'accounts', 'Profit Prior to<br>Incorporation', 'Time ratio · sales ratio'],
  ['corporate-accounting-3-goodwill', 'accounts', 'Goodwill', 'Super profit · average profit'],
  ['corporate-accounting-4-valuation-of-shares', 'accounts', 'Valuation<br>of Shares', 'Net assets · yield · fair value'],
  ['corporate-accounting-5-final-accounts', 'accounts', 'Final<br>Accounts', 'Profit &amp; Loss · Balance Sheet'],
  ['corporate-accounting-6-liquidation', 'accounts', 'Liquidation', 'Remuneration · final statement']
];
// node thumbs2.js corporate-accounting  → draws only the thumbnails whose name starts with an argument (no contact sheet).
const only = process.argv.slice(2);
const chosen = lessons.filter(([name]) => !only.length || only.some(prefix => name.startsWith(prefix)));

async function contactSheet(page) {
  const columns = 4;
  const tiles = lessons.map(([name]) => {
    const jpeg = fs.readFileSync(path.join(out, name + '.jpg')).toString('base64');
    return `<img src="data:image/jpeg;base64,${jpeg}">`;
  });
  await page.setViewportSize({
    width: columns * 320 + (columns + 1) * 8,
    height: Math.ceil(tiles.length / columns) * 188 + 8
  });
  await page.setContent(`<style>body{margin:8px;background:#222;display:grid;
    grid-template-columns:repeat(4,320px);gap:8px}img{width:320px;height:180px}</style>${tiles.join('')}`);
  await page.evaluate(() => Promise.all([...document.images].map(image => image.decode())));
  await page.screenshot({path: path.join(out, 'contact-sheet.jpg'), quality: 94});
}

async function render() {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH,
    args: ['--force-color-profile=srgb'] });
  try {
    const page = await browser.newPage({viewport: {width: 1280, height: 720}});
    for (const [name, course, title, sub, minutes] of chosen) {
      const [series, color, accent] = palettes[course];
      const art = fs.readFileSync(path.join(out, 'art', name + '.png')).toString('base64');
      await page.setContent(`<!doctype html><meta charset="utf-8"><style>
        *{box-sizing:border-box}body{margin:0;color:#fff6df;font:700 28px 'Noto Sans',sans-serif}
        main{position:relative;width:1280px;height:720px;overflow:hidden;background:${color}}
        img{position:absolute;right:0;width:735px;height:720px;object-fit:cover}
        .panel{position:absolute;inset:0 auto 0 0;width:655px;background:${color};clip-path:polygon(0 0,100% 0,88% 100%,0 100%)}
        .brand,section,footer{position:absolute;left:40px}.brand{top:32px;display:flex;align-items:center;gap:12px}
        .book{width:34px;height:23px;border-left:15px solid ${accent};border-right:15px solid ${accent};transform:skewY(-6deg)}
        section{top:52%;transform:translateY(-50%);width:540px}
        .series{text-transform:uppercase;color:${accent};font-size:24px;letter-spacing:3px}
        h1{font:700 132px/1.05 Georgia,serif;letter-spacing:-4px;margin:15px 0}
        h1:lang(hi){font:700 132px/1.3 'Noto Sans Devanagari';letter-spacing:normal;white-space:nowrap}
        .time{color:${color};background:${accent};border-radius:6px;padding:3px 10px;margin-left:12px;letter-spacing:0;text-transform:none}
        .sub{white-space:nowrap;font-size:43px;color:#ffedcd}footer{bottom:32px;background:#fff3da;color:${color};font-size:24px;padding:7px 13px;border-radius:4px}
        </style><main><img src="data:image/png;base64,${art}"><div class="panel"></div>
        <div class="brand"><i class="book"></i>Easy B.Com Classes</div><section><div class="series">${series}${minutes ? `<span class="time">${minutes} min</span>` : ''}</div>
        <h1 lang="${name.startsWith('hindi')?'hi':'en'}">${title}</h1><div class="sub">${sub}</div></section>
        <footer>Davangere University · B.Com 3rd Sem · SEP</footer></main>`);
      await page.evaluate(async () => {
        await document.fonts.ready;
        await document.images[0].decode();
        const title = document.querySelector('h1');
        let size = parseFloat(getComputedStyle(title).fontSize);
        while (title.scrollWidth > title.clientWidth || title.offsetHeight > 313) {
          title.style.fontSize = --size + 'px';
        }
        const subtitle = document.querySelector('.sub');
        let subSize = parseFloat(getComputedStyle(subtitle).fontSize);
        while (subtitle.scrollWidth > subtitle.clientWidth) subtitle.style.fontSize = --subSize + 'px';
      });
      const destination = path.join(out, name + '.jpg');
      await page.screenshot({path: destination, quality: 96});
      if (fs.statSync(destination).size > 400000) {
        await page.screenshot({path: destination, quality: 94});
      }
    }
    if (!only.length) await contactSheet(page);
  } finally {
    await browser.close();
  }
}
render().catch(error => {console.error(error); process.exitCode = 1;});
