"""Slide starts from the title bar (top 64 px): every slide fades in from nothing, so the bar changes at each start."""
import subprocess, sys, json
import numpy as np
f, out = sys.argv[1], sys.argv[2]
W, H, FPS = 480, 16, 25
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"crop=1920:64:0:0,scale={W}:{H},format=gray",
                      "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
cuts, last = [0.0], -99
for i, v in enumerate(d):
    if v > 6 and (i - last) > FPS * 2:
        cuts.append(round((i + 1) / FPS, 2)); last = i
json.dump(cuts, open(out, "w"))
print(f, len(cuts), cuts[:6])
