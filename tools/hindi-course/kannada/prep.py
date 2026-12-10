"""Per video: every English line with its time limit for the Kannada line -> in/<n>.json (input for the writers)."""
import json, glob, sys, importlib
sys.path.insert(0, "/home/user/exam-paper/tools/hindi-course")
for f in sorted(glob.glob("beats/business-statistics-*.beats.json")):
    B = json.load(open(f)); n = B["base"][20]
    L = importlib.import_module(f"plays.{B['module']}").LESSONS[0]
    rows = []
    for o in B["lines"]:
        b = L["slides"][o["slide"]]["beats"][o["line"]]
        q = [a for a in b.get("do", []) if a[0] == "quiz"]
        qs = (q[0][2] if len(q[0]) > 2 else 5) if q else 0
        limit = o["slot"] - 0.35 - (qs + 0.6) if q else o["slot"] - 0.3
        rows.append(dict(id=f"{o['slide']}-{o['line']}", slide_title=L["slides"][o["slide"]].get("title", ""), caption=o["caption"],
                         en=o["en"], limit_s=round(limit, 2), quiz_pause_after=qs or None, kn=""))
    json.dump(dict(video=B["base"], lesson_title=L.get("title", ""), lines=rows), open(f"in/{n}.json", "w"), ensure_ascii=False, indent=1)
    print(n, len(rows), "lines")
