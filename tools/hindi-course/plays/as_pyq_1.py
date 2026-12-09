# Accounting Standards, problem video 1 (his rules, 9 Dec 2026): only the previous year paper (Q.P. 54323, Dec 2025),
# a normal welcome (no hook), every problem explained in detail, 10-11 minutes, tables written column by column,
# every figure explained before it is used. This video: Q5 inventory per kg (AS 2), Q6 revaluation (AS 10),
# Q7 impairment (AS 28), 5 marks each. Rules from notes/accounting-standards (as-2, as-10, as-28). Every figure asserted.
from fractions import Fraction as Fr
from plays.bs_common import (BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, col, sheet_el, worked, quiz, table_html)

# ---------------------------------------------------------------- Q5: inventory per kg (AS 2)
MAT, LAB, VOH = 200, 40, 20
FIXED, NORMAL, STOCK = 20_00_000, 2_00_000, 4_000
FOH = Fr(FIXED, NORMAL)
COST = MAT + LAB + VOH + FOH
assert FOH == 10 and COST == 270 and STOCK * COST == 10_80_000            # = the solved answer sheet
assert Fr(30_00_000, NORMAL) == 15                                        # the pause-and-try
# ---------------------------------------------------------------- Q6: revaluation (AS 10)
C6, LIFE, YRS, REV = 3000, 10, 4, 2700
DEP = C6 * 10 // 100
assert DEP == C6 // LIFE == 300
CA4 = C6 - DEP * YRS
SURPLUS, LEFT = REV - CA4, LIFE - YRS
NEWDEP = Fr(REV, LEFT)
Y5, Y6 = REV - NEWDEP, REV - 2 * NEWDEP
assert (CA4, SURPLUS, LEFT, NEWDEP, Y5, Y6) == (1800, 900, 6, 450, 2250, 1800)   # = the solved answer sheet
# ---------------------------------------------------------------- Q7: impairment (AS 28)
CF = [50, 30, 30, 20, 20]
DF = [Fr("0.909"), Fr("0.826"), Fr("0.751"), Fr("0.683"), Fr("0.620")]
PV = [c * d for c, d in zip(CF, DF)]
RES = 5 * DF[-1]
VIU = sum(PV) + RES
assert [float(x) for x in PV] == [45.45, 24.78, 22.53, 13.66, 12.40] and RES == Fr("3.10")
assert VIU == Fr("121.92") and max(VIU, 60) == VIU and 100 < VIU          # recoverable 121.92 > carrying 100: no loss
assert abs(1 / 1.1 - 0.909) < 0.001                                      # what 0.909 means
assert 100 - max(60, 90) == 10                                           # the quick check
assert Fr(1200, 10 - 2) == 150 and 100 * Fr("0.909") == Fr("90.9")        # the two pause-and-try questions


def m(x):
    return f"{float(x):.2f}"


L5 = [
    dict(t="Working note: fixed overhead per kg", b=True, a="u"),
    "= Fixed production charges / Normal capacity",
    "= Rs. 20,00,000 / 2,00,000 kg = Rs. 10 per kg",
    dict(t="Statement of cost of finished goods (per kg)", b=True, a="c"),
    dict(t="Particulars ¦ Rs. per kg", b=True),
    dict(t="Material cost ¦ 200"),
    dict(t="Direct labour ¦ 40"),
    dict(t="Direct variable overhead ¦ 20"),
    dict(t="Fixed production overhead (W.N.) ¦ 10"),
    dict(t="Cost of finished goods per kg ¦ 270", b=True, a="tot"),
    "Value of closing inventory = 4,000 kg × Rs. 270",
    dict(t="Ans: Closing inventory = Rs. 10,80,000", b=True, a="box"),
]
S5 = [
    (None, None, "Here is question five. Material cost is two hundred rupees per kg. Direct labour, forty rupees. Direct variable overhead, twenty rupees. Then fixed production charges of twenty lakh rupees for the year, on a normal capacity of two lakh kg. And four thousand kg of finished goods are in stock. We must find the value of this stock.",
     "Q5: material 200, labour 40, variable overhead 20 per kg; fixed Rs. 20 lakhs on 2 lakh kg.", {}),
    (0, 1, "Three costs are already per kg. Only the fixed charges are given for the whole year, so first we turn them into a per kg figure. Write a working note. Fixed overhead per kg equals fixed production charges, divided by normal capacity.",
     "Working note: fixed charges ÷ normal capacity.", dict(zoom=True, mark=(1, 1))),
    (2, 2, "Twenty lakh rupees divided by two lakh kg. The lakhs cancel out: twenty by two is ten. So fixed overhead is ten rupees per kg. Why normal capacity and not actual production? Because AS 2 says so. If production falls, the cost of one kg must not go up just because the factory was idle.",
     "Rs. 20,00,000 ÷ 2,00,000 kg = Rs. 10 per kg.", dict(zoom=True, mark=True)),
    (3, 3, "Now the statement. Give it a heading: statement of cost of finished goods, per kg.",
     "Heading: statement of cost per kg.", dict(zoom=True, mark=True)),
    col(4, 9, 0, "Column one, the particulars, one below the other: material cost, direct labour, direct variable overhead, fixed production overhead from our working note, and the total line, cost of finished goods per kg.",
        "Column 1: the particulars."),
    col(4, 7, 1, "Column two, the rupees per kg. The first three come straight from the question: two hundred, forty, twenty.",
        "Column 2: 200 · 40 · 20 from the question."),
    col(8, 8, 1, "Fixed overhead: ten, from the working note.", "Fixed overhead: 10 (W.N.).", mark=True),
    col(9, 9, 1, "Add them: two hundred plus forty plus twenty plus ten. Two hundred seventy rupees per kg.",
        "Total: 270 per kg.", mark=True),
    (10, 11, "Last step. The stock is four thousand kg, and each kg costs two hundred seventy rupees. Four thousand into two seventy is ten lakh eighty thousand. Closing inventory: ten lakh eighty thousand rupees. Box it, and the five marks are yours.",
     "4,000 × 270 = Rs. 10,80,000.", dict(zoom=True, ding=True, mark=(11, 11))),
]
L6 = [
    "Depreciation (SLM) = 10% of Rs. 3,000 lakhs = Rs. 300 lakhs a year",
    dict(t="Carrying amount at the end of year 4", b=True, a="c"),
    dict(t="Particulars ¦ Rs. lakhs", b=True),
    dict(t="Cost ¦ 3,000"),
    dict(t="Less: Depreciation for 4 years (300 × 4) ¦ 1,200"),
    dict(t="Carrying amount, end of year 4 ¦ 1,800", b=True, a="tot"),
    "Revalued amount 2,700 − 1,800 = Rs. 900 lakhs → Revaluation surplus",
    "Remaining life = 10 − 4 = 6 years",
    "New depreciation = 2,700 / 6 = Rs. 450 lakhs a year",
    dict(t="Carrying amount after revaluation", b=True, a="c"),
    dict(t="At the end of ¦ Rs. lakhs", b=True),
    dict(t="Year 5 (2,700 − 450) ¦ 2,250"),
    dict(t="Year 6 (2,250 − 450) ¦ 1,800"),
    dict(t="Ans: Year 5 Rs. 2,250 lakhs; Year 6 Rs. 1,800 lakhs", b=True, a="box"),
]
S6 = [
    (None, None, "Question six, Janatha Limited. Machinery bought for three thousand lakh rupees. Depreciation is ten percent a year on the straight-line method, for a useful life of ten years. At the end of year four, the machinery is revalued to two thousand seven hundred lakhs. We need the carrying amount at the end of year five and year six.",
     "Q6 Janatha Ltd: cost 3,000 lakhs, 10% SLM, revalued to 2,700 at the end of year 4.", {}),
    (0, 0, "First, the yearly depreciation. Straight-line means the same amount every year. Ten percent of three thousand is three hundred lakhs a year. And three thousand over ten years also gives three hundred. Both agree.",
     "Depreciation = 10% × 3,000 = 300 lakhs a year.", dict(zoom=True, mark=True)),
    (1, 1, "Now, what is the machine's book value just before the revaluation? That book value is called the carrying amount: cost minus all the depreciation so far.",
     "Carrying amount = cost − depreciation so far.", dict(zoom=True, mark=True)),
    col(2, 5, 0, "Column one: cost, less depreciation for four years, and the carrying amount at the end of year four.",
        "Column 1: the particulars."),
    col(2, 5, 1, "Column two. Cost, three thousand. Depreciation for four years: three hundred into four, twelve hundred. Three thousand minus twelve hundred: carrying amount, eighteen hundred lakhs.",
        "3,000 − 1,200 = 1,800 lakhs.", mark=(5, 5)),
    (6, 6, "The machine is revalued to twenty-seven hundred. That is nine hundred more than its book value. Under AS 10, this increase is not profit. It is credited to owners' interests, under the heading revaluation surplus.",
     "2,700 − 1,800 = 900 → revaluation surplus (AS 10).", dict(zoom=True, mark=True)),
    (7, 8, "Now listen carefully. From year five, we depreciate the new value, twenty-seven hundred, not the old cost. The useful life does not change, so ten minus four leaves six years. Twenty-seven hundred by six: four hundred fifty lakhs a year.",
     "Remaining life 6 years; 2,700 ÷ 6 = 450 a year.", dict(zoom=True, mark=(8, 8))),
    (9, 9, "Now the second table: the carrying amount after revaluation.", "Second table.", dict(zoom=True)),
    col(10, 12, 0, "Column one: at the end of year five, and year six.", "Column 1: year 5, year 6."),
    col(10, 12, 1, "Column two. Year five: twenty-seven hundred minus four fifty, twenty-two fifty. Year six: twenty-two fifty minus four fifty, eighteen hundred.",
        "Year 5: 2,250 · Year 6: 1,800."),
    (13, 13, "Write both answers in one line and box it. Year five, twenty-two fifty lakhs. Year six, eighteen hundred lakhs.",
     "Year 5 Rs. 2,250 lakhs; Year 6 Rs. 1,800 lakhs.", dict(zoom=True, ding=True, mark=True)),
]
L7 = [
    "Value in use = PV of future cash flows (and of the residual value)",
    dict(t="Year ended ¦ Cash flow ¦ Factor ¦ Present value", b=True),
    *[dict(t=f"31.3.{y} ¦ {c} ¦ {float(d):.3f} ¦ {m(p)}") for y, c, d, p in zip(range(2012, 2017), CF, DF, PV)],
    dict(t=f"Residual value ¦ 5 ¦ 0.620 ¦ {m(RES)}"),
    dict(t=f"Value in use ¦  ¦  ¦ {m(VIU)}", b=True, a="tot"),
    "Recoverable amount = higher of NSP (60) and value in use (121.92)",
    "= Rs. 121.92 lakhs;  carrying amount Rs. 100 lakhs is lower",
    dict(t="Ans: VIU Rs. 121.92 lakhs; recoverable Rs. 121.92 lakhs; no impairment loss", b=True, a="box"),
]
S7 = [
    (None, None, "Question seven, S S Limited. A plant has a carrying amount of one hundred lakhs. Remaining life, five years. Residual value, five lakhs. The question gives five years of cash flows with discount factors at ten percent. Find the value in use, and the recoverable amount if the net selling price is sixty lakhs.",
     "Q7 S.S. Ltd: carrying amount 100 lakhs; 5 years of cash flows; NSP 60 lakhs.", {}),
    (0, 0, "Value in use means: how much is this plant worth to us if we keep using it? It is the present value of all the cash it will bring in, including the residual value at the end.",
     "Value in use = PV of future cash flows + residual value.", dict(zoom=True, mark=True)),
    col(1, 8, 0, "Four columns. Column one: the years, thirty-first March twenty twelve to twenty sixteen, then the residual value, and the total line.",
        "Column 1: the years."),
    col(1, 8, 1, "Column two, the cash flows, copied from the question: fifty, thirty, thirty, twenty, twenty. And the residual value, five.",
        "Column 2: 50 · 30 · 30 · 20 · 20 · 5."),
    col(1, 8, 2, "Column three, the discount factors. What does zero point nine zero nine mean? One rupee received after one year is worth only about ninety-one paise today, at ten percent. Later years are worth even less. The residual value comes at the end of year five, so it takes the year-five factor, zero point six two.",
        "Column 3: factors; residual value uses the year-5 factor 0.620."),
    col(1, 6, 3, "Column four, present value: cash flow into factor. Fifty into zero point nine zero nine, forty-five point four five. Thirty into zero point eight two six, twenty-four point seven eight. Then twenty-two point five three, thirteen point six six, and twelve point four.",
        "Column 4: PV = cash flow × factor."),
    col(7, 8, 3, "The residual value: five into zero point six two, three point one. Add the whole column: value in use is one hundred twenty-one point nine two lakhs.",
        "Value in use = 121.92 lakhs.", mark=(8, 8)),
    (9, 10, "Recoverable amount is the higher of two: the net selling price, sixty, and the value in use, one twenty-one point nine two. The higher one is one twenty-one point nine two lakhs. The carrying amount, one hundred, is lower than that.",
     "Recoverable = higher of 60 and 121.92 = 121.92.", dict(zoom=True, mark=(9, 10))),
    (11, 11, "An asset is impaired only when its carrying amount is more than its recoverable amount. Here it is less, so there is no impairment loss. Box all three: value in use, recoverable amount, and no impairment loss.",
     "Carrying 100 < recoverable 121.92 → no impairment loss.", dict(zoom=True, ding=True, mark=True)),
]

QCARD = lambda title, body, color: [dict(id="q", kind="card", title=title, body=body, x=210, y=230, w=380, color=color),
                                     dict(id="src", kind="text", t="Q.P. 54323 · 5 marks", x=210, y=470, w=360, size=21, color=GREY)]
TITLE = "Accounting Standards · Inventory, Revaluation and Impairment"
MAP = ["Welcome", "Q5 Inventory", "Q6 Revaluation", "Q7 Impairment", "Revision"]

WELCOME = dict(kind="scene", title="Accounting Standards: previous year problems", section="Welcome", theme="sky", els=[
    dict(id="hd", kind="head", t="Accounting Standards", x=640, y=70, size=54),
    dict(id="sub", kind="text", t="B.Com 3rd Sem · previous year paper Q.P. 54323", x=640, y=145, w=1000, size=28, color=GREY),
    dict(id="c1", kind="card", title="Q5 · AS 2", body="Value of inventory per kg", x=250, y=310, w=340, color=BLUE),
    dict(id="c2", kind="card", title="Q6 · AS 10", body="Revaluation of machinery", x=640, y=310, w=340, color=GREEN),
    dict(id="c3", kind="card", title="Q7 · AS 28", body="Impairment: value in use", x=1030, y=310, w=340, color=RED),
    dict(id="mk", kind="chip", t="5 marks each · solved line by line", x=640, y=470, size=26, color=GOLD),
], beats=[
    dict(do=[("in", "hd", "zoom"), ("in", "sub", "up")],
         say="Hello friends, welcome! This is Accounting Standards, for B.Com third semester.",
         en="Welcome! Accounting Standards, B.Com 3rd semester."),
    dict(do=[("in", "c1", "pop"), ("in", "c2", "pop"), ("in", "c3", "pop")],
         say="Today we solve three problems from your previous year question paper, Q P five four three two three. Question five: the value of inventory per kg, under AS 2. Question six: revaluation of machinery, under AS 10. And question seven: impairment of a plant, under AS 28.",
         en="Today: Q5 inventory (AS 2), Q6 revaluation (AS 10), Q7 impairment (AS 28)."),
    dict(do=[("in", "mk", "up")],
         say="Each one is five marks. We will write every line on the answer sheet, and I will tell you where each number comes from. Let's start with question five.",
         en="Each 5 marks. Every number explained."),
])

RULE5 = dict(kind="scene", title="AS 2: what goes into the cost of inventory", section="Q5 Inventory", theme="gold", els=[
    dict(id="a", kind="card", title="Cost of purchase", body="material cost", x=250, y=160, w=330, color=BLUE),
    dict(id="b", kind="card", title="Cost of conversion", body="direct labour<br>+ variable overhead<br>+ fixed overhead", x=640, y=180, w=330, color=GREEN),
    dict(id="c", kind="card", title="Fixed overhead", body="on NORMAL capacity,<br>not actual production", x=1030, y=170, w=330, color=RED),
    dict(id="t", kind="text", t="Cost of inventory = cost of purchase + cost of conversion", x=640, y=420, w=1100, size=30, color=BLUE),
], beats=[
    dict(do=[("in", "a", "pop")], say="Before the problem, one rule from AS 2. The cost of inventory has two parts. First, the cost of purchase: here, the material cost.",
         en="Cost of inventory: 1. cost of purchase (material)."),
    dict(do=[("in", "b", "pop")], say="Second, the cost of conversion: the cost of turning material into finished goods. That is direct labour, variable overhead, and fixed overhead.",
         en="2. cost of conversion: labour + variable + fixed overhead."),
    dict(do=[("in", "c", "pop"), ("shake", "c")], say="And one special rule: fixed overhead is shared out on the normal capacity of the factory, not on the actual production.",
         en="Fixed overhead: on normal capacity."),
    dict(do=[("in", "t", "up")], say="So, cost of inventory equals cost of purchase plus cost of conversion. Now the problem.",
         en="Cost = purchase + conversion."),
])

SLIDES = [
    WELCOME, RULE5,
    worked("Q5 · Value of inventory per kg (AS 2)", "Q5 Inventory",
           QCARD("Q5 · Inventory per kg", "Material 200, labour 40, variable overhead 20 (Rs. per kg). Fixed Rs. 20 lakhs on normal capacity 2 lakh kg. Stock 4,000 kg.", BLUE),
           sheet_el(L5, "Answer sheet · Q5 (Q.P. 54323)", x=870, w=740), S5),
    quiz("Pause and try", "Q5 Inventory", "Fixed production charges Rs. 30 lakhs,<br>normal capacity 2 lakh kg.<br>Fixed overhead per kg?", "Rs. 30,00,000 / 2,00,000 = Rs. 15 per kg",
         "Pause and try this. If the fixed charges were thirty lakhs on the same normal capacity, what is the fixed overhead per kg?",
         "Pause: fixed overhead per kg?", "Thirty lakh by two lakh: fifteen rupees per kg. Well done!", "Rs. 15 per kg."),
    worked("Q6 · Janatha Ltd: revaluation (AS 10)", "Q6 Revaluation",
           QCARD("Q6 · Janatha Ltd", "Machinery Rs. 3,000 lakhs; 10% SLM, life 10 years. Revalued to Rs. 2,700 lakhs at the end of year 4. Carrying amount at the end of years 5 and 6?", GREEN),
           sheet_el(L6, "Answer sheet · Q6 (Q.P. 54323)", x=870, w=740, size=19), S6),
    quiz("Pause and try", "Q6 Revaluation", "Machine Rs. 1,000 · 10% SLM (10 years)<br>revalued to Rs. 1,200 at the end of year 2.<br>New yearly depreciation?", "8 years left · 1,200 / 8 = Rs. 150",
         "Your turn. A machine of one thousand, ten percent straight-line, ten years. At the end of year two it is revalued to twelve hundred. Pause: what is the new yearly depreciation?",
         "Pause: new depreciation?", "Eight years are left. Twelve hundred by eight: one hundred fifty a year. Revalued amount over the remaining life!", "Rs. 150 a year."),
    worked("Q7 · S.S. Ltd: value in use (AS 28)", "Q7 Impairment",
           QCARD("Q7 · S.S. Ltd", "Carrying amount Rs. 100 lakhs; 5 years left; residual value Rs. 5 lakhs. Cash flows 50, 30, 30, 20, 20 at 10%. NSP Rs. 60 lakhs.", RED),
           sheet_el(L7, "Answer sheet · Q7 (Q.P. 54323)", x=880, w=760, size=19), S7),
    quiz("Pause and try", "Q7 Impairment", "A cash flow of Rs. 100 lakhs at the end of year 1<br>factor at 10% = 0.909.<br>Present value?", "100 × 0.909 = Rs. 90.90 lakhs",
         "One more. A cash flow of one hundred lakhs at the end of year one, and the factor is zero point nine zero nine. Pause: what is its present value?",
         "Pause: present value?", "One hundred into zero point nine zero nine: ninety point nine lakhs.", "Rs. 90.90 lakhs."),
    quiz("Quick check", "Revision", "Carrying amount 100 · NSP 60 · value in use 90.<br>Is there an impairment loss?", "Yes: recoverable = 90; loss = 100 − 90 = 10",
         "Quick check. Carrying amount one hundred, net selling price sixty, value in use ninety. Pause: is there an impairment loss?",
         "Quick check: impairment loss?", "Recoverable amount is the higher one, ninety. Carrying amount one hundred is more, so yes: an impairment loss of ten.",
         "Loss = 100 − 90 = 10."),
    dict(kind="points", title="Mistakes that lose marks", section="Revision", lines=[
        "✗ Fixed overhead on **actual** production → use **normal capacity**",
        "✗ Forgetting the **working note** for fixed overhead per kg",
        "✗ Revaluation surplus shown as **profit** → it goes to **revaluation surplus**",
        "✗ After revaluation, depreciating the **old cost** → depreciate the **revalued amount** over the **remaining life**",
        "✗ Leaving out the **residual value** in value in use",
        "✗ Recoverable amount = the **lower** ✗ → it is the **higher** of NSP and value in use"],
     beats=[dict(show=0, say="The mistakes that lose marks. One: fixed overhead on actual production. Use normal capacity.", en="Normal capacity."),
            dict(show=1, say="Two: always show the working note for the fixed overhead per kg.", en="Show the working note."),
            dict(show=2, say="Three: a revaluation increase is not profit. It goes to revaluation surplus.", en="Increase → revaluation surplus."),
            dict(show=3, say="Four: after revaluation, depreciate the revalued amount over the remaining life.", en="Revalued amount ÷ remaining life."),
            dict(show=4, say="Five: don't forget the residual value in value in use.", en="Include the residual value."),
            dict(show=5, say="Six: recoverable amount is the higher of net selling price and value in use, never the lower.", en="Recoverable = the higher.")]),
    dict(kind="scene", title="Revision in one screen", section="Revision", theme="sky", els=[
        dict(id="r1", kind="card", title="Q5 · AS 2", body="cost + fixed OH on normal capacity<br>= 270 × 4,000 = **10,80,000**", x=250, y=180, w=360, color=BLUE),
        dict(id="r2", kind="card", title="Q6 · AS 10", body="1,800 → revalued 2,700<br>÷ 6 years = 450 · **2,250 / 1,800**", x=640, y=180, w=360, color=GREEN),
        dict(id="r3", kind="card", title="Q7 · AS 28", body="VIU 121.92 · NSP 60<br>recoverable 121.92 > 100 · **no loss**", x=1030, y=180, w=360, color=RED),
        dict(id="nx", kind="card", title="Next video", body="Employee benefits (AS 15): Q8 and Q13", x=640, y=420, w=600, color=TEAL)],
     beats=[dict(do=[("in", "r1", "pop"), ("in", "r2", "pop"), ("in", "r3", "pop")],
                 say="Let's revise. Question five: cost per kg with fixed overhead on normal capacity, two seventy, into four thousand kg, ten lakh eighty thousand. Question six: carrying amount eighteen hundred, revalued to twenty-seven hundred, four fifty a year, so twenty-two fifty and eighteen hundred. Question seven: value in use one twenty-one point nine two, more than the carrying amount, so no impairment loss.",
                 en="Q5 10,80,000 · Q6 2,250 / 1,800 · Q7 no impairment loss."),
            dict(do=[("in", "nx", "up"), ("ding",)],
                 say="That's three questions, fifteen marks. In the next video: employee benefits, questions eight and thirteen. If this helped, subscribe. Thank you, and all the best!",
                 en="Next: employee benefits (AS 15). All the best!")]),
]

LESSONS = [dict(n=1, id="as-pyq-1", file="accounting-standards-1-inventory-revaluation-impairment", title=TITLE, map=MAP, **VOICE, slides=SLIDES)]

# the trial (his rule, 9 Dec 2026: a 30-60 s sample with the real voice before any full render): the welcome and the
# Q5 answer sheet from the working note to the cost table (the first six steps of Q5)
TRIAL_WELCOME = dict(WELCOME, beats=WELCOME["beats"][:2])
TRIAL_Q5 = worked("Q5 · Value of inventory per kg (AS 2)", "Q5 Inventory",
                  QCARD("Q5 · Inventory per kg", "Material 200, labour 40, variable overhead 20 (Rs. per kg). Fixed Rs. 20 lakhs on normal capacity 2 lakh kg. Stock 4,000 kg.", BLUE),
                  sheet_el(L5[:10] + [""] * 2, "Answer sheet · Q5 (Q.P. 54323)", x=870, w=740),
                  [(0, 3, "First the working note: fixed overhead per kg is twenty lakh by two lakh, ten rupees. Then the heading.", "W.N.: Rs. 20,00,000 ÷ 2,00,000 kg = Rs. 10 per kg.", dict(zoom=True))] + S5[4:8])
TRIAL = [dict(n=1, id="as-pyq-1-trial", file="accounting-standards-1-trial", title=TITLE, map=MAP, **VOICE, slides=[TRIAL_WELCOME, TRIAL_Q5])]
