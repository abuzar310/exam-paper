"""Animated Hindi lessons: a small stage (characters, speech bubbles, objects passed between people)
and point-by-point reveals, each timed to its own piece of voice.

python3 animate.py OUTDIR MODULE [lesson_id ...]      (MODULE e.g. lessons_anim; HC_PACE default 1.0)

Slides (in MODULE.LESSONS[*]["slides"]):
  kind="points": title, lines (as in lessons.py), beats=[dict(say, show=int|[ints], en)]
  kind="stage":  title, cast=[ids on stage at the start], beats=[dict(say, en, do=[actions])]
Actions: ("enter", id) ("exit", id) ("bubble", id, text) ("prop", id, text) ("drop", id, text)
         ("give", from, to, text) ("mood", id, emoji) ("note", text) ("clear",)
Each beat's voice is made separately, so every reveal lands exactly when it is spoken.
"""
import html, importlib, json, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("HC_PACE", "1.0")
from build import tts  # noqa: E402  (Sarvam voice, pace from HC_PACE)

W, H, FPS, SR = 1280, 720, 25, 24000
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
.note{{position:absolute;left:50%;top:150px;transform:translateX(-50%);background:#fff1c9;border:3px solid #e0a400;border-radius:12px;
 padding:8px 22px;font-size:30px;font-weight:700;opacity:0;white-space:nowrap}}
"""


def slide_doc(lesson, k, sl, n, body, script):
    big = ("big " if sl.get("big") else "") + ("fb" if sl.get("flashback") else "")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style>
<script src="file://{HERE}/assets/gsap.min.js"></script></head><body class="{big}"><div id="root">
{body}
<div class="top"><div class="t">{esc(sl['title'])}</div><div class="s">{esc(lesson['title'])}</div></div>
<div class="foot">Lesson {lesson['n']} · {k + 1}/{n}</div>
<div class="en">{''.join(f'<span id="en{i}">{html.escape(b.get("en", ""))}</span>' for i, b in enumerate(sl["beats"]))}</div>
</div><script>
const tl = gsap.timeline({{paused: true}});
{script}
window.__tl = tl;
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


def stage_slide(sl, starts, chars):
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
        body.append('<div class="fbtag">⏪ फ़्लैशबैक · Flashback</div>')
    return "".join(body), "\n".join(js), lens


def pcm(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def build_lesson(lesson, out):
    d = os.path.join(out, "work", lesson["id"])
    os.makedirs(d, exist_ok=True)
    chars = lesson.get("chars", {})
    pop, whoosh = pcm(os.path.join(HERE, "sfx/pop.wav")), pcm(os.path.join(HERE, "sfx/whoosh.wav"))
    n = len(lesson["slides"])
    audio, shots, offset = [], [], 0.0
    for k, sl in enumerate(lesson["slides"]):
        voices = []
        for bi, b in enumerate(sl["beats"]):
            wv = os.path.join(d, f"v{k:02d}_{bi:02d}.wav")
            if not os.path.exists(wv) or open(wv + ".say", encoding="utf-8").read() != b["say"]:
                tts(b["say"], wv)
                open(wv + ".say", "w", encoding="utf-8").write(b["say"])
            voices.append(pcm(wv))
        starts, t = [], INTRO
        for v in voices:
            starts.append(t)
            t += len(v) / SR + GAP
        total = t - GAP + TAIL
        if sl["kind"] == "points":
            body, js, lens = points_slide(sl, starts)
        else:
            body, js, lens = stage_slide(sl, starts, chars)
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
        times = sorted(x for x in times if x < total)
        shots.append({"html": hp, "times": times, "dir": os.path.join(d, f"f{k:02d}"), "offset": offset, "total": total})
        # sound: voices, a whoosh at each slide start, a soft pop at each reveal
        track = np.zeros(int(total * SR) + 1, np.float32)
        track[: len(whoosh)] += whoosh[: len(track)] * 0.10
        for s, v, b in zip(starts, voices, sl["beats"]):
            i = int(s * SR)
            track[i: i + len(v)] += v[: len(track) - i]
            if b.get("show") is not None or b.get("do"):
                track[i: i + len(pop)] += pop[: len(track) - i] * 0.07
        audio.append(track)
        offset += total
        print(f"  slide {k + 1}/{n}: {total:.1f}s, {len(times)} frames", flush=True)
    json.dump(shots, open(os.path.join(d, "shots.json"), "w"))
    subprocess.run(["node", os.path.join(HERE, "frames.js"), os.path.join(d, "shots.json"), str(W), str(H)], check=True)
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
                    "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", vid], check=True)
    a = np.concatenate(audio)
    a = np.clip(a / max(1.0, np.abs(a).max() / 0.95), -1, 1)
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())
    outp = os.path.join(out, f"{lesson['file']}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vid, "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "64k", "-ar", "48000", "-shortest", "-movflags", "+faststart", outp], check=True)
    return outp


if __name__ == "__main__":
    out, mod = os.path.abspath(sys.argv[1]), sys.argv[2]
    only = set(sys.argv[3:])
    for L in importlib.import_module(mod).LESSONS:
        if only and L["id"] not in only:
            continue
        p = build_lesson(L, out)
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
        print(f"{L['id']}: {p}  {dur / 60:.1f} min  {os.path.getsize(p) / 1e6:.1f} MB", flush=True)
