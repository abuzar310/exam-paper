"""Hindi course: slides (HTML -> PNG via Playwright), Hinglish voice (gTTS), video (ffmpeg), study guide (markdown).

python3 build.py OUTDIR [lesson_id ...]
"""
import importlib, json, os, re, subprocess, sys, time, html
sys.path.insert(0, os.path.dirname(__file__))
# HC_LESSONS=lessons_detailed for the long play lessons; HC_PACE=0.8 is the slower voice he asked for.
LESSONS = importlib.import_module(os.environ.get("HC_LESSONS", "lessons")).LESSONS
PACE = float(os.environ.get("HC_PACE", "1.08"))

OUT = os.path.abspath(sys.argv[1])
ONLY = set(sys.argv[2:])
HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1280, 720


def esc(s):
    s = html.escape(s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def slide_html(lesson, i, sl):
    n = len(lesson["slides"])
    rows = []
    for ln in sl.get("lines", []):
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip("|").split("|")]
            rows.append(("tr", cells))
        else:
            rows.append(("p", ln))
    body, table = [], []
    def flush():
        if table:
            t = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in table)
            body.append(f"<table>{t}</table>")
            table.clear()
    for kind, v in rows:
        if kind == "tr":
            table.append(v)
        else:
            flush()
            cls = "hook" if v.startswith("🔑") else ("li" if v.startswith("• ") else "p")
            if v.startswith("> "):
                cls, v = "q", v[2:]
            body.append(f'<div class="{cls}">{esc(v)}</div>')
    flush()
    big = " big" if sl.get("big") else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:{W}px;height:{H}px;font-family:'Noto Sans Devanagari','Noto Sans',sans-serif;background:#fbfaf6;color:#1d2433;overflow:hidden}}
.top{{background:#1f3b63;color:#fff;padding:22px 48px 18px;font-size:38px;font-weight:700;line-height:1.25}}
.sub{{font-size:20px;font-weight:400;opacity:.8;margin-top:4px}}
.main{{padding:24px 56px 0;font-size:29px;line-height:1.5}}
.big .main{{font-size:36px}}
.p{{margin:6px 0}} .li{{margin:5px 0 5px 10px}}
.q{{margin:4px 0 4px 30px;padding-left:16px;border-left:5px solid #1f3b63;font-style:italic;color:#24406b}}
.hook{{margin-top:14px;background:#fff1c9;border-left:8px solid #e0a400;padding:10px 18px;font-size:28px;border-radius:6px}}
table{{border-collapse:collapse;margin:8px 0;font-size:25px}} td{{border:1px solid #c8cfdb;padding:6px 14px}}
tr:first-child td{{background:#e6ecf5;font-weight:700}}
b{{color:#9b2c1d}}
.foot{{position:absolute;bottom:14px;right:28px;font-size:18px;color:#7a8494}}
</style></head><body class="{big.strip()}"><div class="top">{esc(sl['title'])}<div class="sub">{esc(lesson['title'])}</div></div>
<div class="main">{''.join(body)}</div><div class="foot">हिन्दी · Lesson {lesson['n']} · {i + 1}/{n}</div></body></html>"""


def tts(text, path, lang="hi-IN", pace=None, speaker=None, temperature=None):
    """Sarvam bulbul:v3 Hindi voice (key added by the network proxy). Long text is split at sentence ends."""
    import base64, urllib.request
    parts, cur = [], ""
    for sent in re.split(r"(?<=[।?!])\s+", text.strip()):
        if len(cur) + len(sent) > 450 and cur:
            parts.append(cur); cur = ""
        cur = (cur + " " + sent).strip()
    if cur:
        parts.append(cur)
    wavs = []
    for k, chunk in enumerate(parts):
        req_body = {"inputs": [chunk], "target_language_code": lang, "model": "bulbul:v3", "pace": pace or PACE}
        if speaker:  # a named Sarvam voice, e.g. "shreya" (his pick for the English videos, 3 Dec 2026)
            req_body["speaker"] = speaker
        if temperature is not None:
            req_body["temperature"] = temperature
        body = json.dumps(req_body).encode()
        for attempt in range(5):
            try:
                req = urllib.request.Request("https://api.sarvam.ai/text-to-speech", data=body, headers={
                    "Content-Type": "application/json", "api-subscription-key": "proxy-injected"})
                d = json.load(urllib.request.urlopen(req, timeout=120))
                break
            except Exception as e:
                if attempt == 4:
                    raise
                time.sleep(4 * (attempt + 1))
        w = f"{path}.{k}.wav"
        open(w, "wb").write(base64.b64decode(d["audios"][0]))
        wavs.append(w)
    lst = path + ".txt"
    open(lst, "w").write("".join(f"file '{w}'\n" for w in wavs))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, path], check=True)


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).decode())


def build_lesson(lesson):
    d = os.path.join(OUT, "work", lesson["id"])
    os.makedirs(d, exist_ok=True)
    # slides -> png
    specs = []
    for i, sl in enumerate(lesson["slides"]):
        hp = os.path.join(d, f"s{i:02d}.html")
        open(hp, "w").write(slide_html(lesson, i, sl))
        specs.append({"html": hp, "png": os.path.join(d, f"s{i:02d}.png")})
    json.dump(specs, open(os.path.join(d, "specs.json"), "w"))
    subprocess.run(["node", os.path.join(HERE, "shots.js"), os.path.join(d, "specs.json"), str(W), str(H)], check=True)
    # voice + segments
    segs = []
    for i, sl in enumerate(lesson["slides"]):
        raw = os.path.join(d, f"v{i:02d}.wav")
        if not os.path.exists(raw):
            tts(sl["say"], raw)
        fast = os.path.join(d, f"f{i:02d}.m4a")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-c:a", "aac", "-b:a", "64k", fast], check=True)
        t = dur(fast) + 0.9
        seg = os.path.join(d, f"seg{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "5", "-i", specs[i]["png"], "-i", fast,
                        "-af", "apad", "-t", f"{t:.2f}", "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
                        "-r", "5", "-c:a", "aac", "-b:a", "64k", "-ar", "24000", "-ac", "1", seg], check=True)
        segs.append(seg)
    lst = os.path.join(d, "list.txt")
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    out = os.path.join(OUT, f"{lesson['file']}.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out], check=True)
    return out, dur(out)


def guide_md():
    g = ["<!--", "  Hindi self-study guide: the video course as a printable guide (made 30-11-2026).", "-->", "",
         "# हिन्दी — SELF-STUDY GUIDE", ""]
    for L in LESSONS:
        g += [f"# LESSON {L['n']}: {L['title']}", ""]
        for sl in L["slides"]:
            g += [f"### {sl['title']}", ""]
            tbl = False
            for ln in sl.get("lines", []):
                if ln.startswith("|"):
                    if not tbl:
                        ncol = ln.strip("|").count("|") + 1
                        g.append(ln)
                        g.append("|" + "---|" * ncol)
                        tbl = True
                        continue
                    g.append(ln)
                else:
                    if tbl:
                        g.append(""); tbl = False
                    g.append(("- " + ln[2:]) if ln.startswith("• ") else ln)
                    g.append("")
            if tbl:
                g.append("")
    return "\n".join(g).rstrip() + "\n"


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if "HC_LESSONS" not in os.environ:
        open(os.path.join(OUT, "guide.md"), "w").write(guide_md())
    for L in LESSONS:
        if ONLY and L["id"] not in ONLY:
            continue
        out, t = build_lesson(L)
        print(f"{L['id']}: {out}  {t/60:.1f} min  {os.path.getsize(out)/1e6:.1f} MB", flush=True)
