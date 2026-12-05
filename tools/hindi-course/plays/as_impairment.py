# Accounting Standards, problem video 4 of 6: Revaluation (AS 10) and Impairment (AS 28) (his request, 5 Dec 2026).
# Problems from papers/accounting-standards-predicted-questions: Q27 Janatha Ltd [Dec 2025 Q6, 5 marks], Q28 S.S. Ltd
# [Dec 2025 Q7, 5 marks], Q39 and Q53 [predicted]. Every figure is computed below and checked against the answer sheets.
from fractions import Fraction as F
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY
from plays.as_investments import sheet, r2, r4


def d2(x):
    """Two decimals, as the discount tables print them: 45.45, 0.620."""
    return f"{float(x):.2f}"


# ---------------------------------------------------------------- Q27 Janatha Ltd (Dec 2025, 5 marks), Rs. lakhs
DEP27 = 3000 // 10
CA27 = 3000 - 4 * DEP27
SUR27 = 2700 - CA27
NEW27 = F(2700, 6)
Y5, Y6 = 2700 - NEW27, 2700 - 2 * NEW27
assert (DEP27, CA27, SUR27, NEW27, Y5, Y6) == (300, 1800, 900, 450, 2250, 1800)
# ---------------------------------------------------------------- Q39: the same type
DEP39 = 2000 // 10
CA39 = 2000 - 3 * DEP39
NEW39 = F(1540, 7)
assert (CA39, NEW39, 1540 - NEW39, 1540 - 2 * NEW39) == (1400, 220, 1320, 1100)
# ---------------------------------------------------------------- Q28 S.S. Ltd (Dec 2025, 5 marks): value in use
CF28 = [("31.3.2012", 50, "0.909"), ("31.3.2013", 30, "0.826"), ("31.3.2014", 30, "0.751"), ("31.3.2015", 20, "0.683"),
        ("31.3.2016", 20, "0.620"), ("Residual", 5, "0.620")]
PV28 = [c * F(f) for _, c, f in CF28]
VIU28 = sum(PV28)
REC28 = max(VIU28, 60)
assert [d2(p) for p in PV28] == ["45.45", "24.78", "22.53", "13.66", "12.40", "3.10"] and d2(VIU28) == "121.92"
assert REC28 == VIU28 and 100 < REC28                           # no impairment
# ---------------------------------------------------------------- Q53: impairment loss
CF53 = [("1", 80, "0.909"), ("2", 60, "0.826"), ("3", 50, "0.751"), ("4", 40, "0.683"), ("4 (residual)", 10, "0.683")]
PV53 = [c * F(f) for _, c, f in CF53]
VIU53 = sum(PV53)
REC53 = max(VIU53, 185)
LOSS53 = 200 - REC53
assert [d2(p) for p in PV53] == ["72.72", "49.56", "37.55", "27.32", "6.83"] and d2(VIU53) == "193.98"
assert REC53 == VIU53 and d2(LOSS53) == "6.02"

L1 = [
    r2("Particulars", "Rs. lakhs", b=True),
    r2("Cost", "3,000"),
    r2("Less: Depreciation for 4 years (300 × 4)", "1,200"),
    r2("Carrying amount, end of year 4", ind(CA27), a="tot", b=True),
    r2("Revalued amount adopted", "2,700"),
    r2("Revaluation surplus (to revaluation reserve)", ind(SUR27)),
    "Remaining useful life = 10 − 4 = 6 years",
    dict(t=f"New depreciation = 2,700 ÷ 6 = Rs. {NEW27} lakhs a year", a="i"),
    r2("End of year 5: 2,700 − 450", ind(Y5)),
    r2("End of year 6: 2,250 − 450", ind(Y6)),
    dict(t=f"Ans: Year 5 Rs. {ind(Y5)} lakhs · Year 6 Rs. {ind(Y6)} lakhs", a="box", b=True),
]
S1 = [
    (None, None, "The five-mark question from your December 2025 paper. Janatha Limited bought machinery for three thousand lakhs, with a life of ten years, straight-line at ten percent. At the end of year four it was revalued to two thousand seven hundred lakhs. Find the carrying amount at the end of years five and six.",
     "Q27 Janatha Ltd: cost 3,000 lakhs; revalued to 2,700 at the end of year 4.", None),
    (0, 3, "First, the carrying amount before revaluation. Depreciation is three hundred lakhs a year. Four years: one thousand two hundred. Three thousand minus one thousand two hundred leaves one thousand eight hundred.",
     "Carrying amount, end of year 4 = 1,800.", (3, 3)),
    (4, 5, "The machine is revalued to two thousand seven hundred. That is nine hundred more than the books: a revaluation surplus, which goes to the revaluation reserve.",
     "Surplus 900 → revaluation reserve.", (5, 5)),
    (6, 7, "Now the key step. From year five, we depreciate the revalued amount over the remaining life. Ten years minus four used is six years left. Two thousand seven hundred divided by six: four hundred and fifty lakhs a year.",
     "New depreciation = 2,700 ÷ 6 = 450.", (7, 7)),
    (8, 9, "End of year five: two thousand seven hundred minus four hundred and fifty, two thousand two hundred and fifty. End of year six: minus four hundred and fifty again, one thousand eight hundred.",
     "Year 5: 2,250. Year 6: 1,800.", (8, 9)),
    (10, 10, "Box both answers.", "Ans: 2,250 and 1,800 lakhs.", (10, 10)),
]

L2 = [
    dict(t="Depreciation = 2,000 × 10% = 200 lakhs a year", a=""),
    r2("Carrying amount, end of year 3: 2,000 − 600", ind(CA39)),
    r2("Revalued amount (remaining life 7 years)", "1,540"),
    dict(t=f"New depreciation = 1,540 ÷ 7 = Rs. {NEW39} lakhs a year", a="i"),
    r2("End of year 4: 1,540 − 220", ind(1540 - NEW39)),
    r2("End of year 5: 1,320 − 220", ind(1540 - 2 * NEW39)),
    dict(t="Ans: Year 4 Rs. 1,320 lakhs · Year 5 Rs. 1,100 lakhs", a="box", b=True),
]
S2 = [
    (None, None, "Let's write it.", "Q39: the same steps.", None),
    (0, 1, "Depreciation two hundred a year; after three years the book value is one thousand four hundred.", "End of year 3: 1,400.", (1, 1)),
    (2, 3, "Revalued to one thousand five hundred and forty, with seven years left. New depreciation: two hundred and twenty a year.",
     "1,540 ÷ 7 = 220.", (3, 3)),
    (4, 6, "Year four: one thousand three hundred and twenty. Year five: one thousand one hundred.", "1,320 and 1,100.", (6, 6)),
]

L3 = [
    r4("Year ended", "Cash flow", "Factor", "PV", b=True),
    *[r4(y, str(c), f, d2(p)) for (y, c, f), p in zip(CF28, PV28)],
    r4("Value in use", "", "", d2(VIU28), a="tot", b=True),
    f"Recoverable amount = higher of NSP 60 and VIU {d2(VIU28)}",
    dict(t=f"= Rs. {d2(REC28)} lakhs", a="i"),
    f"Carrying amount 100 < {d2(REC28)} → no impairment loss",
    dict(t=f"Ans: VIU and recoverable amount Rs. {d2(VIU28)} lakhs", a="box", b=True),
]
S3 = [
    (None, None, "The second five-mark question from December 2025. S.S. Limited's plant has a carrying amount of one hundred lakhs, five years left, and a residual value of five lakhs. Cash flows for five years and the discount factors at ten percent are given. Find the value in use, and the recoverable amount if the net selling price is sixty lakhs.",
     "Q28 S.S. Ltd: carrying 100 lakhs; cash flows; residual 5; NSP 60.", None),
    (0, 3, "Make a table: year, cash flow, discount factor, present value. Fifty into point nine zero nine is forty-five point four five. Thirty into point eight two six, twenty-four point seven eight. Thirty into point seven five one, twenty-two point five three.",
     "PV = cash flow × factor.", (1, 3)),
    (4, 5, "Twenty into point six eight three, thirteen point six six. Twenty into point six two zero, twelve point four zero.", "13.66 and 12.40.", (4, 5)),
    (6, 6, "Do not forget the residual value. The plant is sold at the end of year five for five lakhs, so it takes the year-five factor: three point one zero.",
     "Residual 5 × 0.620 = 3.10.", (6, 6)),
    (7, 7, "Add the present values: one hundred and twenty-one point nine two lakhs. That is the value in use.", "Value in use = 121.92.", (7, 7)),
    (8, 10, "The recoverable amount is the higher of the net selling price, sixty, and the value in use, one hundred and twenty-one point nine two. So it is one hundred and twenty-one point nine two. The carrying amount is only one hundred, which is lower: there is no impairment loss.",
     "Recoverable 121.92 > carrying 100: no impairment.", (8, 10)),
    (11, 11, "Box the answer.", "Ans: 121.92 lakhs.", (11, 11)),
]

L4 = [
    r4("Year", "Cash flow", "Factor", "PV", b=True),
    *[r4(y, str(c), f, d2(p)) for (y, c, f), p in zip(CF53, PV53)],
    r4("Value in use", "", "", d2(VIU53), a="tot", b=True),
    f"Recoverable = higher of NSP 185 and VIU {d2(VIU53)} = {d2(REC53)}",
    f"Impairment loss = 200 − {d2(REC53)} = Rs. {d2(LOSS53)} lakhs",
    dict(t="→ charged to the Statement of Profit and Loss", a="i"),
    dict(t=f"Ans: Impairment loss Rs. {d2(LOSS53)} lakhs", a="box", b=True),
]
S4 = [
    (None, None, "Now a plant that is impaired. Carrying amount two hundred lakhs, four years left, residual value ten lakhs, net selling price one hundred and eighty-five.",
     "Q53: carrying 200; four cash flows; residual 10; NSP 185.", None),
    (0, 6, "The same table. Seventy-two point seven two, forty-nine point five six, thirty-seven point five five, twenty-seven point three two, and the residual value six point eight three. Value in use: one hundred and ninety-three point nine eight.",
     "Value in use = 193.98.", (6, 6)),
    (7, 7, "Recoverable amount: the higher of one hundred and eighty-five and one hundred and ninety-three point nine eight. That is one hundred and ninety-three point nine eight.",
     "Recoverable = 193.98.", (7, 7)),
    (8, 9, "This time the carrying amount, two hundred, is more than the recoverable amount. The difference, six point zero two lakhs, is the impairment loss, charged to profit and loss.",
     "Impairment loss = 200 − 193.98 = 6.02.", (8, 9)),
    (10, 10, "Box it.", "Ans: 6.02 lakhs.", (10, 10)),
]

LESSONS = [dict(n=4, id="as-impairment", file="accounting-standards-4-revaluation-and-impairment",
                title="Accounting Standards · Revaluation (AS 10) and Impairment (AS 28)",
                map=["Idea", "Revaluation", "Try it", "Impairment", "Mistakes"],
                lang="en-IN", pace=0.9, slides=[
 dict(kind="scene", title="Revaluation and impairment: 5 marks each", section="Idea", theme="sky", els=[
   dict(id="hd", kind="head", t="Revaluation · Impairment", x=640, y=80, size=50),
   dict(id="c1", kind="card", title="AS 10 · Dec 2025", body="Janatha Ltd · carrying amount<br>after revaluation", x=420, y=250, w=380, color=BLUE),
   dict(id="c2", kind="card", title="AS 28 · Dec 2025", body="S.S. Ltd · value in use and<br>recoverable amount", x=860, y=250, w=380, color=RED),
   dict(id="t1", kind="text", t="Two five-mark questions, one table each.", x=640, y=430, w=900, size=30, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")],
        say="Hello friends! Video four: revaluation under AS 10, and impairment under AS 28.",
        en="Video 4: revaluation and impairment."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop")],
        say="Your December 2025 paper asked both, for five marks each: Janatha Limited's revalued machinery, and S.S. Limited's value in use.",
        en="Dec 2025: Janatha Ltd and S.S. Ltd."),
   dict(do=[("in", "t1", "up"), ("key", "One table each")],
        say="Each one is a single neat table. Let's learn them.", en="One table each."),
  ]),
 dict(kind="points", title="Revaluation: depreciation after", section="Revaluation", lines=[
   "🔑 After revaluation, depreciate the **revalued amount** over the **remaining life**",
   "• Carrying amount = cost − depreciation so far",
   "• Revalued − carrying = **revaluation surplus** (revaluation reserve)",
   "• New depreciation = revalued amount ÷ years left"],
  beats=[
   dict(show=0, say="The one rule of revaluation: from now on, depreciate the revalued amount over the remaining useful life.", en="Revalued amount over the remaining life."),
   dict(show=[1, 2], say="First find the carrying amount: cost minus depreciation so far. The excess of the revalued amount over it is the revaluation surplus.",
        en="Carrying amount; surplus to reserve."),
   dict(show=3, say="Then the new yearly depreciation is the revalued amount divided by the years left.", en="New depreciation = revalued ÷ years left."),
  ]),
 worked("Janatha Ltd · revaluation (Dec 2025, 5 marks)", "Revaluation",
        qcard("Q27 · Janatha Ltd", "Machinery 3,000 lakhs; 10% straight-line, life 10 years. Revalued to 2,700 lakhs at the end of year 4. Carrying amount at the end of years 5 and 6?",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L1, "Answer sheet · Janatha Ltd"), "", S1),
 quiz("Pause and try", "Try it", "Machinery 2,000 lakhs, 10% straight-line (life 10 years).<br>Revalued to 1,540 lakhs at the end of year 3.<br>Carrying amount at the end of years 4 and 5?",
      "1,320 and 1,100 lakhs", "Your turn. Pause and solve it.", "Pause: years 4 and 5?",
      "One thousand three hundred and twenty, and one thousand one hundred lakhs.", "Answer: 1,320 and 1,100."),
 worked("Q39 · the same type (5 marks)", "Try it",
        qcard("Q39", "Machinery 2,000 lakhs, 10% straight-line (life 10 years). Revalued to 1,540 lakhs at the end of year 3 (7 years left).",
              "Predicted question · 5 marks", GREEN),
        sheet(L2, "Answer sheet · Q39"), "", S2),
 dict(kind="points", title="Impairment: three amounts", section="Impairment", lines=[
   "🔑 **Value in use** = present value of future cash flows (with the residual value)",
   "• **Recoverable amount** = higher of net selling price and value in use",
   "• **Impairment loss** = carrying amount − recoverable amount",
   "• No loss if the carrying amount is lower"],
  beats=[
   dict(show=0, say="Now impairment. Value in use is the present value of the cash the asset will bring in, including its residual value at the end.",
        en="Value in use = PV of cash flows."),
   dict(show=1, say="The recoverable amount is the better of two choices: sell it now, the net selling price, or keep using it, the value in use. Take the higher.",
        en="Recoverable = higher of NSP and VIU."),
   dict(show=[2, 3], say="If the books show more than the recoverable amount, the difference is an impairment loss. If the books show less, there is no loss.",
        en="Loss = carrying − recoverable."),
  ]),
 worked("S.S. Ltd · value in use (Dec 2025, 5 marks)", "Impairment",
        qcard("Q28 · S.S. Ltd", "Carrying amount 100 lakhs; 5 years left; residual 5 lakhs. Cash flows 50, 30, 30, 20, 20 at factors 0.909, 0.826, 0.751, 0.683, 0.620. NSP 60 lakhs.",
              "December 2025 paper · 5 marks", RED),
        sheet(L3, "Answer sheet · S.S. Ltd"), "", S3),
 worked("Q53 · impairment loss (10 marks)", "Impairment",
        qcard("Q53", "Carrying amount 200 lakhs; 4 years left; residual 10 lakhs. Cash flows 80, 60, 50, 40 at 0.909, 0.826, 0.751, 0.683. NSP 185 lakhs.",
              "Predicted question · 10 marks", PURPLE),
        sheet(L4, "Answer sheet · Q53"), "", S4),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Depreciating the **old cost** after revaluation",
   "✗ Using the full life instead of the **years left**",
   "✗ Leaving out the **residual value** from value in use",
   "✗ Taking the **lower** of NSP and value in use",
   "✓ Table first, then the comparison in words"],
  beats=[
   dict(show=[0, 1], say="Mistakes to avoid. After revaluation, depreciate the revalued amount, over the years left.", en="Revalued amount, years left."),
   dict(show=2, say="Include the residual value in the value in use.", en="Include the residual value."),
   dict(show=3, say="The recoverable amount is the higher of the two, never the lower.", en="Higher, not lower."),
   dict(show=4, say="And finish with the comparison in words. Next video: employee benefits, AS 15!",
        en="Compare in words. Next: employee benefits, AS 15."),
  ]),
])]
