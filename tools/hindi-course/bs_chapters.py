"""YouTube chapters for the Business Statistics problem videos (his order, 8 Dec 2026), from each render's shots.json.

python3 bs_chapters.py WORK_DIR OUT_DIR   ->  OUT_DIR/<file>.chapters.txt for every finished video

Each chapter starts at a slide's offset. YouTube's rules are checked: the first at 0:00, at least 3, each >= 10 s.
Naming rule: the sample paper's questions are only ever "Extra practice question(s)".
"""
import json, os, sys

CH = {
    "bs-mean-median-mode": ("business-statistics-1-mean-median-mode", [
        (0, "Mean, median and mode: one table, 10 marks"), (2, "The 5 steps and 3 formulas"),
        (3, "Extra practice question 1: the table and the mean (10 marks)"), (5, "Extra practice question 1: median, mode and the trap"),
        (6, "Extra practice question 2: histogram and mode (5 marks)"), (9, "Previous year paper Q.P. 54322 Q10: mean, median, mode"),
        (10, "Quick check"), (11, "Traps that lose marks"), (12, "Recap in 15 seconds")]),
    "bs-sd-cv": ("business-statistics-2-standard-deviation-cv", [
        (0, "Standard deviation and CV: 10 marks"), (2, "The 5 steps and 3 formulas"),
        (3, "Extra practice question 1: SD of a simple series (5 marks)"), (5, "Extra practice question 2: SD and CV (10 marks)"),
        (6, "Extra practice question 3: range and its coefficient"), (9, "Previous year paper Q.P. 54322 Q11: SD and CV"),
        (10, "Previous year paper Q.P. 54322 Q4: quartile deviation"), (11, "Quick check: which is more consistent?"),
        (12, "Traps that lose marks"), (13, "Recap in 15 seconds")]),
    "bs-correlation": ("business-statistics-3-correlation-probable-error", [
        (0, "Karl Pearson's r and probable error: 10 marks"), (2, "The 5 steps and 3 formulas"), (3, "What r tells you"),
        (4, "Extra practice question: r and probable error (10 marks)"), (6, "Previous year paper Q.P. 54322 Q12: r and PE"),
        (8, "Quick check: is it significant?"), (9, "Traps that lose marks"), (10, "Recap in 15 seconds")]),
    "bs-regression": ("business-statistics-4-regression-equations", [
        (0, "Regression: predict x in 5 lines"), (2, "The 5 steps and 3 formulas"), (3, "The one-second rule: which equation?"),
        (4, "Extra practice question: estimate x when y = 50"), (6, "Previous year paper Q.P. 54322 Q7: from totals (5 marks)"),
        (8, "Previous year paper Q.P. 54322 Q13: two equations (10 marks)"), (9, "Quick check"), (10, "Traps that lose marks"),
        (11, "Recap in 15 seconds")]),
    "bs-gm-hm": ("business-statistics-5-gm-hm-logs", [
        (0, "GM and HM with log tables"), (2, "The 5 steps and 2 formulas"), (3, "How to read the log table"),
        (4, "Extra practice question: GM and HM (5 marks)"), (6, "Previous year paper Q.P. 54322 Q5: GM by logs"),
        (8, "Quick check"), (9, "Traps that lose marks"), (10, "Recap in 15 seconds")]),
    "bs-tables-diagrams": ("business-statistics-6-tables-diagrams", [
        (0, "Tables and diagrams: marks for drawing"), (2, "The 5 steps"), (3, "Extra practice question 1: tabulation (5 marks)"),
        (5, "Extra practice question 2: percentages (10 marks)"), (6, "Extra practice question 2: the percentage bar diagram"),
        (8, "Previous year paper Q.P. 54322 Q9: frequency distribution"), (10, "Previous year paper Q.P. 54322 Q8: sub-divided bars"),
        (11, "Previous year paper Q.P. 54322 Q6: blank table"), (12, "Quick check"), (13, "Traps that lose marks"),
        (14, "Recap in 15 seconds")]),
}
BANNED = ["ma'am", "maam", "teacher", "sample", "college paper", "december 2026"]


def ts(t):
    t = int(t)
    return f"{t // 60}:{t % 60:02d}"


def build(work, lid):
    fname, ch = CH[lid]
    shots = json.load(open(os.path.join(work, lid, "shots.json")))
    starts = [shots[i]["offset"] for i, _ in ch]
    end = shots[-1]["offset"] + shots[-1]["total"]
    assert ch[0][0] == 0 and len(ch) >= 3
    for k, (i, name) in enumerate(ch):
        nxt = starts[k + 1] if k + 1 < len(ch) else end
        assert nxt - starts[k] >= 10, (lid, name, nxt - starts[k])
        assert not any(b in name.lower() for b in BANNED), name
    return fname, "".join(f"{ts(s)} {name}\n" for s, (_, name) in zip(starts, ch))


if __name__ == "__main__":
    work, out = sys.argv[1], sys.argv[2]
    for lid in CH:
        if os.path.exists(os.path.join(work, lid, "shots.json")):
            fname, txt = build(work, lid)
            open(os.path.join(out, fname + ".chapters.txt"), "w").write(txt)
            print(fname, "\n" + txt)
