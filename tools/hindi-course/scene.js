// Scene runtime for animate.py "scene" slides: builds the elements and one GSAP timeline from window.SCENE.
// Every tween uses immediateRender:false and every element starts from an explicit gsap.set, so seeking
// forward (frames.js) shows each state only from its own time on.
window.buildScene = async function (tl) {
  const S = window.SCENE;
  await document.fonts.ready;
  const W = 1280, H = 564;
  const stage = document.querySelector('.sc-stage'), world = stage.querySelector('.world');
  const svg = world.querySelector('svg.arrows'), shelf = stage.querySelector('.shelf');
  const NS = 'http://www.w3.org/2000/svg';
  const E = {}, P = {}, vis = {}, drawn = [];
  const IR = { immediateRender: false };
  let seed = 7;
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const fmt = (v) => Math.round(v).toLocaleString('en-IN');

  // ambient: slow drifting colour blobs over the whole slide
  stage.querySelectorAll('.blob').forEach((b, i) => {
    tl.to(b, { x: (i % 2 ? -1 : 1) * (120 + 40 * i), y: (i % 3 ? 1 : -1) * 60, duration: S.total, ease: 'sine.inOut', ...IR }, 0);
  });

  // picture-book backdrop (animate.py "backdrop"): images + a tint layer that the camera ("kb") moves; characters
  // (kind "img", layer "bd") live on it, cards and icons stay in the world above it.
  const bd = stage.querySelector('.bd'), bdi = bd && bd.querySelector('.bdi'), tint = bd && bd.querySelector('.tint');
  if (bd) {
    gsap.set(bd, { transformOrigin: '0 0', x: 0, y: 0, scale: 1 });
    gsap.set(bdi, { transformOrigin: '50% 50%' });
    const dr = S.drift || [1.0, 1.07, -18, -6];  // zoom from, zoom to, x and y drift over the slide
    tl.fromTo(bdi, { scale: dr[0], x: 0, y: 0 }, { scale: dr[1], x: dr[2], y: dr[3], duration: S.total, ease: 'sine.inOut', ...IR }, 0);
    const bgs = [...bd.querySelectorAll('.bgi')];
    bgs.forEach((b, i) => gsap.set(b, { opacity: i === (S.bg0 || 0) ? 1 : 0 }));
    if (S.tint0) gsap.set(tint, { backgroundColor: S.tint0 });
  }

  const make = (e) => {
    const d = document.createElement('div');
    d.className = 'el ' + (e.kind === 'chip' ? 'pill' : e.kind || 'icon');
    d.id = 'e_' + e.id;
    const inn = document.createElement('div');
    inn.className = 'in';
    if (e.kind === 'card') inn.innerHTML = (e.title ? `<div class="ct">${e.title}</div>` : '') + (e.body ? `<div class="cb">${e.body}</div>` : '');
    else if (e.kind === 'paper') inn.innerHTML = `<span class="mk">${e.t}</span>`;
    else if (e.kind === 'quiz') inn.innerHTML = `<div class="qh">${(S.ui && S.ui.quiz) || "⏸ रुको और सोचो!"}</div><div class="qq">${e.t}</div>`
      + `<div class="qr"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" class="rbg"/><circle cx="50" cy="50" r="44" class="rfg"/></svg><span class="qn"></span></div>`
      + `<div class="qa">✅ ${e.ans || ''}</div>`;
    else if (e.kind === 'sheet') {
      // a ruled answer sheet; each line is revealed later by ("write", id, from, to). "a || b" = left and right halves.
      const rh = e.rh || 34;
      const rows = (e.lines || []).map((L) => {
        const o = typeof L === 'string' ? { t: L } : L;
        const halves = String(o.t).split(' || ');
        const cells = String(o.t).split(' ¦ ');
        // six or more columns (statistics tables): an even grid, or the line's own "cols" (a CSS grid-template-columns)
        const body = cells.length > 5 ? `<span class="tx row rowx" style="grid-template-columns:${o.cols || `repeat(${cells.length},1fr)`}">${cells.map((c) => `<span>${c}</span>`).join('')}</span>`
          : cells.length > 1 ? `<span class="tx row${cells.length > 4 ? ' row5' : cells.length > 3 ? ' row4' : cells.length === 3 ? ' row3' : cells.length === 2 ? ' row2' : ''}">${cells.map((c) => `<span>${c}</span>`).join('')}</span>`
          : halves.length > 1 ? `<span class="tx two"><span>${halves[0]}</span><span>${halves[1]}</span></span>` : `<span class="tx">${o.t}</span>`;
        return `<div class="sln ${o.a || ''} ${o.b ? 'b' : ''}${cells.length > 1 ? ' tbl' : ''}" style="height:${rh}px;line-height:${rh}px">${body}</div>`;
      }).join('');
      inn.innerHTML = (e.label ? `<div class="sl">${e.label}</div>` : '')
        + `<div class="pg" style="background-size:100% ${rh}px">${rows}</div><div class="pen">✍️</div>`;
      inn.style.height = (e.h || 470) + 'px';
      if (e.size) inn.style.setProperty('--fs', e.size + 'px');
      d.dataset.rh = rh;
    }
    else if (e.kind === 'raw') inn.innerHTML = e.html || '';
    else if (e.kind === 'img') inn.innerHTML = `<img src="${e.src}" style="height:${e.h || 300}px;display:block">`;
    else if (e.kind === 'quote') inn.innerHTML = `<div class="qm">“</div><div class="qt">${e.t || ''}</div>` + (e.by ? `<div class="qb">— ${e.by}</div>` : '');
    else inn.innerHTML = e.t || '';
    if (e.size) inn.style.fontSize = e.size + 'px';
    if (e.color) inn.style.setProperty('--c', e.color);
    if (e.w) inn.style.width = e.w + 'px';
    if (e.h && e.kind !== 'sheet') inn.style.height = e.h + 'px';
    d.appendChild(inn);
    (e.layer === 'bd' && bd ? bdi : world).appendChild(d);
    if (e.kind === 'img' && e.flip) gsap.set(inn.firstChild, { scaleX: -1 });
    E[e.id] = d;
    P[e.id] = { x: e.x ?? 640, y: e.y ?? 280 };
    vis[e.id] = !!e.show;
    gsap.set(d, { left: P[e.id].x, top: P[e.id].y, xPercent: -50, yPercent: -50, opacity: e.show ? 1 : 0 });
    if (e.idle) tl.to(inn, { y: -8, duration: 1.6, ease: 'sine.inOut', yoyo: true, repeat: Math.ceil(S.total / 1.6) + 1, ...IR }, (e.id.length % 5) * 0.2);
    if (e.kind === 'count') inn.textContent = (e.pre || '') + fmt(e.from || 0) + (e.suf || '');
    if (e.kind === 'sheet') {
      gsap.set(inn.querySelectorAll('.sln'), { clipPath: 'inset(0 100% 0 0)' });
      // table rows: each cell is hidden on its own, so a table can be written column by column ("col")
      gsap.set(inn.querySelectorAll('.sln.tbl .tx > span'), { clipPath: 'inset(0 100% 0 0)' });
    }
  };
  S.els.forEach(make);
  await Promise.all([...stage.querySelectorAll('img')].map((i) => i.decode().catch(() => 0)));
  // characters breathe a little, so a held picture is never quite still
  S.els.filter((e) => e.kind === 'img' && e.layer === 'bd').forEach((e, i) => {
    gsap.set(E[e.id].firstChild, { transformOrigin: '50% 100%' });
    tl.to(E[e.id].firstChild, { scaleY: 1.012, duration: 1.7 + 0.2 * (i % 3), ease: 'sine.inOut', yoyo: true, repeat: Math.ceil(S.total / 1.7) + 1, ...IR }, 0.3 * i);
  });
  const SCROLL = {};  // sheet id -> how far its page has scrolled up
  const deep = S.els.filter((e) => e.depth && e.depth !== 1);

  // the buddy: a round teacher who blinks and talks while the voice plays
  const buddy = stage.querySelector('.buddy');
  if (buddy) {
    const eyes = buddy.querySelector('.eyes'), mouth = buddy.querySelector('.mouth');
    gsap.set([eyes, mouth], { transformOrigin: '50% 50%' });
    gsap.set(mouth, { scaleY: 0.3 });
    tl.to(buddy, { y: -6, duration: 1.4, ease: 'sine.inOut', yoyo: true, repeat: Math.ceil(S.total / 1.4) + 1, ...IR }, 0);
    for (let b = 1.3; b < S.total; b += 3.1) tl.to(eyes, { scaleY: 0.1, duration: 0.07, yoyo: true, repeat: 1, ...IR }, b);
    for (const beat of S.beats) {
      const n = Math.max(1, Math.floor((beat.end - beat.t) / 0.24));
      tl.to(mouth, { scaleY: 1, duration: 0.12, ease: 'sine.inOut', yoyo: true, repeat: 2 * n - 1, ...IR }, beat.t);
      tl.set(mouth, { scaleY: 0.3 }, beat.t + n * 0.24 + 0.01);
    }
  }

  const size = (id) => ({ w: E[id].offsetWidth, h: E[id].offsetHeight });
  const shown = (id, t) => { vis[id] = true; };

  const IN = {
    pop: (d, t) => tl.fromTo(d, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.5, ease: 'back.out(2.2)', ...IR }, t),
    up: (d, t) => tl.fromTo(d, { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.55, ease: 'power3.out', ...IR }, t),
    left: (d, t) => tl.fromTo(d, { opacity: 0, x: -260 }, { opacity: 1, x: 0, duration: 0.6, ease: 'power3.out', ...IR }, t),
    right: (d, t) => tl.fromTo(d, { opacity: 0, x: 260 }, { opacity: 1, x: 0, duration: 0.6, ease: 'power3.out', ...IR }, t),
    drop: (d, t) => tl.fromTo(d, { opacity: 1, y: -420 }, { y: 0, duration: 0.95, ease: 'bounce.out', ...IR }, t),
    zoom: (d, t) => tl.fromTo(d, { opacity: 0, scale: 2.6 }, { opacity: 1, scale: 1, duration: 0.6, ease: 'power3.out', ...IR }, t),
    wipe: (d, t) => tl.fromTo(d, { opacity: 1, clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', duration: 0.9, ease: 'none', ...IR }, t),
    fade: (d, t) => tl.fromTo(d, { opacity: 0 }, { opacity: 1, duration: 0.5, ...IR }, t),
    spin: (d, t) => tl.fromTo(d, { opacity: 0, rotation: -200, scale: 0.2 }, { opacity: 1, rotation: 0, scale: 1, duration: 0.7, ease: 'back.out(1.6)', ...IR }, t),
  };

  const center = (id) => ({ ...P[id] });
  const arrow = (a, b, label, t, color) => {
    const A = center(a), B = center(b), sa = size(a), sb = size(b);
    const dx = B.x - A.x, dy = B.y - A.y, L = Math.hypot(dx, dy) || 1, ux = dx / L, uy = dy / L;
    const ra = Math.min(sa.w, sa.h) / 2 + 10, rb = Math.min(sb.w, sb.h) / 2 + 14;
    const x1 = A.x + ux * ra, y1 = A.y + uy * ra, x2 = B.x - ux * rb, y2 = B.y - uy * rb;
    const mx = (x1 + x2) / 2 - uy * L * 0.12, my = (y1 + y2) / 2 + ux * L * 0.12;
    const p = document.createElementNS(NS, 'path');
    p.setAttribute('d', `M${x1},${y1} Q${mx},${my} ${x2},${y2}`);
    p.setAttribute('class', 'ar');
    if (color) p.style.stroke = color;
    p.setAttribute('marker-end', 'url(#head)');
    svg.appendChild(p);
    const len = p.getTotalLength();
    gsap.set(p, { strokeDasharray: len, strokeDashoffset: len, opacity: 0 });
    tl.set(p, { opacity: 1 }, t);
    tl.to(p, { strokeDashoffset: 0, duration: 0.7, ease: 'power2.out', ...IR }, t);
    drawn.push(p);
    if (label) {
      const l = document.createElement('div');
      l.className = 'el lab';
      l.innerHTML = `<div class="in">${label}</div>`;
      world.appendChild(l);
      gsap.set(l, { left: (x1 + 2 * mx + x2) / 4, top: (y1 + 2 * my + y2) / 4, xPercent: -50, yPercent: -50, opacity: 0 });
      tl.to(l, { opacity: 1, duration: 0.4, ...IR }, t + 0.5);
      drawn.push(l);
    }
  };

  const keyChips = [...shelf.querySelectorAll('.k')];
  let keyN = 0;
  const flyk = stage.querySelector('.flyk');

  for (const beat of S.beats) {
    const t0 = beat.t;
    let lag = 0;  // ("wait", secs): the actions after it start that much later in the beat
    beat.do.forEach((a, ai) => {
      if (a[0] === 'wait') { lag += a[1]; return; }
      const t = t0 + lag + ai * 0.12;
      const k = a[0], d = E[a[1]];
      if (k === 'in') { (IN[a[2] || 'pop'] || IN.pop)(d, t); vis[a[1]] = true; }
      else if (k === 'out') { tl.to(d, { opacity: 0, scale: 0.6, duration: 0.35, ...IR }, t); vis[a[1]] = false; }
      else if (k === 'move') { P[a[1]] = { x: a[2], y: a[3] }; tl.to(d, { left: a[2], top: a[3], duration: a[4] || 0.9, ease: 'power2.inOut', ...IR }, t); }
      else if (k === 'pulse') tl.to(d, { scale: 1.18, duration: 0.22, yoyo: true, repeat: 1, ...IR }, t);
      else if (k === 'shake') { tl.to(d, { rotation: 9, duration: 0.07, yoyo: true, repeat: 7, ...IR }, t); tl.set(d, { rotation: 0 }, t + 0.6); }
      else if (k === 'hl') tl.to(d.firstChild, { boxShadow: '0 0 0 6px #e0a400, 0 0 34px 6px rgba(255,200,60,.85)', duration: 0.35, ...IR }, t);
      else if (k === 'unhl') tl.to(d.firstChild, { boxShadow: '0 0 0 0 rgba(0,0,0,0)', duration: 0.3, ...IR }, t);
      else if (k === 'arrow') arrow(a[1], a[2], a[3], t, a[4]);
      else if (k === 'clear') { drawn.splice(0).forEach((x) => tl.to(x, { opacity: 0, duration: 0.3, ...IR }, t)); }
      else if (k === 'count') {
        const o = { v: a[2] }, inn = d.firstChild, e = S.els.find((x) => x.id === a[1]);
        tl.to(o, { v: a[3], duration: a[4] || 1.6, ease: 'power1.out', ...IR,
          onUpdate: () => { inn.textContent = (e.pre || '') + fmt(o.v) + (e.suf || ''); } }, t);
      }
      else if (k === 'cam') {
        const wx = W / 2 - a[1] * a[3], wy = H / 2 - a[2] * a[3], dur = a[4] || 1.3;
        tl.to(world, { x: wx, y: wy, scale: a[3], duration: dur, ease: 'power2.inOut', ...IR }, t);
        // depth layers: nearer things (depth > 1) slide further than the camera, far things less
        deep.forEach((e) => tl.to(E[e.id], { x: (wx + (a[3] - 1) * a[1] * 0) * (e.depth - 1), y: wy * (e.depth - 1) * 0.5, duration: dur, ease: 'power2.inOut', ...IR }, t));
      }
      else if (k === 'mark' && d.querySelector('.mk')) tl.fromTo(d.querySelector('.mk'), { backgroundSize: '0% 72%' }, { backgroundSize: '100% 72%', duration: a[2] || 1.4, ease: 'power1.inOut', ...IR }, t + 0.2);
      else if (k === 'quiz') {
        IN.pop(d, t); vis[a[1]] = true;
        const secs = a[2] || 5, ring = d.querySelector('.rfg'), num = d.querySelector('.qn'), end = beat.end;
        gsap.set(ring, { strokeDasharray: 276.5, strokeDashoffset: 0 });
        tl.set(num, { textContent: secs }, t);
        tl.to(ring, { strokeDashoffset: 276.5, duration: secs, ease: 'none', ...IR }, end);
        for (let i = 1; i <= secs; i++) tl.set(num, { textContent: secs - i || '⏰' }, end + i);
      }
      else if (k === 'reveal') {
        const qa = d.querySelector('.qa');
        tl.fromTo(qa, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.45, ease: 'back.out(2.5)', ...IR }, t);
        tl.to(d.querySelector('.qr'), { opacity: 0, duration: 0.2, ...IR }, t);
      }
      else if (k === 'dive') {
        const c = P[a[1]], z = 9;
        tl.to(world, { x: W / 2 - c.x * z, y: H / 2 - c.y * z, scale: z, duration: 1.0, ease: 'power3.in', ...IR }, t);
        tl.to(stage.querySelector('.flash'), { opacity: 1, duration: 0.35, ...IR }, t + 0.7);
      }
      else if (k === 'flow') {
        const A = center(a[1]), B = center(a[2]), n = a[4] || 5;
        for (let i = 0; i < n; i++) {
          const f = document.createElement('div');
          f.className = 'tok';
          f.textContent = a[3];
          world.appendChild(f);
          gsap.set(f, { left: A.x, top: A.y, xPercent: -50, yPercent: -50, opacity: 0 });
          const s = t + i * 0.28;
          tl.set(f, { opacity: 1 }, s);
          tl.to(f, { keyframes: [{ left: (A.x + B.x) / 2, top: Math.min(A.y, B.y) - 70, duration: 0.45, ease: 'power1.out' },
            { left: B.x, top: B.y, duration: 0.45, ease: 'power1.in' }], ...IR }, s);
          tl.to(f, { opacity: 0, duration: 0.15, ...IR }, s + 0.9);
        }
      }
      else if (k === 'rain') {
        const n = a[2] || 14;
        for (let i = 0; i < n; i++) {
          const f = document.createElement('div');
          f.className = 'tok';
          f.textContent = a[1];
          world.appendChild(f);
          const x = 60 + rnd() * (W - 120);
          gsap.set(f, { left: x, top: -60, opacity: 0 });
          const s = t + i * 0.09;
          tl.set(f, { opacity: 1 }, s);
          tl.to(f, { top: H + 60, rotation: (rnd() - 0.5) * 300, duration: 1.6 + rnd() * 0.6, ease: 'power1.in', ...IR }, s);
        }
      }
      else if (k === 'key') {
        const chip = keyChips[keyN++];
        if (!chip) return;
        const sr = stage.getBoundingClientRect(), cr = chip.getBoundingClientRect();
        tl.set(flyk, { innerHTML: chip.innerHTML, left: 640, top: 230, xPercent: -50, yPercent: -50, x: 0, y: 0, scale: 0.4, opacity: 0 }, t);
        tl.to(flyk, { opacity: 1, scale: 1, duration: 0.35, ease: 'back.out(2)', ...IR }, t);
        tl.to(flyk, { left: cr.left - sr.left + cr.width / 2, top: cr.top - sr.top + cr.height / 2, scale: 0.3, duration: 0.6, ease: 'power2.in', ...IR }, t + 0.9);
        tl.to(flyk, { opacity: 0, duration: 0.1, ...IR }, t + 1.5);
        tl.to(chip, { opacity: 1, duration: 0.2, ...IR }, t + 1.45);
        tl.fromTo(chip, { scale: 1.4 }, { scale: 1, duration: 0.3, ease: 'back.out(3)', ...IR }, t + 1.45);
      }
      else if (k === 'row') {
        const ids = a[1], y = a[2], gap = a[3] || 18;
        const ws = ids.map((id) => E[id].offsetWidth), tot = ws.reduce((s, w) => s + w, 0) + gap * (ids.length - 1);
        let x = 640 - tot / 2;
        ids.forEach((id, i) => {
          const cx = x + ws[i] / 2;
          x += ws[i] + gap;
          P[id] = { x: cx, y };
          if (vis[id]) tl.to(E[id], { left: cx, top: y, duration: 0.9, ease: 'power2.inOut', ...IR }, t);
          else tl.set(E[id], { left: cx, top: y }, t);
        });
      }
      else if (k === 'emit') {
        const src = P[a[1]], dst = P[a[2]], e2 = E[a[2]];
        tl.set(e2, { left: src.x, top: src.y, opacity: 1, scale: 0.5 }, t);
        tl.to(e2, { left: dst.x, top: dst.y, scale: 1, duration: 0.85, ease: 'power2.out', ...IR }, t + 0.03);
        vis[a[2]] = true;
      }
      else if (k === 'swap') {
        tl.to(d.firstChild, { opacity: 0, duration: 0.2, ...IR }, t);
        tl.set(d.firstChild, { innerHTML: a[2] }, t + 0.2);
        tl.to(d.firstChild, { opacity: 1, duration: 0.25, ...IR }, t + 0.21);
      }
      else if (k === 'write') {
        // ("write", sheet, from, to): lines from..to appear left to right, as if handwritten, spread over the spoken
        // beat; a pen moves along each line and the page scrolls up when the writing reaches the bottom.
        const inn = d.firstChild, pg = inn.querySelector('.pg'), pen = inn.querySelector('.pen');
        const lines = [...pg.querySelectorAll('.sln')], from = a[2], to = a[3] ?? a[2];
        const rh = +d.dataset.rh, viewH = inn.clientHeight - pg.offsetTop;
        const sel = lines.slice(from, to + 1), lens = sel.map((l) => Math.max(6, l.textContent.length));
        const total = lens.reduce((x, y) => x + y, 0), span = Math.max(0.6, beat.end - t - 0.15);
        let tt = t;
        sel.forEach((l, i) => {
          const idx = from + i, dur = Math.max(0.22, span * lens[i] / total);
          const need = Math.max(0, (idx + 3) * rh + 10 - viewH);  // keep two empty lines below the pen
          if (need > (SCROLL[a[1]] || 0)) { SCROLL[a[1]] = need; tl.to(pg, { y: -need, duration: 0.35, ease: 'power1.inOut', ...IR }, tt); }
          tl.fromTo(l, { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', duration: dur, ease: 'none', ...IR }, tt);
          if (l.classList.contains('tbl')) tl.set(l.querySelectorAll('.tx > span'), { clipPath: 'inset(0 0% 0 0)' }, tt);
          const tx = l.querySelector('.tx'), x0 = pg.offsetLeft + l.offsetLeft + tx.offsetLeft, y0 = pg.offsetTop + l.offsetTop - (SCROLL[a[1]] || 0);
          tl.set(pen, { opacity: 1, left: x0, top: y0 - rh * 0.55 }, tt);
          tl.to(pen, { left: x0 + tx.offsetWidth, duration: dur, ease: 'none', ...IR }, tt);
          tt += dur;
        });
        tl.to(pen, { opacity: 0, duration: 0.2, ...IR }, tt);
      }
      else if (k === 'cells') {
        // ("cells", sheet, row, c0, c1): cells c0..c1 of one table row, left to right (a row that depends on the row above)
        const inn = d.firstChild, pg = inn.querySelector('.pg'), pen = inn.querySelector('.pen');
        const l = [...pg.querySelectorAll('.sln')][a[2]], rh = +d.dataset.rh;
        const cs = [...l.querySelectorAll('.tx > span')].slice(a[3], a[4] + 1);
        const lens = cs.map((x) => Math.max(3, x.textContent.length)), total = lens.reduce((x, y) => x + y, 0);
        const span = Math.max(0.6, beat.end - t - 0.15);
        let tt = t;
        tl.set(l, { clipPath: 'inset(0 0% 0 0)' }, tt);
        cs.forEach((x, i) => {
          const dur = Math.max(0.12, span * lens[i] / total);
          tl.fromTo(x, { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', duration: dur, ease: 'none', ...IR }, tt);
          const rg = document.createRange(); rg.selectNodeContents(x);
          const tr = rg.getBoundingClientRect(), ir = inn.getBoundingClientRect();
          const x0 = tr.width ? tr.left - ir.left : x.getBoundingClientRect().left - ir.left;
          const y0 = pg.offsetTop + l.offsetTop - (SCROLL[a[1]] || 0);
          tl.set(pen, { opacity: 1, left: x0, top: y0 - rh * 0.55 }, tt);
          tl.to(pen, { left: x0 + (tr.width || 8), duration: dur, ease: 'none', ...IR }, tt);
          tt += dur;
        });
        tl.to(pen, { opacity: 0, duration: 0.2, ...IR }, tt);
      }
      else if (k === 'col') {
        // ("col", sheet, from, to, c): column c of table rows from..to, written top to bottom (his rule, 9 Dec 2026:
        // copy the given columns first, then each worked column, its total at the bottom, before the next one)
        const inn = d.firstChild, pg = inn.querySelector('.pg'), pen = inn.querySelector('.pen');
        const lines = [...pg.querySelectorAll('.sln')], from = a[2], to = a[3], c = a[4];
        const rh = +d.dataset.rh, viewH = inn.clientHeight - pg.offsetTop;
        const rows = lines.slice(from, to + 1);
        const cells = rows.map((l) => l.querySelectorAll('.tx > span')[c]);
        const lens = cells.map((x) => Math.max(3, x ? x.textContent.length : 0));
        const total = lens.reduce((x, y) => x + y, 0), span = Math.max(0.6, beat.end - t - 0.15);
        let tt = t;
        rows.forEach((l, i) => {
          const idx = from + i, x = cells[i], dur = Math.max(0.12, span * lens[i] / total);
          if (!x) { tt += dur; return; }
          const need = Math.max(0, (idx + 3) * rh + 10 - viewH);
          if (need > (SCROLL[a[1]] || 0)) { SCROLL[a[1]] = need; tl.to(pg, { y: -need, duration: 0.35, ease: 'power1.inOut', ...IR }, tt); }
          tl.set(l, { clipPath: 'inset(0 0% 0 0)' }, tt);  // the row itself (its rule lines); its other cells stay hidden
          tl.fromTo(x, { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', duration: dur, ease: 'none', ...IR }, tt);
          // the text inside the cell (cells are centred or right-aligned): measure it with a range
          const rg = document.createRange(); rg.selectNodeContents(x);
          const tr = rg.getBoundingClientRect(), ir = inn.getBoundingClientRect();
          const x0 = tr.width ? tr.left - ir.left : x.getBoundingClientRect().left - ir.left, w0 = tr.width || 8;
          const y0 = pg.offsetTop + l.offsetTop - (SCROLL[a[1]] || 0);
          tl.set(pen, { opacity: 1, left: x0, top: y0 - rh * 0.55 }, tt);
          tl.to(pen, { left: x0 + w0, duration: dur, ease: 'none', ...IR }, tt);
          tt += dur;
        });
        tl.to(pen, { opacity: 0, duration: 0.2, ...IR }, tt);
      }
      else if (k === 'mark' || k === 'unmark') {
        // ("mark", sheet, from, to, colour?): a highlighter over written lines while they are explained
        const lines = [...d.firstChild.querySelectorAll('.sln')].slice(a[2], (a[3] ?? a[2]) + 1);
        tl.to(lines, { backgroundColor: k === 'mark' ? (a[4] || 'rgba(255,214,0,.42)') : 'rgba(255,214,0,0)', duration: 0.35, ...IR }, t);
      }
      else if (k === 'bg') {  // ("bg", index, secs?) cross-fade to another backdrop picture
        [...bd.querySelectorAll('.bgi')].forEach((b, i) => tl.to(b, { opacity: i === a[1] ? 1 : 0, duration: a[2] || 1.4, ...IR }, t));
      }
      else if (k === 'tint') tl.to(tint, { backgroundColor: a[1], duration: a[2] || 2, ...IR }, t);  // ("tint", rgba, secs?) dusk / night
      else if (k === 'kb') {  // ("kb", x, y, zoom, secs?) the camera on the picture: centre on x,y at this zoom
        const z = Math.max(1, a[3]), cl = (v, lo) => Math.min(0, Math.max(lo, v));  // never past the picture's edge
        tl.to(bd, { x: cl(W / 2 - a[1] * z, W - W * z), y: cl(H / 2 - a[2] * z, H - H * z), scale: z, duration: a[4] || 2.5, ease: 'power1.inOut', ...IR }, t);
      }
      else if (k === 'face') tl.to(d.firstChild.firstChild, { scaleX: a[2], duration: 0.25, ...IR }, t);  // ("face", id, 1 | -1)
      else if (k === 'walk') {  // ("walk", id, x, y?, secs?) walk there, bobbing
        const x = a[2], y = a[3] ?? P[a[1]].y, dur = a[4] || 1.6, n = Math.max(1, Math.round(dur / 0.36));
        P[a[1]] = { x, y };
        tl.to(d, { left: x, top: y, duration: dur, ease: 'none', ...IR }, t);
        tl.to(d.firstChild, { y: -9, duration: dur / (2 * n), ease: 'sine.out', yoyo: true, repeat: 2 * n - 1, ...IR }, t);
      }
      else if (k === 'strike') {
        const line = document.createElement('div');
        line.className = 'strike';
        d.appendChild(line);
        gsap.set(line, { scaleX: 0 });
        tl.to(line, { scaleX: 1, duration: 0.4, ease: 'power2.out', ...IR }, t);
      }
    });
  }
};
