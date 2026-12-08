# Business Statistics problem video 3 of 6: Karl Pearson's coefficient of correlation and probable error (his order,
# 8 Dec 2026). Main problem: Extra practice question (Q14), then the previous year paper (Q.P. 54322 Q12, 10 marks).
# Method: deviations from the actual means, r = Σxy / √(Σx² Σy²), PE = 0.6745 (1 − r²) / √n, compared with 6 PE.
# The previous year answer sheet takes the means as 17.6 and 35.7 (rounded); its figures are reproduced exactly below.
from math import sqrt
from plays.bs_common import (col, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, r, f, hook, table_html, marks_scene,
                             steps_scene, sheet_el, worked, quiz, win, recap)

M = lambda v: str(v).replace("-", "−")


def corr(X, Y, mx, my):
    dx = [x - mx for x in X]
    dy = [y - my for y in Y]
    xy = [a * b for a, b in zip(dx, dy)]
    return dict(dx=dx, dy=dy, xy=xy, x2=[a * a for a in dx], y2=[b * b for b in dy],
                Sxy=sum(xy), Sx2=sum(a * a for a in dx), Sy2=sum(b * b for b in dy))


# ---------------------------------------------------------------- Extra practice question (Q14)
X1 = [25, 35, 45, 52, 20, 33, 40, 30]
Y1 = [20, 15, 10, 14, 23, 18, 28, 30]
assert sum(X1) == 280 and sum(Y1) == 158
P = corr(X1, Y1, 35, 19.75)
assert (P["Sxy"], P["Sx2"], P["Sy2"]) == (-253, 768, 337.5)
r1 = P["Sxy"] / sqrt(P["Sx2"] * P["Sy2"])
assert 768 * 337.5 == 259200 and f(sqrt(259200)) == "509.12" and f(r1, 3) == "−0.497"
pe1 = 0.6745 * (1 - r(r1, 3) ** 2) / sqrt(8)
assert f(r(r1, 3) ** 2, 4) == "0.2470" and f(pe1, 4) == "0.1796" and f(6 * 0.1796, 4) == "1.0776"   # = the answer sheet
assert abs(r(r1, 3)) < 6 * 0.1796   # not significant

# ---------------------------------------------------------------- previous year paper, Q.P. 54322 Q12
X2 = [8, 10, 15, 17, 20, 22, 24, 25]
Y2 = [25, 30, 32, 35, 37, 40, 42, 45]
assert sum(X2) == 141 and sum(Y2) == 286
Q = corr(X2, Y2, 17.6, 35.7)
assert (f(Q["Sxy"]), f(Q["Sx2"]), f(Q["Sy2"])) == ("287.26", "277.88", "307.52")   # = the answer sheet
assert f(277.88 * 307.52) == "85453.66" and f(sqrt(85453.66)) == "292.32"
r2 = 287.26 / sqrt(277.88 * 307.52)
rx = sum((x - 17.625) * (y - 35.75) for x, y in zip(X2, Y2)) / sqrt(sum((x - 17.625) ** 2 for x in X2) * sum((y - 35.75) ** 2 for y in Y2))
assert f(r2, 3) == "0.983" and f(rx ** 2, 4) == "0.9657" and f(1 - 0.9657, 4) == "0.0343"   # the sheet squares the exact r
pe2 = 0.6745 * 0.0343 / sqrt(8)
assert f(pe2, 4) == "0.0082" and f(6 * 0.0082, 4) == "0.0492" and r2 > 6 * pe2
# the exact means (17.625, 35.75) give the same r to three places
Qx = corr(X2, Y2, 17.625, 35.75)
assert f(Qx["Sxy"] / sqrt(Qx["Sx2"] * Qx["Sy2"]), 3) == "0.983"
# quick check: r 0.6, PE 0.05 -> 6 PE 0.3 < 0.6 -> significant
assert 6 * 0.05 < 0.6


def num(v, dp):
    if abs(v) < 1e-9:   # 0 × −4.75 is 0, not "−0.00"
        return "0"
    s = f(v, dp)
    if "." in s:
        s = s.rstrip("0").rstrip(".") if dp > 2 else s
    return s


COL7 = ".55fr .55fr .6fr .75fr .95fr .65fr 1.05fr"


def tl(cells, **kw):
    return dict(t=" ¦ ".join(M(c) for c in cells), cols=COL7, **kw)


def rows(X, Y, p, dpx, dpy):
    out = []
    for i in range(len(X)):
        out.append(tl([X[i], Y[i], num(p["dx"][i], dpx), num(p["dy"][i], dpy), num(p["xy"][i], 2), num(p["x2"][i], 2 if dpx else 0),
                       num(p["y2"][i], 4 if dpy == 2 else 2)]))
    return out


R1 = rows(X1, Y1, P, 0, 2)
assert R1[0]["t"] == "25 ¦ 20 ¦ −10 ¦ 0.25 ¦ −2.50 ¦ 100 ¦ 0.0625"
L1 = [
    "x̄ = 280 / 8 = 35,   ȳ = 158 / 8 = 19.75;   x = X − x̄,   y = Y − ȳ",
    tl(["X", "Y", "x", "y", "xy", "x²", "y²"], b=True),
    *R1,
    tl(["280", "158", "", "", "−253", "768", "337.5"], b=True, a="tot"),
    dict(t="Coefficient of correlation", b=True, a="u"),
    "r = Σxy / √(Σx² × Σy²) = −253 / √(768 × 337.5)",
    "= −253 / √2,59,200 = −253 / 509.12",
    dict(t="r = −0.497", b=True, a="box"),
    dict(t="Probable error", b=True, a="u"),
    "PE = 0.6745 × (1 − r²) / √n",
    "= 0.6745 × (1 − 0.2470) / √8 = 0.6745 × 0.7530 / 2.828",
    dict(t="PE = 0.1796", b=True, a="box"),
    "6 PE = 1.0776;  |r| = 0.497 < 6 PE → not significant",
    dict(t="Ans: r = −0.497 (moderate negative), PE = 0.1796", b=True, a="box"),
]
R2 = rows(X2, Y2, Q, 1, 1)
assert R2[0]["t"] == "8 ¦ 25 ¦ −9.6 ¦ −10.7 ¦ 102.72 ¦ 92.16 ¦ 114.49", R2[0]["t"]
L2 = [
    "x̄ = 141 / 8 ≈ 17.6,   ȳ = 286 / 8 ≈ 35.7;   x = X − x̄,   y = Y − ȳ",
    tl(["X", "Y", "x", "y", "xy", "x²", "y²"], b=True),
    *R2,
    tl(["141", "286", "", "", "287.26", "277.88", "307.52"], b=True, a="tot"),
    "r = 287.26 / √(277.88 × 307.52) = 287.26 / √85,453.66",
    "= 287.26 / 292.32",
    dict(t="r = 0.983", b=True, a="box"),
    "r² = 0.9657;  PE = 0.6745 × (1 − 0.9657) / √8 = 0.6745 × 0.0343 / 2.828",
    dict(t="PE = 0.0082", b=True, a="box"),
    "6 PE = 0.0492;  r = 0.983 > 6 PE → significant",
    dict(t="Ans: r = 0.983 (very high positive), PE = 0.0082", b=True, a="box"),
]

Z = dict(zoom=True, zx=800)
S1 = [
    (None, None, "Here's the extra practice question. Compute Karl Pearson's coefficient of correlation, and its probable error. Eight values of x, eight values of y.",
     "Extra practice question: r and PE, 10 marks.", {}),
    (0, 0, "Step one, both means. Sigma X is two eighty, by eight, thirty-five. Sigma Y is one fifty-eight, by eight, nineteen point seven five.",
     "x̄ = 35, ȳ = 19.75.", dict(mark=True)),
    col(1, 10, 0, "Seven columns, filled one at a time. First copy capital X from the question: twenty-five, thirty-five, up to thirty. Total, two eighty.", "Column 1: copy X.", zx=800),
    col(1, 10, 1, "Then capital Y: twenty, fifteen, up to thirty. Total, one fifty-eight.", "Column 2: copy Y.", zx=800),
    col(1, 10, 2, "Small x is X minus thirty-five: minus ten, zero, ten, seventeen, minus fifteen, minus two, five, minus five.", "Column 3: x = X − 35.", zx=800),
    col(1, 10, 3, "Small y is Y minus nineteen point seven five: zero point two five, minus four point seven five, and so on down the column.", "Column 4: y = Y − 19.75.", zx=800),
    col(1, 10, 4, "x y: multiply the two deviations in each row. Watch the signs! Minus ten into zero point two five, minus two point five. Minus into minus is plus. Total: minus two fifty-three.", "Column 5: xy; Σxy = −253.", zx=800),
    col(1, 10, 5, "x square: squares are always plus. Total, seven sixty-eight.", "Column 6: x²; Σx² = 768.", zx=800),
    col(1, 10, 6, "y square. These decimals look heavy, but it's just multiplication. Total, three thirty-seven point five.", "Column 7: y²; Σy² = 337.5.", zx=800, mark=(10, 10)),
    (11, 13, "r equals sigma x y, by the root of sigma x square into sigma y square. Seven sixty-eight into three thirty-seven point five is two lakh fifty-nine thousand two hundred. Root: five hundred nine point one two.",
     "r = −253 / 509.12.", Z),
    (14, 14, "r equals minus zero point four nine seven. Keep the minus sign! It tells the direction: as x goes up, y goes down.",
     "r = −0.497: keep the minus sign.", dict(zoom=True, zx=800, ding=True, mark=True, subscribe=True)),
    (15, 17, "Probable error. Zero point six seven four five, into one minus r square, by root n. r square is zero point two four seven. One minus that, zero point seven five three. Root eight is two point eight two eight.",
     "PE = 0.6745 × 0.7530 / 2.828.", Z),
    (18, 18, "P E: zero point one seven nine six. Box it!", "PE = 0.1796.", dict(zoom=True, zx=800, ding=True, mark=True)),
    (19, 20, "And here's the line many students skip. Six times P E is one point zero seven seven six. r, without its sign, is only zero point four nine seven. Less than six P E, so the correlation is not significant. Write that line, and your answer is complete.",
     "|r| < 6 PE → not significant.", dict(zoom=True, zx=800, ding=True, mark=(19, 20))),
]
QZ = dict(id="qz", kind="quiz", t="r = 0.983 · 1 − r² = 0.0343 · √8 = 2.828<br>PE = 0.6745 × 0.0343 / 2.828 = ?", ans="PE = 0.0082", x=640, y=250)
S2 = [
    (None, None, "Now the previous year paper, Q P five four three two two. Ten marks, the same type. x goes up from eight to twenty-five, and y from twenty-five to forty-five.",
     "Previous year paper (Q.P. 54322), 10 marks.", {}),
    (0, 0, "Means: one forty-one by eight, about seventeen point six. Two eighty-six by eight, about thirty-five point seven. This answer sheet rounds them to one decimal, so the decimals stay short.",
     "x̄ ≈ 17.6, ȳ ≈ 35.7.", dict(mark=True)),
    col(1, 10, 0, "The same seven columns. Copy X: eight up to twenty-five. Total one forty-one.", "Column 1: copy X.", zx=800),
    col(1, 10, 1, "Copy Y: twenty-five up to forty-five. Total two eighty-six.", "Column 2: copy Y.", zx=800),
    col(1, 10, 2, "Small x, X minus seventeen point six: minus nine point six, minus seven point six, up to seven point four.", "Column 3: x = X − 17.6.", zx=800),
    col(1, 10, 3, "Small y, Y minus thirty-five point seven: minus ten point seven, up to nine point three. See how x and y have the same sign in every row? A strong positive relationship is coming.", "Column 4: y = Y − 35.7.", zx=800),
    col(1, 10, 4, "x y: one oh two point seven two, and so on. Total two eighty-seven point two six.", "Column 5: xy; Σ = 287.26.", zx=800),
    col(1, 10, 5, "x square: total two seventy-seven point eight eight.", "Column 6: x²; Σ = 277.88.", zx=800),
    col(1, 10, 6, "y square: total three oh seven point five two.", "Column 7: y²; Σ = 307.52.", zx=800, mark=(10, 10)),
    (11, 13, "r equals two eighty-seven point two six, by the root of eighty-five thousand four hundred fifty-three point six six. That root is two ninety-two point three two. r is zero point nine eight three.",
     "r = 0.983.", dict(zoom=True, zx=800, ding=True, mark=(13, 13))),
    (None, None, "Your turn! Finish the probable error. Everything you need is on the screen. Pause now.",
     "Pause: find PE.", dict(do=[("in", "qz", "pop"), ("quiz", "qz", 6)])),
    (None, None, "Zero point zero zero eight two. Did you get it? Tiny P E, big r. Let's write it.",
     "PE = 0.0082.", dict(do=[("reveal", "qz"), ("ding",)])),
    (14, 15, "r square is zero point nine six five seven. One minus that, zero point zero three four three. P E: zero point zero zero eight two.",
     "PE = 0.0082.", dict(zoom=True, zx=800, ding=True, mark=(15, 15), first=[("out", "qz")])),
    (16, 17, "Six P E is zero point zero four nine two. r is far bigger, so the correlation is significant. Very high positive correlation. Ten marks, done!",
     "r > 6 PE → significant.", dict(zoom=True, zx=800, ding=True, mark=(16, 17))),
]

TITLE = "Business Statistics · Correlation and Probable Error"
MAP = ["Start", "Steps", "Extra practice", "Previous year", "Traps"]
HOOKT = table_html([["x", "25", "35", "45", "52", "20", "33", "40", "30"], ["y", "20", "15", "10", "14", "23", "18", "28", "30"]], size=28)

LESSONS = [dict(n=3, id="bs-correlation", file="business-statistics-3-correlation-probable-error", title=TITLE, map=MAP, **VOICE, slides=[
 hook("Karl Pearson's r and probable error", "Start", HOOKT,
      "Two answers: r and PE. Ten marks.", "⚠ One last line decides full marks. Stay till the end of the problem.",
      "Eight x values, eight y values. Find Karl Pearson's coefficient of correlation and its probable error. Ten marks.",
      "r and PE: ten marks.",
      "It's one table with seven columns, and two formulas. By the end, you'll do it without fear. No tension, only steps!",
      "Seven columns, two formulas.",
      "And stay till the end of the problem: there's one last line that many students skip, and it decides full marks.",
      "One last line decides full marks."),
 marks_scene("Start", "How it comes in the exam", [
     ("m1", "10 marks", "Karl Pearson's r<br>and its probable error", BLUE),
     ("m2", "2 marks", "Write the formula<br>of probable error", GREEN),
     ("m3", "Previous year", "Q.P. 54322<br>r and PE, 10 marks", RED)],
     [("Here's how it comes. Ten marks: find r and its probable error.", "10 marks: r and PE."),
      ("Two marks: just the formula of probable error. Easy marks, so learn it today.", "2 marks: the PE formula."),
      ("And your previous year paper asked exactly this ten-mark type.", "The previous year paper asked the same type."),
      ("Extra practice question first, slowly. Then the previous year question.", "Extra practice first, then the previous year.")]),
 steps_scene("Steps", "The 5 steps (and 3 formulas)", [
     ("Means", "x̄ = ΣX/n · ȳ = ΣY/n"), ("Deviations", "x = X − x̄ · y = Y − ȳ"), ("Columns", "xy · x² · y²"),
     ("r", "Σxy / √(Σx²Σy²)"), ("PE", "and the 6 PE test")],
     ["r = Σxy / √(Σx² × Σy²)", "PE = 0.6745 × (1 − r²) / √n", "|r| > 6 PE → significant · |r| < 6 PE → not significant"],
     [("Five steps. One: both means. Two: deviations, small x and small y. Three: the columns x y, x square, y square.",
       "Means · deviations · columns.", [("in", "s0", "pop"), ("in", "s1", "pop"), ("in", "s2", "pop")]),
      ("Four: r. Five: the probable error, and the six P E test.", "r · PE.", [("in", "s3", "pop"), ("in", "s4", "pop")]),
      ("The r formula: sigma x y, by root of sigma x square into sigma y square.", "r formula.", [("in", "fm0", "left")]),
      ("The P E formula: zero point six seven four five, into one minus r square, by root n.", "PE formula.", [("in", "fm1", "left")]),
      ("And the test: if r is more than six P E, the correlation is significant. If less, it's not. Screenshot this card!", "The 6 PE test.",
       [("in", "fm2", "left"), ("key", "5 steps · 3 formulas")])]),
 dict(kind="scene", title="What r tells you", section="Steps", theme="sky", els=[
   dict(id="a", kind="card", title="r = −1", body="perfect negative<br>x up → y down", x=240, y=170, w=330, color=RED),
   dict(id="b", kind="card", title="r = 0", body="no correlation", x=640, y=170, w=330, color=GREY),
   dict(id="c", kind="card", title="r = +1", body="perfect positive<br>x up → y up", x=1040, y=170, w=330, color=GREEN),
   dict(id="t", kind="text", t="r is always between −1 and +1. More than 1? Recheck your working!", x=640, y=380, w=1100, size=30, color=BLUE),
  ], beats=[
   dict(do=[("in", "a", "left"), ("in", "b", "pop"), ("in", "c", "right")],
        say="One quick picture before we start. r runs from minus one to plus one. Minus one: perfect negative. Zero: no relation. Plus one: perfect positive.",
        en="r: from −1 to +1."),
   dict(do=[("in", "t", "up"), ("shake", "t")],
        say="So if you ever get r more than one, stop. Something is wrong in your working. That's a free check!",
        en="r > 1? Recheck!"),
  ]),
 worked("Extra practice question · r and probable error", "Extra practice",
        [dict(id="q", kind="raw", html=table_html([["x", "y"]] + [[str(a), str(b)] for a, b in zip(X1, Y1)], size=17), x=170, y=230),
         dict(id="src", kind="text", t="Extra practice question<br>10 marks", x=170, y=490, w=300, size=20, color=GREY)],
        sheet_el(L1, "Answer sheet · Extra practice question", x=800, w=900, size=19), S1),
 win("Done!", "Extra practice", "r and PE done! ✓", "Now the previous year paper", "Extra practice question, done! Now the previous year paper. You already know every step.", "Now the previous year paper."),
 quiz("Pause and try", "Previous year", "x: 8, 10, 15, 17, 20, 22, 24, 25<br>Find x̄.", "x̄ = 141 / 8 = 17.625 ≈ 17.6",
      "Warm-up from the previous year question. Pause and find the mean of x.", "Pause: find x̄.",
      "One forty-one by eight: seventeen point six two five. The answer sheet writes about seventeen point six.", "x̄ ≈ 17.6."),
 worked("Previous year paper · Q.P. 54322, 10 marks", "Previous year",
        [dict(id="q", kind="raw", html=table_html([["x", "y"]] + [[str(a), str(b)] for a, b in zip(X2, Y2)], size=17), x=170, y=230),
         dict(id="src", kind="text", t="Q.P. 54322<br>10 marks", x=170, y=490, w=300, size=20, color=GREY), QZ],
        sheet_el(L2, "Answer sheet · Previous year paper (Q.P. 54322)", x=800, w=900, size=19), S2),
 quiz("Quick check", "Traps", "r = 0.6 and PE = 0.05.<br>Is the correlation significant?", "Yes: 6 PE = 0.3, and 0.6 > 0.3",
      "Quick check! r is zero point six, and P E is zero point zero five. Pause: is it significant?", "Quick check: significant?",
      "Six P E is zero point three. r is zero point six, bigger. So yes, significant!", "Yes: r > 6 PE."),
 dict(kind="points", title="The traps that cost marks", section="Traps", lines=[
   "✗ Dropping the **minus sign** of r → it shows the **direction**",
   "✗ Sign slips in **xy**: minus × minus = **plus**",
   "✗ r **more than 1** → a mistake in the working, recheck",
   "✗ PE with **r** instead of **r²**, or without **√n**",
   "✗ No conclusion → always compare r with **6 PE**",
   "✓ Checklist: means · x, y · xy, x², y² · r · PE · **6 PE line**"],
  beats=[
   dict(show=0, say="The traps. One: dropping the minus sign of r. The sign is the direction.", en="Keep the sign of r."),
   dict(show=1, say="Two: sign slips in x y. Minus into minus is plus.", en="Minus × minus = plus."),
   dict(show=2, say="Three: r more than one means a mistake. Recheck.", en="r > 1: recheck."),
   dict(show=3, say="Four: the P E formula needs r square, and root n at the bottom.", en="PE: r² and √n."),
   dict(show=4, say="Five, the one I promised: always end with the six P E line. Significant or not.", en="Always the 6 PE line."),
   dict(show=5, say="Checklist: means, deviations, the three columns, r, P E, and the six P E line.", en="Means · deviations · columns · r · PE · 6 PE."),
  ]),
 recap("Traps", 3, [("1 Means", "x̄ · ȳ"), ("2 Deviations", "x · y"), ("3 Columns", "xy · x² · y²"), ("4 r", "Σxy / √(Σx²Σy²)"), ("5 PE", "and 6 PE")],
       "Fifteen-second recap. Means, deviations, three columns, r, and P E with the six P E test.",
       "Five steps: r and PE.",
       "Next video: regression equations, and how to estimate one value from the other. See you there!",
       "Next: regression equations."),
])]
