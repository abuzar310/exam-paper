# Corporate Accounting, problem video 1 of 6: Underwriting, the liability of underwriters (his request, 5 Dec 2026:
# problems only, every question explained step by step, simple English).
# Problems from papers/corporate-accounting-predicted-questions: Q58 Arun Ltd [Dec 2025, 5 marks], Q82 [predicted],
# Q90 Surya Ltd [Dec 2025, 10 marks], Q98 [predicted]. Method from notes/corporate-accounting/underwriting-of-shares.md
# (gross liability, less marked, less unmarked in the gross ratio, surplus to the others, net liability) and, for firm
# underwriting, the treatment used in the solved answer sheets (firm shares credited to the underwriter concerned,
# then added back). Every number on screen is computed below by solve(), and checked against the answer sheets.
# Voice: Sarvam "shreya", pace 1.05 (as the English letters video).
from fractions import Fraction

BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY = "#2c5d9e", "#1f7a5a", "#c0392b", "#b9772e", "#7b4bb3", "#0f7c8a", "#5a6577"


def ind(n):
    """Indian digit grouping: 100000 -> 1,00,000; negative numbers in brackets."""
    if n < 0:
        return f"({ind(-n)})"
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


def say_n(n):
    """A number the way an Indian teacher says it: 1,00,000 -> 'one lakh'; 22,500 -> 'twenty-two thousand five hundred'."""
    ones = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
    tens = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()

    def two(x):
        return ones[x] if x < 20 else tens[x // 10] + ("" if x % 10 == 0 else "-" + ones[x % 10])

    def three(x):
        h, r = divmod(x, 100)
        return " ".join(p for p in [ones[h] + " hundred" if h else "", two(r) if r else ""] if p)

    n = int(n)
    if n == 0:
        return "zero"
    out = []
    lakh, n = divmod(n, 100000)
    th, n = divmod(n, 1000)
    if lakh:
        out.append(two(lakh) + " lakh")
    if th:
        out.append(two(th) + " thousand")
    if n:
        out.append(three(n))
    return " ".join(out)


def ratio_text(vals):
    """Smallest whole-number ratio: [100000, 60000, 40000] -> '5 : 3 : 2'."""
    from math import gcd
    from functools import reduce
    g = reduce(gcd, vals)
    return " : ".join(str(v // g) for v in vals)


def solve(issue, pct, marked, apps, firm=None):
    """Liability of underwriters. pct: shares of the issue in %, or absolute shares; marked/firm: shares per underwriter;
    apps: total applications received (including the firm shares, if any). Returns every figure of the statement."""
    names = list(pct)
    gross = {k: (issue * pct[k] // 100 if sum(pct.values()) == 100 else pct[k]) for k in names}
    assert sum(gross.values()) == issue
    firm = firm or {k: 0 for k in names}
    unmarked = apps - sum(marked.values()) - sum(firm.values())
    tot_g = sum(gross.values())
    share = {k: Fraction(unmarked * gross[k], tot_g) for k in names}
    assert all(v.denominator == 1 for v in share.values())
    share = {k: int(v) for k, v in share.items()}
    bal = {k: gross[k] - marked[k] - firm[k] - share[k] for k in names}
    surplus = {k: 0 for k in names}
    neg = [k for k in names if bal[k] < 0]
    for k in neg:  # a surplus goes to the others in the ratio of their gross liability
        others = [o for o in names if o not in neg]
        base = sum(gross[o] for o in others)
        for o in others:
            f = Fraction(-bal[k] * gross[o], base)
            assert f.denominator == 1
            surplus[o] -= int(f)
        surplus[k] += -bal[k]
    net = {k: bal[k] + surplus[k] for k in names}
    assert all(v >= 0 for v in net.values())
    assert sum(net.values()) == issue - apps, "net liability must equal the shortfall"
    total = {k: net[k] + firm[k] for k in names}
    return dict(names=names, gross=gross, marked=marked, firm=firm, unmarked=unmarked, share=share, bal=bal,
                surplus=surplus, neg=neg, net=net, total=total, shortfall=issue - apps, issue=issue, apps=apps,
                ratio=ratio_text([gross[k] for k in names]))


def row(label, vals, **kw):
    return dict(t=" ¦ ".join([label] + [ind(v) if not isinstance(v, str) else v for v in vals]), **kw)


# ----------------------------------------------------------------------------------------------- the four problems
P1 = solve(20000, dict(X=50, Y=30, Z=20), dict(X=4500, Y=3000, Z=2500), 16000)
P2 = solve(30000, dict(X=50, Y=30, Z=20), dict(X=7000, Y=5000, Z=3000), 24000)
P3 = solve(200000, dict(A=100000, B=60000, C=40000), dict(A=70000, B=28000, C=32000), 180000, dict(A=20000, B=10000, C=10000))
P4 = solve(100000, dict(A=40, B=35, C=25), dict(A=25000, B=22000, C=13000), 85000, dict(A=10000, B=5000, C=5000))
# the answer sheets (papers/corporate-accounting-predicted-questions) give the same results
assert P1["net"] == dict(X=2500, Y=1200, Z=300)
assert P2["net"] == dict(X=3500, Y=1300, Z=1200)
assert P3["net"] == dict(A=2500, B=17500, C=0) and P3["total"] == dict(A=22500, B=27500, C=10000)
assert P4["total"] == dict(A=13000, B=11250, C=10750)


def sheet(q, lines, label, h=500):
    return dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=h, rh=33, size=20, lines=lines)


def qcard(title, body, src, color):
    return [dict(id="q", kind="card", title=title, body=body, x=215, y=215, w=370, color=color),
            dict(id="src", kind="text", t=src, x=215, y=440, w=360, size=19, color=GREY)]


def worked(title, section, cards, lines, label, steps):
    """steps: [(first line, last line or None, say, en, mark?)]; lines are written as they are spoken."""
    beats, last = [], None
    for i, (a, b, say, en, mark) in enumerate(steps):
        do = []
        if last:
            do.append(("unmark", "sh", last[0], last[1]))
            last = None
        if a is not None:
            do.append(("write", "sh", a, b if b is not None else a))
        if mark:
            m = mark if isinstance(mark, tuple) else (a, b if b is not None else a)
            do.append(("mark", "sh", m[0], m[1]))
            last = m
        beats.append(dict(do=do, say=say, en=en))
    beats[0]["do"] = [("in", "q", "left"), ("in", "src", "up"), ("in", "sh", "up")] + beats[0]["do"]
    return dict(kind="scene", title=title, section=section, theme="paper", els=cards + [lines], beats=beats)


def quiz(title, section, q, ans, say_q, en_q, say_a, en_a, secs=6):
    return dict(kind="scene", title=title, section=section, theme="night",
                els=[dict(id="qz", kind="quiz", t=q, ans=ans, x=640, y=250)],
                beats=[dict(do=[("quiz", "qz", secs)], say=say_q, en=en_q),
                       dict(do=[("reveal", "qz")], say=say_a, en=en_a)])


# ---------------------------------------------------------------- problem 1: Arun Ltd (Dec 2025, 5 marks)
p = P1
L1 = [
    dict(t="Working notes", b=True, a="u"),
    f"1. Gross liability (issue × agreed %):",
    dict(t=f"X = 20,000 × 50% = {ind(p['gross']['X'])}", a="i"),
    dict(t=f"Y = 20,000 × 30% = {ind(p['gross']['Y'])};  Z = 20,000 × 20% = {ind(p['gross']['Z'])}", a="i"),
    f"2. Unmarked = Total applications − Marked",
    dict(t=f"= 16,000 − (4,500 + 3,000 + 2,500) = 16,000 − 10,000 = {ind(p['unmarked'])}", a="i"),
    dict(t=f"Shared in gross ratio {p['ratio']}: X {ind(p['share']['X'])}, Y {ind(p['share']['Y'])}, Z {ind(p['share']['Z'])}", a="i"),
    dict(t="Statement of liability of underwriters (in shares)", b=True, a="c"),
    row("Particulars", ["X", "Y", "Z"], b=True),
    row("Gross liability", [p["gross"][k] for k in "XYZ"]),
    row("Less: Marked", [p["marked"][k] for k in "XYZ"]),
    row("Balance", [p["gross"][k] - p["marked"][k] for k in "XYZ"]),
    row(f"Less: Unmarked ({p['ratio'].replace(' ', '')})", [p["share"][k] for k in "XYZ"]),
    row("Net liability", [p["net"][k] for k in "XYZ"], a="tot", b=True),
    f"Check: {ind(p['net']['X'])} + {ind(p['net']['Y'])} + {ind(p['net']['Z'])} = {ind(p['shortfall'])} = 20,000 − 16,000 ✓",
    dict(t=f"Ans: X {ind(p['net']['X'])}, Y {ind(p['net']['Y'])}, Z {ind(p['net']['Z'])} shares", a="box", b=True),
]
S1 = [
    (None, None, "Here is the question from your December 2025 paper. Arun Limited issued twenty thousand shares. X underwrote fifty percent, Y thirty percent, and Z twenty percent. Sixteen thousand shares were applied for, and some applications carry the stamps of X, Y and Z. Read it once with me, and note three things: the issue, the ratio, and the marked applications.",
     "Arun Ltd: issue 20,000; X 50%, Y 30%, Z 20%; applications 16,000.", None),
    (0, 3, "Step one, gross liability. Each underwriter promised a share of the whole issue, so multiply the issue by his percentage. X: twenty thousand into fifty percent is ten thousand. Y: six thousand. Z: four thousand. Add them up: twenty thousand, the full issue. Always check this.",
     "Gross liability = issue × %: X 10,000, Y 6,000, Z 4,000.", (2, 3)),
    (4, 5, "Step two, the unmarked applications. Total applications are sixteen thousand. The marked ones add up to four thousand five hundred, plus three thousand, plus two thousand five hundred, which is ten thousand. So sixteen thousand minus ten thousand leaves six thousand applications with no stamp.",
     "Unmarked = 16,000 − 10,000 = 6,000.", (5, 5)),
    (6, 6, "Who gets credit for the unmarked six thousand? Nobody brought them, so all three share them, in the gross liability ratio. Ten thousand, six thousand, four thousand is five is to three is to two. Six thousand in five tenths is three thousand for X. Three tenths is one thousand eight hundred for Y. Two tenths is one thousand two hundred for Z.",
     "Share unmarked in 5 : 3 : 2 → 3,000 / 1,800 / 1,200.", (6, 6)),
    (7, 8, "Now the statement, the part that carries the marks. Write the heading, statement of liability of underwriters, in shares. Then a column for each underwriter: X, Y and Z.",
     "The statement: one column per underwriter.", None),
    (9, 9, "First row, gross liability: ten thousand, six thousand, four thousand.", "Row 1: gross liability.", (9, 9)),
    (10, 11, "Less the marked applications. Each underwriter gets credit only for his own stamp: four thousand five hundred for X, three thousand for Y, two thousand five hundred for Z. That leaves a balance of five thousand five hundred, three thousand, and one thousand five hundred.",
     "Less marked: each one's own stamp only.", (10, 11)),
    (12, 12, "Less the unmarked share we worked out: three thousand, one thousand eight hundred, one thousand two hundred.",
     "Less unmarked share in 5 : 3 : 2.", (12, 12)),
    (13, 13, "And the balance is the net liability: X two thousand five hundred, Y one thousand two hundred, Z three hundred shares. These are the shares each underwriter must buy himself.",
     "Net liability: X 2,500, Y 1,200, Z 300.", (13, 13)),
    (14, 15, "Never skip this last check. The net liabilities add up to four thousand, and the public left exactly four thousand shares unsold: twenty thousand minus sixteen thousand. They match, so the answer is right. Box the answer, and these five marks are yours.",
     "Check: 4,000 = 20,000 − 16,000. Box the answer.", (15, 15)),
]

# ---------------------------------------------------------------- problem 2: Q82 (predicted, 5 marks)
p = P2
L2 = [
    dict(t="Working notes", b=True, a="u"),
    dict(t=f"1. Gross: X 30,000 × 50% = {ind(p['gross']['X'])}; Y {ind(p['gross']['Y'])}; Z {ind(p['gross']['Z'])}", a=""),
    f"2. Unmarked = 24,000 − (7,000 + 5,000 + 3,000) = {ind(p['unmarked'])}",
    dict(t=f"In {p['ratio']}: X {ind(p['share']['X'])}, Y {ind(p['share']['Y'])}, Z {ind(p['share']['Z'])}", a="i"),
    dict(t="Statement of liability of underwriters (in shares)", b=True, a="c"),
    row("Particulars", ["X", "Y", "Z"], b=True),
    row("Gross liability", [p["gross"][k] for k in "XYZ"]),
    row("Less: Marked", [p["marked"][k] for k in "XYZ"]),
    row("Balance", [p["gross"][k] - p["marked"][k] for k in "XYZ"]),
    row(f"Less: Unmarked ({p['ratio'].replace(' ', '')})", [p["share"][k] for k in "XYZ"]),
    row("Net liability", [p["net"][k] for k in "XYZ"], a="tot", b=True),
    f"Check: {ind(sum(p['net'].values()))} = 30,000 − 24,000 ✓",
    dict(t=f"Ans: X {ind(p['net']['X'])}, Y {ind(p['net']['Y'])}, Z {ind(p['net']['Z'])} shares", a="box", b=True),
]
S2 = [
    (None, None, "The same type, with new numbers. Thirty thousand shares, the same ratio fifty, thirty, twenty, and twenty-four thousand applications. Let's go faster this time.",
     "Q82: issue 30,000; applications 24,000.", None),
    (0, 1, "Gross liability: fifteen thousand, nine thousand, six thousand.", "Gross: 15,000 / 9,000 / 6,000.", (1, 1)),
    (2, 3, "Marked applications add up to fifteen thousand, so the unmarked are twenty-four thousand minus fifteen thousand, nine thousand. In five is to three is to two: four thousand five hundred, two thousand seven hundred, one thousand eight hundred.",
     "Unmarked 9,000 → 4,500 / 2,700 / 1,800.", (2, 3)),
    (4, 9, "Now the statement: gross liability, less marked, less the unmarked share.",
     "Gross − marked − unmarked share.", None),
    (10, 10, "Net liability: X three thousand five hundred, Y one thousand three hundred, Z one thousand two hundred.",
     "Net: X 3,500, Y 1,300, Z 1,200.", (10, 10)),
    (11, 12, "Check: they add up to six thousand, and thirty thousand minus twenty-four thousand is six thousand. Correct!",
     "Check: 6,000 = 30,000 − 24,000. ✓", (12, 12)),
]

# ---------------------------------------------------------------- problem 3: Surya Ltd (Dec 2025, 10 marks)
p = P3
AB = "ABC"
L3 = [
    dict(t="Working notes", b=True, a="u"),
    f"1. Gross liability = shares underwritten: A 1,00,000; B 60,000; C 40,000",
    dict(t=f"Ratio 1,00,000 : 60,000 : 40,000 = {p['ratio']}", a="i"),
    f"2. Marked = 70,000 + 28,000 + 32,000 = 1,30,000",
    dict(t="Firm = 20,000 + 10,000 + 10,000 = 40,000", a="i"),
    f"3. Unmarked = 1,80,000 − 1,30,000 − 40,000 = {ind(p['unmarked'])}",
    dict(t=f"In {p['ratio']}: A {ind(p['share']['A'])}, B {ind(p['share']['B'])}, C {ind(p['share']['C'])}", a="i"),
    dict(t="Statement of liability of underwriters (in shares)", b=True, a="c"),
    row("Particulars", list(AB), b=True),
    row("Gross liability", [p["gross"][k] for k in AB]),
    row("Less: Marked", [p["marked"][k] for k in AB]),
    row("Less: Firm underwriting", [p["firm"][k] for k in AB]),
    row(f"Less: Unmarked ({p['ratio'].replace(' ', '')})", [p["share"][k] for k in AB]),
    row("Balance", [p["bal"][k] for k in AB]),
    row("Less: C's surplus (5:3)", [-p["surplus"]["A"], -p["surplus"]["B"], f"+{ind(p['surplus']['C'])}"]),
    row("Net liability", [p["net"][k] if p["net"][k] else "Nil" for k in AB], b=True),
    row("Add: Firm underwriting", [p["firm"][k] for k in AB]),
    row("Total liability", [p["total"][k] for k in AB], a="tot", b=True),
    f"Check: net {ind(p['net']['A'])} + {ind(p['net']['B'])} = {ind(p['shortfall'])} = 2,00,000 − 1,80,000 ✓",
    dict(t=f"Ans: A {ind(p['total']['A'])}, B {ind(p['total']['B'])}, C {ind(p['total']['C'])} shares", a="box", b=True),
]
S3 = [
    (None, None, "Now the ten-mark question from December 2025: Surya Limited. Two lakh shares, underwritten by A one lakh, B sixty thousand, C forty thousand. And there is something new: firm underwriting. A firmly took twenty thousand shares, B ten thousand, C ten thousand. One lakh eighty thousand applications came in, including the firm shares, and the marked ones are seventy thousand, twenty-eight thousand, and thirty-two thousand.",
     "Surya Ltd: 2,00,000 shares; firm underwriting; applications 1,80,000.", None),
    (0, 2, "Here the gross liability is given directly in shares: one lakh, sixty thousand, forty thousand. Their ratio is five is to three is to two. We will need this ratio twice.",
     "Gross is given: 1,00,000 / 60,000 / 40,000 → 5 : 3 : 2.", (2, 2)),
    (3, 4, "Add the marked applications: one lakh thirty thousand. Add the firm shares: forty thousand. Why do firm shares matter? The question says the one lakh eighty thousand applications include them. They are the underwriters' own applications, so they are not unmarked.",
     "Marked 1,30,000; firm 40,000 (inside the 1,80,000).", (3, 4)),
    (5, 6, "So the unmarked applications are one lakh eighty thousand, minus one lakh thirty thousand, minus forty thousand, which is only ten thousand. In five is to three is to two: five thousand, three thousand, two thousand.",
     "Unmarked = 10,000 → 5,000 / 3,000 / 2,000.", (5, 6)),
    (7, 9, "Now the statement. Columns A, B and C, and gross liability first.", "Statement: start with gross liability.", (9, 9)),
    (10, 11, "Less marked, each one's own stamp. Then less firm underwriting: the firm shares are treated like his own marked applications, so each underwriter gets credit for his own firm shares.",
     "Less marked; less firm (each one's own, like marked).", (11, 11)),
    (12, 13, "Less the unmarked share, and look at the balance: A five thousand, B nineteen thousand, and C, minus four thousand! C's applications are more than his liability. That extra four thousand is called a surplus.",
     "Balance: C is minus 4,000 → a surplus.", (13, 13)),
    (14, 14, "An underwriter can never have a minus liability. So C's surplus of four thousand is given to the others, A and B, in their gross ratio, five is to three. A gets two thousand five hundred, B gets one thousand five hundred, and C comes back to zero.",
     "C's surplus 4,000 to A and B in 5 : 3 → 2,500 and 1,500.", (14, 14)),
    (15, 15, "Net liability: A two thousand five hundred, B seventeen thousand five hundred, C nil.", "Net: A 2,500, B 17,500, C nil.", (15, 15)),
    (16, 17, "Last step. The firm shares were taken out earlier like marked applications, but they are also the underwriter's own promise. So add them back. Total liability: A twenty-two thousand five hundred, B twenty-seven thousand five hundred, C ten thousand shares.",
     "Add back firm: total A 22,500, B 27,500, C 10,000.", (17, 17)),
    (18, 19, "And the check: the net liabilities, two thousand five hundred plus seventeen thousand five hundred, are twenty thousand, exactly the shortfall, two lakh minus one lakh eighty thousand. Box the answer. Ten marks!",
     "Check: 20,000 = shortfall. Box the answer.", (19, 19)),
]

# ---------------------------------------------------------------- problem 4: Q98 (predicted, 10 marks)
p = P4
L4 = [
    dict(t="Working notes", b=True, a="u"),
    f"1. Gross: A 40% = {ind(p['gross']['A'])}; B 35% = {ind(p['gross']['B'])}; C 25% = {ind(p['gross']['C'])}",
    f"2. Unmarked = 85,000 − 60,000 (marked) − 20,000 (firm) = {ind(p['unmarked'])}",
    dict(t=f"In 40:35:25 = {p['ratio']}: A {ind(p['share']['A'])}, B {ind(p['share']['B'])}, C {ind(p['share']['C'])}", a="i"),
    dict(t="Statement of liability of underwriters (in shares)", b=True, a="c"),
    row("Particulars", list(AB), b=True),
    row("Gross liability", [p["gross"][k] for k in AB]),
    row("Less: Marked", [p["marked"][k] for k in AB]),
    row("Less: Firm underwriting", [p["firm"][k] for k in AB]),
    row(f"Less: Unmarked ({p['ratio'].replace(' ', '')})", [p["share"][k] for k in AB]),
    row("Net liability", [p["net"][k] for k in AB], b=True),
    row("Add: Firm underwriting", [p["firm"][k] for k in AB]),
    row("Total liability", [p["total"][k] for k in AB], a="tot", b=True),
    f"Check: net {ind(sum(p['net'].values()))} = 1,00,000 − 85,000 ✓",
    dict(t=f"Ans: A {ind(p['total']['A'])}, B {ind(p['total']['B'])}, C {ind(p['total']['C'])} shares", a="box", b=True),
]
S4 = [
    (None, None, "One more ten-marker with firm underwriting. One lakh shares, A forty percent, B thirty-five, C twenty-five. Firm underwriting: ten thousand, five thousand, five thousand. Eighty-five thousand applications, including the firm ones.",
     "Q98: 1,00,000 shares; firm 10,000 / 5,000 / 5,000; applications 85,000.", None),
    (0, 1, "Gross liability: forty thousand, thirty-five thousand, twenty-five thousand.", "Gross: 40,000 / 35,000 / 25,000.", (1, 1)),
    (2, 3, "Unmarked: eighty-five thousand, minus sixty thousand marked, minus twenty thousand firm, is five thousand. The ratio forty, thirty-five, twenty-five becomes eight is to seven is to five. So two thousand, one thousand seven hundred fifty, one thousand two hundred fifty.",
     "Unmarked 5,000 in 8 : 7 : 5 → 2,000 / 1,750 / 1,250.", (2, 3)),
    (4, 9, "The statement: gross, less marked, less firm, less the unmarked share.", "Gross − marked − firm − unmarked.", None),
    (10, 10, "Net liability: three thousand, six thousand two hundred fifty, five thousand seven hundred fifty. All positive, so there is no surplus this time.",
     "Net: 3,000 / 6,250 / 5,750. No surplus.", (10, 10)),
    (11, 12, "Add back the firm shares. Total liability: A thirteen thousand, B eleven thousand two hundred fifty, C ten thousand seven hundred fifty.",
     "Total: A 13,000, B 11,250, C 10,750.", (12, 12)),
    (13, 14, "Check: the net liabilities make fifteen thousand, and one lakh minus eighty-five thousand is fifteen thousand. Done!",
     "Check: 15,000 = 1,00,000 − 85,000. ✓", (14, 14)),
]

# ------------------------------------------------------------------------------------------------- the lesson
LESSONS = [dict(n=1, id="ca-underwriting", file="corporate-accounting-1-underwriting",
                title="Corporate Accounting · Underwriting: Liability of Underwriters",
                map=["Idea", "Method", "Arun Ltd", "Try it", "Surya Ltd", "Try it", "Mistakes"],
                lang="en-IN", pace=1.05, speaker="shreya", temperature=0.8, slides=[
 dict(kind="scene", title="Underwriting problems: 5 and 10 marks", section="Idea", theme="sky", els=[
   dict(id="hd", kind="head", t="Liability of Underwriters", x=640, y=80, size=50),
   dict(id="c1", kind="card", title="5 marks", body="Arun Ltd · marked + unmarked<br>(December 2025 paper)", x=420, y=250, w=380, color=BLUE),
   dict(id="c2", kind="card", title="10 marks", body="Surya Ltd · with firm underwriting<br>(December 2025 paper)", x=860, y=250, w=380, color=RED),
   dict(id="t1", kind="text", t="One method solves both. Learn it once.", x=640, y=430, w=900, size=30, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")],
        say="Hello friends! Welcome to Corporate Accounting problems. In this video we solve every underwriting problem, step by step, the way you write it in the exam.",
        en="Corporate Accounting: underwriting problems, step by step."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop")],
        say="Your December 2025 paper asked underwriting twice: a five-mark problem, Arun Limited, and a ten-mark problem, Surya Limited, with firm underwriting. That is fifteen marks from one chapter!",
        en="December 2025: Arun Ltd for 5 marks and Surya Ltd for 10 marks."),
   dict(do=[("in", "t1", "up"), ("key", "One method")],
        say="The good news: one method solves both. Learn it once, and every underwriting problem becomes easy.",
        en="One method solves both."),
  ]),
 dict(kind="scene", title="What is underwriting?", section="Idea", theme="gold", els=[
   dict(id="co", kind="icon", t="🏢", x=200, y=170),
   dict(id="col", kind="text", t="Company issues<br>20,000 shares", x=200, y=290, w=300, size=26),
   dict(id="pub", kind="icon", t="👥", x=640, y=170),
   dict(id="pubn", kind="count", x=640, y=290, size=48, color=BLUE),
   dict(id="publ", kind="text", t="the public applies", x=640, y=350, w=300, size=22, color=GREY),
   dict(id="uw", kind="icon", t="🤝", x=1080, y=170),
   dict(id="uwn", kind="count", x=1080, y=290, size=48, color=RED),
   dict(id="uwl", kind="text", t="underwriters must buy", x=1080, y=350, w=320, size=22, color=GREY),
   dict(id="def", kind="card", title="Underwriting", body="A promise to buy the shares that the public does not buy.", x=640, y=470, w=700, color=GOLD),
  ], beats=[
   dict(do=[("in", "co", "pop"), ("in", "col", "up")],
        say="First, the idea. A company issues twenty thousand shares to the public. But what if people do not buy them all? The company would not get its money.",
        en="A company issues 20,000 shares. What if the public doesn't buy them all?"),
   dict(do=[("in", "uw", "pop"), ("in", "def", "up")],
        say="So, before the issue, the company makes an agreement with underwriters. They promise: whatever the public does not buy, we will buy. That promise is underwriting.",
        en="Underwriting: a promise to buy what the public does not buy."),
   dict(do=[("in", "pub", "pop"), ("in", "pubn", "pop"), ("count", "pubn", 0, 16000), ("in", "publ", "up"), ("arrow", "co", "pub")],
        say="Now the public applies for sixteen thousand shares.",
        en="The public applies for 16,000 shares."),
   dict(do=[("in", "uwn", "pop"), ("count", "uwn", 0, 4000), ("in", "uwl", "up"), ("arrow", "pub", "uw", "shortfall")],
        say="Four thousand shares are left. That shortfall is what the underwriters must buy. Our whole job in a problem is to find how many of these four thousand each underwriter takes. That is his liability.",
        en="The 4,000 left over is the underwriters' liability."),
  ]),
 dict(kind="points", title="Five words you must know", section="Method", lines=[
   "• **Gross liability:** what each underwriter promised = issue × his %",
   "• **Marked applications:** carry an underwriter's stamp → credit to him alone",
   "• **Unmarked applications:** no stamp → shared by all, in the gross liability ratio",
   "• **Surplus:** an underwriter's balance goes minus → give it to the others in their gross ratio",
   "• **Firm underwriting:** shares he takes for sure → credit to him like marked, then add back"],
  beats=[
   dict(show=0, say="Five words, and you understand every problem. One, gross liability: the share of the issue each underwriter promised. It is the issue multiplied by his percentage.",
        en="Gross liability = issue × his percentage."),
   dict(show=1, say="Two, marked applications. When an underwriter brings in an applicant, the form carries his stamp. That credit goes to him alone.",
        en="Marked: carries his stamp, credit to him alone."),
   dict(show=2, say="Three, unmarked applications. No stamp, so nobody brought them. All the underwriters share them, in the ratio of gross liability.",
        en="Unmarked: no stamp, shared in the gross ratio."),
   dict(show=3, say="Four, surplus. If an underwriter's applications are more than his promise, his balance goes minus. That surplus is given to the others in their gross ratio.",
        en="Surplus: a minus balance, given to the others."),
   dict(show=4, say="And five, firm underwriting: shares an underwriter agrees to take no matter what. They are credited to him like marked applications, and added back at the end.",
        en="Firm: credited like marked, then added back."),
  ]),
 dict(kind="scene", title="The method: 5 steps + 1 check", section="Method", theme="sky", els=[
   dict(id="s1", kind="card", title="1 · Gross liability", body="Issue × each one's %", x=240, y=130, w=360, color=BLUE),
   dict(id="s2", kind="card", title="2 · Less marked", body="Each one's own stamp", x=640, y=130, w=360, color=BLUE),
   dict(id="s3", kind="card", title="3 · Less unmarked", body="Total − marked (− firm),<br>shared in gross ratio", x=1040, y=130, w=360, color=BLUE),
   dict(id="s4", kind="card", title="4 · Surplus?", body="Minus balance → to the others<br>in their gross ratio", x=440, y=320, w=380, color=RED),
   dict(id="s5", kind="card", title="5 · Net liability", body="(+ firm shares = total)", x=840, y=320, w=380, color=GREEN),
   dict(id="ck", kind="pill", t="✓ Check: total net = issue − applications", x=640, y=470, color=GOLD),
  ], beats=[
   dict(do=[("in", "s1", "pop"), ("in", "s2", "pop"), ("in", "s3", "pop")],
        say="Here is the method, the same as your notes. Step one, gross liability. Step two, less marked applications. Step three, less each one's share of the unmarked applications.",
        en="Gross → less marked → less unmarked share."),
   dict(do=[("in", "s4", "pop"), ("in", "s5", "pop")],
        say="Step four, if anyone's balance is minus, share his surplus among the others. Step five, what is left is the net liability. With firm underwriting, add the firm shares to get the total.",
        en="Surplus to the others → net liability (+ firm = total)."),
   dict(do=[("in", "ck", "up"), ("key", "Check every time")],
        say="And one check that catches every mistake: the total of the net liabilities must equal the shortfall, the issue minus the applications. If it matches, your answer is right.",
        en="Check: total net liability = issue − applications."),
  ]),
 worked("Problem 1 · Arun Ltd (Dec 2025, 5 marks)", "Arun Ltd",
        qcard("Q. Arun Ltd", "Issued 20,000 shares. Underwritten: X 50%, Y 30%, Z 20%. Applications 16,000; stamped: X 4,500, Y 3,000, Z 2,500. Find each underwriter's liability.",
              "December 2025 paper · 5 marks", BLUE),
        sheet("58", L1, "Answer sheet · Arun Ltd"), "", S1),
 quiz("Pause and try: Problem 2", "Try it",
      "Issue 30,000 · X 50%, Y 30%, Z 20% · Applications 24,000 · Stamped: X 7,000, Y 5,000, Z 3,000.<br>What is X's net liability?",
      "X = 3,500 shares",
      "Your turn! Pause the video and try this one in your notebook. Thirty thousand shares, the same ratio, twenty-four thousand applications. What is X's net liability?",
      "Pause and solve: X's net liability?",
      "X's net liability is three thousand five hundred shares. Did you get it? Let's write the full answer.",
      "Answer: 3,500 shares."),
 worked("Problem 2 · Q82 (5 marks)", "Try it",
        qcard("Q82", "Issue 30,000. X 50%, Y 30%, Z 20%. Applications 24,000; stamped: X 7,000, Y 5,000, Z 3,000.", "Predicted question · 5 marks", GREEN),
        sheet("82", L2, "Answer sheet · Q82"), "", S2),
 dict(kind="points", title="Two new things in 10-mark problems", section="Surya Ltd", lines=[
   "🔑 **Firm underwriting** = shares an underwriter takes for sure",
   "• Applications include firm shares? → **Unmarked = Total − Marked − Firm**",
   "• Credit firm shares to that underwriter (like marked) … then **add them back** at the end",
   "🔑 **Surplus** = a minus balance",
   "• Give it to the **others** in **their** gross ratio; his line becomes **Nil**"],
  beats=[
   dict(show=[0, 1], say="Before the ten-mark question, two new ideas. First, firm underwriting. When the applications include the firm shares, take them out too when you find the unmarked: total minus marked minus firm.",
        en="Unmarked = total − marked − firm."),
   dict(show=2, say="In the statement, each underwriter gets credit for his own firm shares, just like his marked applications. But they are his own promise too, so at the very end we add them back.",
        en="Credit firm like marked, then add back."),
   dict(show=[3, 4], say="Second, surplus. If a balance goes minus, that underwriter has more than enough. Give his surplus to the others, in their own gross ratio, and his line becomes nil.",
        en="Surplus: give it to the others; his line becomes Nil."),
  ]),
 worked("Problem 3 · Surya Ltd (Dec 2025, 10 marks)", "Surya Ltd",
        qcard("Q. Surya Ltd", "Issued 2,00,000 shares. Underwritten: A 1,00,000 (firm 20,000), B 60,000 (firm 10,000), C 40,000 (firm 10,000). Applications 1,80,000 incl. firm; marked A 70,000, B 28,000, C 32,000.",
              "December 2025 paper · 10 marks", RED),
        sheet("90", L3, "Answer sheet · Surya Ltd"), "", S3),
 quiz("Pause and try: Problem 4", "Try it",
      "Issue 1,00,000 · A 40%, B 35%, C 25% · Firm A 10,000, B 5,000, C 5,000 · Applications 85,000 incl. firm · Marked A 25,000, B 22,000, C 13,000.<br>How many unmarked applications?",
      "5,000 (85,000 − 60,000 − 20,000)",
      "Your turn again. Pause and find the unmarked applications in this problem. Remember, the applications include the firm shares.",
      "Pause: how many unmarked applications?",
      "Five thousand. Eighty-five thousand, minus sixty thousand marked, minus twenty thousand firm.",
      "Answer: 5,000."),
 worked("Problem 4 · Q98 (10 marks)", "Try it",
        qcard("Q98", "Issue 1,00,000. A 40%, B 35%, C 25%. Firm: A 10,000, B 5,000, C 5,000. Applications 85,000 incl. firm; marked A 25,000, B 22,000, C 13,000.",
              "Predicted question · 10 marks", PURPLE),
        sheet("98", L4, "Answer sheet · Q98"), "", S4),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Sharing unmarked in **equal** parts → always the **gross liability ratio**",
   "✗ Forgetting to take **firm** shares out of total applications",
   "✗ Leaving a **minus** net liability → share the surplus, write **Nil**",
   "✗ Forgetting to **add back** firm shares at the end",
   "✓ Always write the **check**: total net = issue − applications"],
  beats=[
   dict(show=0, say="Now the mistakes that cost marks. One: sharing the unmarked applications equally. Never. Always in the gross liability ratio.",
        en="Unmarked: gross ratio, never equal."),
   dict(show=1, say="Two: forgetting to take the firm shares out of the total applications when they are included.",
        en="Take firm shares out of the applications."),
   dict(show=2, say="Three: leaving a minus figure as a liability. A minus means a surplus. Give it to the others and write nil.",
        en="A minus balance is a surplus: share it, write Nil."),
   dict(show=3, say="Four: forgetting to add the firm shares back at the end.", en="Add back firm shares."),
   dict(show=4, say="And always write the check line. It proves your answer to the examiner, and to you.",
        en="Always write the check line."),
  ]),
 dict(kind="scene", title="Recap: underwriting in one picture", section="Mistakes", theme="sky", els=[
   dict(id="r1", kind="card", title="Gross", body="issue × %", x=200, y=150, w=230, color=BLUE),
   dict(id="r2", kind="card", title="− Marked", body="own stamp", x=450, y=150, w=230, color=BLUE),
   dict(id="r3", kind="card", title="− Firm", body="own firm shares", x=700, y=150, w=230, color=PURPLE),
   dict(id="r4", kind="card", title="− Unmarked", body="gross ratio", x=950, y=150, w=230, color=BLUE),
   dict(id="r5", kind="card", title="Surplus?", body="to the others", x=330, y=340, w=260, color=RED),
   dict(id="r6", kind="card", title="Net", body="+ firm = total", x=640, y=340, w=260, color=GREEN),
   dict(id="r7", kind="card", title="✓ Check", body="net = shortfall", x=950, y=340, w=260, color=GOLD),
  ], beats=[
   dict(do=[("in", "r1", "pop"), ("in", "r2", "pop"), ("in", "r3", "pop"), ("in", "r4", "pop")],
        say="Let's revise in one line. Gross liability, minus marked, minus firm, minus the unmarked share in the gross ratio.",
        en="Gross − marked − firm − unmarked share."),
   dict(do=[("in", "r5", "pop"), ("in", "r6", "pop"), ("in", "r7", "pop"), ("key", "Underwriting ✓")],
        say="Share any surplus, get the net liability, add back the firm shares, and check against the shortfall. Practise these four problems once on paper, and fifteen marks are yours. In the next video: profit prior to incorporation. All the best!",
        en="Surplus, net, add back firm, check. Next: profit prior to incorporation."),
  ]),
])]
