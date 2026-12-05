# Corporate Accounting, problem video 2 of 6: Profit prior to incorporation (his request, 5 Dec 2026).
# Problems from papers/corporate-accounting-predicted-questions: Q55 Mr Kumar [Dec 2025, 5 marks], Q83 [predicted],
# Q92 Sources Ltd [Dec 2025, 10 marks], Q99 Sunrise Ltd [predicted]. Method and bases from the teacher's slides,
# notes/corporate-accounting/profit-prior-to-incorporation.md (time ratio, sales ratio, the apportionment matrix,
# capital reserve). Every figure is computed below and checked against the answer sheets.
from fractions import Fraction
from plays.ca_underwriting import ind, worked, quiz, qcard, row, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY


def sheet(lines, label):
    return dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=500, rh=33, size=20, lines=lines)


def months(a, b):
    """Whole months from date a up to date b (both 'd.m.yyyy', b = the first day after the period)."""
    d1, m1, y1 = map(int, a.split(".")); d2, m2, y2 = map(int, b.split("."))
    assert d1 == d2 == 1
    return (y2 - y1) * 12 + (m2 - m1)


def split(amount, r):
    """amount in ratio r = (pre, post)."""
    pre = Fraction(amount * r[0], r[0] + r[1])
    assert pre.denominator == 1, (amount, r)
    return int(pre), amount - int(pre)


def apportion(gp, items, time, sales):
    """items: (name, amount, 'T' | 'S' | 'POST' | 'PRE'). Returns rows and the two profits."""
    pre_gp, post_gp = split(gp, sales)
    rows, pre, post = [("Gross profit", f"Sales {sales[0]}:{sales[1]}", pre_gp, post_gp)], pre_gp, post_gp
    for name, amt, b in items:
        a, c = split(amt, time) if b == "T" else split(amt, sales) if b == "S" else (0, amt) if b == "POST" else (amt, 0)
        basis = {"T": f"Time {time[0]}:{time[1]}", "S": f"Sales {sales[0]}:{sales[1]}", "POST": "Post only", "PRE": "Pre only"}[b]
        rows.append(("Less: " + name, basis, a, c))
        pre -= a; post -= c
    return rows, pre, post


def simple(a, b):
    from math import gcd
    g = gcd(a, b)
    return a // g, b // g


# ---------------------------------------------------------------- the problems, computed
# Q55 (Dec 2025): business from 1.4.2021, incorporated 1.7.2021, accounts closed 31.3.2022
T55 = simple(months("1.4.2021", "1.7.2021"), months("1.7.2021", "1.4.2022"))
assert T55 == (1, 3)
# Q83: from 1.4.2023, incorporated 1.9.2023, closed 31.3.2024; sales 4,00,000 / 8,00,000
T83 = (months("1.4.2023", "1.9.2023"), months("1.9.2023", "1.4.2024"))
S83 = simple(400000, 800000)
assert T83 == (5, 7) and S83 == (1, 2)
# Q92 Sources Ltd (Dec 2025): from 1.4.2021, incorporated 1.8.2021, closed 31.3.2022; turnover 3,00,000 / 7,00,000
T92 = simple(months("1.4.2021", "1.8.2021"), months("1.8.2021", "1.4.2022"))
S92 = simple(300000, 700000)
I92 = [("Rent and taxes", 24000, "T"), ("Insurance", 6000, "T"), ("Electricity", 4800, "T"), ("Salaries", 72000, "T"),
       ("Director's fees", 6200, "POST"), ("Auditor's fees", 3000, "POST"), ("Commission", 12000, "S"), ("Advertisement", 8000, "S"),
       ("Discount", 7000, "S"), ("Office expenses", 15000, "T"), ("Carriage", 6000, "S"), ("Bank charges", 3000, "T"),
       ("Preliminary exp.", 13000, "POST"), ("Bad debts", 4000, "S"), ("Interest on loan", 6000, "T")]
assert 310000 - sum(a for _, a, _ in I92) == 120000  # the question's net profit
R92, PRE92, POST92 = apportion(310000, I92, T92, S92)
assert (T92, S92, PRE92, POST92) == ((1, 2), (3, 7), 38300, 81700)
# Q99 Sunrise Ltd: from 1.4.2023, incorporated 1.7.2023, closed 31.3.2024; sales 2,00,000 / 8,00,000; GP 5,00,000
T99 = simple(months("1.4.2023", "1.7.2023"), months("1.7.2023", "1.4.2024"))
S99 = simple(200000, 800000)
I99 = [("Salaries", 48000, "T"), ("Rent and taxes", 24000, "T"), ("Office expenses", 12000, "T"), ("Commission", 20000, "S"),
       ("Advertisement", 10000, "S"), ("Carriage outward", 5000, "S"), ("Bad debts", 5000, "S"), ("Director's fees", 6000, "POST"),
       ("Preliminary exp.", 8000, "POST"), ("Debenture interest", 12000, "POST")]
R99, PRE99, POST99 = apportion(500000, I99, T99, S99)
assert (T99, S99, PRE99, POST99) == ((1, 3), (1, 4), 71000, 279000)


def statement(rows, pre, post):
    out = [dict(t="Statement showing pre- and post-incorporation profit", b=True, a="c"),
           row("Particulars", ["Basis", "Pre (Rs.)", "Post (Rs.)"], b=True)]
    for name, basis, a, c in rows:
        out.append(row(name, [basis, a if a else "—", c if c else "—"]))
    out.append(row("Profit", ["", pre, post], a="tot", b=True))
    return out


# ---------------------------------------------------------------- Q55
L1 = [
    dict(t="Periods (count the months)", b=True, a="u"),
    "Business taken over 1.4.2021 · Incorporated 1.7.2021 · Closed 31.3.2022",
    "Pre-incorporation = 1.4.2021 to 30.6.2021 = 3 months",
    "Post-incorporation = 1.7.2021 to 31.3.2022 = 9 months",
    dict(t=f"Time ratio = 3 : 9 = {T55[0]} : {T55[1]}", a="box", b=True),
    dict(t="Sales ratio = pre sales : post sales", b=True, a="u"),
    "Paper: total 3,00,000 but pre 10,00,000 — a part can't be",
    dict(t="bigger than the whole: a misprint. Write the method:", a="i"),
    dict(t="Sales ratio = Sales up to 1.7.2021 : Sales after", a="i"),
]
S1 = [
    (None, None, "Question one, from December 2025. A company was incorporated on the first of July 2021, to take over Mr Kumar's business from the first of April 2021. Accounts are closed on the thirty-first of March 2022. Find the time ratio and the sales ratio.",
     "Q55: taken over 1.4.2021, incorporated 1.7.2021, closed 31.3.2022.", None),
    (0, 1, "Always start with the three dates. The date the business was taken over, the date of incorporation, the company's birthday, and the date the accounts close.",
     "Write the three dates first.", (1, 1)),
    (2, 3, "Count the months. Before incorporation: April, May, June, three months. After incorporation: July to March, nine months. Three plus nine is twelve, a full year. Good.",
     "Pre 3 months, post 9 months.", (2, 3)),
    (4, 4, "So the time ratio is three is to nine, which is one is to three. Always reduce it.", "Time ratio = 1 : 3.", (4, 4)),
    (5, 8, "The sales ratio is simply the sales before incorporation, to the sales after. But look at this paper: it says total sales are three lakh, and ten lakh before incorporation. A part cannot be bigger than the whole, so the figure is a misprint. In the exam, write the method clearly, and use the figures exactly as you are given them. In the next question we will find a real sales ratio.",
     "Sales ratio = pre sales : post sales. Here the figures are misprinted.", (6, 7)),
]

L2 = [
    dict(t="Periods", b=True, a="u"),
    "Pre = 1.4.2023 to 31.8.2023 = 5 months",
    "Post = 1.9.2023 to 31.3.2024 = 7 months",
    dict(t=f"Time ratio = {T83[0]} : {T83[1]}", b=True),
    "Sales ratio = 4,00,000 : 8,00,000",
    dict(t=f"= {S83[0]} : {S83[1]}", a="i", b=True),
    dict(t=f"Ans: Time ratio {T83[0]} : {T83[1]} · Sales ratio {S83[0]} : {S83[1]}", a="box", b=True),
]
S2 = [
    (None, None, "Now a clean one. Incorporated on the first of September 2023, business from the first of April 2023, accounts closed on the thirty-first of March 2024. Sales: four lakh before incorporation, eight lakh after.",
     "Q83: 1.4.2023 → 1.9.2023 → 31.3.2024; sales 4 lakh / 8 lakh.", None),
    (0, 3, "Months before: April to August, five. After: September to March, seven. Five and seven cannot be reduced, so the time ratio stays five is to seven.",
     "Time ratio = 5 : 7.", (3, 3)),
    (4, 5, "Sales ratio: four lakh is to eight lakh, which is one is to two.", "Sales ratio = 1 : 2.", (5, 5)),
    (6, 6, "Box both answers. Five marks.", "Box both ratios.", (6, 6)),
]

# ---------------------------------------------------------------- Q92 Sources Ltd
L3 = [
    dict(t="Working notes", b=True, a="u"),
    "1. Pre = 1.4.2021 to 31.7.2021 = 4 months; Post = 8 months",
    dict(t=f"Time ratio = 4 : 8 = {T92[0]} : {T92[1]}", a="i", b=True),
    dict(t=f"2. Sales ratio = 3,00,000 : 7,00,000 = {S92[0]} : {S92[1]}", b=True),
] + statement(R92, PRE92, POST92) + [
    f"Check: {ind(PRE92)} + {ind(POST92)} = {ind(PRE92 + POST92)} = net profit ✓",
    dict(t=f"Pre {ind(PRE92)} → Capital Reserve · Post {ind(POST92)} → P&L", a="box", b=True),
]
n0 = 4  # first statement line
idx = {r[0]: n0 + 2 + i for i, r in enumerate(R92)}
S3 = [
    (None, None, "The ten-mark question from December 2025, Sources Limited. It was incorporated on the first of August 2021, to take over a business from the first of April 2021. The profit and loss account for the year is given: gross profit three lakh ten thousand, a long list of expenses, and net profit one lakh twenty thousand. Turnover was three lakh up to incorporation, and seven lakh after.",
     "Sources Ltd: 1.4.2021 → 1.8.2021 → 31.3.2022; GP 3,10,000; sales 3 lakh / 7 lakh.", None),
    (0, 2, "Working note one, the time ratio. April to July is four months before, and eight months after. Four is to eight is one is to two.",
     "Time ratio = 1 : 2.", (2, 2)),
    (3, 3, "Working note two, the sales ratio. Three lakh is to seven lakh, three is to seven.", "Sales ratio = 3 : 7.", (3, 3)),
    (4, 5, "Now the statement, with four columns: particulars, basis, pre, and post. The basis column is what the examiner looks for, so never leave it out.",
     "Columns: Particulars · Basis · Pre · Post.", None),
    (idx["Gross profit"], None, "Gross profit is earned through sales, so it is divided in the sales ratio, three is to seven. Ninety-three thousand before, two lakh seventeen thousand after.",
     "Gross profit: sales ratio → 93,000 / 2,17,000.", (idx["Gross profit"], idx["Gross profit"])),
    (idx["Less: Rent and taxes"], idx["Less: Salaries"], "Rent, insurance, electricity and salaries are fixed expenses. They run with time, sale or no sale, so we use the time ratio, one is to two. Rent twenty-four thousand becomes eight thousand and sixteen thousand. Salaries seventy-two thousand become twenty-four thousand and forty-eight thousand.",
     "Fixed expenses: time ratio 1 : 2.", (idx["Less: Rent and taxes"], idx["Less: Salaries"])),
    (idx["Less: Director's fees"], idx["Less: Auditor's fees"], "Director's fees and the auditor's fees. Before incorporation there was no company, so there were no directors and no company audit. These go wholly to the post column.",
     "Director's and auditor's fees: post only.", (idx["Less: Director's fees"], idx["Less: Auditor's fees"])),
    (idx["Less: Commission"], idx["Less: Discount"], "Commission, advertisement and discount move with sales. More sales, more commission. So the sales ratio, three is to seven.",
     "Selling expenses: sales ratio 3 : 7.", (idx["Less: Commission"], idx["Less: Discount"])),
    (idx["Less: Office expenses"], idx["Less: Bank charges"], "Office expenses: time. Carriage: sales, because goods are carried when they are sold. Bank charges: time.",
     "Office, bank: time · carriage: sales.", (idx["Less: Office expenses"], idx["Less: Bank charges"])),
    (idx["Less: Preliminary exp."], idx["Less: Interest on loan"], "Preliminary expenses are the cost of forming the company, so post only. Bad debts follow sales. And interest on the loan, by time.",
     "Preliminary: post · bad debts: sales · interest: time.", (idx["Less: Preliminary exp."], idx["Less: Interest on loan"])),
    (n0 + 2 + len(R92), None, "Now subtract down each column. Profit before incorporation: thirty-eight thousand three hundred. After incorporation: eighty-one thousand seven hundred.",
     "Pre profit 38,300 · post profit 81,700.", (n0 + 2 + len(R92), n0 + 2 + len(R92))),
    (n0 + 3 + len(R92), n0 + 4 + len(R92), "Check: the two add up to one lakh twenty thousand, the net profit given in the question. And the conclusion that carries the last mark: the pre-incorporation profit is a capital profit. It goes to capital reserve and cannot be paid as dividend. The post-incorporation profit goes to the statement of profit and loss.",
     "Check = net profit. Pre → capital reserve; post → P&L.", (n0 + 4 + len(R92), n0 + 4 + len(R92))),
]

# ---------------------------------------------------------------- Q99 Sunrise Ltd
L4 = [
    dict(t="Working notes", b=True, a="u"),
    f"1. Pre = 3 months, Post = 9 months → Time ratio {T99[0]} : {T99[1]}",
    f"2. Sales ratio = 2,00,000 : 8,00,000 = {S99[0]} : {S99[1]}",
] + statement(R99, PRE99, POST99) + [
    f"Check: {ind(PRE99)} + {ind(POST99)} = {ind(PRE99 + POST99)} ✓",
    dict(t=f"Pre {ind(PRE99)} → Capital Reserve · Post {ind(POST99)} → P&L", a="box", b=True),
]
m0 = 3
jdx = {r[0]: m0 + 2 + i for i, r in enumerate(R99)}
S4 = [
    (None, None, "One more for practice, Sunrise Limited. Incorporated on the first of July 2023, business from the first of April. Gross profit five lakh. Sales two lakh before and eight lakh after. Then ten expenses.",
     "Sunrise Ltd: GP 5,00,000; sales 2 lakh / 8 lakh.", None),
    (0, 2, "Three months before, nine after: time ratio one is to three. Sales ratio, two lakh is to eight lakh, one is to four.",
     "Time 1 : 3 · Sales 1 : 4.", (1, 2)),
    (m0, jdx["Gross profit"], "Gross profit in the sales ratio: one lakh and four lakh.", "Gross profit 1 : 4 → 1,00,000 / 4,00,000.", (jdx["Gross profit"], jdx["Gross profit"])),
    (jdx["Less: Salaries"], jdx["Less: Office expenses"], "Salaries, rent and office expenses by time, one is to three.", "Fixed: time 1 : 3.", None),
    (jdx["Less: Commission"], jdx["Less: Bad debts"], "Commission, advertisement, carriage outward and bad debts by sales, one is to four.", "Selling: sales 1 : 4.", None),
    (jdx["Less: Director's fees"], jdx["Less: Debenture interest"], "Director's fees, preliminary expenses and debenture interest are company items, so post only. Debentures are issued by a company, so their interest can only be after incorporation.",
     "Company items: post only.", (jdx["Less: Director's fees"], jdx["Less: Debenture interest"])),
    (m0 + 2 + len(R99), None, "Profit: seventy-one thousand before, two lakh seventy-nine thousand after.", "Pre 71,000 · post 2,79,000.", (m0 + 2 + len(R99), m0 + 2 + len(R99))),
    (m0 + 3 + len(R99), m0 + 4 + len(R99), "They add up to three lakh fifty thousand, which is five lakh minus all the expenses. Pre to capital reserve, post to profit and loss. Done!",
     "Check, then pre → capital reserve, post → P&L.", (m0 + 4 + len(R99), m0 + 4 + len(R99))),
]

# ------------------------------------------------------------------------------------------------- the lesson
LESSONS = [dict(n=2, id="ca-profit-prior", file="corporate-accounting-2-profit-prior-to-incorporation",
                title="Corporate Accounting · Profit Prior to Incorporation",
                map=["Idea", "Bases", "Ratios", "Sources Ltd", "Try it", "Mistakes"],
                lang="en-IN", pace=1.05, speaker="shreya", temperature=0.8, slides=[
 dict(kind="scene", title="Profit prior to incorporation: 5 and 10 marks", section="Idea", theme="sky", els=[
   dict(id="hd", kind="head", t="Profit Prior to Incorporation", x=640, y=80, size=48),
   dict(id="c1", kind="card", title="5 marks", body="Time ratio + sales ratio<br>(December 2025 paper)", x=420, y=250, w=380, color=BLUE),
   dict(id="c2", kind="card", title="10 marks", body="Sources Ltd · full statement<br>(December 2025 paper)", x=860, y=250, w=380, color=RED),
   dict(id="t1", kind="text", t="Two ratios + one table = 15 marks", x=640, y=430, w=900, size=30, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")],
        say="Hello friends! Video two of Corporate Accounting problems: profit prior to incorporation.",
        en="Video 2: profit prior to incorporation."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop")],
        say="Your December 2025 paper asked it twice again: a five-mark question on the time ratio and sales ratio, and a ten-mark question, Sources Limited, where you split the whole profit.",
        en="December 2025: ratios for 5 marks, Sources Ltd for 10 marks."),
   dict(do=[("in", "t1", "up"), ("key", "2 ratios + 1 table")],
        say="Two ratios and one table. Learn them today, and fifteen marks are yours.",
        en="Two ratios and one table."),
  ]),
 dict(kind="scene", title="The idea: before and after the company is born", section="Idea", theme="gold", els=[
   dict(id="d1", kind="card", title="1 April", body="business taken over", x=200, y=150, w=260, color=BLUE),
   dict(id="d2", kind="card", title="1 August", body="company incorporated 🎂", x=640, y=150, w=280, color=RED),
   dict(id="d3", kind="card", title="31 March", body="accounts closed", x=1080, y=150, w=260, color=BLUE),
   dict(id="pre", kind="chip", t="PRE: 4 months", x=420, y=290, color=PURPLE),
   dict(id="post", kind="chip", t="POST: 8 months", x=860, y=290, color=GREEN),
   dict(id="cr", kind="card", title="Pre profit = capital profit", body="→ Capital Reserve<br>no dividend", x=380, y=440, w=420, color=PURPLE),
   dict(id="pl", kind="card", title="Post profit = revenue profit", body="→ Statement of P&L<br>can pay dividend", x=900, y=440, w=420, color=GREEN),
  ], beats=[
   dict(do=[("in", "d1", "left"), ("in", "d3", "right")],
        say="Here is the idea. A company buys a running business from the first of April. The accounts close on the thirty-first of March, so one profit and loss account covers the full year.",
        en="The business is bought from 1 April; accounts close 31 March."),
   dict(do=[("in", "d2", "drop"), ("pulse", "d2")],
        say="But the company is legally born only on the first of August, its date of incorporation. A company cannot earn a business profit before it exists.",
        en="The company is born on 1 August."),
   dict(do=[("in", "pre", "pop"), ("in", "post", "pop"), ("arrow", "d1", "d2"), ("arrow", "d2", "d3")],
        say="So we split the year in two. The pre-incorporation period, from purchase to birth. And the post-incorporation period, from birth to the closing date.",
        en="Split the year: pre and post."),
   dict(do=[("in", "cr", "up"), ("in", "pl", "up"), ("key", "Pre → capital reserve")],
        say="The profit before birth is a capital profit. It goes to capital reserve and can never be paid as dividend. The profit after birth is a normal revenue profit, and goes to the profit and loss statement.",
        en="Pre → capital reserve. Post → P&L."),
  ]),
 dict(kind="points", title="Which ratio for which item? (teacher's matrix)", section="Bases", lines=[
   "| Item | Basis |",
   "| Gross profit | **Sales ratio** |",
   "| Fixed: rent, salaries, insurance, office, bank, depreciation | **Time ratio** |",
   "| Selling: commission, advertisement, discount, carriage, bad debts | **Sales ratio** |",
   "| Company items: directors' fees, preliminary exp., debenture interest | **Post only** |",
   "| Vendor items: partner's salary, interest on vendor's capital | **Pre only** |",
   "🔑 Ask: does it move with **sales**, with **time**, or did it need a **company**?"],
  beats=[
   dict(show=[0, 1], say="This table is the heart of the chapter, straight from your teacher's notes. Gross profit is earned by selling, so it is divided in the sales ratio.",
        en="Gross profit: sales ratio."),
   dict(show=2, say="Fixed expenses, like rent, salaries, insurance, office and bank charges, and depreciation, run with time. Time ratio.",
        en="Fixed expenses: time ratio."),
   dict(show=3, say="Selling expenses, like commission, advertisement, discount, carriage outward and bad debts, rise and fall with sales. Sales ratio.",
        en="Selling expenses: sales ratio."),
   dict(show=4, say="Items that need a company, like directors' fees, preliminary expenses, and debenture interest, can only be after incorporation. Post only.",
        en="Company items: post only."),
   dict(show=5, say="And items of the old owner, the vendor, like his salary or interest on his capital, are before incorporation only.",
        en="Vendor items: pre only."),
   dict(show=6, say="So for every item ask one question: does it move with sales, with time, or did it need a company?",
        en="Sales? Time? Or a company?"),
  ]),
 worked("Q55 · Time ratio (Dec 2025, 5 marks)", "Ratios",
        qcard("Q55", "Company incorporated 1.7.2021 to take over Mr Kumar's business from 1.4.2021. Accounts closed 31.3.2022. Find the time ratio and sales ratio.",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L1, "Answer sheet · Q55"), "", S1),
 worked("Q83 · Time ratio and sales ratio (5 marks)", "Ratios",
        qcard("Q83", "Incorporated 1.9.2023; business from 1.4.2023; closed 31.3.2024. Sales 4,00,000 before and 8,00,000 after incorporation.",
              "Predicted question · 5 marks", GREEN),
        sheet(L2, "Answer sheet · Q83"), "", S2),
 quiz("Pause and think", "Sources Ltd", "Director's fees: pre, post, or both?", "Post only (no directors before the company)",
      "Quick check before the big question. Director's fees: pre, post, or both? Pause and think.",
      "Director's fees: pre, post or both?",
      "Post only. Before incorporation there were no directors.", "Post only."),
 worked("Sources Ltd (Dec 2025, 10 marks)", "Sources Ltd",
        qcard("Q92 · Sources Ltd", "Incorporated 1.8.2021; business from 1.4.2021; closed 31.3.2022. GP 3,10,000; 15 expenses; net profit 1,20,000. Turnover 3,00,000 up to 1.8.2021, 7,00,000 after.",
              "December 2025 paper · 10 marks", RED),
        sheet(L3, "Answer sheet · Sources Ltd"), "", S3),
 quiz("Pause and try", "Try it", "Sunrise Ltd: incorporated 1.7.2023, business from 1.4.2023. Sales 2,00,000 before, 8,00,000 after.<br>Time ratio and sales ratio?",
      "Time 1 : 3 · Sales 1 : 4",
      "Your turn. Pause and find both ratios for Sunrise Limited.", "Pause: both ratios?",
      "Time ratio one is to three, sales ratio one is to four. Now the full statement.", "Time 1 : 3, sales 1 : 4."),
 worked("Sunrise Ltd (10 marks)", "Try it",
        qcard("Q99 · Sunrise Ltd", "GP 5,00,000. Sales 2,00,000 / 8,00,000. Salaries 48,000; rent 24,000; office 12,000; commission 20,000; advertisement 10,000; carriage 5,000; bad debts 5,000; director's fees 6,000; preliminary 8,000; debenture interest 12,000.",
              "Predicted question · 10 marks", PURPLE),
        sheet(L4, "Answer sheet · Sunrise Ltd"), "", S4),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Counting the months wrong → write both periods with dates",
   "✗ Not reducing the ratio (4 : 8 → **1 : 2**)",
   "✗ Gross profit in the **time** ratio → it is always the **sales** ratio",
   "✗ Splitting directors' fees or preliminary expenses → **post only**",
   "✗ No **Basis** column, no conclusion → write **capital reserve** / **P&L**"],
  beats=[
   dict(show=0, say="The mistakes. One, counting the months wrong. Write both periods with their dates, and check they make twelve.", en="Write both periods; they must make 12 months."),
   dict(show=1, say="Two, not reducing the ratio. Four is to eight is one is to two.", en="Reduce the ratio."),
   dict(show=2, say="Three, dividing gross profit by time. Gross profit always follows sales.", en="Gross profit: always the sales ratio."),
   dict(show=3, say="Four, splitting company items. Directors' fees, preliminary expenses and debenture interest are post only.", en="Company items: post only."),
   dict(show=4, say="And five, leaving out the basis column or the conclusion. Always end with: pre to capital reserve, post to profit and loss.", en="Basis column + conclusion."),
  ]),
 dict(kind="scene", title="Recap", section="Mistakes", theme="sky", els=[
   dict(id="r1", kind="card", title="1 · Dates → months", body="pre : post → time ratio", x=240, y=150, w=340, color=BLUE),
   dict(id="r2", kind="card", title="2 · Sales ratio", body="pre sales : post sales", x=640, y=150, w=340, color=BLUE),
   dict(id="r3", kind="card", title="3 · Split each item", body="sales · time · post · pre", x=1040, y=150, w=340, color=GOLD),
   dict(id="r4", kind="card", title="4 · Two profits", body="Pre → Capital Reserve<br>Post → P&L", x=640, y=340, w=420, color=GREEN),
  ], beats=[
   dict(do=[("in", "r1", "pop"), ("in", "r2", "pop"), ("in", "r3", "pop")],
        say="Revise in four steps. Dates to months, and the time ratio. Sales to the sales ratio. Then split each item by sales, time, post only, or pre only.",
        en="Time ratio, sales ratio, split each item."),
   dict(do=[("in", "r4", "up"), ("key", "Profit prior ✓")],
        say="And two profits: pre to capital reserve, post to profit and loss. Next video: valuation of goodwill. All the best!",
        en="Pre → capital reserve, post → P&L. Next: goodwill."),
  ]),
])]
