// Run with node tools/youtube/thumbs2.js. Install Playwright, Chromium,
// Noto Sans and Noto Sans Devanagari first. Set CHROMIUM_PATH for system Chromium.
const { chromium } = require('playwright');
const fs = require('node:fs');
const path = require('node:path');

const out = path.join(__dirname, 'thumbs');
const samples = [
  { name: 'hindi-play-1-do-kalakar', title: 'दो कलाकार', sub: 'Do Kalakar', series: 'Hindi Plays', color: '#74282b', accent: '#ffab8f' },
  { name: 'hindi-essay-1-bank', title: 'बैंक', sub: 'Bank Essay', series: 'Hindi Essays', color: '#134e41', accent: '#abdf9a' },
  { name: 'english-1-the-overcoat', title: 'The<br>Overcoat', sub: 'Nikolai Gogol', series: 'English Literature', color: '#203f69', accent: '#a5d5f1' }
];

async function render() {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH,
    args: ['--force-color-profile=srgb'] });
  try {
    const page = await browser.newPage({viewport: {width: 1280, height: 720}});
    for (const {name, title, sub, series, color, accent} of samples) {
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
        .sub{font-size:43px;color:#ffedcd}footer{bottom:32px;background:#fff3da;color:${color};font-size:24px;padding:7px 13px;border-radius:4px}
        </style><main><img src="data:image/png;base64,${art}"><div class="panel"></div>
        <div class="brand"><i class="book"></i>Easy B.Com Classes</div><section><div class="series">${series}</div>
        <h1 lang="${name.startsWith('hindi')?'hi':'en'}">${title}</h1><div class="sub">${sub}</div></section>
        <footer>Davangere University · B.Com 3rd Sem · SEP</footer></main>`);
      await page.evaluate(async () => {
        await document.fonts.ready;
        await document.images[0].decode();
        const title = document.querySelector('h1');
        let size = parseFloat(getComputedStyle(title).fontSize);
        while (title.scrollWidth > title.clientWidth) title.style.fontSize = --size + 'px';
      });
      await page.screenshot({path:path.join(out, name + '.jpg'),quality:96});
    }
  } finally {
    await browser.close();
  }
}
render().catch(error => {console.error(error); process.exitCode = 1;});
