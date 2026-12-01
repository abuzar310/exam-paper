"""Builds manifest.json (what upload.py uploads) from the courses' course.json files.

python3 tools/youtube/make_manifest.py            -> tools/youtube/manifest.json

One playlist per course, the lessons in course order. Titles stay under YouTube's 100 characters.
"""
import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SITE = "https://bcom3.vercel.app/"
SIGN = "Made by Abuzar"

# course folder -> playlist title, video language, title suffix, tags, and a searchable English name per lesson
COURSES = {
    "papers/hindi-plays-animated": dict(
        playlist="B.Com 3rd Sem Hindi — All 6 Plays (एकांकी कुंज) Explained, Animated", lang="hi",
        suffix="Full Story Animated | B.Com 3rd Sem Hindi",
        tags=["B.Com 3rd semester Hindi", "Ekanki Kunj", "एकांकी कुंज", "Hindi ekanki", "Hindi play summary"],
        names=["Do Kalakar", "Rajrani Sita", "Shivaji ka Saccha Swaroop", "Sukhi Dali", "Ek Din", "Maa"],
        roman=["Do Kalakar", "Rajrani Sita", "Shivaji", "Sukhi Dali", "Ek Din", "Maa"]),
    "papers/hindi-essays-animated": dict(
        playlist="B.Com 3rd Sem Hindi — Essays (निबन्ध) & Translation (अनुवाद), Animated", lang="hi",
        suffix="Animated | B.Com 3rd Sem Hindi",
        tags=["B.Com 3rd semester Hindi", "Hindi nibandh", "निबन्ध", "Hindi essay", "anuvad"],
        names=["Bank essay in Hindi", "Kar (Tax) essay in Hindi", "Bima (Insurance) essay in Hindi",
               "Kutir tatha Laghu Udyog essay", "Nai Shiksha Niti 2020 essay", "Anuvad (Translation)"],
        roman=["Bank Essay", None, None, "Cottage & Small Industries", "New Education Policy", None]),
    "papers/english-animated": dict(
        playlist="B.Com 3rd Sem English — Stories, Business Letters & Commercial Terms, Animated", lang="en",
        suffix="Explained | B.Com 3rd Sem English",
        tags=["B.Com 3rd semester English", "business English", "business letters", "commercial terms"],
        names=["The Overcoat summary", "Kirubunkal summary", "On the Way to Goregaon summary",
               "enquiry and quotation letters", "order, complaint and circular letters", "commercial terms"]),
    "papers/hindi-study-guide": dict(
        playlist="B.Com 3rd Sem Hindi — Quick Revision (short lessons)", lang="hi",
        suffix="Hindi Quick Revision | B.Com 3rd Sem",
        tags=["B.Com 3rd semester Hindi", "Hindi revision", "Hindi exam tips"], names=None),
}


def title_for(lesson, cfg, i):
    base = lesson["title"]
    roman = (cfg.get("roman") or [None] * 99)[i]
    if roman:                                   # "दो कलाकार — वर्मा" -> "दो कलाकार (Do Kalakar) — वर्मा"
        head, _, rest = base.partition(" — ")
        base = f"{head} ({roman})" + (f" — {rest}" if rest else "")
    for t in (f"{base} | {cfg['suffix']}", f"{base} | B.Com 3rd Sem", base):
        if len(t) <= 100:
            return t
    return base[:99] + "…"


def main():
    out = {"playlists": []}
    for folder, cfg in COURSES.items():
        c = json.load(open(os.path.join(ROOT, folder, "course.json"), encoding="utf-8"))
        n = len(c["lessons"])
        pl = {"id": c["id"], "title": cfg["playlist"][:150],
              "description": f"{c['about']}\n\nNotes, solved papers and all video lessons: {SITE}\n\n{SIGN}", "videos": []}
        for i, l in enumerate(c["lessons"]):
            tags = list(cfg["tags"]) + ([cfg["names"][i]] if cfg["names"] else [])
            pl["videos"].append({
                "file": f"{folder}/{l['file']}",
                "title": title_for(l, cfg, i),
                "description": (f"{l['title']}\nLesson {i + 1} of {n} — {c['name']}\n\n{c['about']}\n\n"
                                f"Notes, solved papers and all video lessons: {SITE}\n\n{SIGN}"),
                "tags": tags, "lang": cfg["lang"]})
        out["playlists"].append(pl)
    p = os.path.join(os.path.dirname(__file__), "manifest.json")
    json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"wrote {p}: {sum(len(x['videos']) for x in out['playlists'])} videos in {len(out['playlists'])} playlists")


if __name__ == "__main__":
    main()
