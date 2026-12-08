# Business Statistics problem video 5 of 6: geometric mean and harmonic mean using log tables (his order, 8 Dec 2026).
# Main problem: Extra practice question (Q6: GM and HM of 3468, 648.5, 28.84, 0.8964, 0.000864), then the previous year
# paper (Q.P. 54322 Q5: GM of 20, 350, 450, 600, 861, 958). Log and antilog readings are checked below against the
# four-figure tables in notes/business-statistics/log-and-antilog*.md (row, column, mean difference).
# Note: the 54322 answer sheet gives GM = 340.52 (a calculator on the unrounded 2.53215); the antilog table gives 3406, i.e. 340.6,
# which is what a student gets with the tables, so the video shows 340.6 and says why the two differ.
import math, os, re
from plays.bs_common import (col, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, r, f, hook, table_html, marks_scene,
                             steps_scene, sheet_el, worked, quiz, win, recap)

NOTES = os.path.join(os.path.dirname(__file__), "..", "..", "..", "notes", "business-statistics")


def load(name):
    t = {}
    for line in open(os.path.join(NOTES, name), encoding="utf-8"):
        m = re.match(r"\| (\d\d|\.\d\d) \|(.*)", line)
        if m:
            t[m.group(1)] = [c.strip() for c in m.group(2).split("|") if c.strip()]
    return t


LOG, ALOG = load("log-and-antilog.md"), load("log-and-antilog-2.md")


def mantissa(digits):
    """Four significant digits 'abcd' -> table entry (row ab, column c) + mean difference (column d)."""
    row, c, d = digits[:2], int(digits[2]), int(digits[3])
    e = int(LOG[row][c])
    md = int(LOG[row][9 + d]) if d else 0
    assert e + md == round(math.log10(int(digits) / 1000) * 10000), digits
    return e, md, e + md


def antilog(m4):
    """Mantissa .abcd -> antilog table row .ab, column c, mean difference d -> four digits."""
    s = f"{m4:.4f}"[2:]
    row, c, d = "." + s[:2], int(s[2]), int(s[3])
    e = int(ALOG[row][c])
    md = int(ALOG[row][9 + d]) if d else 0
    return e, md, e + md


def char(x):
    return math.floor(math.log10(x))


# ---------------------------------------------------------------- Extra practice question (Q6)
X6 = [3468, 648.5, 28.84, 0.8964, 0.000864]
DIG6 = ["3468", "6485", "2884", "8964", "8640"]
M6 = [mantissa(dg) for dg in DIG6]
C6 = [char(x) for x in X6]
assert C6 == [3, 2, 1, -1, -4] and [m[2] for m in M6] == [5401, 8119, 4600, 9525, 9365]   # = the answer sheet
assert sum(C6) == 1 and sum(m[2] for m in M6) == 37010
S6 = sum(C6) + sum(m[2] for m in M6) / 10000
assert f(S6, 4) == "4.7010" and f(S6 / 5, 4) == "0.9402"
a6 = antilog(0.9402)
assert a6 == (8710, 4, 8714)   # -> 8.714 (characteristic 0: one digit before the point), = the answer sheet
REC = [1 / x for x in X6]
REC_S = ["0.000288", "0.001542", "0.034674", "1.115573", "1157.407407"]
assert [f(v, 6) for v in REC] == REC_S
SR = sum(float(s) for s in REC_S)
assert f(SR, 6) == "1158.559484" and f(5 / SR, 6) == "0.004316"   # = the answer sheet

# ---------------------------------------------------------------- previous year paper, Q.P. 54322 Q5
X5 = [20, 350, 450, 600, 861, 958]
DIG5 = ["2000", "3500", "4500", "6000", "8610", "9580"]
M5 = [mantissa(dg) for dg in DIG5]
C5 = [char(x) for x in X5]
L5v = [c + m[2] / 10000 for c, m in zip(C5, M5)]
assert [f(v, 4) for v in L5v] == ["1.3010", "2.5441", "2.6532", "2.7782", "2.9350", "2.9814"]   # = the answer sheet
assert f(sum(L5v), 4) == "15.1929" and f(sum(L5v) / 6, 4) == "2.5322"
a5 = antilog(0.5322)
assert a5 == (3404, 2, 3406)   # characteristic 2 -> three digits before the point: 340.6
assert abs(10 ** (15.1929 / 6) - 340.52) < 0.01   # the answer sheet's figure: a calculator on the unrounded 2.53215
# quick checks: log 0.0567 has characteristic -2; Σ log x = 6, n = 3 -> antilog 2 = 100
assert char(0.0567) == -2 and 10 ** (6 / 3) == 100

LOGS6 = ["3.5401", "2.8119", "1.4600", "−1 + 0.9525", "−4 + 0.9365"]
L1 = [
    "Characteristic = digits before the point − 1",
    dict(t="x ¦ log x ¦ 1/x", b=True),
    *[dict(t=f"{x} ¦ {lg} ¦ {rc}") for x, lg, rc in zip(["3468", "648.5", "28.84", "0.8964", "0.000864"], LOGS6, REC_S)],
    dict(t="n = 5 ¦ 4.7010 ¦ 1158.559484", b=True, a="tot"),
    "Characteristics: 3 + 2 + 1 − 1 − 4 = 1",
    "Mantissae: 0.5401 + 0.8119 + 0.4600 + 0.9525 + 0.9365 = 3.7010",
    "Σ log x = 1 + 3.7010 = 4.7010",
    "GM = Antilog (Σ log x / n) = Antilog (4.7010 / 5)",
    "= Antilog 0.9402  (row .94, col 0: 8710; MD 2: +4 → 8714)",
    dict(t="GM = 8.714", b=True, a="box"),
    "HM = n / Σ(1/x) = 5 / 1158.559484",
    dict(t="HM = 0.004316", b=True, a="box"),
]
L2 = [
    dict(t="x ¦ log x", b=True),
    *[dict(t=f"{x} ¦ {f(v, 4)}") for x, v in zip(X5, L5v)],
    dict(t="n = 6 ¦ Σ log x = 15.1929", b=True, a="tot"),
    "GM = Antilog (15.1929 / 6) = Antilog 2.5322",
    "Antilog .5322: row .53, col 2 → 3404; MD 2 → +2 → 3406",
    "Characteristic 2 → three digits before the point",
    dict(t="GM = 340.6", b=True, a="box"),
]

Z = dict(zoom=True)
S1 = [
    (None, None, "Here's the extra practice question. Find the harmonic mean and geometric mean of three thousand four hundred sixty-eight, six forty-eight point five, twenty-eight point eight four, zero point eight nine six four, and zero point zero zero zero eight six four.",
     "Extra practice question: GM and HM, 5 marks.", {}),
    (0, 0, "Step one for every number: the characteristic. Count the digits before the decimal point, and subtract one.",
     "Characteristic = digits before the point − 1.", dict(mark=True)),
    col(1, 7, 0, "Three columns: x, log x, and one by x. First copy the x values from the question. Five values, so n is five.",
        "Column 1: copy x; n = 5."),
    col(1, 4, 1, "Now the log column, top to bottom. Three four six eight: four digits, characteristic three, mantissa point five four zero one. Six forty-eight point five: characteristic two, point eight one one nine. Twenty-eight point eight four: characteristic one, point four six zero zero.",
        "log column: 3.5401 · 2.8119 · 1.4600."),
    col(5, 5, 1, "Now the tricky ones. Zero point eight nine six four: nothing before the point, no zeros after it. Characteristic minus one. Mantissa point nine five two five. The mantissa is always positive!",
        "0.8964 → −1 + 0.9525.", mark=True),
    col(6, 6, 1, "And here's the trap I promised. Zero point zero zero zero eight six four. Three zeros after the point, so the characteristic is minus four. Not minus three! Zeros plus one, with a minus sign.",
        "THE TRAP: 0.000864 → characteristic −4.", mark=True),
    (8, 10, "Add the logs in two parts. Characteristics: three plus two plus one, minus one, minus four. That's one. Mantissae: three point seven zero one zero. Total: four point seven zero one zero.",
     "Σ log x = 1 + 3.7010 = 4.7010.", dict(zoom=True)),
    col(7, 7, 1, "Write that total at the bottom of the log column.", "Σ log x = 4.7010.", mark=True),
    (11, 12, "G M is the antilog of sigma log x by n. Four point seven zero one zero by five, zero point nine four zero two. In the antilog table: row point nine four, column zero, eight seven one zero. Mean difference two: plus four. Eight seven one four.",
     "Antilog 0.9402 → 8714.", Z),
    (13, 13, "Characteristic zero means one digit before the point. G M: eight point seven one four. Box it!",
     "GM = 8.714.", dict(zoom=True, ding=True, mark=True, subscribe=True)),
    col(1, 7, 2, "Now the third column, one by x, top to bottom: zero point zero zero zero two eight eight, zero point zero zero one five four two, and so on. Total: eleven fifty-eight point five five nine four eight four.",
        "Column 3: 1/x; Σ = 1158.559484.", mark=(7, 7)),
    (14, 15, "H M is n by sigma one by x. The reciprocals are in the last column, and they add to eleven fifty-eight point five five nine four eight four. Five by that: zero point zero zero four three one six. Two answers, five marks!",
     "HM = 5 / 1158.559484 = 0.004316.", dict(zoom=True, ding=True, mark=(15, 15))),
]
QZ = dict(id="qz", kind="quiz", t="Σ log x = 15.1929 · n = 6<br>Σ log x / n = ?", ans="2.5322", x=640, y=250)
S2 = [
    (None, None, "Now the previous year paper, Q P five four three two two, five marks. Find the geometric mean of twenty, three fifty, four fifty, six hundred, eight sixty-one and nine fifty-eight.",
     "Previous year paper (Q.P. 54322), 5 marks.", {}),
    col(0, 7, 0, "Two columns. Copy x first: twenty, three fifty, four fifty, six hundred, eight sixty-one, nine fifty-eight. n is six.",
        "Column 1: copy x; n = 6."),
    col(0, 3, 1, "Then the log column. All whole numbers, so all characteristics are positive. Twenty: two digits, characteristic one, log one point three zero one zero. Three fifty: two point five four four one. Four fifty: two point six five three two.",
        "20 → 1.3010 · 350 → 2.5441 · 450 → 2.6532."),
    col(4, 6, 1, "Six hundred, two point seven seven eight two. Eight sixty-one, two point nine three five zero. Nine fifty-eight, two point nine eight one four.",
        "600 → 2.7782 · 861 → 2.9350 · 958 → 2.9814."),
    col(7, 7, 1, "Add them, and write the total at the bottom: fifteen point one nine two nine.", "Σ log x = 15.1929.", mark=True),
    (None, None, "Your turn. Pause and divide by n.", "Pause: Σ log x / n?", dict(do=[("in", "qz", "pop"), ("quiz", "qz", 6)])),
    (None, None, "Two point five three two two. Now the antilog.", "2.5322.", dict(do=[("reveal", "qz"), ("ding",)])),
    (8, 9, "Antilog of two point five three two two. Use only the mantissa in the table: row point five three, column two, three four zero four. Mean difference two: plus two. Three four zero six.",
     "Antilog .5322 → 3406.", dict(zoom=True, mark=(9, 9), first=[("out", "qz")])),
    (10, 11, "Characteristic two means three digits before the point. G M: three forty point six. A calculator, keeping more decimals, gives about three forty point five. The tiny gap is only the rounding in four-figure tables.",
     "GM = 340.6 (tables).", dict(zoom=True, ding=True, mark=(11, 11))),
]

TITLE = "Business Statistics · Geometric and Harmonic Mean (Logs)"
MAP = ["Start", "Steps", "Log table", "Extra practice", "Previous year", "Traps"]
HOOK = ('<div style="background:#fffdf6;border-radius:16px;padding:18px 34px;font-size:40px;line-height:1.5;color:#1d2433;text-align:center;'
        'border:4px solid #ffd76a">3468 · 648.5 · 28.84 · 0.8964 · 0.000864<br><b style="color:#9b2c1d">Find GM and HM</b></div>')

LESSONS = [dict(n=5, id="bs-gm-hm", file="business-statistics-5-gm-hm-logs", title=TITLE, map=MAP, **VOICE, slides=[
 hook("GM and HM with log tables", "Start", HOOK,
      "Five ugly numbers. Log tables make them easy.", "⚠ 0.000864 hides a trap. Watch for it.",
      "Five ugly numbers. Find the geometric mean and the harmonic mean. Five marks.",
      "GM and HM: five marks.",
      "Log tables turn this into simple addition. By the end, you'll read a log table like a pro. No tension, only steps!",
      "Log tables: simple addition.",
      "But this last number, zero point zero zero zero eight six four, hides a trap in its characteristic. Stay with me, I'll show you.",
      "A trap in the characteristic."),
 marks_scene("Start", "How it comes in the exam", [
     ("m1", "5 marks", "GM and HM<br>with decimals", GREEN),
     ("m2", "5 marks", "GM by logs<br>(previous year paper)", RED),
     ("m3", "2 marks", "Formula of GM<br>or define HM", PURPLE)],
     [("Five marks: G M and H M, often with decimals like these.", "5 marks: GM and HM."),
      ("Five marks: your previous year paper asked the geometric mean using logs.", "5 marks: GM (previous year paper)."),
      ("And two marks: the formula of G M, or the definition of H M.", "2 marks: formula or definition."),
      ("First, how to read the log table. Then the extra practice question, then the previous year question.", "Log table first.")]),
 steps_scene("Steps", "The 5 steps (and 2 formulas)", [
     ("Characteristic", "digits − 1"), ("Mantissa", "log table"), ("Σ log x", "add in two parts"),
     ("÷ n, antilog", "antilog table"), ("HM", "n / Σ(1/x)")],
     ["GM = Antilog (Σ log x / n)", "HM = n / Σ(1/x)"],
     [("Five steps. One: the characteristic. Two: the mantissa from the log table. Three: add the logs.",
       "Characteristic · mantissa · add.", [("in", "s0", "pop"), ("in", "s1", "pop"), ("in", "s2", "pop")]),
      ("Four: divide by n and take the antilog. That's G M. Five: H M, n by sigma one by x.", "Antilog → GM · HM.",
       [("in", "s3", "pop"), ("in", "s4", "pop")]),
      ("Two formulas. G M is the antilog of sigma log x by n.", "GM formula.", [("in", "fm0", "left")]),
      ("H M is n by sigma one by x. Screenshot this card!", "HM formula.", [("in", "fm1", "left"), ("key", "5 steps · 2 formulas")])]),
 dict(kind="scene", title="Reading the log table: 3468", section="Log table", theme="sky", els=[
   dict(id="n", kind="head", t="log 3468 = ?", x=640, y=70, size=52),
   dict(id="c1", kind="card", title="Characteristic", body="4 digits before the point<br>4 − 1 = **3**", x=230, y=230, w=360, color=BLUE),
   dict(id="c2", kind="card", title="Table: row 34, col 6", body="**5391**", x=640, y=230, w=360, color=GREEN),
   dict(id="c3", kind="card", title="Mean diff. col 8", body="**+ 10** → 5401", x=1050, y=230, w=360, color=PURPLE),
   dict(id="ans", kind="pill", t="log 3468 = 3.5401", x=640, y=410, color=RED),
   dict(id="z", kind="text", t="0.000864 → three zeros after the point → characteristic −(3 + 1) = −4", x=640, y=500, w=1150, size=27, color=RED),
  ], beats=[
   dict(do=[("in", "n", "zoom")], say="Let's read one log together: three four six eight.", en="Reading log 3468."),
   dict(do=[("in", "c1", "pop")], say="Characteristic: four digits before the point, minus one. Three.", en="Characteristic 3."),
   dict(do=[("in", "c2", "pop"), ("arrow", "c1", "c2")], say="Mantissa: take the first two digits, three four, as the row. The third digit, six, is the column. The table says five three nine one.",
        en="Row 34, column 6 → 5391."),
   dict(do=[("in", "c3", "pop"), ("arrow", "c2", "c3")], say="The fourth digit, eight, goes to the mean difference columns on the right. Row three four, column eight: plus ten. Five three nine one plus ten, five four zero one.",
        en="Mean difference 8 → +10 → 5401."),
   dict(do=[("in", "ans", "up"), ("ding",)], say="So log three four six eight is three point five four zero one. Characteristic, point, mantissa.", en="log 3468 = 3.5401."),
   dict(do=[("in", "z", "up"), ("shake", "z")], say="And for a number like zero point zero zero zero eight six four: count the zeros right after the point, three, add one, and put a minus. Minus four.",
        en="0.000864 → −4."),
  ]),
 worked("Extra practice question · GM and HM", "Extra practice",
        [dict(id="q", kind="card", title="Extra practice question", body="Calculate HM and GM.<br>x: 3468, 648.5, 28.84,<br>0.8964, 0.000864", x=220, y=210, w=380, color=GREEN),
         dict(id="src", kind="text", t="5 marks", x=220, y=370, w=360, size=22, color=GREY)],
        sheet_el(L1, "Answer sheet · Extra practice question", x=870, w=740, size=19), S1),
 win("Done!", "Extra practice", "GM and HM done! ✓", "Now the previous year paper", "Extra practice question, done! And you beat the trap. Now the previous year paper.", "Now the previous year paper."),
 quiz("Pause and try", "Previous year", "What is the characteristic of log 0.0567?", "−2 (one zero after the point → −(1 + 1))",
      "Quick one. Pause: what is the characteristic of log zero point zero five six seven?", "Pause: characteristic of log 0.0567?",
      "One zero after the point, plus one: minus two. You've got it!", "−2."),
 worked("Previous year paper · GM by logs, 5 marks", "Previous year",
        [dict(id="q", kind="card", title="Q.P. 54322 · 5 marks", body="Find the geometric mean.<br>x: 20, 350, 450,<br>600, 861, 958", x=220, y=210, w=380, color=RED),
         dict(id="src", kind="text", t="Previous year paper", x=220, y=370, w=360, size=22, color=GREY), QZ],
        sheet_el(L2, "Answer sheet · Previous year paper (Q.P. 54322)", x=870, w=740), S2),
 quiz("Quick check", "Traps", "Σ log x = 6.0000 and n = 3.<br>Find the GM.", "Antilog (6 / 3) = Antilog 2 = 100",
      "Quick check! Sigma log x is six, and n is three. Pause: what's the G M?", "Quick check: GM?",
      "Six by three is two. Antilog of two is one hundred. Easy!", "GM = 100."),
 dict(kind="points", title="The traps that cost marks", section="Traps", lines=[
   "✗ **0.000864** → characteristic **−4**, not −3 (zeros + 1)",
   "✗ A **negative mantissa** → the mantissa is **always positive**",
   "✗ Adding −1 + 0.9525 as −1.9525 → add **characteristics** and **mantissae** separately",
   "✗ Forgetting the **mean difference** column (4th digit)",
   "✗ Antilog: wrong **decimal point** → characteristic + 1 digits before the point",
   "✓ Checklist: characteristic · mantissa · Σ log x · ÷ n · antilog · **HM = n / Σ(1/x)**"],
  beats=[
   dict(show=0, say="The traps. One, the one I promised: zero point zero zero zero eight six four has characteristic minus four. Zeros plus one.", en="0.000864 → −4."),
   dict(show=1, say="Two: the mantissa from the table is always positive.", en="Mantissa: always positive."),
   dict(show=2, say="Three: add characteristics and mantissae separately, then combine.", en="Add the two parts separately."),
   dict(show=3, say="Four: don't forget the mean difference for the fourth digit.", en="Mean difference for the 4th digit."),
   dict(show=4, say="Five: after the antilog, place the point. Characteristic plus one digits before it.", en="Place the decimal point."),
   dict(show=5, say="Checklist: characteristic, mantissa, sigma log x, divide by n, antilog. And H M is n by sigma one by x.", en="The checklist."),
  ]),
 recap("Traps", 5, [("1 Characteristic", "digits − 1"), ("2 Mantissa", "row · col · MD"), ("3 Σ log x", "two parts"), ("4 Antilog", "÷ n first"), ("5 HM", "n / Σ(1/x)")],
       "Fifteen-second recap. Characteristic, mantissa, add, divide by n, antilog. And H M is n by sigma one by x.",
       "Five steps: GM and HM.",
       "Next and last video: tables and diagrams. Tabulation and the percentage bar diagram. See you there!",
       "Next: tables and diagrams."),
])]
