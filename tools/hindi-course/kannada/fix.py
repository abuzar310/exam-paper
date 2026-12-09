"""Try new Kannada for lines: python3 fix.py <N> '<id>=<text>' ...  -> voices each, prints its length against its slot,
and saves the text into text/<N>.json when it fits at x1.10 or less (otherwise prints FAIL and keeps the old text)."""
import sys, json, os, subprocess
import numpy as np
S = os.path.dirname(os.path.abspath(__file__))
N = sys.argv[1]; pairs = [a.split("=", 1) for a in sys.argv[2:]]
argv = sys.argv; sys.argv = ["build_kn.py", N, "--voice-only"]
src = open(f"{S}/build_kn.py").read()
head = src[:src.index("lines = B[\"lines\"]")]      # imports, voice(), pcm() and the line data, without building
exec(compile(head, "build_kn", "exec"))
R = {(s, l): av for s, l, d0, av, sp in json.load(open(f"{W}/report.json"))["report"]}
path = f"{S}/text/{N}.json"; d = json.load(open(path))
for lid, text in pairs:
    s, l = map(int, lid.split("-"))
    wv = f"{W}/try_{s:02d}_{l:02d}_{abs(hash(text)) % 10**8}.wav"
    voice(text, wv)
    v = pcm(wv); loud = np.flatnonzero(np.abs(v) > 0.006); d0 = (loud[-1] / SR + 0.05) if len(loud) else 0
    av = R[(s, l)]; sp = d0 / av
    ok = sp <= 1.10
    print(f"{lid}: {d0:.2f}s / {av:.2f}s  x{sp:.3f}  {'OK' if ok else 'FAIL'}  {text}")
    if ok:
        for r in d["lines"]:
            if r["id"] == lid: r["kn"] = text
        os.replace(wv, f"{W}/k{s:02d}_{l:02d}.wav"); os.replace(wv + ".say", f"{W}/k{s:02d}_{l:02d}.wav.say")
json.dump(d, open(path, "w"), ensure_ascii=False, indent=1)
