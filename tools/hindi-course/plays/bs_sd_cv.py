# Business Statistics problem video 2 of 6: standard deviation, coefficient of variation, range and quartile deviation
# (his order, 8 Dec 2026). Main problems: the Extra practice questions (Q9 SD of a simple series, Q13 SD and CV by step
# deviation, Q7 range and its coefficient), then the previous year paper (Q.P. 54322: Q11 SD and CV, 10 marks; Q4
# quartile deviation, 5 marks). Formulas as in his formula notebook, page 3. Every figure computed and asserted below.
from math import sqrt
from fractions import Fraction as Fr
from plays.bs_common import (col, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, r, f, hook, table_html, marks_scene,
                             steps_scene, sheet_el, worked, quiz, win, recap)

M = lambda v: str(v).replace("-", "−")

# ---------------------------------------------------------------- Extra practice question 1 (Q9): simple series
X9 = [8, 15, 17, 28, 30, 40]
mean9 = Fr(sum(X9), len(X9))
d9 = [x - mean9 for x in X9]
s9 = sqrt(sum(v * v for v in d9) / len(X9))
assert sum(X9) == 138 and mean9 == 23 and sum(d9) == 0 and sum(v * v for v in d9) == 688
assert f(688 / 6) == "114.67" and f(s9) == "10.71"   # = the answer sheet

# ---------------------------------------------------------------- Extra practice question 2 (Q13): SD and CV
C13 = [(0, 10), (10, 20), (20, 30), (30, 40), (40, 50), (50, 60), (60, 70)]
F13 = [7, 12, 18, 25, 16, 14, 8]
A13, c13 = 35, 10
x13 = [(a + b) // 2 for a, b in C13]
d13 = [(x - A13) // c13 for x in x13]
fd13 = [fi * di for fi, di in zip(F13, d13)]
fdd13 = [fi * di * di for fi, di in zip(F13, d13)]
N13, S13, SS13 = sum(F13), sum(fd13), sum(fdd13)
mean13 = A13 + S13 / N13 * c13
sig13 = sqrt(SS13 / N13 - (S13 / N13) ** 2) * c13
cv13 = r(sig13) / mean13 * 100    # the sheet divides the rounded σ (16.52)
assert (N13, S13, SS13) == (100, 5, 273) and mean13 == 35.5
assert f(sqrt(2.7275), 4) == "1.6515" and f(sig13) == "16.52" and f(cv13) == "46.54"   # = the answer sheet

# ---------------------------------------------------------------- Extra practice question 3 (Q7): range
S1, S2 = list(range(10, 101, 10)), list(range(91, 101))
rng = lambda s: (max(s) - min(s), (max(s) - min(s)) / (max(s) + min(s)))
assert rng(S1)[0] == 90 and f(rng(S1)[1], 3) == "0.818" and rng(S2)[0] == 9 and f(rng(S2)[1], 3) == "0.047"

# ---------------------------------------------------------------- previous year paper, Q.P. 54322 Q11: SD and CV
C11 = [(10, 20), (20, 30), (30, 40), (40, 50), (50, 60), (60, 70)]
F11 = [10, 18, 20, 6, 4, 2]
x11 = [(a + b) // 2 for a, b in C11]
d11 = [(x - 15) // 10 for x in x11]
fd11 = [fi * di for fi, di in zip(F11, d11)]
dd11 = [di * di for di in d11]
fdd11 = [fi * di * di for fi, di in zip(F11, d11)]
fx11 = [fi * x for fi, x in zip(F11, x11)]
N11, S11, SS11, FX11 = sum(F11), sum(fd11), sum(fdd11), sum(fx11)
sig11 = sqrt(SS11 / N11 - (S11 / N11) ** 2) * 10
mean11 = FX11 / N11
cv11 = sig11 / mean11 * 100
assert (N11, S11, SS11, FX11) == (60, 102, 266, 1920) and mean11 == 32
assert f(266 / 60, 4) == "4.4333" and f(4.4333 - 2.89, 4) == "1.5433" and f(sig11 / 10, 4) == "1.2423"
assert f(sig11) == "12.42" and f(cv11) == "38.82"   # = the answer sheet (CV from the unrounded σ, 12.4231)
assert f(sig11, 4) == "12.4231"

# ---------------------------------------------------------------- previous year paper, Q.P. 54322 Q4: quartile deviation
X4 = [20, 60, 80, 100, 120, 140, 160, 200]
F4 = [25, 48, 60, 57, 29, 10, 8, 2]
cf4, run = [], 0
for v in F4:
    run += v
    cf4.append(run)
N4 = run
q1i, q3i = (N4 + 1) / 4, 3 * (N4 + 1) / 4
Q1 = X4[next(i for i, v in enumerate(cf4) if v >= q1i)]
Q3 = X4[next(i for i, v in enumerate(cf4) if v >= q3i)]
assert (N4, q1i, q3i, Q1, Q3) == (239, 60, 180, 60, 100)
assert (Q3 - Q1) / 2 == 20 and (Q3 - Q1) / (Q3 + Q1) == 0.25   # = the answer sheet

# quick check: CV 20% vs 35% -> the lower CV is more consistent


def tl(cells, cols, **kw):
    return dict(t=" ¦ ".join(M(c) for c in cells), cols=cols, **kw)


L9 = [
    "x̄ = Σx / n = 138 / 6 = 23;   d = x − x̄",
    dict(t="x ¦ d ¦ d²", b=True),
    *[dict(t=f"{x} ¦ {M(int(d))} ¦ {int(d * d)}") for x, d in zip(X9, d9)],
    dict(t="Σx = 138 ¦ Σd = 0 ¦ Σd² = 688", b=True, a="tot"),
    "σ = √(Σd² / n − (Σd / n)²)",
    "= √(688 / 6 − 0) = √114.67",
    dict(t=f"σ = {f(s9)}", b=True, a="box"),
]
COL6 = "1.1fr .7fr .7fr .7fr 1.1fr 1.2fr"
L13 = [
    "A = 35,  c = 10,  d' = (x − A) / c",
    tl(["CI", "f", "x", "d'", "fd'", "fd'²"], COL6, b=True),
    *[tl([f"{a}–{b}", fi, x, d, fd, fdd], COL6) for (a, b), fi, x, d, fd, fdd in zip(C13, F13, x13, d13, fd13, fdd13)],
    tl(["", "N = 100", "", "", "Σfd' = 5", "Σfd'² = 273"], COL6, b=True, a="tot"),
    dict(t="Mean", b=True, a="u"),
    "x̄ = A + (Σfd' / N) × c = 35 + (5 / 100) × 10",
    dict(t="x̄ = 35.5", b=True, a="box"),
    dict(t="Standard deviation", b=True, a="u"),
    "σ = √(Σfd'² / N − (Σfd' / N)²) × c",
    "= √(273 / 100 − (5 / 100)²) × 10",
    "= √(2.73 − 0.0025) × 10 = √2.7275 × 10",
    "= 1.6515 × 10",
    dict(t=f"σ = {f(sig13)}", b=True, a="box"),
    dict(t="Coefficient of variation", b=True, a="u"),
    "CV = (σ / x̄) × 100 = (16.52 / 35.5) × 100",
    dict(t=f"CV = {f(cv13)}%", b=True, a="box"),
]
L7 = [
    "Range = L − S;   Coeff. of range = (L − S) / (L + S)",
    dict(t="Series I", b=True, a="u"),
    "L = 100,  S = 10  →  Range = 100 − 10 = 90",
    f"Coeff. of range = 90 / 110 = {f(rng(S1)[1], 3)}",
    dict(t="Series II", b=True, a="u"),
    "L = 100,  S = 91  →  Range = 100 − 91 = 9",
    f"Coeff. of range = 9 / 191 = {f(rng(S2)[1], 3)}",
    dict(t="Ans: I 90 (0.818) · II 9 (0.047): II more uniform", b=True, a="box"),
]
COL8 = "1.15fr .6fr .6fr .55fr .8fr .6fr .85fr .95fr"
L11 = [
    "A = 15,  c = 10,  d' = (x − A) / c",
    tl(["CI", "f", "x", "d'", "fd'", "d'²", "fd'²", "fx"], COL8, b=True),
    *[tl([f"{a}–{b}", fi, x, d, fd, dd, fdd, fx], COL8) for (a, b), fi, x, d, fd, dd, fdd, fx in zip(C11, F11, x11, d11, fd11, dd11, fdd11, fx11)],
    tl(["", "60", "", "", "102", "", "266", "1,920"], COL8, b=True, a="tot"),
    "σ = √(266 / 60 − (102 / 60)²) × 10",
    "= √(4.4333 − 2.89) × 10 = √1.5433 × 10",
    dict(t=f"σ = 1.2423 × 10 = {f(sig11)}", b=True, a="box"),
    "x̄ = Σfx / N = 1,920 / 60 = 32",
    "CV = (σ / x̄) × 100 = (12.4231 / 32) × 100",
    dict(t=f"CV = {f(cv11)}%", b=True, a="box"),
]
L4 = [
    dict(t="x ¦ f ¦ cf", b=True),
    *[dict(t=f"{x} ¦ {fi} ¦ {c}") for x, fi, c in zip(X4, F4, cf4)],
    dict(t=" ¦ N = 239 ¦ ", b=True, a="tot"),
    "Q1 = ((N + 1) / 4)th = 240 / 4 = 60th item → cf 73 → Q1 = 60",
    "Q3 = 3((N + 1) / 4)th = 180th item → cf 190 → Q3 = 100",
    "QD = (Q3 − Q1) / 2 = (100 − 60) / 2",
    dict(t="QD = 20", b=True, a="box"),
    "Coeff. of QD = (Q3 − Q1) / (Q3 + Q1) = 40 / 160",
    dict(t="Coeff. of QD = 0.25", b=True, a="box"),
]

Z = dict(zoom=True)
S9 = [
    (None, None, "Extra practice question one. Find the standard deviation of eight, fifteen, seventeen, twenty-eight, thirty and forty. A simple series: no frequencies.",
     "Extra practice question 1: SD of a simple series.", {}),
    (0, 0, "Step one, the mean. Add them up: one hundred thirty-eight. Six items. One thirty-eight by six is twenty-three. Nice round number, the examiner is being kind!",
     "x̄ = 138 / 6 = 23.", dict(mark=True)),
    col(1, 8, 0, "Now three columns, one at a time. First copy x from the question: eight, fifteen, seventeen, twenty-eight, thirty, forty. Total, one thirty-eight.",
        "Column 1: copy x."),
    col(1, 8, 1, "Then d, the deviation from the mean: x minus twenty-three. Minus fifteen, minus eight, minus six, five, seven, seventeen. The d column must add up to zero. That's your free check!",
        "Column 2: d = x − 23; Σd = 0 ✓."),
    col(1, 8, 2, "Then d square. Squares are always positive: two twenty-five, sixty-four, thirty-six, twenty-five, forty-nine, two eighty-nine. Sigma d square: six eighty-eight.",
        "Column 3: d²; Σd² = 688.", mark=(8, 8)),
    (9, 10, "The formula: sigma d square by n, minus sigma d by n, whole square. Sigma d is zero, so the second part is zero. Six eighty-eight by six, one hundred fourteen point six seven.",
     "σ = √(688/6 − 0) = √114.67.", Z),
    (11, 11, "Square root: ten point seven one. Box it, and the marks are in your pocket!", "σ = 10.71.", dict(zoom=True, ding=True, mark=True, subscribe=True)),
]
S13 = [
    (None, None, "Extra practice question two, the big one. Standard deviation and coefficient of variation from a frequency table. Classes zero to ten, up to sixty to seventy.",
     "Extra practice question 2: SD and CV, 10 marks.", {}),
    (0, 0, "Assumed mean A: thirty-five, the middle class with the biggest frequency. c is ten. d dash is x minus thirty-five, by ten.",
     "A = 35, c = 10.", dict(mark=True)),
    col(1, 9, 0, "Column by column. First copy the classes from the question: zero to ten, up to sixty to seventy.",
        "Column 1: copy the classes."),
    col(1, 9, 1, "Then f: seven, twelve, eighteen, twenty-five, sixteen, fourteen, eight. N, one hundred.",
        "Column 2: f, then N = 100."),
    col(1, 9, 2, "Mid-values: five, fifteen, twenty-five, up to sixty-five.", "Column 3: mid-values."),
    col(1, 9, 3, "d dash, x minus thirty-five by ten: minus three, minus two, minus one, zero, one, two, three.",
        "Column 4: d' = (x − 35) / 10."),
    col(1, 9, 4, "f d dash: minus twenty-one, minus twenty-four, minus eighteen, zero, sixteen, twenty-eight, twenty-four. Total: five.",
        "Column 5: fd'; Σfd' = 5."),
    col(1, 9, 5, "And one new column, f d dash square. Shortcut: f d dash into d dash again. Minus twenty-one into minus three, sixty-three. Minus into minus is plus, so this column is never negative. Total: two seventy-three.",
        "Column 6: fd'² = fd' × d'; Σ = 273.", mark=(9, 9)),
    (10, 12, "The mean first, because C V needs it. Thirty-five plus five by hundred, into ten. Thirty-five point five.",
     "x̄ = 35.5.", dict(zoom=True, ding=True, mark=(12, 12))),
    (13, 15, "Now the standard deviation. Root of: sigma f d dash square by N, minus sigma f d dash by N, the whole square. Then into c. Two seventy-three by hundred, minus five by hundred, squared.",
     "σ = √(Σfd'²/N − (Σfd'/N)²) × c.", Z),
    (16, 17, "Now listen carefully. This little square on the second part is the trap I mentioned. Five by hundred is zero point zero five. Squared, it's zero point zero zero two five. Forget the square and your answer is wrong. Two point seven three minus zero point zero zero two five is two point seven two seven five. Root, one point six five one five.",
     "THE TRAP: square (Σfd'/N) → 0.0025.", dict(zoom=True, mark=(16, 16))),
    (18, 18, "Into ten. Standard deviation: sixteen point five two.", "σ = 16.52.", dict(zoom=True, ding=True, mark=True)),
    (19, 21, "C V: sigma by x bar, into hundred. Sixteen point five two by thirty-five point five, into hundred. Forty-six point five four percent. Don't forget the percent sign!",
     "CV = 46.54%.", dict(zoom=True, ding=True, mark=(21, 21))),
]
S7 = [
    (None, None, "Extra practice question three. Range and coefficient of range of two series. Series one: ten, twenty, up to hundred. Series two: ninety-one, ninety-two, up to hundred.",
     "Extra practice question 3: range and its coefficient.", {}),
    (0, 0, "Two formulas. Range is L minus S, largest minus smallest. Coefficient of range is L minus S, by L plus S.",
     "Range = L − S · Coeff. = (L − S)/(L + S).", dict(mark=True)),
    (1, 3, "Series one: largest hundred, smallest ten. Range ninety. Coefficient: ninety by one hundred ten, zero point eight one eight.",
     "Series I: 90 and 0.818.", Z),
    (4, 6, "Series two: hundred and ninety-one. Range nine. Coefficient: nine by one ninety-one, zero point zero four seven.",
     "Series II: 9 and 0.047.", Z),
    (7, 7, "So series two is far more uniform. Smaller range, smaller coefficient, less spread. Two minutes, five marks!",
     "Series II is more uniform.", dict(zoom=True, ding=True, mark=True)),
]
QZ = dict(id="qz", kind="quiz", t="Σfd'² = 266 · Σfd' = 102 · N = 60 · c = 10<br>√1.5433 = 1.2423 · Find σ!", ans="σ = 12.42", x=640, y=250)
S11 = [
    (None, None, "Now the previous year paper, Q P five four three two two. Ten marks: standard deviation and coefficient of variation. Same method, faster.",
     "Previous year paper (Q.P. 54322), 10 marks.", {}),
    (0, 0, "Here A is fifteen, the first mid-value, so d dash is zero, one, two, up to five. No minus signs at all!",
     "A = 15 → d' = 0 to 5.", dict(mark=True)),
    col(1, 8, 0, "Column by column again. Copy the classes.", "Column 1: copy the classes.", zx=800),
    col(1, 8, 1, "Then f: ten, eighteen, twenty, six, four, two. N, sixty.", "Column 2: f, then N = 60.", zx=800),
    col(1, 8, 2, "Mid-values: fifteen up to sixty-five.", "Column 3: mid-values.", zx=800),
    col(1, 8, 3, "Here A is fifteen, the first mid-value, so d dash is zero to five. No minus signs at all!", "Column 4: d' = 0 to 5.", zx=800),
    col(1, 8, 4, "f d dash: zero, eighteen, forty, eighteen, sixteen, ten. Total one hundred two.", "Column 5: fd'; Σ = 102.", zx=800),
    col(1, 8, 5, "This sheet also writes d dash square: zero, one, four, nine, sixteen, twenty-five.", "Column 6: d'².", zx=800),
    col(1, 8, 6, "f d dash square, f into d dash square: zero, eighteen, eighty, fifty-four, sixty-four, fifty. Total two sixty-six.", "Column 7: fd'²; Σ = 266.", zx=800),
    col(1, 8, 7, "And f x, for the mean: one fifty, four fifty, seven hundred, two seventy, two twenty, one thirty. Total nineteen twenty.", "Column 8: fx; Σ = 1,920.", zx=800, mark=(8, 8)),
    (9, 10, "Into the formula. Two sixty-six by sixty is four point four three three three. One oh two by sixty is one point seven, squared two point eight nine. The difference, one point five four three three.",
     "√(4.4333 − 2.89) = √1.5433.", dict(zoom=True, zx=800)),
    (None, None, "Your turn! The root of one point five four three three is one point two four two three. Pause, and finish the standard deviation.",
     "Pause: find σ.", dict(do=[("in", "qz", "pop"), ("quiz", "qz", 6)])),
    (None, None, "Into ten. Twelve point four two. Did you get it?", "σ = 12.42.", dict(do=[("reveal", "qz"), ("ding",)])),
    (11, 11, "Write it and box it. Sigma: twelve point four two.", "σ = 12.42.", dict(zoom=True, zx=800, ding=True, mark=True, first=[("out", "qz")])),
    (12, 14, "Mean: nineteen twenty by sixty, thirty-two. C V: twelve point four two three one by thirty-two, into hundred. Thirty-eight point eight two percent.",
     "x̄ = 32 · CV = 38.82%.", dict(zoom=True, zx=800, ding=True, mark=(14, 14))),
]
S4 = [
    (None, None, "One more from the previous year paper, five marks: the quartile deviation and its coefficient. x and f, a discrete series.",
     "Previous year paper: quartile deviation, 5 marks.", {}),
    col(0, 9, 0, "Copy x first: twenty, sixty, eighty, up to two hundred.", "Column 1: copy x."),
    col(0, 9, 1, "Then f: twenty-five, forty-eight, sixty, fifty-seven, twenty-nine, ten, eight, two. N, two thirty-nine.", "Column 2: f, then N = 239.", mark=(9, 9)),
    col(0, 9, 2, "Then c f, the running total: twenty-five, seventy-three, one thirty-three, one ninety, two nineteen, two twenty-nine, two thirty-seven, two thirty-nine.", "Column 3: cf."),
    (10, 10, "Q one is the N plus one by four th item: two forty by four, the sixtieth item. Look down the c f: seventy-three is the first to cross sixty. So Q one is sixty.",
     "Q1 = 60th item → 60.", dict(zoom=True, mark=True)),
    (11, 11, "Q three: three times that, the one hundred eightieth item. The first c f to cross it is one ninety. So Q three is one hundred.",
     "Q3 = 180th item → 100.", dict(zoom=True, mark=True)),
    (12, 13, "Quartile deviation: Q three minus Q one, by two. Forty by two, twenty.", "QD = 20.", dict(zoom=True, ding=True, mark=(13, 13))),
    (14, 15, "Coefficient: Q three minus Q one, by Q three plus Q one. Forty by one sixty, zero point two five. Done!",
     "Coeff. of QD = 0.25.", dict(zoom=True, ding=True, mark=(15, 15))),
]

TITLE = "Business Statistics · Standard Deviation and CV"
MAP = ["Start", "Steps", "Extra practice", "Previous year", "Traps"]
Q13T = table_html([["CI", "0–10", "10–20", "20–30", "30–40", "40–50", "50–60", "60–70"], ["f", "7", "12", "18", "25", "16", "14", "8"]], size=26)

LESSONS = [dict(n=2, id="bs-sd-cv", file="business-statistics-2-standard-deviation-cv", title=TITLE, map=MAP, **VOICE, slides=[
 hook("Standard deviation and CV, step by step", "Start", Q13T,
      "SD and CV from one table. Ten marks.", "⚠ One tiny square in the formula costs marks. Watch for it.",
      "Standard deviation and coefficient of variation. One table, ten marks. Looks scary?",
      "SD and CV: one table, ten marks.",
      "It's just a few columns, and I'll fill every single one with you. No tension, only steps!",
      "A few columns. No tension, only steps!",
      "And watch closely: there's one tiny square in the formula that many students forget. I'll show you exactly where.",
      "Watch for the tiny square."),
 marks_scene("Start", "How it comes in the exam", [
     ("m1", "5 marks", "SD of a simple series<br>Range and its coefficient", GREEN),
     ("m2", "10 marks", "SD and CV<br>from a frequency table", BLUE),
     ("m3", "Previous year", "Q.P. 54322: SD and CV (10)<br>Quartile deviation (5)", RED)],
     [("Here's how it comes. Five marks: the standard deviation of a few numbers, or the range and its coefficient.", "5 marks: simple SD, or range."),
      ("Ten marks: standard deviation and C V from a frequency table.", "10 marks: SD and CV from a table."),
      ("Your previous year paper asked both: S D and C V for ten marks, and quartile deviation for five.", "The previous year paper asked SD, CV and QD."),
      ("Extra practice questions first, slowly. Then the previous year questions, faster.", "Extra practice first, then the previous year.")]),
 steps_scene("Steps", "The 5 steps (and 3 formulas)", [
     ("Mean", "x̄ (or assumed A)"), ("Deviations", "d = x − x̄ · d'"), ("Squares", "d² · fd'²"),
     ("σ", "root of the formula"), ("CV", "σ / x̄ × 100")],
     ["Simple: σ = √(Σd² / n − (Σd / n)²)", "Table: σ = √(Σfd'² / N − (Σfd' / N)²) × c", "CV = (σ / x̄) × 100 · lower CV = more consistent"],
     [("Five steps. One: the mean, or an assumed mean. Two: deviations. Three: square them.",
       "Mean · deviations · squares.", [("in", "s0", "pop"), ("in", "s1", "pop"), ("in", "s2", "pop")]),
      ("Four: put them in the sigma formula and take the root. Five: C V, sigma by x bar into hundred.", "σ · CV.",
       [("in", "s3", "pop"), ("in", "s4", "pop")]),
      ("For a simple series: root of sigma d square by n, minus sigma d by n, whole square.", "Simple series formula.", [("in", "fm0", "left")]),
      ("For a table: the same with f, and into c at the end.", "Table formula: × c.", [("in", "fm1", "left")]),
      ("And C V. Remember: the series with the lower C V is the more consistent one. Screenshot this card!", "Lower CV = more consistent.",
       [("in", "fm2", "left"), ("key", "5 steps · 3 formulas")])]),
 worked("Extra practice question 1 · SD of a simple series", "Extra practice",
        [dict(id="q", kind="card", title="Extra practice question 1", body="Calculate the standard deviation.<br>x: 8, 15, 17, 28, 30, 40", x=220, y=200, w=380, color=GREEN),
         dict(id="src", kind="text", t="5 marks", x=220, y=330, w=360, size=22, color=GREY)],
        sheet_el(L9, "Answer sheet · Extra practice question 1", x=870, w=740), S9),
 win("SD done!", "Extra practice", "First SD done! ✓", "Now the 10-mark version", "First standard deviation, done! Now the ten-mark version with a table. Same idea, more columns.", "First SD done!"),
 worked("Extra practice question 2 · SD and CV", "Extra practice",
        [dict(id="q", kind="raw", html=table_html([["CI", "f"]] + [[f"{a}–{b}", str(x)] for (a, b), x in zip(C13, F13)], size=18), x=200, y=220),
         dict(id="src", kind="text", t="Extra practice question 2 · 10 marks", x=200, y=480, w=360, size=20, color=GREY)],
        sheet_el(L13, "Answer sheet · Extra practice question 2", x=880, w=760), S13),
 quiz("Pause and try", "Extra practice", "Largest value 100, smallest value 10.<br>Find the coefficient of range.", "(100 − 10) / (100 + 10) = 90 / 110 = 0.818",
      "Quick one. Largest hundred, smallest ten. Pause and find the coefficient of range.", "Pause: coefficient of range?",
      "Ninety by one hundred ten: zero point eight one eight. Let's see it in the full question.", "0.818."),
 worked("Extra practice question 3 · range and its coefficient", "Extra practice",
        [dict(id="q", kind="card", title="Extra practice question 3", body="Range and coefficient of range.<br>I: 10, 20, 30, … 100<br>II: 91, 92, 93, … 100", x=220, y=210, w=380, color=PURPLE),
         dict(id="src", kind="text", t="5 marks", x=220, y=360, w=360, size=22, color=GREY)],
        sheet_el(L7, "Answer sheet · Extra practice question 3", x=870, w=740), S7),
 win("Extra practice done", "Extra practice", "All 3 extra practice ✓", "Now the previous year paper", "All three extra practice questions, done! Now the previous year paper. You already know the method.", "Now the previous year paper."),
 worked("Previous year paper · Q.P. 54322, 10 marks", "Previous year",
        [dict(id="q", kind="raw", html=table_html([["CI", "f"]] + [[f"{a}–{b}", str(x)] for (a, b), x in zip(C11, F11)], size=18), x=170, y=200),
         dict(id="src", kind="text", t="Q.P. 54322 · 10 marks", x=170, y=420, w=300, size=20, color=GREY), QZ],
        sheet_el(L11, "Answer sheet · Previous year paper (Q.P. 54322)", x=800, w=900, size=19), S11),
 worked("Previous year paper · quartile deviation, 5 marks", "Previous year",
        [dict(id="q", kind="raw", html=table_html([["x", "f"]] + [[str(a), str(b)] for a, b in zip(X4, F4)], size=17), x=200, y=230),
         dict(id="src", kind="text", t="Q.P. 54322 · 5 marks", x=200, y=505, w=360, size=20, color=GREY)],
        sheet_el(L4, "Answer sheet · Previous year paper (Q.P. 54322)", x=870, w=740), S4),
 quiz("Quick check", "Traps", "Series A: CV = 20% · Series B: CV = 35%<br>Which series is more consistent?", "Series A (the lower CV)",
      "Quick check! Series A has a C V of twenty percent, series B thirty-five percent. Pause: which is more consistent?",
      "Quick check: which is more consistent?",
      "Series A. Lower C V means less variation, so more consistent. If you got that, you've got this chapter!", "Series A: lower CV."),
 dict(kind="points", title="The traps that cost marks", section="Traps", lines=[
   "✗ Forgetting the **square** on (Σfd' / N) → 0.05 becomes **0.0025**",
   "✗ Forgetting **× c** at the end of the table formula",
   "✗ fd'² = fd' × **d'** (not fd' × f) · it is **never negative**",
   "✗ CV without **× 100** and the **%** sign",
   "✗ Higher CV = more consistent ✗ → the **lower CV** is more consistent",
   "✓ Checklist: mean · deviations · squares · σ · CV · **box each answer**"],
  beats=[
   dict(show=0, say="The traps. One, the one I promised: square sigma f d dash by N. Zero point zero five becomes zero point zero zero two five.", en="Square (Σfd'/N)."),
   dict(show=1, say="Two: in the table formula, multiply by c at the very end.", en="× c at the end."),
   dict(show=2, say="Three: f d dash square is f d dash into d dash. It can never be negative.", en="fd'² = fd' × d', never negative."),
   dict(show=3, say="Four: C V needs into hundred, and the percent sign.", en="CV: × 100 and %."),
   dict(show=4, say="Five: the lower C V is the more consistent series. Not the higher one.", en="Lower CV = more consistent."),
   dict(show=5, say="Checklist: mean, deviations, squares, sigma, C V, and box each answer.", en="Mean · deviations · squares · σ · CV · box."),
  ]),
 recap("Traps", 2, [("1 Mean", "x̄ or A"), ("2 Deviations", "d · d'"), ("3 Squares", "d² · fd'²"), ("4 σ", "√(… − (…)²) × c"), ("5 CV", "σ/x̄ × 100")],
       "Fifteen-second recap. Mean, deviations, squares, sigma, C V. Lower C V, more consistent.",
       "Five steps. Lower CV = more consistent.",
       "Next video: Karl Pearson's coefficient of correlation and probable error. See you there!",
       "Next: correlation and probable error."),
])]
