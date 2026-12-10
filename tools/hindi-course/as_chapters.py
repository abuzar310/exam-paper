"""YouTube chapters for the Accounting Standards PYQ videos (Q.P. 54323), from each render's shots.json.

python3 as_chapters.py WORK_DIR    ->  tools/youtube/chapters.json (these 5 entries) and
                                       papers/accounting-standards-problems-animated/<file>.chapters.txt

Each chapter starts at a slide's offset. YouTube's rules are checked: the first at 0:00, at least 3, each >= 10 s.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
COURSE = os.path.join(ROOT, "papers", "accounting-standards-problems-animated")
CH = {
    "as-pyq-1": ("accounting-standards-1-inventory-revaluation-impairment", [
        (0, "Accounting Standards: today's 3 problems (Q.P. 54323)"), (1, "AS 2: what goes into the cost of inventory"),
        (2, "Q5: value of inventory per kg (AS 2, 5 marks)"), (3, "Pause and try: fixed overhead per kg"),
        (4, "Q6 Janatha Ltd: revaluation (AS 10, 5 marks)"), (5, "Pause and try: new depreciation"),
        (6, "Q7 S.S. Ltd: value in use and impairment (AS 28, 5 marks)"), (7, "Pause and try: present value"),
        (8, "Quick check: is there an impairment loss?"), (9, "Mistakes that lose marks"), (10, "Revision in one screen")]),
    "as-pyq-2": ("accounting-standards-2-employee-benefits", [
        (0, "Accounting Standards: Q8 and Q13 (Q.P. 54323)"), (1, "AS 15: plan assets"),
        (2, "Q8 Shri Ltd: actual return on plan assets (5 marks)"), (3, "Pause and try: actual return"),
        (4, "AS 15: the projected unit credit method"), (5, "Why each year has its own PV factor"),
        (6, "Q13 Sharath: gratuity by projected unit credit (10 marks)"), (7, "Pause and try: current service cost"),
        (8, "Quick check: interest cost"), (9, "Mistakes that lose marks"), (10, "Revision in one screen")]),
    "as-pyq-3": ("accounting-standards-3-revenue-construction-contracts", [
        (0, "Accounting Standards: Q9 and Q14 (Q.P. 54323)"), (1, "AS 9: when is it revenue?"),
        (2, "Q9 Meghana Ltd: revenue to recognise (5 marks)"), (3, "Pause and try: consignment and trade discount"),
        (5, "AS 7: construction contracts"), (6, "Profit contract or loss contract?"),
        (7, "Q14 Yodha Ltd: loss-making contract (10 marks)"), (8, "Pause and try: provision for foreseeable loss"),
        (9, "Quick check: stage of completion"), (10, "Mistakes that lose marks"), (11, "Revision in one screen")]),
    "as-pyq-4": ("accounting-standards-4-investments", [
        (0, "Accounting Standards: Q11 investments (Q.P. 54323)"), (1, "AS 13: the rules for this problem"),
        (2, "What is a bonus issue?"), (3, "Cum-bonus and ex-bonus prices"), (4, "Why two columns: nominal and cost"),
        (5, "Q11 Mr Jagan: investment account (10 marks)"), (6, "Pause and try: 5 quick questions"),
        (11, "Quick check: how many bonus shares?"), (12, "Mistakes that lose marks"), (13, "Revision in one screen")]),
    "as-pyq-5": ("accounting-standards-5-borrowing-costs", [
        (0, "Accounting Standards: Q12 borrowing costs (Q.P. 54323)"), (1, "AS 16: borrowing costs"),
        (2, "Why add interest to the building?"), (3, "Simple average or weighted average?"),
        (4, "Counting the months (to 31 March 2018)"), (5, "Q12 First Ltd: borrowing costs (10 marks)"),
        (6, "Pause and try: 5 quick questions"), (11, "Quick check: weighted amount"),
        (12, "Mistakes that lose marks"), (13, "Revision in one screen")]),
}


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
        assert "<" not in name and ">" not in name, name
    return fname, [[int(s), name] for s, (_, name) in zip(starts, ch)]


def main():
    work = sys.argv[1]
    chp = os.path.join(ROOT, "tools", "youtube", "chapters.json")
    allc = json.load(open(chp, encoding="utf-8"))
    for lid in CH:
        fname, ch = build(work, lid)
        allc[fname] = ch
        with open(os.path.join(COURSE, fname + ".chapters.txt"), "w", encoding="utf-8") as f:
            f.write("".join(f"{ts(s)} {name}\n" for s, name in ch))
        print(fname, len(ch), "chapters")
    json.dump(allc, open(chp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
