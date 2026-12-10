"""Line (beat) start times of a rendered lesson, read from the caption strip at the bottom: each line's caption
fades out 0.05 s before the next line starts and the new one fades in at that start."""
import subprocess, sys, json
import numpy as np
f, out = sys.argv[1], sys.argv[2]
FPS, W, H = 25, 960, 40
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"crop=1920:80:0:996,scale={W}:{H},format=gray",
                      "-f", "rawvideo", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
ink = (fr > 170).mean(axis=(1, 2))
diff = np.r_[0, np.abs(np.diff(fr.astype(np.int16), axis=0)).mean(axis=(1, 2))]
json.dump({"ink": ink.round(5).tolist(), "diff": diff.round(3).tolist()}, open(out, "w"))
print(len(fr) / FPS, "s;", "ink median", float(np.median(ink)))
