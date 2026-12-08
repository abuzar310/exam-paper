# Business Statistics problem video 6 of 6: tables and diagrams (his order, 8 Dec 2026). Main problems: the Extra
# practice questions (Q4 tabulation of 147 students; Q11 percentage sub-divided bar diagram), then the previous year
# paper (Q.P. 54322: Q9 frequency distribution with tally bars, Q8 sub-divided bar diagram, Q6 blank table).
# Every figure computed and asserted below against the solved answer sheets.
from plays.bs_common import (BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, r, f, hook, table_html, marks_scene,
                             steps_scene, sheet_el, worked, quiz, win, recap, bar_layers)

# ---------------------------------------------------------------- Extra practice question 1 (Q4): tabulation
total, male, male_r, fem_l = 147, 84, 56, 15
male_l, fem = male - male_r, total - male
fem_r = fem - fem_l
assert (male_l, fem, fem_r) == (28, 63, 48) and (male_r + fem_r, male_l + fem_l) == (104, 43)   # = the answer sheet

# ---------------------------------------------------------------- Extra practice question 2 (Q11): percentage bars
ITEMS = ["Food", "Clothing", "House rent", "Education", "Fuel", "Others"]
A = [1500, 750, 600, 700, 800, 650]
B = [2100, 1200, 900, 720, 600, 480]
assert sum(A) == 5000 and sum(B) == 6000 and all(v * 100 % 5000 == 0 for v in A) and all(v * 100 % 6000 == 0 for v in B)
pA = [v * 100 // 5000 for v in A]
pB = [v * 100 // 6000 for v in B]
assert pA == [30, 15, 12, 14, 16, 13] and pB == [35, 20, 15, 12, 10, 8]   # = the answer sheet
cum = lambda p: [sum(p[:i + 1]) for i in range(len(p))]
assert cum(pA) == [30, 45, 57, 71, 87, 100] and cum(pB) == [35, 55, 70, 82, 92, 100]

# ---------------------------------------------------------------- previous year paper, Q.P. 54322 Q9: frequency distribution
DATA = [18, 35, 46, 22, 7, 11, 3, 12, 20, 32, 17, 21, 13, 29, 24, 39, 23, 36, 27, 43, 25, 49, 10, 4, 14, 26, 8, 16, 28, 41]
CL = [(0, 10), (10, 20), (20, 30), (30, 40), (40, 50)]
FQ = [sum(1 for v in DATA if a <= v < b) for a, b in CL]
assert FQ == [4, 8, 10, 4, 4] and sum(FQ) == 30   # = the answer sheet


def tally(n):
    return " ".join(["<s>IIII</s>"] * (n // 5) + (["I" * (n % 5)] if n % 5 else []))


assert tally(8) == "<s>IIII</s> III" and tally(10) == "<s>IIII</s> <s>IIII</s>"

# ---------------------------------------------------------------- previous year paper, Q.P. 54322 Q8: sub-divided bars
IT8 = ["Food", "House rent", "Cloth", "Miscellaneous", "Savings"]
A8 = [1400, 1200, 700, 1000, 700]
B8 = [1600, 1600, 800, 1000, 2400]
assert sum(A8) == 5000 and sum(B8) == 7400   # the items of Family B add up to 7,400 (= the answer sheet)
assert cum(A8) == [1400, 2600, 3300, 4300, 5000] and cum(B8) == [1600, 3200, 4000, 5000, 7400]
# quick check: 900 of 6,000 = 15%
assert 900 * 100 / 6000 == 15

R4 = lambda c: dict(t=" ¦ ".join(str(x) for x in c))
L1 = [
    f"Male left-hand writers = 84 − 56 = {male_l}",
    f"Female students = 147 − 84 = {fem}",
    f"Female right-hand writers = 63 − 15 = {fem_r}",
    dict(t="Table No. 1: Students according to sex and writing hand", b=True, a="c"),
    dict(t="Sex ¦ Right-hand ¦ Left-hand ¦ Total", b=True),
    R4(["Male", 56, 28, 84]),
    R4(["Female", 48, 15, 63]),
    dict(t="Total ¦ 104 ¦ 43 ¦ 147", b=True, a="tot"),
    "Source: given data",
]
COL7 = "1.3fr .8fr .5fr .7fr .8fr .5fr .7fr"
L2 = [
    "% = item / total × 100   (Food, A: 1,500 / 5,000 × 100 = 30%)",
    dict(t="Items ¦ A (Rs.) ¦ % ¦ Cum. % ¦ B (Rs.) ¦ % ¦ Cum. %", cols=COL7, b=True),
    *[dict(t=f"{it} ¦ {a:,} ¦ {int(pa)} ¦ {ca} ¦ {b:,} ¦ {int(pb)} ¦ {cb}", cols=COL7)
      for it, a, pa, ca, b, pb, cb in zip(ITEMS, A, pA, cum(pA), B, pB, cum(pB))],
    dict(t=" ¦ ".join(["Total", "5,000", "100", "", "6,000", "100", ""]), cols=COL7, b=True, a="tot"),
    "Both bars = 100; divide each at its cumulative %",
]
L3 = [
    dict(t="Class ¦ Tally bars ¦ Frequency", b=True),
    *[dict(t=f"{a} – {b} ¦ {tally(n)} ¦ {n}") for (a, b), n in zip(CL, FQ)],
    dict(t="¦ Total ¦ 30", b=True, a="tot"),
]
L3[-1] = dict(t=" ¦ Total ¦ 30", b=True, a="tot")
COL8 = "1.5fr .8fr .8fr .8fr .8fr .8fr .8fr .8fr"
L5 = [
    dict(t="Table: employees according to designation, sex and salary grade", b=True, a="c"),
    dict(t="Salary (Rs.) ¦ Sup. M ¦ Sup. F ¦ Asst. M ¦ Asst. F ¦ Clerk M ¦ Clerk F ¦ Total", cols=COL8, b=True),
    dict(t=" ¦ ".join(["Below 3,000"] + [""] * 7), cols=COL8),
    dict(t=" ¦ ".join(["3,000 – 5,000"] + [""] * 7), cols=COL8),
    dict(t=" ¦ ".join(["5,000 & above"] + [""] * 7), cols=COL8),
    dict(t=" ¦ ".join(["Total"] + [""] * 7), cols=COL8, b=True, a="tot"),
    "Sup. = Supervisor, Asst. = Assistant, M = Male, F = Female",
    "Source: ……  Note: ……",
]

Z = dict(zoom=True)
S1 = [
    (None, None, "Extra practice question one, five marks. In a school there are one hundred forty-seven students. Eighty-four are male, and fifty-six of them write with the right hand. Fifteen female students write with the left hand. Tabulate it.",
     "Extra practice question 1: tabulation, 5 marks.", {}),
    (0, 2, "First, find the missing figures. Male left-hand: eighty-four minus fifty-six, twenty-eight. Female students: one forty-seven minus eighty-four, sixty-three. Female right-hand: sixty-three minus fifteen, forty-eight.",
     "Missing figures: 28 · 63 · 48.", dict(zoom=True, mark=(0, 2))),
    (3, 3, "Now the table. Part one, the title, with a table number. Say what, and classified by what: students according to sex and writing hand.",
     "Part 1: the title.", dict(zoom=True, mark=True)),
    (4, 4, "Part two, the captions: the column headings. Right-hand, left-hand, total. The stub, the row headings, goes on the left: male and female.",
     "Part 2: captions and stub.", dict(zoom=True, mark=True)),
    (5, 6, "Part three, the body: fifty-six and twenty-eight for male, forty-eight and fifteen for female.",
     "Part 3: the body.", Z),
    (7, 7, "Totals: one oh four right-handers, forty-three left-handers, one forty-seven in all. That matches the question. Your check!",
     "Totals: 104 + 43 = 147 ✓.", dict(zoom=True, ding=True, mark=True)),
    (8, 8, "And the last part, the source. Here: given data. Title, captions, stub, body, source. Five parts, five marks!",
     "Part 5: the source.", dict(zoom=True, ding=True, mark=True, subscribe=True)),
]
S2 = [
    (None, None, "Extra practice question two, ten marks. Present the expenditure of two families by a percentage sub-divided bar diagram. Food, clothing, house rent, education, fuel and others.",
     "Extra practice question 2: percentage bars, 10 marks.", {}),
    (0, 0, "In a percentage diagram, every item becomes a percentage of its own family's total. Food for family A: fifteen hundred by five thousand, into hundred. Thirty percent.",
     "% = item / total × 100.", dict(mark=True)),
    (1, 4, "Make a table. For each family: rupees, percent, and cumulative percent. Family A: thirty, then fifteen, so the cumulative is forty-five. Then twelve, fifty-seven.",
     "Rs. → % → cumulative %.", dict(zoom=True, z=1.3, zx=840)),
    (5, 7, "Family B, the same: thirty-five, twenty, fifteen. Cumulative: thirty-five, fifty-five, seventy.",
     "Family B: 35 · 55 · 70 …", dict(zoom=True, z=1.3, zx=840)),
    (8, 8, "Both cumulative columns must end at exactly one hundred. If not, check your division.",
     "Cumulative % ends at 100 ✓.", dict(zoom=True, z=1.3, zx=840, mark=True)),
    (9, 9, "And now the key idea. Both bars are the same height: one hundred. We divide each bar at its cumulative percentages.",
     "Both bars = 100.", dict(ding=True, mark=True)),
]
D2 = bar_layers(ITEMS, [("Family A", A), ("Family B", B)], percent=True)
D8 = bar_layers(IT8, [("Family A", A8), ("Family B", B8)], percent=False, ymax=8000, ystep=1000)


def diagram(title, section, layers, side, beats):
    els = [dict(id=f"d{i}", kind="raw", html=h, x=430, y=290) for i, h in enumerate(layers)]
    els += [dict(id=f"n{i}", kind="card", title=t, body=b, x=1040, y=120 + 125 * i, w=400, color=c) for i, (t, b, c) in enumerate(side)]
    return dict(kind="scene", title=title, section=section, theme="paper", els=els, beats=beats)


TITLE = "Business Statistics · Tables and Diagrams"
MAP = ["Start", "Steps", "Extra practice", "Previous year", "Traps"]
Q11T = table_html([["Items"] + ITEMS + ["Total"], ["Family A (Rs.)"] + [f"{a:,}" for a in A] + ["5,000"],
                   ["Family B (Rs.)"] + [f"{b:,}" for b in B] + ["6,000"]], size=21)

LESSONS = [dict(n=6, id="bs-tables-diagrams", file="business-statistics-6-tables-diagrams", title=TITLE, map=MAP, **VOICE, slides=[
 hook("Tables and diagrams: marks for drawing", "Start", Q11T,
      "Turn this into a picture. Ten marks.", "⚠ One rule makes or breaks this diagram. Watch for it.",
      "Two families, six items of expenditure. Show it as a percentage sub-divided bar diagram. Ten marks.",
      "A percentage bar diagram: ten marks.",
      "It's simple division and neat drawing, and I'll show you every line. No tension, only steps!",
      "Division and neat drawing.",
      "But one rule makes or breaks this diagram. Get it wrong, and the picture tells a lie. I'll show you which.",
      "One rule makes or breaks it."),
 marks_scene("Start", "How it comes in the exam", [
     ("m1", "5 marks", "Tabulate the given<br>information", GREEN),
     ("m2", "10 marks", "Percentage sub-divided<br>bar diagram", BLUE),
     ("m3", "Previous year", "Q.P. 54322: frequency table,<br>bar diagram, blank table", RED)],
     [("Five marks: tabulate some given information in a neat table.", "5 marks: tabulation."),
      ("Ten marks: a percentage sub-divided bar diagram.", "10 marks: percentage bars."),
      ("And your previous year paper asked three of these, five marks each: a frequency distribution, a sub-divided bar diagram, and a blank table.", "Previous year: three questions of this type."),
      ("Extra practice questions first, slowly. Then the previous year questions.", "Extra practice first, then the previous year.")]),
 steps_scene("Steps", "The 5 steps (for tables and diagrams)", [
     ("Read", "what is given"), ("Work out", "missing figures · %"), ("Frame", "title · captions · axes"),
     ("Fill", "body · divide bars"), ("Finish", "totals · source · index")],
     ["% = item / total × 100", "Table: title · captions · stub · body · source", "Diagram: title · scale · index"],
     [("Five steps. One: read what's given. Two: work out the missing figures, or the percentages. Three: draw the frame.",
       "Read · work out · frame.", [("in", "s0", "pop"), ("in", "s1", "pop"), ("in", "s2", "pop")]),
      ("Four: fill it in. Five: finish it, with totals, source and index.", "Fill · finish.", [("in", "s3", "pop"), ("in", "s4", "pop")]),
      ("One formula: percent is item by total, into hundred.", "Percentage.", [("in", "fm0", "left")]),
      ("A table has five parts: title, captions, stub, body and source.", "Five parts of a table.", [("in", "fm1", "left")]),
      ("And a diagram needs a title, a scale, and an index. Screenshot this card!", "Title · scale · index.", [("in", "fm2", "left"), ("key", "5 steps")])]),
 worked("Extra practice question 1 · tabulation", "Extra practice",
        [dict(id="q", kind="card", title="Extra practice question 1", body="147 students in a school. 84 male, of whom 56 are right-hand writers. 15 female students are left-hand writers. Tabulate.", x=220, y=220, w=380, color=GREEN),
         dict(id="src", kind="text", t="5 marks", x=220, y=420, w=360, size=22, color=GREY)],
        sheet_el(L1, "Answer sheet · Extra practice question 1", x=870, w=740), S1),
 win("Done!", "Extra practice", "Table done! ✓", "Now the diagram", "Table, done! Five parts, five marks. Now the ten-mark diagram.", "Now the diagram."),
 worked("Extra practice question 2 · percentages", "Extra practice",
        [dict(id="q", kind="raw", html=table_html([["Items", "A", "B"]] + [[it, f"{a:,}", f"{b:,}"] for it, a, b in zip(ITEMS, A, B)], size=16), x=170, y=220),
         dict(id="src", kind="text", t="Extra practice question 2 · 10 marks", x=170, y=470, w=300, size=19, color=GREY)],
        sheet_el(L2, "Answer sheet · Extra practice question 2", x=800, w=900, size=19), S2),
 diagram("Extra practice question 2 · the diagram", "Extra practice", D2, [
     ("Equal heights", "both bars = 100%", RED), ("Divide", "at the cumulative %", BLUE), ("Index", "same shade = same item", GREEN)], [
     dict(do=[("in", "d0", "fade"), ("in", "n0", "pop")],
          say="Draw the axes. Percentage up the side, zero to hundred. And here is the rule that makes or breaks it: both bars are the same height, one hundred. Not five thousand and six thousand!",
          en="THE RULE: both bars = 100."),
     dict(do=[("in", "d1", "up"), ("in", "n1", "pop")],
          say="Family A. Mark thirty for food, forty-five for clothing, fifty-seven, seventy-one, eighty-seven, and one hundred. Shade each part.",
          en="Family A: 30 · 45 · 57 · 71 · 87 · 100."),
     dict(do=[("in", "d2", "up")],
          say="Family B, the same way: thirty-five, fifty-five, seventy, eighty-two, ninety-two, one hundred. Same shade for the same item in both bars.",
          en="Family B: 35 · 55 · 70 · 82 · 92 · 100."),
     dict(do=[("in", "d3", "fade"), ("in", "n2", "pop"), ("ding",)],
          say="Finish with the index: which shade is which item. Now the picture speaks: family B spends a bigger share on food, clothing and rent. Family A spends more on education, fuel and others. Ten marks!",
          en="Add the index. Ten marks!"),
 ]),
 win("Two down!", "Extra practice", "Both extra practice ✓", "Now the previous year paper", "Both extra practice questions, done! Now three quick ones from the previous year paper.", "Now the previous year paper."),
 quiz("Pause and try", "Previous year", "Classes 0–10, 10–20, 20–30 …<br>Where does the value 10 go?", "In 10–20 (the upper limit is not included)",
      "Quick one before the next question. Classes zero to ten, ten to twenty. Pause: where does the value ten go?", "Pause: where does 10 go?",
      "Ten to twenty. In these classes the upper limit is not included, so ten starts the next class. Let's use that now.", "10 → class 10–20."),
 worked("Previous year paper · frequency distribution, 5 marks", "Previous year",
        [dict(id="q", kind="raw", html=table_html([[str(v) for v in DATA[i:i + 10]] for i in range(0, 30, 10)], head_bg="#fffdf6", size=17), x=280, y=150),
         dict(id="src", kind="text", t="Q.P. 54322 · 5 marks<br>Classes 0–10, 10–20, …", x=280, y=300, w=420, size=20, color=GREY)],
        sheet_el(L3, "Answer sheet · Previous year paper (Q.P. 54322)", x=900, w=680), [
     (None, None, "Previous year paper, Q P five four three two two, five marks. Thirty marks scores. Make a frequency distribution with classes zero to ten, ten to twenty, and so on.",
      "Previous year paper (Q.P. 54322): frequency distribution.", {}),
     (0, 0, "Three columns: class, tally bars, frequency.", "Class · tally · frequency.", dict(mark=True)),
     (1, 2, "Go through the numbers once, in order, and put one stroke against the right class for each number. Every fifth stroke cuts across the four. Zero to ten gets four. Ten to twenty gets eight: one gate of five, plus three.",
      "Every 5th stroke cuts across the four.", dict(zoom=True, zx=900)),
     (3, 5, "Twenty to thirty: ten, two full gates. Thirty to forty: four. Forty to fifty: four.", "10 · 4 · 4.", dict(zoom=True, zx=900)),
     (6, 6, "Total: thirty. Exactly the number of values given. Your check!", "Total = 30 ✓.", dict(zoom=True, zx=900, ding=True, mark=True)),
 ]),
 diagram("Previous year paper · sub-divided bar diagram, 5 marks", "Previous year", D8, [
     ("Actual values", "bar height = family total", BLUE), ("Divide", "at running totals", GREEN), ("Check", "B's items add to 7,400", RED)], [
     dict(do=[("in", "d0", "fade"), ("in", "n0", "pop")],
          say="Next from the previous year paper: a sub-divided bar diagram of two family budgets. This time not percentages, actual rupees. So each bar is as tall as its family's total.",
          en="Actual values: bar height = total."),
     dict(do=[("in", "d1", "up"), ("in", "n1", "pop")],
          say="Family A: food fourteen hundred, then add house rent, twenty-six hundred, then thirty-three hundred, forty-three hundred, and five thousand at the top.",
          en="Family A: 1,400 · 2,600 · 3,300 · 4,300 · 5,000."),
     dict(do=[("in", "d2", "up"), ("in", "n2", "pop")],
          say="Family B: sixteen hundred, thirty-two hundred, four thousand, five thousand, and seventy-four hundred. Careful: the paper prints the total as eight thousand, but the items add up to seven thousand four hundred. Always add them yourself.",
          en="Family B's items add up to 7,400."),
     dict(do=[("in", "d3", "fade"), ("ding",)],
          say="Index, title, scale. Done. Family B saves much more: twenty-four hundred against seven hundred.",
          en="Index · title · scale."),
 ]),
 worked("Previous year paper · blank table, 5 marks", "Previous year",
        [dict(id="q", kind="card", title="Q.P. 54322 · 5 marks", body="Draft a blank table: employees by sex, salary grade (below 3,000; 3,000–5,000; 5,000 and above) and designation (supervisor, assistant, clerk).", x=220, y=230, w=380, color=RED),
         dict(id="src", kind="text", t="Previous year paper", x=220, y=450, w=360, size=22, color=GREY)],
        sheet_el(L5, "Answer sheet · Previous year paper (Q.P. 54322)", x=860, w=760, h=380, size=18), [
     (None, None, "Last one from the previous year paper: a blank table. No numbers at all! Employees by sex, salary grade, and designation.",
      "Previous year paper (Q.P. 54322): a blank table.", {}),
     (0, 0, "Title first: employees according to designation, sex and salary grade.", "The title.", dict(mark=True)),
     (1, 1, "Captions: each designation splits into male and female. Supervisor male, supervisor female, and so on, then a total column.",
      "Captions: designation × sex.", dict(mark=True)),
     (2, 5, "The stub: the three salary grades, and a total row. Leave the body empty. It's a blank table!", "Stub: salary grades. Body: blank.", {}),
     (6, 7, "Explain the short forms, and leave space for source and note. Easiest five marks in the paper? Maybe!",
      "Short forms · source · note.", dict(ding=True, mark=(6, 7))),
 ]),
 quiz("Quick check", "Traps", "An item costs Rs. 900 out of a total of Rs. 6,000.<br>What percentage is it?", "900 / 6,000 × 100 = 15%",
      "Quick check! Nine hundred out of six thousand. Pause: what percent?", "Quick check: what percent?",
      "Fifteen percent. That's house rent for family B. Well done!", "15%."),
 dict(kind="points", title="The traps that cost marks", section="Traps", lines=[
   "✗ Percentage bars of **different heights** → both bars = **100**",
   "✗ No **index** → nobody knows which shade is which",
   "✗ A table without **title** or **source**",
   "✗ Value **10** in class 0–10 → it goes in **10–20**",
   "✗ Trusting a printed total → **add the items** yourself",
   "✓ Checklist: title · captions · stub · body · totals · source · **index**"],
  beats=[
   dict(show=0, say="The traps. One, the rule I promised: in a percentage diagram, both bars are one hundred tall.", en="Both bars = 100."),
   dict(show=1, say="Two: always draw the index.", en="Always the index."),
   dict(show=2, say="Three: every table needs a title and a source.", en="Title and source."),
   dict(show=3, say="Four: a value equal to a class limit goes in the next class.", en="10 → 10–20."),
   dict(show=4, say="Five: add the items yourself, and don't trust a printed total.", en="Add the items yourself."),
   dict(show=5, say="Checklist: title, captions, stub, body, totals, source, and index.", en="The checklist."),
  ]),
 recap("Traps", 6, [("1 Read", "what is given"), ("2 Work out", "missing · %"), ("3 Frame", "title · captions"), ("4 Fill", "body · bars"), ("5 Finish", "source · index")],
       "Fifteen-second recap. Read, work out, frame, fill, finish. And for percentage bars, both bars are one hundred.",
       "Five steps: tables and diagrams.",
       "That's the whole series: six videos, every problem type. Revise them once before the exam, and go get those marks. All the best!",
       "Series complete. All the best!"),
])]
