"""Mark every captured slide of a finished render as done (f<k>/done.sha), so animate.py's frame cache can reuse it.
python3 seed_cache.py WORK_DIR/<lesson id> [RENDER_SCALE]   (run only after that render has finished)"""
import hashlib, json, os, sys
d, scale = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 1.5
n = 0
for sh in json.load(open(os.path.join(d, "shots.json"))):
    if os.path.exists(os.path.join(sh["dir"], f"{len(sh['times']) - 1:05d}.jpg")):
        h = hashlib.sha1((open(sh["html"], encoding="utf-8").read() + json.dumps(sh["times"]) + str(scale)).encode()).hexdigest()
        open(os.path.join(sh["dir"], "done.sha"), "w").write(h)
        n += 1
print(f"{d}: {n} slides marked done")
