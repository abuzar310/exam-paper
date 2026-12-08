# Business Statistics problem video 4 of 6: regression equations (his order, 8 Dec 2026). Main problem: Extra practice
# question (Q8: x on y from means, standard deviations and r; estimate x when y = 50), then the previous year paper
# (Q.P. 54322: Q7 from totals, 5 marks; Q13 two equations from raw data, 10 marks, solved in the predicted-questions
# sheet as Q42). Every figure computed and asserted below against the solved answer sheets.
from plays.bs_common import (col, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, r, f, hook, table_html, marks_scene,
                             steps_scene, sheet_el, worked, quiz, win, recap)

M = lambda v: str(v).replace("-", "−")

# ---------------------------------------------------------------- Extra practice question (Q8)
xb, yb, sx, sy, rr = 39.5, 47.5, 10.8, 17.8, 0.75
bxy = r(rr * sx / sy, 3)
assert bxy == 0.455
k = r(bxy * yb, 2)
assert k == 21.61 and f(xb - k) == "17.89"
est = r(bxy * 50, 2) + r(xb - k, 2)
assert r(bxy * 50, 2) == 22.75 and f(est) == "40.64"   # = the answer sheet

# ---------------------------------------------------------------- previous year paper, Q.P. 54322 Q7 (from totals)
N7, xb7, yb7, Sdx2, Sdy2, Sdxdy = 20, 4, 2, 1680, 320, 480
bxy7, byx7 = Sdxdy / Sdy2, Sdxdy / Sdx2
assert bxy7 == 1.5 and f(byx7, 4) == "0.2857" and f(byx7) == "0.29"
assert xb7 - bxy7 * yb7 == 1 and f(yb7 - 0.29 * xb7) == "0.84" and 1.5 * 7 + 1 == 11.5   # = the answer sheet

# ---------------------------------------------------------------- previous year paper, Q.P. 54322 Q13 (raw data)
X = [25, 28, 35, 32, 31, 36, 29, 38, 34, 32]
Y = [43, 46, 49, 41, 36, 32, 31, 30, 33, 29]
assert sum(X) == 320 and sum(Y) == 370
dx = [x - 32 for x in X]
dy = [y - 37 for y in Y]
Sdx2b, Sdy2b, Sdxdyb = sum(a * a for a in dx), sum(b * b for b in dy), sum(a * b for a, b in zip(dx, dy))
assert (sum(dx), sum(dy), Sdx2b, Sdy2b, Sdxdyb) == (0, 0, 140, 468, -93)
byx13, bxy13 = Sdxdyb / Sdx2b, Sdxdyb / Sdy2b
assert f(byx13, 4) == "−0.6643" and f(bxy13, 4) == "−0.1987"
assert f(0.6643 * 32) == "21.26" and f(37 + 0.6643 * 32) == "58.26"   # y = −0.66x + 58.26
assert f(0.1987 * 37) == "7.35" and f(32 + 0.1987 * 37) == "39.35"    # x = −0.20y + 39.35 (= the answer sheet)

L1 = [
    "Estimate x when y is given → regression of x on y",
    "bxy = r × σx / σy = 0.75 × 10.8 / 17.8",
    dict(t="bxy = 0.455", b=True, a="box"),
    "x − x̄ = bxy (y − ȳ)",
    "x − 39.5 = 0.455 (y − 47.5)",
    "x − 39.5 = 0.455y − 21.61",
    "x = 0.455y − 21.61 + 39.5",
    dict(t="x = 0.455y + 17.89", b=True, a="box"),
    "When y = 50:  x = 0.455 (50) + 17.89",
    "= 22.75 + 17.89",
    dict(t="x = 40.64", b=True, a="box"),
]
L2 = [
    "N = 20,  x̄ = 4,  ȳ = 2,  Σdx² = 1,680,  Σdy² = 320,  Σdxdy = 480",
    "bxy = Σdxdy / Σdy² = 480 / 320 = 1.5",
    "byx = Σdxdy / Σdx² = 480 / 1,680 = 0.2857 ≈ 0.29",
    dict(t="x on y", b=True, a="u"),
    "x − 4 = 1.5 (y − 2)  →  x − 4 = 1.5y − 3",
    dict(t="x = 1.5y + 1", b=True, a="box"),
    dict(t="y on x", b=True, a="u"),
    "y − 2 = 0.29 (x − 4)  →  y − 2 = 0.29x − 1.16",
    dict(t="y = 0.29x + 0.84", b=True, a="box"),
    "When y = 7:  x = 1.5 (7) + 1 = 10.5 + 1",
    dict(t="x = 11.5", b=True, a="box"),
]
COL7 = ".6fr .6fr .8fr .8fr .7fr .7fr .9fr"


def tl(cells, **kw):
    return dict(t=" ¦ ".join(M(c) for c in cells), cols=COL7, **kw)


L3 = [
    "x̄ = 320 / 10 = 32,   ȳ = 370 / 10 = 37",
    tl(["x", "y", "dx", "dy", "dx²", "dy²", "dxdy"], b=True),
    *[tl([x, y, a, b, a * a, b * b, a * b]) for x, y, a, b in zip(X, Y, dx, dy)],
    tl(["320", "370", "0", "0", "140", "468", "−93"], b=True, a="tot"),
    "byx = Σdxdy / Σdx² = −93 / 140 = −0.6643",
    "bxy = Σdxdy / Σdy² = −93 / 468 = −0.1987",
    dict(t="y on x", b=True, a="u"),
    "y − 37 = −0.6643 (x − 32)  →  y − 37 = −0.6643x + 21.26",
    dict(t="y = −0.66x + 58.26", b=True, a="box"),
    dict(t="x on y", b=True, a="u"),
    "x − 32 = −0.1987 (y − 37)  →  x − 32 = −0.1987y + 7.35",
    dict(t="x = −0.20y + 39.35", b=True, a="box"),
]

Z = dict(zoom=True)
S1 = [
    (None, None, "Here's the extra practice question. No table at all. Just five numbers: x bar thirty-nine point five, y bar forty-seven point five, sigma x ten point eight, sigma y seventeen point eight, and r zero point seven five. Estimate x when y is fifty.",
     "Extra practice question: estimate x when y = 50.", {}),
    (0, 0, "Now listen carefully. This is the trap. We want x, so x must be on the left. That's the regression of x on y. Pick y on x by mistake, and the whole answer goes wrong.",
     "THE TRAP: want x → use x on y.", dict(zoom=True, mark=True)),
    (1, 2, "Step two, the regression coefficient b x y. r into sigma x by sigma y. Zero point seven five into ten point eight, by seventeen point eight. Zero point four five five.",
     "bxy = r σx / σy = 0.455.", dict(zoom=True, ding=True, mark=(2, 2), subscribe=True)),
    (3, 4, "Step three, the equation. x minus x bar equals b x y into y minus y bar. Put the numbers in.",
     "x − 39.5 = 0.455 (y − 47.5).", Z),
    (5, 6, "Open the bracket. Zero point four five five into forty-seven point five is twenty-one point six one. Then move thirty-nine point five to the right side.",
     "0.455 × 47.5 = 21.61.", Z),
    (7, 7, "x equals zero point four five five y, plus seventeen point eight nine. That's the regression equation. Box it!",
     "x = 0.455y + 17.89.", dict(zoom=True, ding=True, mark=True)),
    (8, 9, "Last step, the estimate. Put y equals fifty. Zero point four five five into fifty, twenty-two point seven five. Plus seventeen point eight nine.",
     "x = 22.75 + 17.89.", Z),
    (10, 10, "x equals forty point six four. Five marks, in five lines. Box it, and the marks are in your pocket!",
     "x = 40.64.", dict(zoom=True, ding=True, mark=True)),
]
S2 = [
    (None, None, "Previous year paper, Q P five four three two two, five marks. Here they give totals instead of the data: N twenty, the two means, sigma d x square, sigma d y square, and sigma d x d y. Find both equations, and x when y is seven.",
     "Previous year paper (Q.P. 54322): from totals, 5 marks.", {}),
    (0, 2, "With totals, the coefficients come from sums. b x y is sigma d x d y by sigma d y square: four eighty by three twenty, one point five. b y x is four eighty by sixteen eighty: zero point two nine.",
     "bxy = 1.5 · byx = 0.29.", dict(zoom=True, mark=(1, 2))),
    (3, 5, "x on y: x minus four equals one point five into y minus two. That's one point five y minus three. So x equals one point five y plus one.",
     "x = 1.5y + 1.", dict(zoom=True, ding=True, mark=(5, 5))),
    (6, 8, "y on x: y minus two equals zero point two nine into x minus four. So y equals zero point two nine x plus zero point eight four.",
     "y = 0.29x + 0.84.", dict(zoom=True, ding=True, mark=(8, 8))),
    (9, 10, "And x when y is seven? We want x, so the x on y equation. One point five into seven plus one: eleven point five. Done!",
     "x = 11.5.", dict(zoom=True, ding=True, mark=(10, 10))),
]
QZ = dict(id="qz", kind="quiz", t="Σdxdy = −93 · Σdx² = 140<br>byx = Σdxdy / Σdx² = ?", ans="byx = −0.6643", x=640, y=250)
S3 = [
    (None, None, "And the ten-mark question from the previous year paper. Ten pairs of x and y. Obtain the two regression equations.",
     "Previous year paper (Q.P. 54322): two equations, 10 marks.", {}),
    (0, 0, "Means first. Sigma x is three twenty, by ten, thirty-two. Sigma y is three seventy, by ten, thirty-seven. Whole numbers, lucky us!",
     "x̄ = 32, ȳ = 37.", dict(mark=True)),
    col(1, 12, 0, "Seven columns, one at a time. Copy x from the question: twenty-five, twenty-eight, up to thirty-two. Total three twenty.", "Column 1: copy x.", zx=820),
    col(1, 12, 1, "Copy y: forty-three, forty-six, up to twenty-nine. Total three seventy.", "Column 2: copy y.", zx=820),
    col(1, 12, 2, "d x is x minus thirty-two: minus seven, minus four, three, zero, minus one, four, minus three, six, two, zero. The total is zero: that's your check.", "Column 3: dx = x − 32; Σdx = 0 ✓.", zx=820),
    col(1, 12, 3, "d y is y minus thirty-seven: six, nine, twelve, four, minus one, minus five, minus six, minus seven, minus four, minus eight. Total zero again.", "Column 4: dy = y − 37; Σdy = 0 ✓.", zx=820),
    col(1, 12, 4, "d x square: forty-nine, sixteen, nine, and so on. Total one forty.", "Column 5: dx²; Σ = 140.", zx=820),
    col(1, 12, 5, "d y square: thirty-six, eighty-one, and so on. Total four sixty-eight.", "Column 6: dy²; Σ = 468.", zx=820),
    col(1, 12, 6, "d x d y. Careful with the signs: plus into minus is minus. Total: minus ninety-three.", "Column 7: dxdy; Σ = −93.", zx=820, mark=(12, 12)),
    (None, None, "Your turn. Pause, and find b y x.", "Pause: find byx.", dict(do=[("in", "qz", "pop"), ("quiz", "qz", 6)])),
    (None, None, "Minus ninety-three by one forty: minus zero point six six four three. The minus sign stays!", "byx = −0.6643.", dict(do=[("reveal", "qz"), ("ding",)])),
    (13, 14, "Write both coefficients. b y x, minus zero point six six four three. b x y, minus ninety-three by four sixty-eight, minus zero point one nine eight seven.",
     "byx = −0.6643 · bxy = −0.1987.", dict(zoom=True, zx=820, mark=(13, 14), first=[("out", "qz")])),
    (15, 17, "y on x: y minus thirty-seven equals minus zero point six six four three into x minus thirty-two. Open the bracket and move thirty-seven across. y equals minus zero point six six x, plus fifty-eight point two six.",
     "y = −0.66x + 58.26.", dict(zoom=True, zx=820, ding=True, mark=(17, 17))),
    (18, 20, "x on y, the same way. x equals minus zero point two zero y, plus thirty-nine point three five. Both equations, boxed. Ten marks!",
     "x = −0.20y + 39.35.", dict(zoom=True, zx=820, ding=True, mark=(20, 20))),
]

TITLE = "Business Statistics · Regression Equations"
MAP = ["Start", "Steps", "Extra practice", "Previous year", "Traps"]
HOOK = ('<div style="background:#fffdf6;border-radius:16px;padding:18px 34px;font-size:32px;line-height:1.5;color:#1d2433;text-align:center;'
        'border:4px solid #ffd76a">x̄ = 39.5 · ȳ = 47.5 · σx = 10.8 · σy = 17.8 · r = 0.75<br><b style="color:#9b2c1d">Estimate x when y = 50</b></div>')

LESSONS = [dict(n=4, id="bs-regression", file="business-statistics-4-regression-equations", title=TITLE, map=MAP, **VOICE, slides=[
 hook("Regression: predict x in 5 lines", "Start", HOOK,
      "Five numbers in. One prediction out.", "⚠ Pick the wrong equation and every line after it is wrong.",
      "Five numbers. One question: estimate x when y is fifty. That's a regression problem.",
      "Estimate x when y = 50.",
      "By the end of this video, you'll do it in five lines. No tension, only steps!",
      "Five lines. No tension, only steps!",
      "But first you must choose the right equation. Choose wrong, and every line after it is wrong. I'll show you the one-second rule.",
      "The right equation: a one-second rule."),
 marks_scene("Start", "How it comes in the exam", [
     ("m1", "5 marks", "Means, σ and r given<br>estimate one value", GREEN),
     ("m2", "5 marks", "Totals given<br>(previous year paper)", PURPLE),
     ("m3", "10 marks", "Raw x and y data<br>(previous year paper)", RED)],
     [("Here's how it comes. Five marks: means, standard deviations and r are given. Find the equation and estimate a value.", "5 marks: from means, σ and r."),
      ("Five marks: only totals are given. Your previous year paper asked this one.", "5 marks: from totals (previous year)."),
      ("Ten marks: raw x and y values, both equations. Also in your previous year paper.", "10 marks: from raw data (previous year)."),
      ("Extra practice question first, slowly. Then both previous year questions.", "Extra practice first, then the previous year.")]),
 steps_scene("Steps", "The 5 steps (and 3 formulas)", [
     ("Means", "x̄ and ȳ"), ("Coefficients", "bxy and byx"), ("Equation", "x − x̄ = bxy (y − ȳ)"),
     ("Simplify", "x = a + b·y"), ("Estimate", "put the value in")],
     ["bxy = r × σx / σy  ·  byx = r × σy / σx", "bxy = Σdxdy / Σdy²  ·  byx = Σdxdy / Σdx²", "x − x̄ = bxy (y − ȳ)  ·  y − ȳ = byx (x − x̄)"],
     [("Five steps. One: the means. Two: the regression coefficients, b x y and b y x. Three: the equation.",
       "Means · coefficients · equation.", [("in", "s0", "pop"), ("in", "s1", "pop"), ("in", "s2", "pop")]),
      ("Four: simplify it to x equals something plus something y. Five: put in the value and estimate.", "Simplify · estimate.",
       [("in", "s3", "pop"), ("in", "s4", "pop")]),
      ("The coefficients, when sigma and r are given: b x y is r into sigma x by sigma y. b y x is r into sigma y by sigma x.", "From σ and r.", [("in", "fm0", "left")]),
      ("When sums are given: b x y is sigma d x d y by sigma d y square. b y x is sigma d x d y by sigma d x square.", "From sums.", [("in", "fm1", "left")]),
      ("And the two equations. Screenshot this card!", "The two equations.", [("in", "fm2", "left"), ("key", "5 steps · 3 formulas")])]),
 dict(kind="scene", title="The one-second rule", section="Steps", theme="gold", els=[
   dict(id="a", kind="card", title="Want x?", body="use **x on y**<br>x − x̄ = bxy (y − ȳ)", x=380, y=190, w=420, color=BLUE),
   dict(id="b", kind="card", title="Want y?", body="use **y on x**<br>y − ȳ = byx (x − x̄)", x=900, y=190, w=420, color=GREEN),
   dict(id="t", kind="text", t="The one you want goes on the left. That's it.", x=640, y=400, w=1100, size=34, color=RED),
  ], beats=[
   dict(do=[("in", "a", "left"), ("in", "b", "right")],
        say="Here's the one-second rule. Want x? Use x on y. Want y? Use y on x.",
        en="Want x → x on y. Want y → y on x."),
   dict(do=[("in", "t", "up"), ("pulse", "t"), ("ding",)],
        say="The one you want sits on the left side of the equation. That's it. One second, no confusion.",
        en="What you want goes on the left."),
  ]),
 worked("Extra practice question · estimate x when y = 50", "Extra practice",
        [dict(id="q", kind="card", title="Extra practice question", body="x̄ = 39.5, ȳ = 47.5<br>σx = 10.8, σy = 17.8<br>r = 0.75<br>Estimate x when y = 50.", x=220, y=220, w=380, color=BLUE),
         dict(id="src", kind="text", t="5 marks", x=220, y=420, w=360, size=22, color=GREY)],
        sheet_el(L1, "Answer sheet · Extra practice question", x=870, w=740), S1),
 win("Done!", "Extra practice", "Regression done! ✓", "Now the previous year paper", "Extra practice question, done! Now two questions from the previous year paper.", "Now the previous year paper."),
 quiz("Pause and try", "Previous year", "bxy = 1.5 · x̄ = 4 · ȳ = 2<br>Write the regression equation of x on y.", "x − 4 = 1.5 (y − 2) → x = 1.5y + 1",
      "Warm-up. b x y is one point five, x bar four, y bar two. Pause and write the equation of x on y.", "Pause: x on y?",
      "x minus four equals one point five into y minus two. So x equals one point five y plus one. Now the full question.", "x = 1.5y + 1."),
 worked("Previous year paper · from totals, 5 marks", "Previous year",
        [dict(id="q", kind="card", title="Q.P. 54322 · 5 marks", body="N = 20, x̄ = 4, ȳ = 2<br>Σdx² = 1,680, Σdy² = 320<br>Σdxdy = 480<br>Two equations; x when y = 7.", x=220, y=220, w=380, color=PURPLE),
         dict(id="src", kind="text", t="Previous year paper", x=220, y=420, w=360, size=22, color=GREY)],
        sheet_el(L2, "Answer sheet · Previous year paper (Q.P. 54322)", x=870, w=740), S2),
 worked("Previous year paper · two equations, 10 marks", "Previous year",
        [dict(id="q", kind="raw", html=table_html([["x", "y"]] + [[str(a), str(b)] for a, b in zip(X, Y)], size=16), x=170, y=240),
         dict(id="src", kind="text", t="Q.P. 54322<br>10 marks", x=170, y=505, w=300, size=20, color=GREY), QZ],
        sheet_el(L3, "Answer sheet · Previous year paper (Q.P. 54322)", x=820, w=860, size=19, rh=30), S3),
 quiz("Quick check", "Traps", "You must estimate y when x = 10.<br>Which equation do you use?", "y on x: y − ȳ = byx (x − x̄)",
      "Quick check! You must estimate y when x is ten. Pause: which equation?", "Quick check: which equation?",
      "Y on x. You want y, so y goes on the left. The one-second rule!", "y on x."),
 dict(kind="points", title="The traps that cost marks", section="Traps", lines=[
   "✗ Wrong equation → **want x: x on y** · **want y: y on x**",
   "✗ Mixing **σx / σy** in bxy → bxy = r × **σx / σy**",
   "✗ bxy with **Σdx²** → bxy = Σdxdy / **Σdy²**",
   "✗ Losing the **minus sign** when opening the bracket",
   "✗ Stopping at the equation → finish the **estimate** if asked",
   "✓ Checklist: means · bxy, byx · equation · simplify · **estimate, boxed**"],
  beats=[
   dict(show=0, say="The traps. One, the big one: the wrong equation. Want x, x on y. Want y, y on x.", en="Want x: x on y."),
   dict(show=1, say="Two: in b x y, sigma x goes on top. r into sigma x by sigma y.", en="bxy = r σx / σy."),
   dict(show=2, say="Three: from sums, b x y divides by sigma d y square.", en="bxy = Σdxdy / Σdy²."),
   dict(show=3, say="Four: minus signs when you open the bracket.", en="Signs in the bracket."),
   dict(show=4, say="Five: if they ask for an estimate, finish it. The equation alone is not the answer.", en="Finish the estimate."),
   dict(show=5, say="Checklist: means, coefficients, equation, simplify, estimate, and box it.", en="Means · b · equation · simplify · estimate."),
  ]),
 recap("Traps", 4, [("1 Means", "x̄ · ȳ"), ("2 b", "bxy · byx"), ("3 Equation", "x − x̄ = bxy (y − ȳ)"), ("4 Simplify", "x = a + by"), ("5 Estimate", "put the value in")],
       "Fifteen-second recap. Means, coefficients, equation, simplify, estimate. And the one-second rule: what you want goes on the left.",
       "Five steps + the one-second rule.",
       "Next video: geometric mean and harmonic mean, using log tables. See you there!",
       "Next: GM and HM with logs."),
])]
