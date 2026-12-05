# Accounting Standards, problem video 5 of 6: Employee benefits (AS 15) (his request, 5 Dec 2026).
# Problems from papers/accounting-standards-predicted-questions: Q29 Shri Ltd [Dec 2025 Q8, 5 marks], Q45 Sharath
# [Dec 2025 Q13, 10 marks]. Every figure is computed below and checked against the answer sheets.
from fractions import Fraction as F
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY
from plays.as_investments import sheet, r2, r4


def r5(*cells, **kw):
    return dict(t=" ¦ ".join(c if isinstance(c, str) else ind(c) for c in cells), **kw)


def rnd(x):
    """Rupees, rounded half up as the answer sheet does (1,23,447.52 -> 1,23,448)."""
    return int(F(x) + F(1, 2))


# ---------------------------------------------------------------- Q29 Shri Ltd (Dec 2025, 5 marks)
INC29 = 1140000 - 800000
RET29 = INC29 - 280000 + 200000
assert (INC29, RET29) == (340000, 260000)
# ---------------------------------------------------------------- Q45 Sharath (Dec 2025, 10 marks)
FINAL = 1490210 * F(11, 10) ** 5
assert int(FINAL) == 2399998 and round(FINAL, -4) == 2400000
SAL = 2400000
UNIT = SAL * 25 // 100
FACT = ["0.735", "0.794", "0.857", "0.926", "1.000"]
CSC = [int(UNIT * F(f)) for f in FACT]
assert (UNIT, CSC) == (600000, [441000, 476400, 514200, 555600, 600000])
ROWS, opening = [], 0
for y in range(5):
    interest = rnd(opening * F(8, 100))
    closing = opening + interest + CSC[y]
    ROWS.append((y + 1, opening, interest, CSC[y], closing, interest + CSC[y]))
    opening = closing
assert [r[4] for r in ROWS] == [441000, 952680, 1543094, 2222142, 2999913]
assert [r[2] for r in ROWS] == [0, 35280, 76214, 123448, 177771]
assert [r[5] for r in ROWS] == [441000, 511680, 590414, 679048, 777771]

L1 = [
    r2("Particulars", "Rs.", b=True),
    r2("Fair value of plan assets, 31.3.2022", 1140000),
    r2("Less: Fair value of plan assets, 31.3.2021", 800000),
    r2("Increase in fair value", INC29, b=True),
    r2("Less: Employer contribution received", 280000),
    r2("Add: Benefits paid", 200000),
    r2("Actual return on plan assets", RET29, a="tot", b=True),
    dict(t=f"Ans: Actual return on plan assets = Rs. {ind(RET29)}", a="box", b=True),
]
S1 = [
    (None, None, "The five-mark question from your December 2025 paper. Shri Limited's pension fund: plan assets were worth eight lakh at the start of the year and eleven lakh forty thousand at the end. The employer put in two lakh eighty thousand, and the fund paid two lakh in benefits. Find the actual return on plan assets.",
     "Q29 Shri Ltd: opening 8,00,000; closing 11,40,000; contribution 2,80,000; benefits 2,00,000.", None),
    (0, 3, "Start with how much the fund grew: eleven lakh forty thousand minus eight lakh, three lakh forty thousand.",
     "Increase = 3,40,000.", (3, 3)),
    (4, 4, "But part of that growth is not a return at all: the employer simply put in two lakh eighty thousand. Take it out.",
     "Less contribution 2,80,000.", (4, 4)),
    (5, 5, "And the fund paid out two lakh to retired employees. That money had been earned by the fund before it left, so add it back.",
     "Add benefits paid 2,00,000.", (5, 5)),
    (6, 7, "The actual return on plan assets: two lakh sixty thousand rupees. Box it.", "Actual return = 2,60,000.", (6, 7)),
]

L2 = [
    dict(t="W.N. 1: Final salary = 14,90,210 × (1.10)⁵", a=""),
    dict(t="= 14,90,210 × 1.61051 = 23,99,998 ≈ Rs. 24,00,000", a="i"),
    f"W.N. 2: Benefit per year = 25% × 24,00,000 = Rs. {ind(UNIT)}",
    dict(t="Total for 5 years = 5 × 6,00,000 = Rs. 30,00,000", a="i"),
    dict(t="W.N. 3: Current service cost = 6,00,000 × factor", b=True, a="u"),
    r4("Year", "Benefit", "Factor", "Service cost", b=True),
    *[r4(str(y + 1), UNIT, FACT[y], CSC[y]) for y in range(5)],
    dict(t="Statement of obligation and charge to P&L", b=True, a="c"),
    r5("Yr", "Opening", "Interest 8%", "Service", "Closing", b=True),
    *[r5(str(y), "—" if not o else o, "—" if not i else i, c, cl) for y, o, i, c, cl, _ in ROWS],
    dict(t="Charged to P&L = interest + service cost:", b=True),
    dict(t=" · ".join(f"Y{r[0]} {ind(r[5])}" for r in ROWS[:3]), a="i"),
    dict(t=" · ".join(f"Y{r[0]} {ind(r[5])}" for r in ROWS[3:]), a="i"),
    "Closing 29,99,913 ≈ 30,00,000 (the factors are rounded)",
    dict(t="Ans: P&L charge Y1 4,41,000 … Y5 7,77,771", a="box", b=True),
]
S2 = [
    (None, None, "The ten-mark question from your December 2025 paper. Sharath earns fourteen lakh ninety thousand two hundred and ten rupees a year. After five years he gets a lump sum of twenty-five percent of his last salary for every year of service. Salary grows ten percent a year, the discount rate is eight percent, and the factors are given.",
     "Q45 Sharath: salary 14,90,210; 25% of last salary per year; growth 10%; discount 8%.", None),
    (0, 1, "Working note one, the last salary. Five increments of ten percent: multiply by one point one, five times, which is one point six one zero five one. That gives twenty-four lakh rupees, near enough.",
     "Final salary ≈ 24,00,000.", (1, 1)),
    (2, 3, "Working note two. Each year of service earns twenty-five percent of that: six lakh rupees. Five years earn thirty lakh. This is the projected unit credit method: one unit of benefit for every year worked.",
     "Each year earns 6,00,000; total 30,00,000.", (2, 3)),
    (4, 6, "Working note three, the current service cost. Year one's six lakh will be paid only after four more years, so we take its present value: six lakh into point seven three five, four lakh forty-one thousand.",
     "Year 1: 6,00,000 × 0.735 = 4,41,000.", (6, 6)),
    (7, 10, "Each later year is one year nearer the payment, so the factor rises: point seven nine four, point eight five seven, point nine two six, and in year five, the full six lakh.",
     "Factors rise as payment comes nearer.", (7, 10)),
    (11, 13, "Now the statement. Year one: no opening obligation, so no interest. Closing obligation is just the service cost, four lakh forty-one thousand.",
     "Year 1: closing 4,41,000.", (13, 13)),
    (14, 14, "Year two: interest at eight percent on the opening four lakh forty-one thousand is thirty-five thousand two hundred and eighty. Add the service cost: closing nine lakh fifty-two thousand six hundred and eighty.",
     "Year 2: interest 35,280; closing 9,52,680.", (14, 14)),
    (15, 17, "Years three, four and five work the same way: eight percent of the opening, plus that year's service cost. The closing obligation grows to twenty-nine lakh ninety-nine thousand nine hundred and thirteen.",
     "Interest = 8% × opening; add service cost.", (15, 17)),
    (18, 20, "What goes to profit and loss each year? Interest cost plus current service cost: four lakh forty-one thousand in year one, rising to seven lakh seventy-seven thousand seven hundred and seventy-one in year five.",
     "P&L = interest + service cost.", (18, 20)),
    (21, 22, "The closing obligation is almost exactly the thirty lakh he will receive. The small gap is only because the printed factors are rounded. Write that line, and box the answer.",
     "Closing ≈ 30,00,000.", (22, 22)),
]

LESSONS = [dict(n=5, id="as-employee", file="accounting-standards-5-employee-benefits",
                title="Accounting Standards · Employee Benefits (AS 15)",
                map=["Idea", "Plan assets", "Gratuity", "Mistakes"],
                lang="en-IN", pace=0.9, slides=[
 dict(kind="scene", title="Employee benefits: 5 and 10 marks", section="Idea", theme="gold", els=[
   dict(id="hd", kind="head", t="Employee Benefits (AS 15)", x=640, y=80, size=50),
   dict(id="c1", kind="card", title="5 marks · Dec 2025", body="Shri Ltd · actual return<br>on plan assets", x=420, y=250, w=380, color=BLUE),
   dict(id="c2", kind="card", title="10 marks · Dec 2025", body="Sharath · gratuity, service cost<br>and interest cost", x=860, y=250, w=380, color=RED),
   dict(id="t1", kind="text", t="Fifteen marks from one standard.", x=640, y=430, w=900, size=30, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")],
        say="Hello friends! Video five: employee benefits, AS 15.", en="Video 5: employee benefits, AS 15."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop")],
        say="Your December 2025 paper asked it twice: a five-mark question on the return on plan assets, and a ten-mark gratuity question. Fifteen marks from one standard.",
        en="Dec 2025: Shri Ltd (5 marks) and Sharath (10 marks)."),
   dict(do=[("in", "t1", "up"), ("key", "Fifteen marks")],
        say="Both look scary, but both follow a fixed pattern. Let's learn it.", en="A fixed pattern."),
  ]),
 dict(kind="points", title="Actual return on plan assets", section="Plan assets", lines=[
   "🔑 **Actual return** = closing fair value − opening fair value − contributions + benefits paid",
   "• Contributions came in from the employer: not a return → **less**",
   "• Benefits paid left the fund: they were earned first → **add back**"],
  beats=[
   dict(show=0, say="The formula: closing fair value minus opening fair value, less contributions, plus benefits paid.", en="Closing − opening − contributions + benefits."),
   dict(show=[1, 2], say="Why? Contributions are just money put in; they are not earnings. Benefits paid went out of the fund, but the fund had earned them, so add them back.",
        en="Less contributions; add back benefits."),
  ]),
 worked("Shri Ltd · return on plan assets (Dec 2025, 5 marks)", "Plan assets",
        qcard("Q29 · Shri Ltd", "Plan assets: 8,00,000 on 31.3.2021 and 11,40,000 on 31.3.2022. Employer contribution 2,80,000. Benefits paid 2,00,000. Actual return?",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L1, "Answer sheet · Shri Ltd"), "", S1),
 dict(kind="points", title="Gratuity: projected unit credit method", section="Gratuity", lines=[
   "🔑 Each year of service earns **one unit** of the final benefit",
   "• Final salary = present salary × (1.10)⁵",
   "• **Current service cost** = benefit per year × discount factor",
   "• **Interest cost** = 8% × opening obligation",
   "• Charged to P&L = interest cost + current service cost"],
  beats=[
   dict(show=0, say="For gratuity, AS 15 uses the projected unit credit method: every year of service earns one unit of the final benefit.", en="One unit per year of service."),
   dict(show=[1, 2], say="Find the final salary, and the benefit for one year. The current service cost is that benefit brought to today's value with the discount factor.",
        en="Service cost = unit × factor."),
   dict(show=[3, 4], say="The interest cost is the discount rate on the opening obligation. And the charge to profit and loss is interest cost plus service cost.",
        en="Interest = 8% × opening; P&L = both."),
  ]),
 quiz("Pause and think", "Gratuity", "Opening obligation in year 2 = Rs. 4,41,000.<br>Discount rate 8%.<br>Interest cost for year 2?",
      "Rs. 35,280", "Before we solve Sharath's question, a quick one. Pause.", "Pause: interest cost?",
      "Thirty-five thousand two hundred and eighty: eight percent of four lakh forty-one thousand.", "Answer: 8% × 4,41,000 = 35,280."),
 worked("Sharath · gratuity (Dec 2025, 10 marks)", "Gratuity",
        qcard("Q45 · Sharath", "Salary 14,90,210; 5 increments of 10%. Lump sum 25% of last salary per year of service after 5 years. Discount 8%; factors 0.735, 0.794, 0.857, 0.926.",
              "December 2025 paper · 10 marks", RED),
        sheet(L2, "Answer sheet · Sharath"), "", S2),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Treating the employer's contribution as a return",
   "✗ Forgetting to add back benefits paid",
   "✗ Discounting the whole 30 lakh instead of one year's 6 lakh",
   "✗ Interest on the closing obligation instead of the **opening**",
   "✓ Three working notes, then the year-by-year table"],
  beats=[
   dict(show=[0, 1], say="Mistakes to avoid. Contributions are not a return, and benefits paid must be added back.", en="Less contributions; add back benefits."),
   dict(show=2, say="Discount one year's unit of six lakh, not the full thirty lakh.", en="Discount one unit, not the whole."),
   dict(show=3, say="Interest is on the opening obligation.", en="Interest on the opening obligation."),
   dict(show=4, say="And write the working notes before the table. Last video: construction contracts and revenue!",
        en="Working notes, then the table. Next: AS 7 and AS 9."),
  ]),
])]
