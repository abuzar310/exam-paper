"""Copies the YouTube video ids from state.json into each course.json lesson ("youtube"), so the website shows
"Watch in HD on YouTube" under every lesson that is up. Then run site/build.py and deploy.

python3 tools/youtube/link_site.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
st = json.load(open(os.path.join(HERE, "state.json")))
m = json.load(open(os.path.join(HERE, "manifest.json"), encoding="utf-8"))
folders = sorted({os.path.dirname(os.path.dirname(v["file"])) for p in m["playlists"] for v in p["videos"]})
n = 0
for folder in folders:
    p = os.path.join(ROOT, folder, "course.json")
    c = json.load(open(p, encoding="utf-8"))
    for l in c["lessons"]:
        vid = st["videos"].get(f"{folder}/{l['file']}")
        if vid and l.get("youtube") != vid:
            l["youtube"] = vid; n += 1
    json.dump(c, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(p, "a").write("\n")
print(f"{n} lessons linked to YouTube; {len(st['videos'])} videos are up")
