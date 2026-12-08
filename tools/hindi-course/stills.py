"""Key frames of a play without voice (no Sarvam credits): beat lengths are guessed at ~14 characters a second.
Usage: python3 stills.py OUTDIR plays.<module> 3,4,5   (slide numbers from 0; OUTDIR absolute; frames at 1920x1080)"""
import importlib, json, os, subprocess, sys
HC = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HC); os.chdir(HC)
import animate as A
out, mod, ks = sys.argv[1], sys.argv[2], [int(x) for x in sys.argv[3].split(",")]
LS = importlib.import_module(mod).LESSONS
L = next(x for x in LS if x["id"] == sys.argv[4]) if len(sys.argv) > 4 else LS[0]
os.makedirs(out, exist_ok=True)
shots = []
for k in ks:
    sl = L["slides"][k]
    starts, ends, t = [], [], A.INTRO
    for b in sl["beats"]:
        d = max(1.5, len(b["say"]) / 14)
        starts.append(t); ends.append(t + d); t += d + A.GAP
    total = t - A.GAP + A.TAIL
    if sl["kind"] == "scene":
        body, js = A.scene_slide(sl, starts, total, ends, L)
    elif sl["kind"] == "points":
        body, js, _ = A.points_slide(sl, starts)
    else:
        body, js, _ = A.stage_slide(sl, starts, L.get("chars", {}), L.get("lang", "hi-IN"))
    for bi in range(len(sl["beats"])):
        js += f'\ntl.to("#en{bi}", {{opacity: 1, duration: .3}}, {starts[bi]:.3f});'
        if bi + 1 < len(sl["beats"]):
            js += f'\ntl.to("#en{bi}", {{opacity: 0, duration: .25}}, {starts[bi + 1] - .05:.3f});'
    js += f'\ntl.fromTo("#root", {{opacity: 0}}, {{opacity: 1, duration: .35}}, 0);\ntl.to({{}}, {{duration: {total:.3f}}}, 0);'
    hp = os.path.join(out, f"s{k:02d}.html")
    open(hp, "w").write(A.slide_doc(L, k, sl, len(L["slides"]), body, js))
    times = sorted({round(min(e + 0.8, total - 0.05), 3) for e in ends[len(ends)//2::max(1, len(ends)//2)]} | {round(total - 0.05, 3)})
    shots.append({"html": hp, "times": times, "dir": os.path.join(out, f"f{k:02d}"), "offset": 0, "total": total})
json.dump(shots, open(os.path.join(out, "shots.json"), "w"))
subprocess.run(["node", os.path.join(HC, "frames.js"), os.path.join(out, "shots.json"), str(A.W), str(A.H), "1.5"], check=True)
print("done")
