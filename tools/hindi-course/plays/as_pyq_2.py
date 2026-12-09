# Accounting Standards, problem video 2 (his rules, 9 Dec 2026; previous year paper Q.P. 54323 only): employee benefits
# under AS 15. Q8 Shri Ltd, actual return on plan assets (5 marks); Q13 Sharath, gratuity by the projected unit credit
# method (10 marks). Every figure asserted against the solved answer sheet (accounting-standards-predicted-questions
# Q29, Q45). The gratuity table is written year by year after its independent columns, because each year's opening
# obligation is the previous year's closing one (said in the voice).
from plays.bs_common import (BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, col, sheet_el, worked, quiz)
from plays.as_common import welcome, rules, qcard, mistakes, revision

# ---------------------------------------------------------------- Q8 Shri Ltd
FV1, FV0, CONTR, PAID = 11_40_000, 8_00_000, 2_80_000, 2_00_000
INC = FV1 - FV0
ACT = INC - CONTR + PAID
assert (INC, ACT) == (3_40_000, 2_60_000)                                  # = the answer sheet
# ---------------------------------------------------------------- Q13 Sharath
SAL = 14_90_210
FINAL = SAL * 1.1 ** 5
assert round(1.1 ** 5, 5) == 1.61051 and round(FINAL) == 23_99_998       # ≈ 24,00,000
UNIT = 24_00_000 * 25 // 100
assert UNIT == 6_00_000 and 5 * UNIT == 30_00_000
PVF = [0.735, 0.794, 0.857, 0.926, 1.0]
assert all(abs(1 / 1.08 ** n - f) < 0.0006 for n, f in zip([4, 3, 2, 1, 0], PVF))   # the printed factors
SC = [round(UNIT * f) for f in PVF]
assert SC == [4_41_000, 4_76_400, 5_14_200, 5_55_600, 6_00_000]
OPEN, INT, CLOSE, PL = [], [], [], []
ob = 0
for s in SC:
    i = round(ob * 0.08)
    OPEN.append(ob); INT.append(i); CLOSE.append(ob + i + s); PL.append(i + s)
    ob = ob + i + s
assert CLOSE == [4_41_000, 9_52_680, 15_43_094, 22_22_142, 29_99_913]     # = the answer sheet
assert INT == [0, 35_280, 76_214, 1_23_448, 1_77_771] and PL == [4_41_000, 5_11_680, 5_90_414, 6_79_048, 7_77_771]
assert 100 * 0.08 == 8                                                      # the quick check
assert round(6_00_000 * 0.857) == 5_14_200 == SC[2]                       # the pause-and-try


def ind(n):
    s = str(int(n))
    if len(s) <= 3:
        return s
    h, t = s[:-3], s[-3:]
    parts = []
    while len(h) > 2:
        parts.insert(0, h[-2:]); h = h[:-2]
    return ",".join(([h] if h else []) + parts + [t])


L8 = [
    "Actual return = closing FV − opening FV − contributions + benefits paid",
    dict(t="Particulars ¦ Rs.", b=True),
    dict(t="Fair value of plan assets on 31.03.2022 ¦ 11,40,000"),
    dict(t="Less: Fair value of plan assets on 31.03.2021 ¦ 8,00,000"),
    dict(t="Increase in fair value ¦ 3,40,000", b=True),
    dict(t="Less: Employer contribution received ¦ 2,80,000"),
    dict(t="Add: Benefits paid ¦ 2,00,000"),
    dict(t="Actual return on plan assets ¦ 2,60,000", b=True, a="tot"),
    dict(t="Ans: Actual return on plan assets = Rs. 2,60,000", b=True, a="box"),
]
S8 = [
    (None, None, "Question eight, Shri Limited. It runs a defined-benefit pension plan. For the year ended thirty-first March twenty twenty-two we are given: benefits paid, two lakh. Employer contribution, two lakh eighty thousand. Fair value of plan assets at the end of the year, eleven lakh forty thousand, and at the start of the year, eight lakh. Find the actual return on plan assets.",
     "Q8 Shri Ltd: actual return on plan assets.", {}),
    (0, 0, "Plan assets are the fund the company keeps aside to pay pensions. The actual return is what that fund earned by itself, from interest and investments. So start with how much the fund grew, and remove everything that was not earned.",
     "Actual return = what the fund itself earned.", dict(zoom=True, mark=True)),
    col(1, 7, 0, "Two columns. Column one, the particulars: closing fair value, less opening fair value, the increase, less contributions, add benefits paid, and the actual return.",
        "Column 1: the particulars."),
    col(1, 4, 1, "Column two. Closing fair value, eleven lakh forty thousand. Less opening fair value, eight lakh. The fund grew by three lakh forty thousand.",
        "11,40,000 − 8,00,000 = 3,40,000."),
    col(5, 5, 1, "But part of that growth is not earned. The company itself put two lakh eighty thousand into the fund. That is a contribution, not a return, so we subtract it.",
        "Less contribution 2,80,000: not earned.", mark=True),
    col(6, 6, 1, "And the fund paid two lakh to retired employees. That payment made the fund smaller, but it is not a loss of return. So we add it back.",
        "Add benefits paid 2,00,000: paid out, not lost.", mark=True),
    col(7, 7, 1, "Three lakh forty thousand, minus two lakh eighty thousand, plus two lakh. Actual return on plan assets: two lakh sixty thousand.",
        "Actual return = 2,60,000.", mark=True),
    (8, 8, "Box it. Two lakh sixty thousand rupees. Five marks.", "Rs. 2,60,000.", dict(zoom=True, ding=True, mark=True)),
]

COL6 = ".55fr 1.1fr 1fr 1.1fr 1.15fr 1.15fr"
TROW = lambda cells, **kw: dict(t=" ¦ ".join(cells), cols=COL6, **kw)
L13 = [
    "Final salary = 14,90,210 × (1.10)⁵ = 14,90,210 × 1.61051 = Rs. 24,00,000",
    "Benefit per year of service = 25% × 24,00,000 = Rs. 6,00,000",
    "Total benefit after 5 years = 5 × 6,00,000 = Rs. 30,00,000",
    "Current service cost = 6,00,000 × PV factor (years still to run)",
    "Yr 1 × 0.735 = 4,41,000 · Yr 2 × 0.794 = 4,76,400 · Yr 3 × 0.857 = 5,14,200",
    "Yr 4 × 0.926 = 5,55,600 · Yr 5 = 6,00,000 (paid now)",
    "Interest cost = 8% of the opening obligation",
    dict(t="Statement of defined-benefit cost (Rs.)", b=True, a="c"),
    TROW(["Year", "Opening", "Interest 8%", "Service cost", "Closing", "Charge to P&L"], b=True),
    *[TROW([str(y), "—" if o == 0 else ind(o), "—" if i == 0 else ind(i), ind(s), ind(c), ind(p)])
      for y, o, i, s, c, p in zip(range(1, 6), OPEN, INT, SC, CLOSE, PL)],
    "Closing obligation year 5 ≈ 30,00,000 (the factors are rounded)",
    dict(t="Ans: charge to P&L 4,41,000 · 5,11,680 · 5,90,414 · 6,79,048 · 7,77,771", b=True, a="box"),
]
assert L13[9]["t"] == "1 ¦ — ¦ — ¦ 4,41,000 ¦ 4,41,000 ¦ 4,41,000"
S13 = [
    (None, None, "Question thirteen, ten marks. Sharath joins XYZ Limited. His salary is fourteen lakh ninety thousand two hundred ten. The company pays a lump sum of twenty-five percent of his last salary for each completed year, if he works at least five years. Salary grows ten percent a year, and he will get five increments. We must find the service cost, the interest cost and the charge to profit and loss each year, at eight percent.",
     "Q13 Sharath: gratuity, 25% of last salary per year; 5 increments of 10%; discount 8%.", {}),
    (0, 0, "Step one: his last salary. Five increments of ten percent means multiply by one point one, five times. One point one to the power five is one point six one zero five one. Fourteen lakh ninety thousand two hundred ten into that is twenty-four lakh. The question was set to give this round figure.",
     "Last salary = 14,90,210 × 1.61051 = 24,00,000.", dict(zoom=True, mark=True)),
    (1, 2, "Step two: the benefit. Twenty-five percent of twenty-four lakh is six lakh for each year of service. After five years, five into six lakh: thirty lakh, paid as a lump sum at the end.",
     "6,00,000 per year · 30,00,000 in all.", dict(zoom=True, mark=(1, 1))),
    (3, 3, "Now the projected unit credit method. Each year of service earns one equal unit of benefit: six lakh. But that six lakh is paid only at the end of year five. So the cost of each year is the present value of six lakh, today.",
     "Service cost = PV of the 6,00,000 unit.", dict(zoom=True, mark=True)),
    (4, 5, "Year one's unit is paid four years later, so we use the four-year factor, zero point seven three five: four lakh forty-one thousand. Year two: three years later, zero point seven nine four, four lakh seventy-six thousand four hundred. Year three: five lakh fourteen thousand two hundred. Year four: five lakh fifty-five thousand six hundred. Year five is paid right away: the full six lakh.",
     "Service costs: 4,41,000 · 4,76,400 · 5,14,200 · 5,55,600 · 6,00,000.", dict(zoom=True, mark=(4, 5))),
    (6, 6, "And the interest cost. The obligation we owe grows with time, at eight percent of the opening obligation each year.",
     "Interest cost = 8% × opening obligation.", dict(zoom=True, mark=True)),
    (7, 8, "Now the statement. Write the heading and the six column titles: year, opening obligation, interest, service cost, closing obligation, and the charge to profit and loss.",
        "The statement: six columns.", dict(zoom=True, zx=860)),
    col(9, 13, 0, "Column one: years one to five.", "Column 1: years 1-5.", zx=860),
    col(9, 13, 3, "The service cost column we already know. Write it down: four lakh forty-one thousand, up to six lakh.", "Service cost column, from the working.", zx=860),
    (9, None, "The other columns depend on each other: each year's opening is the previous year's closing. So here we fill year by year. Year one: there is no opening obligation yet, so no interest.",
     "Year 1: no opening, no interest.", dict(cells=(1, 2), zoom=True, zx=860)),
    (9, None, "Closing obligation: just the service cost, four lakh forty-one thousand. Charge to profit and loss, the same: four lakh forty-one thousand.",
     "Year 1: closing 4,41,000; charge 4,41,000.", dict(cells=(4, 5), zoom=True, zx=860)),
    (10, None, "Year two. Opening, last year's closing: four lakh forty-one thousand. Interest, eight percent of that: thirty-five thousand two hundred eighty.",
     "Year 2: opening 4,41,000; interest 35,280.", dict(cells=(1, 2), zoom=True, zx=860)),
    (10, None, "Closing: opening plus interest plus service cost, nine lakh fifty-two thousand six hundred eighty. Charge to profit and loss: interest plus service cost, five lakh eleven thousand six hundred eighty.",
     "Closing 9,52,680; charge 5,11,680.", dict(cells=(4, 5), zoom=True, zx=860)),
    (11, None, "Year three. Opening nine lakh fifty-two thousand six hundred eighty. Interest, seventy-six thousand two hundred fourteen.",
     "Year 3: opening 9,52,680; interest 76,214.", dict(cells=(1, 2), zoom=True, zx=860)),
    (11, None, "Closing, fifteen lakh forty-three thousand ninety-four. Charge, five lakh ninety thousand four hundred fourteen.",
     "Closing 15,43,094; charge 5,90,414.", dict(cells=(4, 5), zoom=True, zx=860)),
    (12, None, "Year four. Opening fifteen lakh forty-three thousand ninety-four. Interest, one lakh twenty-three thousand four hundred forty-eight.",
     "Year 4: interest 1,23,448.", dict(cells=(1, 2), zoom=True, zx=860)),
    (12, None, "Closing, twenty-two lakh twenty-two thousand one hundred forty-two. Charge, six lakh seventy-nine thousand forty-eight.",
     "Closing 22,22,142; charge 6,79,048.", dict(cells=(4, 5), zoom=True, zx=860)),
    (13, None, "Year five. Opening twenty-two lakh twenty-two thousand one hundred forty-two. Interest, one lakh seventy-seven thousand seven hundred seventy-one.",
     "Year 5: interest 1,77,771.", dict(cells=(1, 2), zoom=True, zx=860)),
    (13, None, "Closing, twenty-nine lakh ninety-nine thousand nine hundred thirteen. Charge, seven lakh seventy-seven thousand seven hundred seventy-one.",
     "Closing 29,99,913; charge 7,77,771.", dict(cells=(4, 5), zoom=True, zx=860)),
    (14, 15, "Check: the closing obligation in year five is about thirty lakh, the full lump sum. It is not exact only because the factors are rounded to three places. Write the five charges in one answer line and box it. Ten marks.",
     "Closing ≈ 30,00,000 ✓ · box the five charges.", dict(zoom=True, zx=860, ding=True, mark=(15, 15))),
]
SLIDES = [
    welcome([("Q8 · AS 15", "Actual return on plan assets"), ("Q13 · AS 15", "Gratuity: projected unit credit")],
            [("Today we solve two problems on employee benefits, under AS 15, from your previous year question paper, Q P five four three two three. Question eight: the actual return on plan assets, Shri Limited. And question thirteen: gratuity for Sharath, by the projected unit credit method.",
              "Today: Q8 Shri Ltd and Q13 Sharath (AS 15)."),
             ("Question eight is five marks, and question thirteen is ten marks. I will explain every number before we use it. Let's start.",
              "5 + 10 marks. Every number explained.")],
            "Q8: 5 marks · Q13: 10 marks"),
    rules("AS 15: plan assets", "Q8 Plan assets", [
        ("Plan assets", "a fund kept aside<br>to pay employee benefits"),
        ("Grows by", "contributions + return"),
        ("Falls by", "benefits paid")],
        [("Before question eight, one idea from AS 15. Plan assets are a fund that the company keeps aside to pay benefits to its employees, like pensions.", "Plan assets: a fund for employee benefits."),
         ("The fund grows in two ways: the company puts money in, called contributions, and the fund earns a return.", "It grows by contributions + return."),
         ("And it falls when it pays benefits to retired employees.", "It falls by benefits paid."),
         ("So the return is whatever growth is left after we take out the contributions and put back the benefits paid.", "Return = growth − contributions + benefits paid.")],
        bottom="Actual return = closing FV − opening FV − contributions + benefits paid"),
    worked("Q8 · Shri Ltd: actual return on plan assets", "Q8 Plan assets",
           qcard("Q8 · Shri Ltd", "Benefits paid 2,00,000; employer contribution 2,80,000; fair value of plan assets 31.3.2022 11,40,000, 31.3.2021 8,00,000.", BLUE, 5),
           sheet_el(L8, "Answer sheet · Q8 (Q.P. 54323)", x=870, w=740), S8),
    quiz("Pause and try", "Q8 Plan assets", "Opening FV 5,00,000 · closing FV 6,00,000<br>contributions 50,000 · benefits paid 20,000.<br>Actual return?", "6,00,000 − 5,00,000 − 50,000 + 20,000 = 70,000",
         "Your turn. Opening fair value five lakh, closing six lakh, contributions fifty thousand, benefits paid twenty thousand. Pause and find the actual return.",
         "Pause: actual return?", "One lakh growth, minus fifty thousand, plus twenty thousand: seventy thousand. Well done!", "70,000."),
    rules("AS 15: the projected unit credit method", "Q13 Gratuity", [
        ("Unit", "each year of service earns<br>an equal unit of benefit"),
        ("Service cost", "present value of<br>this year's unit"),
        ("Interest cost", "discount rate ×<br>opening obligation")],
        [("Question thirteen uses the projected unit credit method. The idea: every year the employee works, he earns one equal unit of the final benefit.", "Each year earns an equal unit."),
         ("The current service cost is the present value of the unit earned this year, because it is paid only later.", "Service cost = PV of this year's unit."),
         ("The interest cost is the discount rate on the obligation at the start of the year, because a year has passed and it has come closer to payment.", "Interest cost = rate × opening obligation."),
         ("And the charge to profit and loss each year is service cost plus interest cost.", "Charge to P&L = service cost + interest cost.")],
        bottom="Charge to P&L = current service cost + interest cost"),
    dict(kind="scene", title="Why each year has its own PV factor", section="Q13 Gratuity", theme="sky", els=[
        *[dict(id=f"y{i}", kind="card", title=f"Year {i + 1}", body=f"paid {4 - i} years later<br>factor **{f}**" if i < 4 else "paid now<br>factor **1**", x=150 + 245 * i, y=180, w=220, color=[BLUE, GREEN, PURPLE, TEAL, RED][i])
          for i, f in enumerate(["0.735", "0.794", "0.857", "0.926", "1"])],
        dict(id="t", kind="text", t="The later the payment, the smaller its value today", x=640, y=400, w=1100, size=30, color=RED)],
     beats=[dict(do=[("in", "y0", "pop"), ("in", "y1", "pop")], say="Why does each year use a different factor? All the six lakh units are paid together at the end of year five. The unit earned in year one waits four more years, so it uses the four-year factor, zero point seven three five. Year two's unit waits three years: zero point seven nine four.", en="Year 1 waits 4 years → 0.735; year 2 waits 3 → 0.794."),
            dict(do=[("in", "y2", "pop"), ("in", "y3", "pop"), ("in", "y4", "pop")], say="Year three waits two years, year four waits one year, and year five's unit is paid immediately, so its factor is one.", en="Year 3 → 0.857 · year 4 → 0.926 · year 5 → 1."),
            dict(do=[("in", "t", "up")], say="The later money is paid, the smaller its value today. That is why the service cost grows every year, from four lakh forty-one thousand to six lakh.", en="Later payment → smaller value today.")]),
    worked("Q13 · Sharath: gratuity (projected unit credit)", "Q13 Gratuity",
           qcard("Q13 · Sharath", "Salary 14,90,210; lump sum 25% of last salary per year (min. 5 years); 5 increments of 10%; discount 8%; factors 0.735, 0.794, 0.857, 0.926.", RED, 10),
           sheet_el(L13, "Answer sheet · Q13 (Q.P. 54323)", x=820, w=860, size=18), S13),
    quiz("Pause and try", "Q13 Gratuity", "Unit of benefit Rs. 6,00,000<br>paid 2 years later · factor 0.857.<br>Current service cost?", "6,00,000 × 0.857 = Rs. 5,14,200",
         "Pause and try. A unit of six lakh, paid two years later, with the factor zero point eight five seven. What is the current service cost?",
         "Pause: service cost?", "Six lakh into zero point eight five seven: five lakh fourteen thousand two hundred. That's year three in our table!", "Rs. 5,14,200."),
    quiz("Quick check", "Revision", "Opening obligation Rs. 1,00,000 · discount rate 8%.<br>Interest cost?", "8% × 1,00,000 = Rs. 8,000",
         "Quick check. The opening obligation is one lakh and the discount rate is eight percent. Pause: what is the interest cost?",
         "Quick check: interest cost?", "Eight percent of one lakh: eight thousand rupees.", "Rs. 8,000."),
    mistakes([
        "✗ Actual return = closing − opening only → also **less contributions, add benefits paid**",
        "✗ **Adding** contributions → they are **subtracted** (not earned)",
        "✗ Gratuity on the **present** salary → on the **last** salary after all increments",
        "✗ Service cost without the **PV factor**",
        "✗ Interest on the **closing** obligation → on the **opening** obligation",
        "✗ Charge to P&L = service cost only → **service cost + interest cost**"],
        [("The mistakes that lose marks. One: the actual return is not just closing minus opening. Take out contributions and add back benefits paid.", "Less contributions, add benefits."),
         ("Two: contributions are subtracted, because the fund did not earn them.", "Contributions: subtract."),
         ("Three: gratuity is on the last salary, after all the increments, not the present one.", "Last salary, not present salary."),
         ("Four: the service cost always uses the present value factor.", "Use the PV factor."),
         ("Five: interest is on the opening obligation.", "Interest on the opening obligation."),
         ("Six: the charge to profit and loss is service cost plus interest cost.", "Charge = service + interest.")]),
    revision([("Q8 · Shri Ltd", "3,40,000 − 2,80,000 + 2,00,000<br>= **2,60,000**"),
              ("Q13 · Sharath", "unit 6,00,000 · PV factors · 8% interest<br>charges **4,41,000 … 7,77,771**")],
             "Let's revise. Question eight: growth three lakh forty thousand, less contributions, plus benefits paid: two lakh sixty thousand. Question thirteen: a unit of six lakh a year, service cost by the present value factors, interest at eight percent on the opening obligation, and the charges from four lakh forty-one thousand to seven lakh seventy-seven thousand seven hundred seventy-one.",
             "Q8 2,60,000 · Q13 charges 4,41,000 to 7,77,771.",
             "Next video", "Revenue (AS 9) and construction contracts (AS 7): Q9 and Q14",
             "That's fifteen marks. In the next video: revenue under AS 9, and construction contracts under AS 7, questions nine and fourteen. If this helped, subscribe. Thank you, and all the best!",
             "Next: Q9 and Q14. All the best!"),
]
LESSONS = [dict(n=2, id="as-pyq-2", file="accounting-standards-2-employee-benefits",
                title="Accounting Standards · Employee Benefits (AS 15)", map=["Welcome", "Q8 Plan assets", "Q13 Gratuity", "Revision"], **VOICE, slides=SLIDES)]
