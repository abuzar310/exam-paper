"""Caption-strip dips -> each line's start time, matched to the lesson's slides and lines.
python3 mapbeats.py <lesson module> <video basename>  -> kn/<basename>.beats.json"""
import os, sys, json, subprocess
import numpy as np
HC = "/home/user/exam-paper/tools/hindi-course"
sys.path.insert(0, HC)
import importlib
mod, base = sys.argv[1], sys.argv[2]
S = os.path.dirname(os.path.abspath(__file__))
AS = base.startswith("accounting-standards-")     # the Accounting Standards videos: kept apart under as-<n> names
VID = (f"/home/user/exam-paper/papers/accounting-standards-problems-animated/{base}.mp4" if AS else
       f"/home/user/exam-paper/papers/business-statistics-problems-animated/videos/{base}.mp4")
KEY = base.replace("business-statistics-", "").replace("accounting-standards-", "as-")
L = importlib.import_module(f"plays.{mod}").LESSONS[0]
ink = np.array(json.load(open(f"{S}/work/strip-{KEY}.json"))["ink"])
FPS = 25
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VID]))
diff = np.array(json.load(open(f"{S}/work/strip-{KEY}.json"))["diff"])
n = len(diff)
# a line change = the caption cross-fade: a burst of frame difference in the caption strip after a still stretch
dips, i = [], 0
while i < n:                       # runs of change; a keyframe blip (one frame, sum < 0.3) is not a line change
    if diff[i] > 0.05:
        j = i
        while j < n and diff[j:j + 4].max() > 0.05:
            j += 1
        if diff[i:j].sum() > 1.0:
            dips.append((i / FPS, -float(diff[i:j].sum())))
        i = j
    else:
        i += 1
nbeats = [len(s["beats"]) for s in L["slides"]]
cuts = [c for c in json.load(open(f"{S}/beats/titles-{KEY}.json")) if c == 0 or c > 0.2]
main_end = round(dur - 3.2, 2)                     # the silent end card (brand.CARD_SECS)
if len(cuts) == len(nbeats) + 1 and abs(cuts[-1] - main_end) < 0.3:
    cuts = cuts[:-1]
print(base, "slides", len(nbeats), "lines", sum(nbeats), "| title cuts", len(cuts), "| dips", len(dips), "| main part", main_end)
assert len(cuts) == len(nbeats), f"{len(cuts)} slide starts found for {len(nbeats)} slides"
out = []
for k, nb in enumerate(nbeats):
    s0, s1 = cuts[k], (cuts[k + 1] if k + 1 < len(cuts) else main_end)
    cand = [(t, r) for t, r in dips if s0 + 0.75 < t < s1 - 0.3]
    pick = []
    for t, r in sorted(cand, key=lambda x: x[1]):          # deepest first, at least 1 s apart
        if len(pick) < nb - 1 and all(abs(t - u) >= 1.0 for u in pick):
            pick.append(t)
    pick.sort()
    if len(pick) != nb - 1:
        raise SystemExit(f"slide {k} ({s0}-{s1}): {nb - 1} line changes expected, {len(pick)} found: {[round(x, 2) for x in pick]}")
    extra = [round(t, 2) for t, r in cand if t not in pick]
    if extra:
        print(f"  slide {k}: skipped shallower dips {extra}")
    st = [s0 + 0.5] + [t + 0.01 for t in pick]   # the old caption starts fading 0.05 s before the line
    for bi in range(nb):
        b = L["slides"][k]["beats"][bi]
        out.append(dict(slide=k, line=bi, start=round(st[bi], 2), slide_start=round(s0, 2), en=b["say"], caption=b.get("en", ""),
                        hold=b.get("hold"), do=[x[0] for x in b.get("do", [])]))
for j, o in enumerate(out):
    nxt = out[j + 1]["start"] if j + 1 < len(out) else None
    if nxt is None or out[j + 1]["slide"] != o["slide"]:
        nxt = out[j + 1]["slide_start"] if j + 1 < len(out) else main_end
    o["next"] = round(nxt, 2); o["slot"] = round(nxt - o["start"], 2)
json.dump(dict(base=base, module=mod, duration=dur, main_end=main_end, lines=out), open(f"{S}/beats/{base}.beats.json", "w"), ensure_ascii=False, indent=1)
print("  shortest slots:", sorted((o["slot"], o["slide"], o["line"]) for o in out)[:3])
