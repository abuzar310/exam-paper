# Accounting Standards, problem video 5 (his rules, 9 Dec 2026; previous year paper Q.P. 54323 only): Q12 First Ltd,
# borrowing costs to capitalise on a factory building under AS 16, and the journal entry (10 marks). Every figure
# asserted against the solved answer sheet (accounting-standards-predicted-questions Q44).
from fractions import Fraction as Fr
from plays.bs_common import (BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, col, sheet_el, worked, quiz)
from plays.as_common import welcome, rules, qcard, mistakes, revision

LOANS = [(4_00_000, 9), (5_00_000, 12), (3_00_000, 10)]
INTS = [a * r // 100 for a, r in LOANS]
GEN, GINT = sum(a for a, _ in LOANS), sum(INTS)
RATE = Fr(GINT * 100, GEN)
assert INTS == [36_000, 60_000, 30_000] and (GEN, GINT, RATE) == (12_00_000, 1_26_000, Fr(21, 2))   # 10.5%
SPEC, SRATE = 2_00_000, 8
SINT = SPEC * SRATE // 100
EXP = [("01.04.2017", 3_00_000, 12), ("31.05.2017", 2_40_000, 10), ("01.08.2017", 4_00_000, 8), ("31.12.2017", 3_60_000, 3)]
WEXP = [Fr(a * m, 12) for _, a, m in EXP]
TOT, WTOT = sum(a for _, a, _ in EXP), sum(WEXP)
GEN_PART = WTOT - SPEC
GEN_INT = GEN_PART * RATE / 100
CAP = SINT + GEN_INT
assert [float(w) for w in WEXP] == [3_00_000, 2_00_000, 2_66_666.6666666667, 90_000]
assert TOT == 13_00_000 and round(float(WTOT), 2) == 8_56_666.67 and round(float(GEN_PART), 2) == 6_56_666.67
assert SINT == 16_000 and GEN_INT == 68_950 and CAP == 84_950 and TOT + CAP == 13_84_950           # = the answer sheet
assert Fr(6_000 + 4_000, 1_00_000) * 100 == 10                                                       # the pause-and-try
assert 1_20_000 * 6 // 12 == 60_000                                                                  # the quick check
assert round((9 + 12 + 10) / 3, 2) == 10.33 and (5_00_000 - 1_00_000) * 10 // 100 == 40_000            # traps and practice
assert 3_00_000 * 3 // 12 == 75_000                                                                 # and one more

L12 = [
    dict(t="W.N. 1: Weighted average rate of the general loans", b=True, a="u"),
    dict(t="Loan (Rs.) ¦ Rate ¦ Interest (Rs.)", b=True),
    dict(t="4,00,000 ¦ 9% ¦ 36,000"),
    dict(t="5,00,000 ¦ 12% ¦ 60,000"),
    dict(t="3,00,000 ¦ 10% ¦ 30,000"),
    dict(t="12,00,000 ¦  ¦ 1,26,000", b=True, a="tot"),
    "Rate = 1,26,000 / 12,00,000 × 100 = 10.5%",
    dict(t="W.N. 2: Weighted expenditure up to 31.3.2018", b=True, a="u"),
    dict(t="Date ¦ Amount ¦ Months ¦ Weighted", b=True),
    *[dict(t=f"{d} ¦ {a:,} ¦ {m}/12 ¦ {round(float(w), 2):,}".replace(",", "§")) for d, a, m, w in zip([e[0] for e in EXP], [e[1] for e in EXP], [e[2] for e in EXP], WEXP)],
    dict(t="Total ¦ 13,00,000 ¦  ¦ 8,56,666.67", b=True, a="tot"),
    dict(t="W.N. 3: Interest to capitalise", b=True, a="u"),
    "Specific loan: 2,00,000 × 8% = Rs. 16,000",
    "General: (8,56,666.67 − 2,00,000) × 10.5% = 6,56,666.67 × 10.5% = Rs. 68,950",
    dict(t="Interest to capitalise = 16,000 + 68,950 = Rs. 84,950", b=True, a="box"),
    dict(t="Journal entry (31.3.2018)", b=True, a="c"),
    dict(t="Particulars ¦ Dr (Rs.) ¦ Cr (Rs.)", b=True),
    dict(t="Factory building A/c Dr. ¦ 13,84,950 ¦ "),
    dict(t="To Bank A/c ¦  ¦ 13,00,000"),
    dict(t="To Interest (borrowing cost) A/c ¦  ¦ 84,950"),
    "(Being the building and its borrowing cost capitalised)",
    dict(t="Ans: Interest capitalised Rs. 84,950; building Rs. 13,84,950", b=True, a="box"),
]


def indian(x):
    s = f"{x:.2f}" if x != int(x) else str(int(x))
    w, _, d = s.partition(".")
    if len(w) > 3:
        h, t = w[:-3], w[-3:]
        parts = []
        while len(h) > 2:
            parts.insert(0, h[-2:]); h = h[:-2]
        w = ",".join(([h] if h else []) + parts + [t])
    return w + ("." + d if d else "")


L12[9:13] = [dict(t=f"{d} ¦ {indian(a)} ¦ {m}/12 ¦ {indian(round(float(w), 2))}") for (d, a, m), w in zip(EXP, WEXP)]
assert L12[11]["t"] == "01.08.2017 ¦ 4,00,000 ¦ 8/12 ¦ 2,66,666.67" and L12[10]["t"] == "31.05.2017 ¦ 2,40,000 ¦ 10/12 ¦ 2,00,000"

S12 = [
    (None, None, "Here is question twelve, ten marks. First Limited starts building a factory on first April twenty seventeen. It takes a special loan of two lakh at eight percent for it. The rest is paid from three general loans: four lakh at nine percent, five lakh at twelve percent, and three lakh at ten percent. It spends money on four dates, and the building is finished on thirty-first March twenty eighteen. Find the interest to capitalise, and pass the journal entry.",
     "Q12 First Ltd: special loan 2,00,000 at 8%; general loans; four payments.", {}),
    (0, 0, "Working note one. The general loans have different rates, so we need one average rate for them: the weighted average rate.", "W.N. 1: one average rate for the general loans.", dict(zoom=True)),
    col(1, 5, 0, "Three columns. Column one, the loans: four lakh, five lakh, three lakh. Total, twelve lakh.", "Column 1: the loans, total 12,00,000."),
    col(1, 5, 1, "Column two, their rates: nine, twelve and ten percent.", "Column 2: the rates."),
    col(1, 5, 2, "Column three, the yearly interest. Nine percent of four lakh, thirty-six thousand. Twelve percent of five lakh, sixty thousand. Ten percent of three lakh, thirty thousand. Total interest, one lakh twenty-six thousand.",
        "Column 3: interest; total 1,26,000.", mark=(5, 5)),
    (6, 6, "The weighted average rate is total interest by total loans, into hundred. One lakh twenty-six thousand by twelve lakh, into hundred: ten point five percent.",
     "Rate = 1,26,000 ÷ 12,00,000 × 100 = 10.5%.", dict(zoom=True, mark=True)),
    (7, 7, "Working note two. The money was not all spent on day one. Interest runs only from the day each payment was made. So we weight each payment by the months it was used before the building was ready.",
     "W.N. 2: weight each payment by its months.", dict(zoom=True)),
    col(8, 13, 0, "Four columns. Column one, the dates of payment.", "Column 1: the dates."),
    col(8, 13, 1, "Column two, the amounts: three lakh, two lakh forty thousand, four lakh, three lakh sixty thousand. Total, thirteen lakh.",
        "Column 2: amounts; total 13,00,000."),
    col(8, 13, 2, "Column three, the months, counted up to thirty-first March twenty eighteen. First April to March: twelve months. Thirty-first May: June to March, ten months. First August: August to March, eight months. Thirty-first December: January to March, three months.",
        "Column 3: months to 31.3.2018: 12 · 10 · 8 · 3."),
    col(8, 13, 3, "Column four, amount into months by twelve. Three lakh into twelve by twelve, three lakh. Two lakh forty thousand into ten by twelve, two lakh. Four lakh into eight by twelve, two lakh sixty-six thousand six hundred sixty-six point six seven. Three lakh sixty thousand into three by twelve, ninety thousand. Total: eight lakh fifty-six thousand six hundred sixty-six point six seven.",
        "Column 4: weighted; total 8,56,666.67.", mark=(13, 13)),
    (14, 15, "Working note three, the interest to capitalise. First the special loan, because it was taken only for this building. Two lakh at eight percent for the full year: sixteen thousand.",
     "Specific loan: 2,00,000 × 8% = 16,000.", dict(zoom=True, mark=(15, 15))),
    (16, 16, "The special loan covered two lakh of the spending, for the whole year. The rest, eight lakh fifty-six thousand six hundred sixty-six point six seven minus two lakh, six lakh fifty-six thousand six hundred sixty-six point six seven, came from the general loans. At ten point five percent: sixty-eight thousand nine hundred fifty.",
     "General: 6,56,666.67 × 10.5% = 68,950.", dict(zoom=True, mark=True)),
    (17, 17, "Interest to capitalise: sixteen thousand plus sixty-eight thousand nine hundred fifty, eighty-four thousand nine hundred fifty. Box it.",
     "Interest to capitalise = 84,950.", dict(zoom=True, ding=True, mark=True)),
    (18, 18, "Last, the journal entry. Capitalising means adding the interest to the cost of the building, instead of showing it as an expense.",
     "Journal: interest added to the building's cost.", dict(zoom=True)),
    col(19, 22, 0, "Column one, particulars. Factory building account, debit. To bank account. To interest, borrowing cost, account.", "Column 1: the accounts."),
    col(19, 22, 1, "Debit column. The building: thirteen lakh spent, plus eighty-four thousand nine hundred fifty interest. Thirteen lakh eighty-four thousand nine hundred fifty.",
        "Dr: building 13,84,950."),
    col(19, 22, 2, "Credit column. Bank, thirteen lakh, the money spent. Interest account, eighty-four thousand nine hundred fifty. Both sides: thirteen lakh eighty-four thousand nine hundred fifty.",
        "Cr: bank 13,00,000 + interest 84,950."),
    (23, 24, "Write the narration below the entry, and box the answers: interest capitalised eighty-four thousand nine hundred fifty, and the building at thirteen lakh eighty-four thousand nine hundred fifty. Ten marks.",
     "Building Rs. 13,84,950.", dict(zoom=True, ding=True, mark=(24, 24))),
]

MONTHS = "Apr May Jun Jul Aug Sep Oct Nov Dec Jan Feb Mar".split()


def timeline(start, months, colour, label):
    """One payment as a bar over the months it was used (to 31 March)."""
    cells = "".join(f'<td style="width:60px;height:34px;border:1px solid #c8cfdb;background:{colour if i >= 12 - months else "#fff"}"></td>' for i in range(12))
    return (f'<table style="border-collapse:collapse;font:600 18px Noto Sans"><tr><td style="width:230px;padding-right:10px;text-align:right">{label}</td>'
            f'{cells}<td style="padding-left:12px;font-weight:800">{months} months</td></tr></table>')


HEAD = ('<table style="border-collapse:collapse;font:700 16px Noto Sans;color:#33405a"><tr><td style="width:240px"></td>'
        + "".join(f'<td style="width:62px;text-align:center">{m}</td>' for m in MONTHS) + '<td style="width:110px"></td></tr></table>')
TL = dict(kind="scene", title="Counting the months (to 31 March 2018)", section="Q12 Borrowing costs", theme="paper", els=[
    dict(id="h", kind="raw", html=HEAD, x=640, y=60),
    *[dict(id=f"t{i}", kind="raw", html=timeline(d, m, c, f"{d}: {indian(a)}"), x=640, y=120 + 70 * i)
      for i, ((d, a, m), c) in enumerate(zip(EXP, ["#4e79a7", "#59a14f", "#f28e2b", "#e15759"]))],
    dict(id="n", kind="text", t="Spent at the END of a month → count from the next month", x=640, y=440, w=1100, size=28, color=RED)],
    beats=[dict(do=[("in", "h", "fade"), ("in", "t0", "wipe")], say="Let's count the months on a picture. Twelve months, April to March. The first payment, on first April, is used all year: twelve months.", en="1.4.2017 → 12 months."),
           dict(do=[("in", "t1", "wipe")], say="The second payment is on thirty-first May, the last day of May. So it is used from June: June to March is ten months.", en="31.5.2017 → June to March = 10 months."),
           dict(do=[("in", "t2", "wipe")], say="The third, on first August: August to March, eight months.", en="1.8.2017 → 8 months."),
           dict(do=[("in", "t3", "wipe")], say="And the last, on thirty-first December: January to March, three months.", en="31.12.2017 → 3 months."),
           dict(do=[("in", "n", "up"), ("pulse", "n")], say="The trick: a payment on the last day of a month starts counting from the next month. A payment on the first day counts that month too.", en="End of month → count from the next month.")])

SLIDES = [
    welcome([("Q12 · AS 16", "Borrowing costs:<br>First Ltd's factory building")],
            [("Today we solve one big problem from your previous year question paper, Q P five four three two three. Question twelve, ten marks: First Limited's factory building, and how much interest to add to its cost, under AS 16, borrowing costs.",
              "Today: Q12 First Ltd (AS 16)."),
             ("We make three working notes and then the journal entry. Every number will be explained. Let's start.",
              "Three working notes, then the journal.")],
            "Q12: 10 marks"),
    rules("AS 16: borrowing costs", "The rules", [
        ("Qualifying asset", "takes a long time<br>to get ready for use"),
        ("Specific loan", "taken for the asset:<br>its interest is capitalised"),
        ("General loans", "weighted average rate ×<br>spending they financed"),
        ("Capitalise", "add to the asset's cost,<br>not to expenses")],
        [("Four ideas from AS 16. One: a qualifying asset is one that takes a long time to get ready, like this factory building.", "Qualifying asset: takes long to get ready."),
         ("Two: the interest on a loan taken specially for the asset is capitalised.", "Specific loan: capitalise its interest."),
         ("Three: if general loans also paid for it, use their weighted average rate on the spending they financed.", "General loans: weighted average rate."),
         ("Four: capitalised means added to the cost of the asset, not shown as an expense in profit and loss.", "Capitalise = add to the asset's cost."),
         ("Interest is capitalised only until the asset is ready. Here that is thirty-first March twenty eighteen.", "Only until the asset is ready.")]),
    dict(kind="scene", title="Why add interest to the building?", section="The rules", theme="sky", els=[
        dict(id="a", kind="card", title="Without the loans", body="no money to build<br>→ no factory", x=400, y=190, w=430, color=BLUE),
        dict(id="b", kind="card", title="So the interest", body="is part of the cost of<br>getting the building ready", x=880, y=190, w=430, color=GREEN),
        dict(id="t", kind="text", t="Interest until the building is ready → added to its cost (AS 16)", x=640, y=420, w=1150, size=28, color=RED)],
     beats=[dict(do=[("in", "a", "left")], say="Why do we add interest to the building at all? Because without these loans there would be no money to build the factory.", en="No loans → no factory."),
            dict(do=[("in", "b", "right")], say="So the interest paid while the building was being made is part of the cost of getting it ready, just like the bricks and the labour.", en="Interest = part of the cost of getting it ready."),
            dict(do=[("in", "t", "up")], say="That's why AS 16 adds it to the building's cost, but only until the building is ready. After that, interest is a normal expense again.", en="Capitalise only until ready.")]),
    dict(kind="scene", title="Simple average or weighted average?", section="The rules", theme="gold", els=[
        dict(id="a", kind="card", title="Simple average", body="(9 + 12 + 10) ÷ 3<br>= **10.33%** ✗", x=400, y=190, w=430, color=RED),
        dict(id="b", kind="card", title="Weighted average", body="1,26,000 ÷ 12,00,000 × 100<br>= **10.5%** ✓", x=880, y=190, w=430, color=GREEN)],
     beats=[dict(do=[("in", "a", "left")], say="One trap before we start. Can we just average the three rates? Nine plus twelve plus ten, by three, is ten point three three percent. That is wrong.", en="Simple average 10.33%: wrong."),
            dict(do=[("in", "b", "right"), ("pulse", "b")], say="The biggest loan, five lakh, has the highest rate, twelve percent, so it must count more. The weighted average, total interest by total loans, gives ten point five percent. Always use this one.", en="Weighted average 10.5%: right.")]),
    TL,
    worked("Q12 · First Ltd: borrowing costs (AS 16)", "Q12 Borrowing costs",
           qcard("Q12 · First Ltd", "Special loan 2,00,000 at 8% (1.4.2017). General loans 4,00,000 at 9%, 5,00,000 at 12%, 3,00,000 at 10%. Spent 3,00,000 (1.4), 2,40,000 (31.5), 4,00,000 (1.8), 3,60,000 (31.12). Ready 31.3.2018.", BLUE, 10),
           sheet_el(L12, "Answer sheet · Q12 (Q.P. 54323)", x=860, w=800, size=18), S12),
    quiz("Pause and try", "Q12 Borrowing costs", "Money spent on 31st October;<br>the building is ready on 31st March.<br>How many months?", "November to March = 5 months",
         "Pause and try. Money spent on thirty-first October, and the building is ready on thirty-first March. How many months do we count?",
         "Pause: how many months?", "The last day of October, so we start from November. November to March: five months.", "5 months."),
    quiz("Pause and try", "Q12 Borrowing costs", "Weighted spending Rs. 5,00,000 · specific loan Rs. 1,00,000<br>general rate 10%.<br>Interest on general loans?", "(5,00,000 − 1,00,000) × 10% = Rs. 40,000",
         "One more. Weighted spending five lakh, a specific loan of one lakh, and a general rate of ten percent. Pause: the interest on the general loans?",
         "Pause: general interest?", "Take out the specific loan: four lakh. Ten percent of four lakh: forty thousand.", "Rs. 40,000."),
    quiz("Pause and try", "Q12 Borrowing costs", "General loans: Rs. 1,00,000 in all,<br>total interest Rs. 10,000 a year.<br>Weighted average rate?", "10,000 / 1,00,000 × 100 = 10%",
         "Pause and try. General loans of one lakh in all, with total interest of ten thousand a year. What is the weighted average rate?",
         "Pause: weighted average rate?", "Ten thousand by one lakh, into hundred: ten percent.", "10%."),
    quiz("Pause and try", "Revision", "Rs. 3,00,000 spent on 1st January;<br>the building is ready on 31st March.<br>Weighted amount?", "January to March = 3 months · 3,00,000 × 3/12 = Rs. 75,000",
         "Pause and try. Three lakh spent on first January, and the building is ready on thirty-first March. What is the weighted amount?",
         "Pause: weighted amount?", "First January counts January too: January to March, three months. Three lakh into three by twelve: seventy-five thousand.", "Rs. 75,000."),
    quiz("Pause and try", "Revision", "Interest is capitalised on a building.<br>Which account is debited?", "The building (the asset) account",
         "And the journal. When interest is capitalised on a building, which account is debited?",
         "Pause: which account is debited?", "The building account. The interest becomes part of the asset, so the asset is debited, not an expense.", "Building A/c Dr."),
    quiz("Quick check", "Revision", "Rs. 1,20,000 spent on 1st October;<br>the asset is ready on 31st March.<br>Weighted amount?", "1,20,000 × 6/12 = Rs. 60,000",
         "Quick check. One lakh twenty thousand spent on first October, and the asset is ready on thirty-first March. Pause: what is the weighted amount?",
         "Quick check: weighted amount?", "October to March is six months. One lakh twenty thousand into six by twelve: sixty thousand.", "Rs. 60,000."),
    mistakes([
        "✗ A **simple** average of 9, 12 and 10 → the **weighted** rate: total interest ÷ total loans",
        "✗ Counting months **wrongly** → count to the date the asset is **ready**",
        "✗ Forgetting to take out the **specific loan** before using the general rate",
        "✗ Showing the interest as an **expense** → **capitalise** it",
        "✗ Journal without the **building** at cost + interest",
        "✓ Write the **narration** below the entry"],
        [("The mistakes that lose marks. One: a simple average of the rates. Use total interest divided by total loans.", "Weighted rate, not a simple average."),
         ("Two: count the months up to the day the asset is ready.", "Count months to the ready date."),
         ("Three: take out the specific loan before applying the general rate.", "Take out the specific loan first."),
         ("Four: the interest is capitalised, not shown as an expense.", "Capitalise, don't expense."),
         ("Five: the building is debited with its cost plus the interest.", "Building = cost + interest."),
         ("And write the narration below the journal entry.", "Write the narration.")]),
    revision([("W.N.", "rate **10.5%** · weighted spending<br>8,56,666.67"),
              ("Answer", "16,000 + 68,950 = **84,950**<br>building **13,84,950**")],
             "Let's revise. Weighted average rate of the general loans, ten point five percent. Weighted spending, eight lakh fifty-six thousand six hundred sixty-six point six seven. Specific loan interest sixteen thousand, general sixty-eight thousand nine hundred fifty. Capitalise eighty-four thousand nine hundred fifty, and the building costs thirteen lakh eighty-four thousand nine hundred fifty.",
             "84,950 capitalised · building 13,84,950.",
             "Series complete", "All 9 problems of the previous year paper are done",
             "That completes all nine problems from your previous year question paper. Revise them once before the exam. If this helped, subscribe. Thank you, and all the best!",
             "All 9 problems done. All the best!"),
]
LESSONS = [dict(n=5, id="as-pyq-5", file="accounting-standards-5-borrowing-costs",
                title="Accounting Standards · Borrowing Costs (AS 16)", map=["Welcome", "The rules", "Q12 Borrowing costs", "Revision"], **VOICE, slides=SLIDES)]
