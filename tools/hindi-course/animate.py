"""Animated Hindi lessons: a small stage (characters, speech bubbles, objects passed between people)
and point-by-point reveals, each timed to its own piece of voice.

python3 animate.py OUTDIR MODULE [lesson_id ...]      (MODULE e.g. lessons_anim; HC_PACE default 1.0)

Slides (in MODULE.LESSONS[*]["slides"]):
  kind="points": title, lines (as in lessons.py), beats=[dict(say, show=int|[ints], en)]
  kind="stage":  title, cast=[ids on stage at the start], beats=[dict(say, en, do=[actions])]
Actions: ("enter", id) ("exit", id) ("bubble", id, text) ("prop", id, text) ("drop", id, text)
         ("give", from, to, text) ("mood", id, emoji) ("note", text) ("clear",)
  kind="scene":  title, theme (sky|paper|night|green|gold), els=[dict(id, kind=icon|text|head|card|chip|count,
                 t|title+body, x, y (centre, stage 1280x564), size, color, w, show, idle, pre/suf/from for count)],
                 beats=[dict(say, en, do=[actions])]  -- runtime in scene.js
Scene actions: ("in", id, pop|up|left|right|drop|zoom|wipe|fade|spin) ("out", id) ("move", id, x, y)
         ("pulse", id) ("shake", id) ("hl", id) ("unhl", id) ("arrow", a, b, label?, colour?) ("clear",)
         ("count", id, from, to, secs?) ("cam", x, y, zoom) ("flow", a, b, emoji, n) ("rain", emoji, n)
         ("key", text) -> keyword flies into the shelf at the bottom ("row", [ids], y, gap?) lays chips in a
         centred row (animates visible ones = reorder) ("emit", src, id) id flies out of src to its row place
         ("swap", id, text) ("strike", id)
Lesson keys: map=[essay sections] + slide section="..." shows the outline bar with the current part lit.
Each beat's voice is made separately, so every reveal lands exactly when it is spoken.
"""
import html, importlib, json, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.abspath(os.path.join(HERE, "..", "english-art"))  # the story pictures (backgrounds, characters, icons)
sys.path.insert(0, HERE)
os.environ.setdefault("HC_PACE", "1.0")
from build import tts  # noqa: E402  (Sarvam voice, pace from HC_PACE)
from brand import finalize  # noqa: E402

def install_fonts():
    """The fonts every scene uses (all OFL), copied where Chromium's fontconfig finds them: Kalam (the handwriting on
    answer sheets) and Noto Sans / Noto Sans Devanagari (titles, cards, captions). A fresh container has no Noto Sans:
    on 9 Dec 2026 a whole video came out with the emoji font's grey, wide-spaced digits, so it is bundled and checked."""
    import glob, shutil
    dst = os.path.expanduser("~/.local/share/fonts")
    new = [f for f in glob.glob(os.path.join(HERE, "assets", "fonts", "*.ttf")) if not os.path.exists(os.path.join(dst, os.path.basename(f)))]
    if new:
        os.makedirs(dst, exist_ok=True)
        for f in new:
            shutil.copy(f, dst)
        subprocess.run(["fc-cache", "-f"], check=False)
    have = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True).stdout
    for fam in ("Kalam", "Noto Sans"):
        if not any(line.split(",")[0].strip() == fam for line in have.splitlines()):
            sys.exit(f"font '{fam}' is missing: put its .ttf files in {os.path.join(HERE, 'assets', 'fonts')}")


install_fonts()
W, H, FPS, SR = 1280, 720, 25, 48000          # layout size; frames are captured at SCALE x this. Audio 48 kHz (5 Dec 2026; was 24 kHz)
SCALE = float(os.environ.get("RENDER_SCALE", "1.5"))  # 1.5 = 1920x1080 (Full HD, his rule since 1 Dec 2026)
INTRO, GAP, TAIL = 0.5, 0.35, 0.9
SLOTS = {1: [640], 2: [430, 850], 3: [300, 640, 980], 4: [220, 500, 780, 1060], 5: [170, 400, 630, 860, 1090],
         6: [140, 330, 520, 710, 900, 1090]}
# stage settings: wall colour, floor colours, door shown
BGS = dict(room=("#f6efe2", "#d8c3a0", "#cdb48c", True), home=("#f3ead8", "#c9a77c", "#b88f63", True),
           garden=("#e4f1e0", "#9cc58a", "#7fae6c", False), fort=("#ece6dc", "#b8ab96", "#a2947c", True),
           palace=("#f4ecdc", "#c9a86a", "#b08d4f", True), clinic=("#eef4f7", "#c7d3da", "#b3c2cb", True))


def esc(s):
    s = html.escape(s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


CSS = f"""
body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#fbfaf6;color:#1d2433;
 font-family:'Noto Sans Devanagari','Noto Sans','Noto Color Emoji',sans-serif}}
#root{{position:absolute;inset:0}}
.top{{position:absolute;left:0;right:0;top:0;height:86px;background:#1f3b63;color:#fff;padding:14px 44px 0;box-sizing:border-box}}
.top .t{{font-size:34px;font-weight:700;line-height:1.2}} .top .s{{font-size:17px;opacity:.8}}
.foot{{position:absolute;right:20px;top:58px;font-size:15px;color:#c8d3e6}}
.en{{position:absolute;left:0;right:0;bottom:0;height:70px;background:#16263d;color:#fff;font-family:'Noto Sans',sans-serif;
 font-size:24px;display:flex;align-items:center;justify-content:center;padding:0 40px;box-sizing:border-box;text-align:center}}
.en span{{position:absolute;left:40px;right:40px;opacity:0}}
.main{{position:absolute;left:0;right:0;top:86px;bottom:70px;padding:18px 56px 0;font-size:28px;line-height:1.45}}
.big .main{{font-size:34px}}
.ln{{margin:5px 0;padding:2px 12px;border-radius:8px}} .li{{margin-left:10px}}
.hook{{margin-top:12px;background:#fff1c9;border-left:8px solid #e0a400;padding:8px 16px}}
.q{{margin-left:30px;border-left:5px solid #1f3b63;font-style:italic;color:#24406b;border-radius:0}}
table{{border-collapse:separate;border-spacing:0;margin:6px 0;font-size:24px}}
td:first-child{{border-left:1px solid #c8cfdb}} tr:first-child td{{border-top:1px solid #c8cfdb}}
td{{border-right:1px solid #c8cfdb;border-bottom:1px solid #c8cfdb;padding:5px 13px}}
tr.hd td{{background:#e6ecf5;font-weight:700}}
b{{color:#9b2c1d}}
.stage{{position:absolute;left:0;right:0;top:86px;bottom:70px;overflow:hidden}}
.fb .stage{{filter:sepia(.55) saturate(.8)}}
.fbtag{{position:absolute;left:18px;top:100px;background:#6b4a2d;color:#fff;border-radius:14px;padding:3px 14px;font-size:18px;
 font-family:'Noto Sans Devanagari','Noto Sans',sans-serif;z-index:5}}
.link{{position:absolute;top:307px;height:5px;background:#9aa6b8;transform-origin:left center;opacity:0;z-index:0}}
.link span{{position:absolute;left:50%;top:-74px;transform:translateX(-50%);background:#fff;border:2px solid #9aa6b8;border-radius:12px;
 padding:0 10px;font-size:18px;white-space:nowrap}}
.char{{z-index:1}}
.door{{position:absolute;right:26px;top:110px;width:92px;height:300px;background:#6b4a2d;border-radius:6px 6px 0 0;perspective:500px}}
.door .pn{{position:absolute;inset:6px;background:#8a6340;border-radius:4px;transform-origin:left center}}
.door .pn:after{{content:'';position:absolute;right:10px;top:150px;width:10px;height:10px;border-radius:5px;background:#e4c083}}
.decor{{position:absolute;font-size:64px}}
.char{{position:absolute;top:250px;width:220px;margin-left:-110px;text-align:center}}
.av{{width:118px;height:118px;border-radius:59px;margin:0 auto;display:flex;align-items:center;justify-content:center;
 font-size:58px;background:#fff;border:7px solid;box-shadow:0 4px 10px rgba(0,0,0,.15);position:relative}}
.nm{{font-size:25px;font-weight:700;margin-top:4px;line-height:1.2}}
.rl{{font-size:16px;color:#5a6577;font-family:'Noto Sans',sans-serif}}
.mood{{position:absolute;right:-14px;top:-12px;font-size:38px;opacity:0}}
.props{{margin-top:4px;display:flex;flex-direction:column;align-items:center;gap:3px}}
.chip{{display:inline-block;background:#fff;border:2px solid #b9772e;border-radius:16px;padding:1px 12px;font-size:18px;white-space:nowrap}}
.fly{{position:absolute;opacity:0;font-size:22px;border-width:3px}}
.bubble{{position:absolute;top:22px;max-width:540px;box-sizing:border-box;background:#fff;border:3px solid #1f3b63;border-radius:18px;
 padding:10px 18px;font-size:26px;line-height:1.35;opacity:0;box-shadow:0 4px 12px rgba(0,0,0,.12)}}
.bubble.r:after{{left:auto;right:var(--tailr)}}
.bubble:after{{content:'';position:absolute;bottom:-18px;left:var(--tail);border:12px solid transparent;border-top:16px solid #1f3b63}}
.bubble .who{{font-size:16px;font-weight:700;color:#1f3b63;display:block;line-height:1.2}}
.sc-stage{{position:absolute;left:0;right:0;top:86px;bottom:70px;overflow:hidden}}
.th-sky{{background:linear-gradient(#e6f1ff,#f9fbff)}} .th-paper{{background:#fbf7ee}} .th-green{{background:linear-gradient(#e6f4e1,#f8fcf6)}}
.th-gold{{background:linear-gradient(#fff3d6,#fffaf0)}} .th-night{{background:linear-gradient(#14213d,#22406b)}}
.blob{{position:absolute;width:440px;height:440px;border-radius:50%;filter:blur(70px);opacity:.5}}
.world{{position:absolute;left:0;top:0;width:1280px;height:564px;transform-origin:0 0}}
svg.arrows{{position:absolute;left:0;top:0;width:1280px;height:564px;overflow:visible}}
.ar{{fill:none;stroke:#1f3b63;stroke-width:5;stroke-linecap:round}}
.th-night .ar{{stroke:#ffd76a}} .th-night b{{color:#ffb199}}
.el{{position:absolute;white-space:nowrap}}
.el .in{{display:inline-block;border-radius:16px}}
.icon .in{{font-size:96px;line-height:1.1}}
.text .in{{font-size:36px;font-weight:700;color:var(--c,#1d2433);text-align:center;white-space:normal;line-height:1.3}}
.th-night .text .in{{color:var(--c,#fff)}}
.head .in{{font-size:62px;font-weight:800;color:var(--c,#1f3b63);line-height:1.2}}
.th-night .head .in{{color:var(--c,#ffd76a)}}
.card .in{{background:#fff;border-top:7px solid var(--c,#1f3b63);box-shadow:0 6px 18px rgba(0,0,0,.13);padding:10px 18px;
 width:260px;white-space:normal;text-align:center;box-sizing:border-box}}
.card .ct{{font-size:27px;font-weight:800;color:var(--c,#1f3b63);line-height:1.25}}
.card .cb{{font-size:20px;line-height:1.35;margin-top:4px;color:#33405a}}
.pill .in{{background:var(--c,#1f3b63);color:#fff;border-radius:999px;padding:5px 20px;font-size:32px;font-weight:700}}
.count .in{{font-size:56px;font-weight:800;color:var(--c,#1f7a5a)}}
.lab .in{{background:#fff;border:2px solid #9aa6b8;border-radius:12px;padding:0 10px;font-size:19px;color:#1d2433}}
.tok{{position:absolute;font-size:42px}}
.strike{{position:absolute;left:-4%;right:-4%;top:50%;height:6px;background:#c0392b;transform-origin:left center;border-radius:3px}}
.shelf{{position:absolute;left:16px;right:16px;bottom:8px;display:flex;gap:8px;flex-wrap:wrap;justify-content:center;z-index:5}}
.shelf .k{{background:#1f3b63;color:#fff;border-radius:14px;padding:2px 12px;font-size:18px;opacity:0}}
.th-night .shelf .k{{background:#ffd76a;color:#14213d}}
.flyk{{position:absolute;font-size:58px;font-weight:800;color:#1f3b63;background:#fff1c9;border:4px solid #e0a400;border-radius:18px;
 padding:4px 24px;opacity:0;white-space:nowrap;z-index:9}}
.paper .in{{background:repeating-linear-gradient(#fffdf6 0 33px,#dfe6f2 33px 34px);border-left:5px solid #e8a0a0;padding:14px 26px;
 width:var(--w,900px);white-space:normal;font-size:30px;line-height:34px;color:#1d2433;box-shadow:0 10px 30px rgba(0,0,0,.18);
 transform:rotate(-1.2deg);border-radius:4px;box-sizing:border-box}}
.sheet .in{{position:relative;overflow:hidden;background:#fffdf6;border-radius:8px;box-shadow:0 10px 30px rgba(0,0,0,.18);white-space:normal}}
.sheet .sl{{position:absolute;left:0;right:0;top:0;height:34px;background:#1f3b63;color:#fff;font-family:'Noto Sans',sans-serif;font-size:17px;font-weight:700;line-height:34px;padding-left:16px;z-index:3}}
.sheet .pg{{position:absolute;left:0;right:0;top:34px;padding:6px 26px 40px 70px;background-image:linear-gradient(transparent calc(100% - 1px),#c9d6ea calc(100% - 1px));background-position:0 6px}}
.sheet .pg::before{{content:'';position:absolute;left:56px;top:0;bottom:-2000px;width:2px;background:#e8a0a0}}
.sheet .sln{{font-family:'Kalam',cursive;font-size:var(--fs,21px);color:#1b2f7a;white-space:nowrap;border-radius:4px}}
.sheet .sln.b{{font-weight:700}} .sheet .sln.c{{text-align:center}} .sheet .sln.r{{text-align:right}}
.sheet .tx{{display:inline-block}} .sheet .tx.two{{display:flex;justify-content:space-between;width:100%}}
.sheet .tx.row{{display:grid;grid-template-columns:58% 22% 20%;width:100%}} .sheet .tx.row span{{overflow:hidden;text-overflow:clip}}
.sheet .tx.row.row2{{grid-template-columns:68% 32%}} .sheet .tx.row.row2 span+span{{text-align:right;padding-right:16px}} .sheet .tx.row.row4{{grid-template-columns:40% 20% 20% 20%}} .sheet .tx.row.row4 span+span{{text-align:right;padding-right:16px}}
.sheet .tx.row.row3{{grid-template-columns:56% 22% 22%}} .sheet .tx.row.row3 span+span{{text-align:right;padding-right:16px}} .sheet .tx.row.row5{{grid-template-columns:12% 22% 22% 22% 22%}} .sheet .tx.row.row5 span+span{{text-align:right;padding-right:12px}}
.sheet .sln.tot .tx{{border-top:2px solid #1b2f7a;border-bottom:4px double #1b2f7a}} .sheet .sln.box .tx{{border:2.5px solid #c0392b;border-radius:6px;padding:0 10px;color:#9b1c1c}}
.sheet .tx.row.rowx span{{text-align:center}} .sheet .tx.row.rowx span:first-child{{text-align:left}}
.sheet .sln.i{{padding-left:26px}} .sheet .sln.u .tx{{text-decoration:underline}}
.sheet .pen{{position:absolute;font-size:30px;opacity:0;z-index:4;pointer-events:none;transform:translate(-4px,-6px)}}
.raw .in{{border-radius:0}}
.bd{{position:absolute;left:0;top:0;width:1280px;height:564px}} .bdi{{position:absolute;inset:0}}
.bgi{{position:absolute;inset:0;width:1280px;height:564px;object-fit:cover}}
.tint{{position:absolute;inset:-40px;background:rgba(10,20,60,0);pointer-events:none}}
.img .in{{border-radius:0;filter:drop-shadow(0 10px 8px rgba(0,0,0,.28))}}
.quote .in{{background:rgba(255,250,236,.96);border-left:8px solid var(--c,#b9772e);border-radius:14px;padding:12px 26px 14px 66px;
 width:var(--w,640px);white-space:normal;box-shadow:0 10px 28px rgba(0,0,0,.25);position:relative;box-sizing:border-box}}
.quote .qm{{position:absolute;left:14px;top:-6px;font:800 84px Georgia,serif;color:var(--c,#b9772e);line-height:1}}
.quote .qt{{font-size:30px;font-style:italic;font-weight:600;line-height:1.35;color:#2a2116}} .quote .qb{{font-size:19px;color:#6b5a40;margin-top:4px;text-align:right}}
.th-book{{background:#2a2116}}
.mk{{background:linear-gradient(#ffe36e,#ffe36e) no-repeat 0 70%/0% 72%;-webkit-box-decoration-break:clone;box-decoration-break:clone;padding:0 2px}}
.quiz .in{{background:#fff;border:5px solid #7b4bb3;border-radius:22px;padding:14px 26px;width:760px;white-space:normal;text-align:center;
 box-shadow:0 12px 32px rgba(0,0,0,.2);box-sizing:border-box;position:relative}}
.qh{{font-size:22px;font-weight:800;color:#7b4bb3;letter-spacing:.5px}} .qq{{font-size:32px;font-weight:700;line-height:1.35;margin:6px 0 8px;color:#1d2433}}
.qr{{position:relative;width:92px;height:92px;margin:0 auto}} .qr svg{{width:92px;height:92px;transform:rotate(-90deg)}}
.rbg{{fill:none;stroke:#e6dcf3;stroke-width:9}} .rfg{{fill:none;stroke:#7b4bb3;stroke-width:9;stroke-linecap:round}}
.qn{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800;color:#7b4bb3}}
.qa{{font-size:32px;font-weight:800;color:#1f7a5a;opacity:0;margin-top:4px}}
.buddy{{position:absolute;left:14px;bottom:2px;width:130px;height:130px;z-index:7}}
.flash{{position:absolute;inset:0;background:#fff;opacity:0;z-index:20;pointer-events:none}}
.map{{position:absolute;left:0;right:0;top:86px;height:34px;display:flex;justify-content:center;gap:4px;align-items:center;
 background:#e9eef6;z-index:6;font-size:16px}}
.map span{{padding:1px 11px;border-radius:10px;color:#8a93a3}} .map span.done{{color:#1f3b63}}
.map span.cur{{background:#1f3b63;color:#fff;font-weight:700}}
.hasmap .main{{top:120px}}
.note{{position:absolute;left:50%;top:150px;transform:translateX(-50%);background:#fff1c9;border:3px solid #e0a400;border-radius:12px;
 padding:8px 22px;font-size:30px;font-weight:700;opacity:0;white-space:nowrap}}
"""


def outline(lesson, sl):
    secs, cur = lesson.get("map"), sl.get("section")
    if not secs or cur not in secs:
        return ""
    i = secs.index(cur)
    return '<div class="map">' + "".join(
        f'<span class="{"cur" if j == i else "done" if j < i else ""}">{esc(x)}</span>' for j, x in enumerate(secs)) + "</div>"


def slide_doc(lesson, k, sl, n, body, script):
    bar = outline(lesson, sl)
    big = ("big " if sl.get("big") else "") + ("fb " if sl.get("flashback") else "") + ("hasmap" if bar else "")
    scene = sl["kind"] == "scene"
    ready = "window.__ready = buildScene(tl).then(() => { window.__tl = tl; });" if scene else "window.__tl = tl;"
    extra = f'<script src="file://{HERE}/scene.js"></script>' if scene else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style>
<script src="file://{HERE}/assets/gsap.min.js"></script>{extra}</head><body class="{big}"><div id="root">
{body}{bar}
<div class="top"><div class="t">{esc(sl['title'])}</div><div class="s">{esc(lesson['title'])}</div></div>
<div class="foot">Lesson {lesson['n']} · {k + 1}/{n}</div>
<div class="en">{''.join(f'<span id="en{i}">{html.escape(b.get("en", ""))}</span>' for i, b in enumerate(sl["beats"]))}</div>
</div><script>
const tl = gsap.timeline({{paused: true}});
{script}
{ready}
</script></body></html>"""


def points_slide(sl, starts):
    items, js, table = [], [], []
    for i, ln in enumerate(sl["lines"]):
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip("|").split("|")]
            cls = "hd" if not table else ""
            table.append(f'<tr id="L{i}" class="{cls}">' + "".join(f"<td>{esc(c)}</td>" for c in cells) + "</tr>")
            continue
        if table:
            items.append("<table>" + "".join(table) + "</table>"); table = []
        cls = "ln hook" if ln.startswith("🔑") else "ln li" if ln.startswith("• ") else "ln"
        if ln.startswith("> "):
            cls, ln = "ln q", ln[2:]
        items.append(f'<div id="L{i}" class="{cls}">{esc(ln)}</div>')
    if table:
        items.append("<table>" + "".join(table) + "</table>")
    shown = set()
    for b in sl["beats"]:
        s = b.get("show", [])
        shown |= set([s] if isinstance(s, int) else s)
    js.append("gsap.set([" + ",".join(f'"#L{i}"' for i in sorted(shown)) + "], {opacity: 0});" if shown else "")
    prev = []
    for bi, (b, t) in enumerate(zip(sl["beats"], starts)):
        s = b.get("show", [])
        s = [s] if isinstance(s, int) else s
        if s:
            for i in prev:
                js.append(f'tl.to("#L{i}", {{backgroundColor: "rgba(255,241,201,0)", duration: .3}}, {t:.3f});')
            for j, i in enumerate(s):
                js.append(f'tl.fromTo("#L{i}", {{opacity: 0, y: 16}}, {{opacity: 1, y: 0, duration: .45, ease: "power2.out"}}, {t + .08 * j:.3f});')
                if not sl["lines"][i].startswith(("|", "🔑")):
                    js.append(f'tl.to("#L{i}", {{backgroundColor: "rgba(255,241,201,1)", duration: .3}}, {t:.3f});')
            prev = [i for i in s if not sl["lines"][i].startswith(("|", "🔑"))]
    return '<div class="main">' + "".join(items) + "</div>", "\n".join(js), [0.75] * len(starts)


def stage_slide(sl, starts, chars, lang="hi-IN"):
    present = list(sl.get("cast", []))
    order = list(present)
    for b in sl["beats"]:
        for a in b.get("do", []):
            if a[0] == "enter" and a[1] not in order:
                order.append(a[1])
    xs = dict(zip(order, SLOTS.get(len(order), [])))
    wall, f1, f2, door = BGS[sl.get("bg", "room")]
    body = [f'<div class="stage" style="background:linear-gradient({wall} 0,{wall} 78%,{f1} 78%,{f2} 100%)">']
    if door:
        body.append('<div class="door"><div class="pn"></div></div>')
    for d in sl.get("decor", []):
        body.append(f'<div class="decor" style="left:{d[1]}px;top:{d[2]}px">{d[0]}</div>')
    props, bubbles, notes, flies, links = {}, [], [], [], []
    for bi, b in enumerate(sl["beats"]):
        for ai, a in enumerate(b.get("do", [])):
            if a[0] in ("prop", "give"):
                who = a[1] if a[0] == "prop" else a[2]
                props.setdefault(who, []).append((f"p{bi}_{ai}", a[-1]))
            if a[0] == "give":
                flies.append((f"f{bi}_{ai}", a[-1]))
    for cid in order:
        c = chars[cid]
        chips = "".join(f'<span class="chip" id="{pid}" style="opacity:0">{esc(t)}</span>' for pid, t in props.get(cid, []))
        body.append(f'<div class="char" id="c_{cid}" style="left:{xs[cid]}px"><div class="av" style="border-color:{c["color"]}">{c["icon"]}'
                    f'<span class="mood" id="m_{cid}"></span></div><div class="nm" style="color:{c["color"]}">{esc(c["name"])}</div>'
                    f'<div class="rl">{html.escape(c["role"])}</div><div class="props">{chips}</div></div>')
    for fid, t in flies:
        body.append(f'<span class="chip fly" id="{fid}">{esc(t)}</span>')
    js = [f'gsap.set("#c_{c}", {{x: {1400 - xs[c]}}});' for c in order if c not in present]
    lens, last_bubble, last_note, here = [], None, None, set(present)
    for bi, (b, t) in enumerate(zip(sl["beats"], starts)):
        ln = 0.75
        for ai, a in enumerate(b.get("do", [])):
            k = a[0]
            if k == "enter":
                js.append(f'tl.to(".door .pn", {{rotateY: -75, duration: .3}}, {t:.3f});')
                js.append(f'tl.to("#c_{a[1]}", {{x: 0, duration: .9, ease: "power2.out"}}, {t + .15:.3f});')
                js.append(f'tl.to(".door .pn", {{rotateY: 0, duration: .3}}, {t + 1.0:.3f});')
                here.add(a[1]); ln = max(ln, 1.35)
            elif k == "exit":
                js.append(f'tl.to(".door .pn", {{rotateY: -75, duration: .3}}, {t:.3f});')
                js.append(f'tl.to("#c_{a[1]}", {{x: {1400 - xs[a[1]]}, duration: .9, ease: "power2.in"}}, {t + .1:.3f});')
                js.append(f'tl.to(".door .pn", {{rotateY: 0, duration: .3}}, {t + 1.0:.3f});')
                ln = max(ln, 1.35)
            elif k == "bubble":
                bid = f"b{bi}_{ai}"
                x = xs[a[1]]
                # right-half speakers: anchor the bubble's right edge so the pointer stays on short bubbles
                if x > W / 2:
                    right = max(W - x - 110, 30)
                    pos, cls = f"right:{right}px;--tailr:{W - x - right - 12}px", "bubble r"
                else:
                    left = max(x - 110, 30)
                    pos, cls = f"left:{left}px;--tail:{x - left - 12}px", "bubble"
                c = chars[a[1]]
                bubbles.append(f'<div class="{cls}" id="{bid}" style="{pos}">'
                               f'<span class="who">{esc(c["name"])}:</span>{esc(a[2])}</div>')
                if last_bubble:
                    js.append(f'tl.to("#{last_bubble}", {{opacity: 0, duration: .2}}, {t:.3f});')
                js.append(f'tl.fromTo("#{bid}", {{opacity: 0, scale: .7, y: 20}}, {{opacity: 1, scale: 1, y: 0, duration: .4, ease: "back.out(2)"}}, {t + .1:.3f});')
                js.append(f'tl.fromTo("#c_{a[1]} .av", {{scale: 1}}, {{scale: 1.12, duration: .18, yoyo: true, repeat: 1}}, {t:.3f});')
                last_bubble = bid
            elif k == "note":
                nid = f"n{bi}_{ai}"
                notes.append(f'<div class="note" id="{nid}">{esc(a[1])}</div>')
                if last_note:
                    js.append(f'tl.to("#{last_note}", {{opacity: 0, duration: .2}}, {t:.3f});')
                js.append(f'tl.fromTo("#{nid}", {{opacity: 0, scale: .6}}, {{opacity: 1, scale: 1, duration: .45, ease: "back.out(2)"}}, {t + .1:.3f});')
                last_note = nid
            elif k == "clear":
                # clears what earlier beats showed; a bubble or note from this same beat stays
                mine = (f"b{bi}_", f"n{bi}_")
                if last_bubble and not last_bubble.startswith(mine):
                    js.append(f'tl.to("#{last_bubble}", {{opacity: 0, duration: .25}}, {t:.3f});')
                    last_bubble = None
                if last_note and not last_note.startswith(mine):
                    js.append(f'tl.to("#{last_note}", {{opacity: 0, duration: .25}}, {t:.3f});')
                    last_note = None
            elif k == "prop":
                js.append(f'tl.fromTo("#p{bi}_{ai}", {{opacity: 0, scale: .4}}, {{opacity: 1, scale: 1, duration: .4, ease: "back.out(2.5)"}}, {t + .1:.3f});')
            elif k == "drop":
                for (pid, txt) in props.get(a[1], []):
                    if txt == a[2]:
                        js.append(f'tl.to("#{pid}", {{opacity: 0, duration: .3}}, {t:.3f});')
            elif k == "give":
                fid, x1, x2 = f"f{bi}_{ai}", xs[a[1]], xs[a[2]]
                for (pid, txt) in props.get(a[1], []):
                    if txt == a[3]:
                        js.append(f'tl.to("#{pid}", {{opacity: 0, duration: .2}}, {t:.3f});')
                # set + to, not fromTo: fromTo renders its start (visible) state from time 0
                js.append(f'tl.set("#{fid}", {{left: {x1 - 70}, top: 300, opacity: 1, scale: 1.3}}, {t:.3f});')
                js.append(f'tl.to("#{fid}", {{left: {x2 - 70}, duration: 1.0, ease: "power1.inOut"}}, {t + .01:.3f});')
                js.append(f'tl.to("#{fid}", {{opacity: 0, duration: .2}}, {t + 1.05:.3f});')
                js.append(f'tl.fromTo("#p{bi}_{ai}", {{opacity: 0, scale: .4}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(2.5)"}}, {t + 1.0:.3f});')
                ln = max(ln, 1.45)
            elif k == "link":
                lid = f"l{bi}_{ai}"
                x1, x2 = sorted((xs[a[1]], xs[a[2]]))
                links.append(f'<div class="link" id="{lid}" style="left:{x1}px;width:{x2 - x1}px"><span>{esc(a[3])}</span></div>')
                js.append(f'tl.fromTo("#{lid}", {{opacity: 1, scaleX: 0}}, {{scaleX: 1, duration: .6, ease: "power2.out"}}, {t + .1:.3f});')
            elif k == "mood":
                js.append(f'tl.set("#m_{a[1]}", {{textContent: "{a[2]}"}}, {t:.3f});')
                js.append(f'tl.fromTo("#m_{a[1]}", {{opacity: 0, scale: .3}}, {{opacity: 1, scale: 1, duration: .35, ease: "back.out(3)"}}, {t + .05:.3f});')
        lens.append(ln)
    body += links + bubbles + notes + ["</div>"]
    if sl.get("flashback"):
        body.append('<div class="fbtag">⏪ Flashback</div>' if lang.startswith("en") else '<div class="fbtag">⏪ फ़्लैशबैक · Flashback</div>')
    return "".join(body), "\n".join(js), lens


BLOBS = dict(sky=("#9cc9ff", "#ffd1a8", "#b8f0d8"), paper=("#ffe0a3", "#c9e4ff", "#f7c6d9"),
             green=("#b8eaa6", "#fff0a8", "#a8dcff"), gold=("#ffd27a", "#ffb4a2", "#fff3b0"),
             night=("#3a6ea5", "#7b4bb3", "#1f7a5a"))


BUDDY = ('<svg class="buddy" viewBox="0 0 120 120"><defs><radialGradient id="bgd" cx="40%" cy="35%"><stop offset="0" stop-color="#ffd36e"/>'
         '<stop offset="1" stop-color="#f5a623"/></radialGradient></defs><ellipse cx="60" cy="114" rx="32" ry="5" fill="rgba(0,0,0,.18)"/>'
         '<circle cx="60" cy="64" r="44" fill="url(#bgd)" stroke="#c77d12" stroke-width="3"/>'
         '<g class="eyes"><ellipse cx="44" cy="56" rx="7" ry="9" fill="#1d2433"/><ellipse cx="76" cy="56" rx="7" ry="9" fill="#1d2433"/>'
         '<circle cx="46" cy="53" r="2.6" fill="#fff"/><circle cx="78" cy="53" r="2.6" fill="#fff"/></g>'
         '<ellipse cx="33" cy="74" rx="7" ry="4" fill="#ff7a6a" opacity=".55"/><ellipse cx="87" cy="74" rx="7" ry="4" fill="#ff7a6a" opacity=".55"/>'
         '<ellipse class="mouth" cx="60" cy="82" rx="11" ry="8" fill="#7a2b1d"/>'
         '<path d="M28 26 L60 11 L92 26 L60 38 Z" fill="#1f3b63"/><path d="M84 29 L84 44" stroke="#e0a400" stroke-width="3"/></svg>')


def scene_slide(sl, starts, total, ends, lesson):
    theme = sl.get("theme", "sky")
    els = []
    for e in sl["els"]:
        e = dict(e)
        for f in ("t", "title", "body", "ans"):
            if f in e:
                e[f] = esc(e[f]).replace("&lt;br&gt;", "<br>")  # a line break inside a card stays a line break
        els.append(e)
    beats, keys = [], []
    for b, t, e in zip(sl["beats"], starts, ends):
        acts = []
        for a in b.get("do", []):
            a = list(a)
            if a[0] == "key":
                keys.append(esc(a[1])); a[1] = esc(a[1])
            elif a[0] == "arrow" and len(a) > 3 and a[3]:
                a[3] = esc(a[3])
            elif a[0] == "swap":  # a lesson's own markup (it starts with "<") stays markup, e.g. a card's title and body
                a[2] = a[2] if a[2].startswith("<") else esc(a[2])
            acts.append(a)
        beats.append({"t": round(t, 3), "end": round(e, 3), "do": acts})
    lang = lesson.get("lang", "hi-IN")
    ui = {"quiz": "⏸ Pause and think!"} if lang.startswith("en") else {"quiz": "⏸ रुको और सोचो!"}
    for e in els:  # pictures: paths under tools/english-art unless absolute
        if e.get("kind") == "img" and not e["src"].startswith("/"):
            e["src"] = "file://" + os.path.join(ART, e["src"])
    spec = {"els": els, "beats": beats, "total": round(total, 3), "ui": ui}
    for k in ("drift", "bg0", "tint0"):
        if k in sl:
            spec[k] = sl[k]
    spec = json.dumps(spec, ensure_ascii=False).replace("</", "<\\/")
    c = BLOBS.get(theme, BLOBS["sky"])
    blobs = "".join(f'<div class="blob" style="background:{c[i]};left:{x}px;top:{y}px"></div>'
                    for i, (x, y) in enumerate(((-120, -140), (820, 160), (300, 330))))
    if sl.get("backdrop"):  # picture-book stage: the pictures replace the colour blobs
        imgs = "".join(f'<img class="bgi" src="file://{os.path.join(ART, b)}">' for b in sl["backdrop"])
        blobs = f'<div class="bd"><div class="bdi">{imgs}<div class="tint"></div></div></div>'
    body = (f'<div class="sc-stage th-{theme}">{blobs}<div class="world">'
            '<svg class="arrows"><defs><marker id="head" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto">'
            '<path d="M0,0 L10,5 L0,10 z" fill="context-stroke"/></marker></defs></svg></div>'
            f'<div class="shelf">{"".join(f"<span class=k>{k}</span>" for k in keys)}</div><div class="flyk"></div>'
            f'{BUDDY if sl.get("buddy", lesson.get("buddy")) else ""}<div class="flash"></div></div>')
    return body, f"window.SCENE = {spec};"


def pcm(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def build_lesson(lesson, out):
    d = os.path.join(out, "work", lesson["id"])
    os.makedirs(d, exist_ok=True)
    chars = lesson.get("chars", {})
    lang = lesson.get("lang", "hi-IN")  # "en-IN" for the English lessons: English voice, English labels
    pace = lesson.get("pace")
    speaker, temp = lesson.get("speaker"), lesson.get("temperature")   # e.g. "shreya", 0.8 (English videos from 3 Dec 2026)
    model = lesson.get("model")   # "bulbul:v4-flash" with speaker "shubh_en_numbers" (his pick, 5 Dec 2026); None = bulbul:v3
    pop, whoosh = pcm(os.path.join(HERE, "sfx/pop.wav")), pcm(os.path.join(HERE, "sfx/whoosh.wav"))
    chime = pcm(os.path.join(HERE, "sfx/chime.wav"))
    tick = pcm(os.path.join(HERE, "sfx/tick.wav"))
    n = len(lesson["slides"])
    audio, shots, offset = [], [], 0.0
    # every voice line ever made in this work folder, kept by its key (text + voice) in work/<id>/_voice/, so a line that
    # moved (a scene was inserted before it) is copied, not voiced and paid for again
    import glob, hashlib, shutil
    vc = os.path.join(d, "_voice")
    os.makedirs(vc, exist_ok=True)
    kh = lambda key: os.path.join(vc, hashlib.sha1(key.encode("utf-8")).hexdigest() + ".wav")
    for f in glob.glob(os.path.join(d, "v*_*.wav.say")):
        w = f[:-4]
        if os.path.exists(w) and not os.path.exists(kh(open(f, encoding="utf-8").read())):
            shutil.copy(w, kh(open(f, encoding="utf-8").read()))
    for k, sl in enumerate(lesson["slides"]):
        voices = []
        for bi, b in enumerate(sl["beats"]):
            wv = os.path.join(d, f"v{k:02d}_{bi:02d}.wav")
            key = b["say"] if lang == "hi-IN" else f"[{lang} {pace}] " + b["say"]
            if speaker:  # a voice choice is part of the cache key, so lines made with another voice are re-made
                key = f"[{speaker} {temp}{' ' + model if model else ''}] " + key
            if not os.path.exists(wv) or open(wv + ".say", encoding="utf-8").read() != key:
                if os.path.exists(kh(key)):
                    shutil.copy(kh(key), wv)
                else:
                    tts(b["say"], wv, lang, pace, speaker, temp, model)
                    shutil.copy(wv, kh(key))
                open(wv + ".say", "w", encoding="utf-8").write(key)
            voices.append(pcm(wv))
        if os.environ.get("VOICE_ONLY"):  # make (or reuse) every voice line, render nothing (batch rule, 9 Dec 2026)
            continue
        starts, ends, t = [], [], INTRO
        for v, b in zip(voices, sl["beats"]):
            starts.append(t)
            ends.append(t + len(v) / SR)
            quiz = [a for a in b.get("do", []) if a[0] == "quiz"]
            hold = b.get("hold", (quiz[0][2] if len(quiz[0]) > 2 else 5) + 0.6 if quiz else 0)
            t += len(v) / SR + GAP + hold
        total = t - GAP + TAIL
        if sl["kind"] == "points":
            body, js, lens = points_slide(sl, starts)
        elif sl["kind"] == "scene":
            body, js = scene_slide(sl, starts, total, ends, lesson)
            lens = []
        else:
            body, js, lens = stage_slide(sl, starts, chars, lang)
        for bi, b in enumerate(sl["beats"]):
            js += f'\ntl.to("#en{bi}", {{opacity: 1, duration: .3}}, {starts[bi]:.3f});'
            if bi + 1 < len(sl["beats"]):
                js += f'\ntl.to("#en{bi}", {{opacity: 0, duration: .25}}, {starts[bi + 1] - .05:.3f});'
        js += f'\ntl.fromTo("#root", {{opacity: 0}}, {{opacity: 1, duration: .35}}, 0);\ntl.to({{}}, {{duration: {total:.3f}}}, 0);'
        hp = os.path.join(d, f"s{k:02d}.html")
        open(hp, "w", encoding="utf-8").write(slide_doc(lesson, k, sl, n, body, js))
        # frames only where something moves; the rest holds the last frame
        times = {round(i / FPS, 3) for i in range(int(INTRO * FPS) + 1)}
        for s, ln in zip(starts, lens):
            times |= {round(s + i / FPS, 3) for i in range(int(ln * FPS) + 2)}
        if sl["kind"] == "scene":  # things float and drift the whole time: every frame
            times = {round(i / FPS, 3) for i in range(int(total * FPS) + 1)}
        times = sorted(x for x in times if x < total)
        shots.append({"html": hp, "times": times, "dir": os.path.join(d, f"f{k:02d}"), "offset": offset, "total": total})
        # sound: voices, a whoosh at each slide start, a soft pop at each reveal
        track = np.zeros(int(total * SR) + 1, np.float32)
        track[: len(whoosh)] += whoosh[: len(track)] * 0.10
        for s, v, b, e in zip(starts, voices, sl["beats"], ends):
            for a in b.get("do", []):
                if a[0] == "quiz":
                    for q in range(a[2] if len(a) > 2 else 5):
                        j = int((e + q) * SR)
                        track[j: j + len(tick)] += tick[: max(0, len(track) - j)] * 0.25
                if a[0] == "reveal":
                    j = int(s * SR)
                    track[j: j + len(chime)] += chime[: max(0, len(track) - j)] * 0.12
            i = int(s * SR)
            track[i: i + len(v)] += v[: len(track) - i]
            kinds = {a[0] for a in b.get("do", [])}
            if "cam" in kinds:
                track[i: i + len(whoosh)] += whoosh[: len(track) - i] * 0.12
            if "ding" in kinds:  # ("ding",): a chime on a final answer (scene.js ignores the action itself)
                j = i + int(0.25 * SR)
                track[j: j + len(chime)] += chime[: max(0, len(track) - j)] * 0.14
            if "key" in kinds:
                j = i + int(0.35 * SR)
                track[j: j + len(chime)] += chime[: max(0, len(track) - j)] * 0.09
            if b.get("show") is not None or kinds - {"cam", "key"}:
                track[i: i + len(pop)] += pop[: len(track) - i] * 0.07
        audio.append(track)
        offset += total
        print(f"  slide {k + 1}/{n}: {total:.1f}s, {len(times)} frames", flush=True)
    if os.environ.get("VOICE_ONLY"):
        print(f"  voice ready: {sum(len(sl['beats']) for sl in lesson['slides'])} lines in {d}", flush=True)
        return None
    json.dump(shots, open(os.path.join(d, "shots.json"), "w"))
    # frame cache (8 Dec 2026): a slide whose page and frame times are unchanged since its last capture is not
    # captured again (its f<k>/done.sha holds the hash), so adding one beat to one slide re-captures only that slide.
    import hashlib
    todo = []
    for sh in shots:
        h = hashlib.sha1((open(sh["html"], encoding="utf-8").read() + json.dumps(sh["times"]) + str(SCALE)).encode()).hexdigest()
        hf = os.path.join(sh["dir"], "done.sha")
        if os.path.exists(hf) and open(hf).read() == h and os.path.exists(os.path.join(sh["dir"], f"{len(sh['times']) - 1:05d}.jpg")):
            continue
        todo.append(dict(sh, sha=h))
    print(f"  capturing {len(todo)} of {len(shots)} slides ({sum(len(x['times']) for x in todo)} frames)", flush=True)
    if todo:
        json.dump(todo, open(os.path.join(d, "shots_todo.json"), "w"))
        subprocess.run(["node", os.path.join(HERE, "frames.js"), os.path.join(d, "shots_todo.json"), str(W), str(H), str(SCALE)], check=True)
        for sh in todo:
            open(os.path.join(sh["dir"], "done.sha"), "w").write(sh["sha"])
    lst = []
    for sh in shots:
        ts = sh["times"] + [sh["total"]]
        for i, x in enumerate(sh["times"]):
            lst.append(f"file '{sh['dir']}/{i:05d}.jpg'\nduration {ts[i + 1] - x:.4f}\n")
    last = shots[-1]
    lst.append(f"file '{last['dir']}/{len(last['times']) - 1:05d}.jpg'\n")
    open(os.path.join(d, "frames.txt"), "w").write("".join(lst))
    vid, wav = os.path.join(d, "video.mp4"), os.path.join(d, "audio.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(d, "frames.txt"),
                    "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20" if SCALE > 1 else "26", vid], check=True)
    a = np.concatenate(audio)
    a = np.clip(a / max(1.0, np.abs(a).max() / 0.95), -1, 1)
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())
    outp = os.path.join(out, f"{lesson['file']}.mp4")
    raw = os.path.join(d, "final_raw.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-shortest", "-movflags", "+faststart", raw], check=True)
    finalize(raw, outp)  # small "Made by Abuzar" label + the end card
    return outp


if __name__ == "__main__":
    out, mod = os.path.abspath(sys.argv[1]), sys.argv[2]
    only = set(sys.argv[3:])
    for L in getattr(importlib.import_module(mod), os.environ.get("LESSONS_VAR", "LESSONS")):  # LESSONS_VAR=TRIAL: a play's trial
        if only and L["id"] not in only:
            continue
        p = build_lesson(L, out)
        if p is None:
            continue
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
        print(f"{L['id']}: {p}  {dur / 60:.1f} min  {os.path.getsize(p) / 1e6:.1f} MB", flush=True)
