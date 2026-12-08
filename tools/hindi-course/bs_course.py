"""Fill papers/business-statistics-problems-animated/course.json (minutes from the mp4s; the quick revisions after the
full videos) and merge every <video>.chapters.txt there into tools/youtube/chapters.json. Re-run after each render."""
import json, os, re, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
C = os.path.join(ROOT, "papers", "business-statistics-problems-animated")
FULL = [("1-mean-median-mode", "Mean, median and mode: one table, three answers"),
        ("2-standard-deviation-cv", "Standard deviation and CV: which is more consistent"),
        ("3-correlation-probable-error", "Karl Pearson's correlation and probable error"),
        ("4-regression-equations", "Regression equations: estimate x or y"),
        ("5-gm-hm-logs", "Geometric and harmonic mean using log tables"),
        ("6-tables-diagrams", "Tables and diagrams: tabulation and bar diagrams")]
QUICK = ["Mean, Median and Mode in 2 Minutes: Quick Revision", "Standard Deviation and CV in 2 Minutes: Quick Revision",
         "Correlation and Probable Error in 2 Minutes: Quick Revision", "Regression Equations in 2 Minutes: Quick Revision",
         "GM and HM with Logs in 2 Minutes: Quick Revision", "Tables and Diagrams in 2 Minutes: Quick Revision"]


def minutes(f):
    p = os.path.join(C, f)
    if not os.path.exists(p):
        return None
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    return round(d / 60, 1)


c = json.load(open(os.path.join(C, "course.json")))
lessons = [dict(title=t, file=f"videos/business-statistics-{n}.mp4") for n, t in FULL]
lessons += [dict(title=t, file=f"videos/business-statistics-{n}-quick-revision.mp4") for (n, _), t in zip(FULL, QUICK)]
for l in lessons:
    l["minutes"] = minutes(l["file"])
c["lessons"] = lessons
json.dump(c, open(os.path.join(C, "course.json"), "w"), ensure_ascii=False, indent=2)
open(os.path.join(C, "course.json"), "a").write("\n")
chp = os.path.join(ROOT, "tools", "youtube", "chapters.json")
ch = json.load(open(chp, encoding="utf-8"))
for fn in sorted(os.listdir(os.path.join(C, "videos"))):
    if fn.endswith(".chapters.txt"):
        rows = []
        for line in open(os.path.join(C, "videos", fn), encoding="utf-8"):
            m = re.match(r"(\d+):(\d\d) (.+)", line.strip())
            if m:
                rows.append([int(m.group(1)) * 60 + int(m.group(2)), m.group(3)])
        ch[fn[:-len(".chapters.txt")]] = rows
json.dump(ch, open(chp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print([(l["file"].split("/")[-1], l["minutes"]) for l in lessons])
