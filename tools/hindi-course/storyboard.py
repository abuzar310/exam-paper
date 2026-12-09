"""Storyboard of a play (his rule, 9 Dec 2026: storyboard + trial before any full render), written from the script
itself, so the words are exactly what will be voiced. Times are estimates (about 13.5 characters a second at pace 0.9).
python3 storyboard.py plays.<module> OUT.md"""
import importlib, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
mod, out = sys.argv[1], sys.argv[2]
L = importlib.import_module(mod).LESSONS[0]
CPS, GAP = 13.5, 0.35


def ts(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def plain(x):
    return re.sub(r"<[^>]+>", " ", str(x)).replace("**", "").strip()


def sheet_lines(sl):
    for e in sl.get("els", []):
        if e.get("kind") == "sheet":
            return [l["t"] if isinstance(l, dict) else l for l in e["lines"]]
    return []


out_lines = [f"# Storyboard: {L['title']}", "",
             "Voice: Sarvam bulbul:v4-flash, speaker shubh_en_numbers, pace 0.9. 1080p, 25 fps. Times are estimates.", ""]
t = 0.0
for k, sl in enumerate(L["slides"]):
    beats = sl["beats"]
    dur = sum(len(b["say"]) / CPS + GAP + (6.6 if any(a[0] == "quiz" for a in b.get("do", [])) else 0) for b in beats) + 1.2
    out_lines.append(f"## {ts(t)}–{ts(t + dur)} · Scene {k + 1}: {sl['title']}  ({sl.get('section', '')})")
    lines = sheet_lines(sl)
    if sl["kind"] == "points":
        out_lines.append("On screen: " + " / ".join(plain(x) for x in sl["lines"]))
    else:
        cards = [plain(e.get("title", "") + " " + e.get("body", "") + e.get("t", "")) for e in sl.get("els", [])
                 if e.get("kind") in ("card", "head", "text", "chip", "quiz")]
        if cards:
            out_lines.append("On screen: " + " | ".join(c for c in cards if c))
    out_lines.append("")
    for i, b in enumerate(beats):
        acts = []
        for a in b.get("do", []):
            if a[0] == "write":
                acts.append("writes: " + " / ".join(plain(lines[j]).replace(" ¦ ", " | ") for j in range(a[2], a[3] + 1)))
            elif a[0] == "col":
                cells = [plain(lines[j]).split(" ¦ ")[a[4]] if " ¦ " in lines[j] else "" for j in range(a[2], a[3] + 1)]
                acts.append(f"writes column {a[4] + 1}, top to bottom: " + ", ".join(c for c in cells if c.strip()))
            elif a[0] == "quiz":
                acts.append(f"pause-and-try countdown ({a[2]} s)")
            elif a[0] == "mark":
                acts.append("highlights the line")
            elif a[0] == "cam" and a[3] > 1:
                acts.append("zooms in")
            elif a[0] == "ding":
                acts.append("chime on the boxed answer")
        if b.get("show") is not None:
            s = b["show"]; s = [s] if isinstance(s, int) else s
            acts.append("shows: " + " / ".join(plain(sl["lines"][j]) for j in s))
        out_lines.append(f"- **Voice:** {b['say']}")
        out_lines.append(f"  - Caption: {b.get('en', '')}")
        if acts:
            out_lines.append("  - Screen: " + "; ".join(dict.fromkeys(acts)))
    out_lines.append("")
    t += dur
out_lines.insert(3, f"Estimated length: about {t / 60:.1f} minutes (+ 3 s end card).")
open(out, "w", encoding="utf-8").write("\n".join(out_lines) + "\n")
print(out, f"{t / 60:.1f} min")
