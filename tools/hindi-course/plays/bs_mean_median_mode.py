# Business Statistics problem video 1 of 6: mean, median and mode from a frequency table (his order, 8 Dec 2026).
# Main problems: the Extra practice questions (Q12: mean, median, mode; Q5: histogram and mode), then the previous year
# paper (Q.P. 54322, Q10, 10 marks). Methods as in his formula notebook (notes/business-statistics/formula-notebook):
# step deviation mean, median = L1 + ((L2 - L1) / f)(m - c), mode Z = 3M - 2x̄ ("easy formula"), mode formula for a
# histogram. Every figure is computed below and checked against the solved answer sheets.
from fractions import Fraction as Fr
from plays.bs_common import (col, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, r, f, w, hook, table_html, marks_scene,
                             steps_scene, sheet_el, worked, quiz, win, recap, histogram_layers)


def grouped(classes, freqs, A, c, bounds=None):
    """Mean (step deviation), median and empirical mode. bounds = exclusive class limits for the median."""
    xs = [Fr(a + b, 2) for a, b in classes]
    d = [(x - A) / c for x in xs]
    assert all(v.denominator == 1 for v in d)
    d = [int(v) for v in d]
    fd = [fi * di for fi, di in zip(freqs, d)]
    cf, run = [], 0
    for fi in freqs:
        run += fi
        cf.append(run)
    N, S = sum(freqs), sum(fd)
    mean = A + Fr(S, N) * c
    m = Fr(N, 2)
    k = next(i for i, v in enumerate(cf) if v >= m)
    L1, L2 = (bounds or classes)[k]
    cprev = cf[k - 1] if k else 0
    median = L1 + Fr(L2 - L1) / freqs[k] * (m - cprev)
    mode = float(3 * median - 2 * mean)   # from the unrounded mean and median, as the solved sheets do
    return dict(x=xs, d=d, fd=fd, cf=cf, N=N, S=S, mean=float(mean), m=m, k=k, L1=L1, L2=L2, f=freqs[k], c=cprev,
                median=float(median), mode=mode)


# --------------------------------------------------------------------------- Extra practice question 1 (Q12)
C1 = [(20, 30), (30, 40), (40, 50), (50, 60), (60, 70), (70, 80)]
F1 = [5, 12, 20, 13, 20, 6]
P1 = grouped(C1, F1, 55, 10)
assert P1["N"] == 76 and P1["S"] == -27 and P1["cf"] == [5, 17, 37, 50, 70, 76]
assert (r(P1["mean"]), r(P1["median"]), r(P1["mode"])) == (51.45, 50.77, 49.41)   # = the solved answer sheet
assert P1["k"] == 3 and P1["c"] == 37 and F1.count(max(F1)) == 2   # two classes share the top frequency: bimodal
assert f(3 * r(P1["median"])) == "152.31" and f(2 * r(P1["mean"])) == "102.90" and f(152.31 - 102.90) == f(P1["mode"])

# --------------------------------------------------------------------------- Extra practice question 2 (Q5)
C2 = [(10, 20), (20, 30), (30, 40), (40, 50), (50, 60), (60, 70), (70, 80)]
F2 = [8, 13, 16, 20, 15, 11, 5]
i2 = F2.index(max(F2))
f1, f0, f2 = F2[i2], F2[i2 - 1], F2[i2 + 1]
MODE2 = C2[i2][0] + Fr(f1 - f0, 2 * f1 - f0 - f2) * 10
assert C2[i2] == (40, 50) and (f1, f0, f2) == (20, 16, 15) and f(float(MODE2)) == "44.44"   # = the answer sheet
HIST, _ = histogram_layers(C2, F2, mode=float(MODE2), W=520, H=370, ymax=25)

# --------------------------------------------------------------------------- previous year paper, Q.P. 54322 Q10
C3 = [(10, 19), (20, 29), (30, 39), (40, 49), (50, 59), (60, 69), (70, 79), (80, 89)]
B3 = [(a - 0.5, b + 0.5) for a, b in C3]
F3 = [10, 18, 8, 6, 4, 2, 5, 7]
P3 = grouped(C3, F3, Fr(29, 2), 10, B3)
assert P3["N"] == 60 and P3["S"] == 157 and P3["d"] == list(range(8))
assert (r(P3["mean"]), r(P3["median"]), r(P3["mode"])) == (40.67, 32.0, 14.67)    # = the solved answer sheet
assert (P3["L1"], P3["L2"], P3["f"], P3["c"]) == (29.5, 39.5, 8, 28)

# quick check: mean 40, median 42 -> Z = 3(42) - 2(40) = 46
assert 3 * 42 - 2 * 40 == 46


def ft(x):
    """A class limit or mid-value: 25, 14.5."""
    return str(int(x)) if float(x) == int(x) else str(float(x))


def tline(cells, **kw):
    return dict(t=" ¦ ".join(str(c) for c in cells), cols="1.25fr .7fr .7fr .7fr 1.15fr .7fr", **kw)


def rows(classes, freqs, p, inclusive=False):
    out = []
    for (a, b), fi, x, d, fd, cf in zip(classes, freqs, p["x"], p["d"], p["fd"], p["cf"]):
        out.append(tline([f"{a}–{b}", fi, ft(x), str(d).replace("-", "−"), str(fd).replace("-", "−"), cf]))
    return out


def qtable(head, classes, freqs, size=17):
    return table_html([[head] + [f"{a}–{b}" if isinstance(a, int) and b else str(a) for a, b in classes],
                       ["f"] + [str(x) for x in freqs]], size=size)


# ------------------------------------------------------------------------------------------------- sheets
p = P1
Q12 = table_html([["Marks (above)"] + [str(a) for a, _ in C1], ["Students"] + [str(x) for x in F1]], size=18)
L1 = [
    "Marks above 20 → class 20–30, above 30 → 30–40, …",
    "A = 55,  c = 10,  d' = (x − A) / c",
    tline(["Marks", "f", "x", "d'", "fd'", "cf"], b=True),
    *rows(C1, F1, p),
    tline(["", f"N = {p['N']}", "", "", f"Σfd' = {p['S']}".replace("-", "−"), ""], b=True, a="tot"),
    dict(t="Mean", b=True, a="u"),
    "x̄ = A + (Σfd' / N) × c",
    f"= 55 + (−27 / 76) × 10 = 55 − {f(27 / 76 * 10)}",
    dict(t=f"x̄ = {f(p['mean'])} marks", b=True, a="box"),
]
assert f(27 / 76 * 10) == "3.55"
L1b = [
    dict(t="Median", b=True, a="u"),
    f"m = N / 2 = 76 / 2 = {int(p['m'])}th item",
    "cf just above 38 is 50 → median class 50–60",
    f"L1 = 50,  L2 = 60,  f = 13,  c = {p['c']} (cf of the class before)",
    "Median = L1 + ((L2 − L1) / f) × (m − c)",
    f"= 50 + (10 / 13) × (38 − 37) = 50 + {f(10 / 13)}",
    dict(t=f"Median = {f(p['median'])} marks", b=True, a="box"),
    dict(t="Mode", b=True, a="u"),
    "Highest f = 20 for 40–50 AND 60–70 → bimodal",
    "So use the empirical formula: Z = 3M − 2x̄",
    f"Z = 3 ({f(p['median'])}) − 2 ({f(p['mean'])}) = 152.31 − 102.90",
    dict(t=f"Mode = {f(p['mode'])} marks", b=True, a="box"),
    dict(t=f"Ans: x̄ = {f(p['mean'])},  M = {f(p['median'])},  Z = {f(p['mode'])}", b=True, a="box"),
]
assert f(10 / 13) == "0.77"
L2 = [
    "Modal class = 40–50 (highest frequency, 20)",
    "Graph: join the corners, drop a perpendicular",
    dict(t="Check by formula", b=True, a="u"),
    "L1 = 40, f1 = 20, f0 = 16, f2 = 15, i = 10",
    "Mode = L1 + (f1 − f0) / (2f1 − f0 − f2) × i",
    "= 40 + (20 − 16) / (40 − 16 − 15) × 10",
    f"= 40 + 4/9 × 10 = 40 + {f(40 / 9)}",
    dict(t=f"Mode = {f(float(MODE2))} marks", b=True, a="box"),
]
p = P3
L3 = [
    "A = 14.5,  c = 10;  median: 9.5–19.5, 19.5–29.5, …",
    tline(["CI", "f", "x", "d'", "fd'", "cf"], b=True),
    *rows(C3, F3, p),
    tline(["", f"N = {p['N']}", "", "", f"Σfd' = {p['S']}", ""], b=True, a="tot"),
    f"x̄ = 14.5 + (157 / 60) × 10 = 14.5 + {f(157 / 6)}",
    dict(t=f"x̄ = {f(p['mean'])}", b=True, a="box"),
    "m = 60 / 2 = 30th item → class 29.5–39.5 (cf 36)",
    "L1 = 29.5,  L2 = 39.5,  f = 8,  c = 28",
    "M = 29.5 + (10 / 8) × (30 − 28) = 29.5 + 2.5",
    dict(t=f"Median = {f(p['median'], 0)}", b=True, a="box"),
    f"Z = 3M − 2x̄ = 3 (32) − 2 ({f(p['mean'])}) = 96 − {f(2 * r(p['mean']))}",
    dict(t=f"Mode = {f(p['mode'])}", b=True, a="box"),
    dict(t=f"Ans: x̄ = {f(p['mean'])},  M = 32,  Z = {f(p['mode'])}", b=True, a="box"),
]
assert f(157 / 6) == "26.17" and f(2 * r(P3["mean"])) == "81.34"
# the sheet writes 96 − 81.33 (2 × 40.6667): use the unrounded double, as the solved answer sheet does
L3[-3] = f"Z = 3M − 2x̄ = 3 (32) − 2 ({f(p['mean'])}) = 96 − {f(2 * p['mean'])}"
assert f(2 * P3["mean"]) == "81.33" and f(96 - 2 * P3["mean"]) == "14.67"

Z = dict(zoom=True)

S1 = [
    (None, None, "Here's Extra practice question one. Marks above twenty: five students. Above thirty: twelve. Above forty: twenty. And so on, up to above seventy: six.",
     "Extra practice question 1: mean, median and mode.", {}),
    (0, 0, "First, a small puzzle. What does above twenty mean? In your notes, above forty means the class forty to fifty. So above twenty is twenty to thirty. Above thirty, thirty to forty. Easy!",
     "Marks above 20 → class 20–30.", dict(mark=True)),
    (1, 1, "Step two. Pick an assumed mean, A. Take the middle of a class near the centre: fifty-five. The class width, c, is ten. Why? Smaller numbers, fewer mistakes.",
     "A = 55, c = 10: smaller numbers.", dict(mark=True)),
    col(2, 9, 0, "Now the table, column by column, the way you write it in the exam. First copy the classes from the question: twenty to thirty, thirty to forty, up to seventy to eighty.",
        "Column 1: copy the classes."),
    col(2, 9, 1, "Next, the frequencies, also from the question: five, twelve, twenty, thirteen, twenty, six. Their total at the bottom: N equals seventy-six.",
        "Column 2: f, then N = 76."),
    col(2, 9, 2, "Now the mid-values. Add the limits and halve: twenty plus thirty, by two, twenty-five. Then thirty-five, forty-five, fifty-five, sixty-five, seventy-five.",
        "Column 3: x = (lower + upper) / 2."),
    col(2, 9, 3, "d dash is x minus fifty-five, by ten. Twenty-five minus fifty-five is minus thirty, by ten, minus three. Then minus two, minus one, zero, one, two. Below A minus, at A zero, above A plus.",
        "Column 4: d' = (x − 55) / 10."),
    col(2, 9, 4, "f d dash is f times d dash. Five into minus three, minus fifteen. Then minus twenty-four, minus twenty, zero, twenty, twelve. Total at the bottom: minus twenty-seven. Check that sign twice!",
        "Column 5: fd' = f × d'; Σfd' = −27.", mark=(9, 9)),
    col(2, 9, 5, "And the last column, c f, the running total: five, seventeen, thirty-seven, fifty, seventy, seventy-six. The last c f must equal N. It does!",
        "Column 6: cf, the running total.", mark=(9, 9)),
    (10, 12, "Mean. x bar equals A, plus sigma f d dash by N, into c. Fifty-five, plus minus twenty-seven by seventy-six, into ten. That's fifty-five minus three point five five.",
     "x̄ = 55 + (−27/76) × 10 = 55 − 3.55.", Z),
    (13, 13, "Mean: fifty-one point four five marks. Box it, and the marks are in your pocket!",
     "Mean = 51.45 marks.", dict(zoom=True, ding=True, mark=True, subscribe=True)),
]
S1b = [
    (None, None, "Page two of the same answer. Median next. Same table, so keep it in front of you.",
     "Median and mode, from the same table.", {}),
    (0, 1, "Median. m equals N by two: seventy-six by two, the thirty-eighth item.",
     "m = N/2 = 38th item.", Z),
    (2, 2, "Now look down the c f column. Thirty-seven? Not yet. Fifty? Yes, fifty is the first c f that crosses thirty-eight. So the median class is fifty to sixty.",
     "First cf above 38 → median class 50–60.", dict(zoom=True, mark=True)),
    (3, 3, "L one, fifty. L two, sixty. f, thirteen, the frequency of the median class. And c is thirty-seven: the c f of the class before. Not its own c f! This one catches many students.",
     "c = cf of the class BEFORE = 37.", dict(zoom=True, mark=True)),
    (4, 5, "Put it in. Fifty, plus ten by thirteen, into thirty-eight minus thirty-seven. Fifty plus zero point seven seven.",
     "Median = 50 + (10/13) × 1.", Z),
    (6, 6, "Median: fifty point seven seven marks. Box it!", "Median = 50.77 marks.", dict(zoom=True, ding=True, mark=True)),
    (7, 8, "And now, the trap I promised. Look at the frequencies. Forty to fifty has twenty. Sixty to seventy also has twenty. Two classes share the top! This table can't pick a favourite, like me at a buffet.",
     "THE TRAP: two classes share the highest frequency.", dict(zoom=True, mark=True)),
    (9, 9, "So the mode formula with f one, f zero, f two doesn't work here. Which class would you even pick? Use the empirical formula: Z equals three M minus two x bar.",
     "Bimodal → Z = 3M − 2x̄.", dict(zoom=True, mark=True)),
    (10, 10, "Three into fifty point seven seven is one fifty-two point three one. Two into fifty-one point four five is one hundred two point nine. Subtract.",
     "152.31 − 102.90.", Z),
    (11, 12, "Mode: forty-nine point four one marks. Then write all three together in one answer line. Mean, median, mode. Ten marks, done!",
     "Mean 51.45 · Median 50.77 · Mode 49.41.", dict(zoom=True, ding=True, mark=(11, 12))),
]
S2 = [
    (None, None, "Extra practice question two, five marks. Draw a histogram and locate the mode. Marks ten to twenty, eight students. Up to seventy to eighty, five students.",
     "Extra practice question 2: histogram and mode.", dict(do=[("in", "h0", "fade")])),
    (None, None, "Draw the axes. Marks on the x axis, number of students on the y axis. Now one bar for each class, touching each other. No gaps in a histogram!",
     "Bars touch: no gaps in a histogram.", dict(do=[("in", "h1", "wipe")])),
    (0, 0, "The tallest bar is forty to fifty, with twenty students. That's the modal class.",
     "Tallest bar: 40–50, the modal class.", dict(mark=True, do=[("pulse", "h1")])),
    (1, 1, "Now the trick. Join the top right corner of the tall bar to the top right corner of the bar before it. And the top left corner to the top left corner of the bar after it. Two lines make a cross.",
     "Join the corners: the lines cross.", dict(mark=True, do=[("in", "h2", "wipe")])),
    (None, None, "From the crossing point, drop a line straight down to the x axis. Where it lands is the mode: about forty-four point four four.",
     "Drop a perpendicular: mode ≈ 44.44.", dict(do=[("in", "h3", "drop")])),
    (2, 3, "Now check it by formula. L one, forty. f one, twenty. f zero, the bar before, sixteen. f two, the bar after, fifteen. i, ten.",
     "L1 40 · f1 20 · f0 16 · f2 15 · i 10.", dict(mark=(3, 3))),
    (4, 6, "L one, plus f one minus f zero, by two f one minus f zero minus f two, into i. Forty, plus four by nine, into ten. Forty plus four point four four.",
     "40 + 4/9 × 10.", {}),
    (7, 7, "Mode: forty-four point four four marks. The graph and the formula agree. That's how you know you're right!",
     "Mode = 44.44 marks: graph = formula.", dict(ding=True, mark=True)),
]
QZ = dict(id="qz", kind="quiz", t="Σfd' = 157 · N = 60 · A = 14.5 · c = 10<br>Find the mean!", ans="x̄ = 40.67", x=640, y=250)
S3 = [
    (None, None, "Now the previous year paper, Q P five four three two two, ten marks. The same question type. Look at the classes: ten to nineteen, twenty to twenty-nine. See the gaps? These are inclusive classes.",
     "Previous year paper (Q.P. 54322), 10 marks.", {}),
    (0, 0, "For the mean, the mid-values are fine as they are. But for the median we need true limits: take half a mark off the lower limit and add half to the upper. Nine point five to nineteen point five.",
     "Median needs 9.5–19.5, 19.5–29.5, …", dict(mark=True)),
    col(1, 10, 0, "Same table, column by column. Copy the classes first: ten to nineteen, up to eighty to eighty-nine.",
        "Column 1: copy the classes."),
    col(1, 10, 1, "Then the frequencies: ten, eighteen, eight, six, four, two, five, seven. N is sixty.",
        "Column 2: f, then N = 60."),
    col(1, 10, 2, "Mid-values: fourteen point five, twenty-four point five, and so on, ten more each time.",
        "Column 3: mid-values."),
    col(1, 10, 3, "Take A as fourteen point five, the first mid-value. Now d dash is simply zero, one, two, up to seven. Super easy!",
        "Column 4: d' = 0, 1, 2, … 7."),
    col(1, 10, 4, "f d dash: zero, eighteen, sixteen, eighteen, sixteen, ten, thirty, forty-nine. Total: one hundred fifty-seven.",
        "Column 5: fd'; Σfd' = 157.", mark=(10, 10)),
    col(1, 10, 5, "And c f: ten, twenty-eight, thirty-six, forty-two, forty-six, forty-eight, fifty-three, sixty.",
        "Column 6: cf."),
    (None, None, "Your turn! Pause the video and find the mean. You have everything on the screen.",
     "Pause and find the mean.", dict(do=[("in", "qz", "pop"), ("quiz", "qz", 6)])),
    (None, None, "Got it? Fourteen point five, plus one fifty-seven by sixty into ten. Forty point six seven. Let's write it.",
     "x̄ = 40.67.", dict(do=[("reveal", "qz"), ("ding",)])),
    (11, 12, "Fourteen point five plus twenty-six point one seven. Mean: forty point six seven.", "x̄ = 40.67.",
     dict(zoom=True, ding=True, mark=(12, 12), first=[("out", "qz")])),
    (13, 14, "Median. The thirtieth item. The first c f above thirty is thirty-six, so the class is twenty-nine point five to thirty-nine point five. f is eight, and the c f before is twenty-eight.",
     "30th item → 29.5–39.5; f 8; c 28.", Z),
    (15, 16, "Twenty-nine point five, plus ten by eight into two. Plus two point five. Median: thirty-two.",
     "Median = 32.", dict(zoom=True, ding=True, mark=(16, 16))),
    (17, 18, "Mode with the easy formula from your notes: three into thirty-two, minus two into forty point six seven. Ninety-six minus eighty-one point three three. Fourteen point six seven.",
     "Z = 96 − 81.33 = 14.67.", dict(zoom=True, ding=True, mark=(18, 18))),
    (19, 19, "All three in one line, boxed. Ten marks. You just solved a full previous year question!",
     "Mean 40.67 · Median 32 · Mode 14.67.", dict(zoom=True, ding=True, mark=True)),
]

TITLE = "Business Statistics · Mean, Median and Mode"
MAP = ["Start", "Steps", "Extra practice 1", "Extra practice 2", "Previous year", "Traps"]

LESSONS = [dict(n=1, id="bs-mean-median-mode", file="business-statistics-1-mean-median-mode", title=TITLE, map=MAP, **VOICE, slides=[
 hook("Mean, median and mode in 5 steps", "Start", table_html([["Marks (above)", "20", "30", "40", "50", "60", "70"],
                                                                   ["Students", "5", "12", "20", "13", "20", "6"]], size=28),
      "One table. Three answers. Ten marks.", "⚠ There's a trap in this table. Stay with me.",
      "Look at this table. One question, three answers: mean, median and mode. Ten marks.",
      "Mean, median and mode: one table, ten marks.",
      "By the end of this video, you'll solve it in five steps. No tension, only steps!",
      "Five steps. No tension, only steps!",
      "And stay with me. This exact table hides a trap in the mode, and it can cost you marks. I'll show you where it hides.",
      "A trap in the mode. Watch for it."),
 marks_scene("Start", "How it comes in the exam", [
     ("m1", "10 marks", "Mean, median and mode<br>from one frequency table", BLUE),
     ("m2", "5 marks", "Draw a histogram<br>and locate the mode", GREEN),
     ("m3", "10 marks", "Previous year paper<br>Q.P. 54322, the same type", RED)],
     [("Here's how it comes in the exam. A ten-mark question: mean, median and mode, all from one frequency table.", "10 marks: mean, median and mode."),
      ("A five-mark question: draw a histogram and find the mode from it.", "5 marks: histogram and mode."),
      ("And your previous year paper, Q P five four three two two, asked the same ten-mark type. We solve all of them today.", "The previous year paper asked the same type."),
      ("First, the extra practice questions, slowly, line by line. Then the previous year question, faster.", "Extra practice first, then the previous year.")]),
 steps_scene("Steps", "The 5 steps (and 3 formulas)", [
     ("Classes", "true class limits"), ("Table", "f · x · d' · fd' · cf"), ("Mean", "step deviation"),
     ("Median", "m = N/2 → median class"), ("Mode", "Z = 3M − 2x̄ or formula")],
     ["x̄ = A + (Σfd' / N) × c", "Median = L1 + ((L2 − L1) / f) × (m − c)", "Mode = L1 + (f1 − f0) / (2f1 − f0 − f2) × i  ·  Z = 3M − 2x̄"],
     [("Here are the five steps. One: write the classes with true limits. Two: build the table. f, the mid-value x, d dash, f d dash, and c f.",
       "1 Classes · 2 Table.", [("in", "s0", "pop"), ("in", "s1", "pop")]),
      ("Three: the mean. Four: the median. Five: the mode.", "3 Mean · 4 Median · 5 Mode.",
       [("in", "s2", "pop"), ("in", "s3", "pop"), ("in", "s4", "pop")]),
      ("And just three formulas. The mean: A, plus sigma f d dash by N, into c.", "Mean formula.", [("in", "fm0", "left")]),
      ("The median: L one, plus L two minus L one by f, into m minus c.", "Median formula.", [("in", "fm1", "left")]),
      ("And the mode: the mode formula for a single tallest class, or Z equals three M minus two x bar. That's the whole chapter on one card. Screenshot it!",
       "Mode: formula or Z = 3M − 2x̄.", [("in", "fm2", "left"), ("key", "5 steps · 3 formulas")])]),
 worked("Extra practice question 1 · the table and the mean", "Extra practice 1",
        [dict(id="q", kind="raw", html=Q12, x=230, y=150), dict(id="src", kind="text", t="Extra practice question 1<br>Mean, median and mode · 10 marks", x=230, y=290, w=420, size=22, color=GREY)],
        sheet_el(L1, "Answer sheet · Extra practice question 1", x=870, w=740), S1),
 win("Step 3 done!", "Extra practice 1", "Mean done! ✓", "Two more answers from the same table", "Mean done! Two more answers to go, from the same table. Let's keep the momentum.", "Mean done!"),
 worked("Extra practice question 1 · median, mode, and the trap", "Extra practice 1",
        [dict(id="q", kind="raw", html=Q12, x=230, y=150), dict(id="src", kind="text", t="N = 76 · x̄ = 51.45<br>cf: 5, 17, 37, 50, 70, 76", x=230, y=290, w=420, size=22, color=GREY)],
        sheet_el(L1b, "Answer sheet · Extra practice question 1 (continued)", x=870, w=740), S1b),
 quiz("Pause and try", "Extra practice 2",
      "Marks: 10–20, 20–30, 30–40, 40–50, 50–60, 60–70, 70–80<br>Students: 8, 13, 16, 20, 15, 11, 5<br>Which is the modal class?",
      "40–50 (frequency 20)",
      "Quick one before the next question. Pause and tell me: which class is the modal class here?",
      "Pause: which is the modal class?",
      "Forty to fifty, the class with the highest frequency, twenty. Now let's draw it!",
      "Modal class: 40–50."),
 worked("Extra practice question 2 · histogram and mode", "Extra practice 2",
        [dict(id="q", kind="raw", html=qtable("Marks", C2, F2, size=15), x=290, y=40),
         dict(id="src", kind="text", t="Extra practice question 2 · 5 marks", x=290, y=95, w=500, size=19, color=GREY)]
        + [dict(id=f"h{j}", kind="raw", html=HIST[j], x=290, y=320) for j in range(4)],
        sheet_el(L2, "Answer sheet · Extra practice question 2", x=930, w=640, h=480, size=19), S2),
 win("Two down!", "Extra practice 2", "Both extra practice questions ✓", "Now the previous year paper, faster",
     "Both extra practice questions, done! Now the previous year paper. Same method, faster. Ready?", "Now the previous year paper."),
 worked("Previous year paper · Q.P. 54322, 10 marks", "Previous year",
        [dict(id="q", kind="raw", html=table_html([["Class", "f"]] + [[f"{a}–{b}", str(x)] for (a, b), x in zip(C3, F3)], size=17), x=200, y=230),
         dict(id="src", kind="text", t="Q.P. 54322 · 10 marks", x=200, y=505, w=360, size=20, color=GREY), QZ],
        sheet_el(L3, "Answer sheet · Previous year paper (Q.P. 54322)", x=880, w=760), S3),
 quiz("Quick check", "Traps",
      "A table has mean 40 and median 42.<br>Find the mode with Z = 3M − 2x̄.",
      "Z = 3 × 42 − 2 × 40 = 126 − 80 = 46",
      "Quick check! Mean forty, median forty-two. Pause and find the mode with the empirical formula.",
      "Quick check: mean 40, median 42. Mode?",
      "Three into forty-two is one twenty-six. Minus two into forty, eighty. Forty-six! If you got it, you're ready.",
      "Mode = 46."),
 dict(kind="points", title="The traps that cost marks", section="Traps", lines=[
   "✗ **Marks above 20** read as 0–20 → it is the class **20–30**",
   "✗ Mode formula when **two classes tie** for the top f → use **Z = 3M − 2x̄**",
   "✗ Median from **10–19, 20–29** as they are → use **9.5–19.5, 19.5–29.5**",
   "✗ **c** in the median = the cf of the class **before**, not its own",
   "✗ Forgetting **× c** in the mean, or a wrong **sign** in Σfd'",
   "✓ Checklist: classes · table · mean · median · mode · **box all three**"],
  beats=[
   dict(show=0, say="Now the traps. One: above twenty does not mean zero to twenty. It's the class twenty to thirty.", en="Above 20 = class 20–30."),
   dict(show=1, say="Two, the big one from today: when two classes tie for the highest frequency, don't force the mode formula. Use three M minus two x bar.", en="Tie at the top → Z = 3M − 2x̄."),
   dict(show=2, say="Three: inclusive classes like ten to nineteen. For the median, make them nine point five to nineteen point five.", en="Inclusive classes: make them exclusive for the median."),
   dict(show=3, say="Four: c in the median formula is the c f of the class before the median class. Not its own.", en="c = cf of the class before."),
   dict(show=4, say="Five: never forget to multiply by c in the mean, and check the sign of sigma f d dash.", en="× c, and check the sign."),
   dict(show=5, say="And the checklist: classes, table, mean, median, mode, and box all three answers.", en="Classes · table · mean · median · mode · box."),
  ]),
 recap("Traps", 1, [("1 Classes", "above 20 = 20–30"), ("2 Table", "f · x · d' · fd' · cf"), ("3 Mean", "A + (Σfd'/N) × c"),
                    ("4 Median", "L1 + ((L2−L1)/f)(m−c)"), ("5 Mode", "Z = 3M − 2x̄")],
       "Fifteen-second recap. Classes. Table. Mean. Median. Mode. Five steps, three answers, ten marks.",
       "Five steps, ten marks.",
       "Next video: standard deviation and the coefficient of variation, and how to say which series is more consistent. See you there!",
       "Next: standard deviation and CV."),
])]
