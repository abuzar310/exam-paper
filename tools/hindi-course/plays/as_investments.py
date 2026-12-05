# Accounting Standards, problem video 2 of 6: Investments (AS 13) (his request, 5 Dec 2026).
# Problems from papers/accounting-standards-predicted-questions: Q43 Mr Jagan [Dec 2025 Q11, 10 marks], Q49 Surya Ltd
# [college, 10 marks]. Every figure is computed below. Q49's account: the interest credited to P&L goes on the Dr side
# (the answer sheet's table had it on the Cr side); both sides then agree at 54,166.67.
from fractions import Fraction
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY


def indd(x):
    """Indian grouping with paise when there are any: 6666.666 -> 6,666.67."""
    x = Fraction(x)
    paise = round(x * 100)
    r, p = divmod(paise, 100)
    return ind(r) + (f".{p:02d}" if p else "")


def sheet(lines, label, h=500):
    return dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=h, rh=33, size=20, lines=lines)


def r2(label, amt, **kw):
    return dict(t=f"{label} ¦ {amt if isinstance(amt, str) else indd(amt)}", **kw)


def r3(label, x, y, **kw):
    f = lambda v: v if isinstance(v, str) else indd(v)
    return dict(t=f"{label} ¦ {f(x)} ¦ {f(y)}", **kw)


def r4(label, x, y, z, **kw):
    f = lambda v: v if isinstance(v, str) else indd(v)
    return dict(t=f"{label} ¦ {f(x)} ¦ {f(y)} ¦ {f(z)}", **kw)


# ---------------------------------------------------------------- Q43 Mr Jagan (Dec 2025, 10 marks)
PRICE43 = 1000 * 120
BRK43, STAMP43 = PRICE43 * 2 // 100, PRICE43 * Fraction(50, 100) / 100
COST43 = PRICE43 + BRK43 + STAMP43
BONUS43 = 1000 // 2
AVG43 = COST43 / (1000 + BONUS43)
SALE43 = 500 * 90
NET43 = SALE43 - SALE43 * 2 // 100
SOLD43 = 500 * AVG43
PROFIT43 = NET43 - SOLD43
LEFT43 = 1000 * AVG43
MKT43 = 1000 * 90
CLOSE43 = min(LEFT43, MKT43)
assert (COST43, BONUS43, AVG43, NET43, SOLD43, PROFIT43, LEFT43, CLOSE43) == (123000, 500, 82, 44100, 41000, 3100, 82000, 82000)
assert COST43 + PROFIT43 == NET43 + CLOSE43 == 126100       # the cost column agrees on both sides

# ---------------------------------------------------------------- Q49 Surya Ltd debentures (college, 10 marks)
QUOTE49 = 5000 * 96
INT_IN49 = Fraction(500000 * 10, 100) * Fraction(3, 12)
EX49 = QUOTE49 - INT_IN49
BRK49 = EX49 / 100
COST49 = EX49 + BRK49 + 2000
SALE49 = 2000 * 98
NETSALE49 = SALE49 - SALE49 / 100
SOLDCOST49 = COST49 * Fraction(2, 5)
PROFIT49 = NETSALE49 - SOLDCOST49
I1 = Fraction(500000 * 10, 100) * Fraction(3, 12)          # 1.4 to 30.6, all 5,000
I2 = Fraction(200000 * 10, 100) * Fraction(4, 12)          # 1.7 to 1.11, the 2,000 sold
I3 = Fraction(300000 * 10, 100) * Fraction(6, 12)          # 1.7 to 31.12, the 3,000 kept
I4 = Fraction(300000 * 10, 100) * Fraction(3, 12)          # 1.1 to 31.3, accrued
INC49 = I1 + I2 + I3 + I4
LEFTCOST49 = COST49 - SOLDCOST49
MKT49 = 3000 * 92
FALL49 = LEFTCOST49 - MKT49
assert (INT_IN49, EX49, BRK49, COST49) == (12500, 467500, 4675, 474175)
assert (NETSALE49, SOLDCOST49, PROFIT49) == (194040, 189670, 4370)
assert (I1, I3, I4, indd(I2), indd(INC49)) == (12500, 15000, 7500, "6,666.67", "41,666.67")
assert (LEFTCOST49, MKT49, FALL49) == (284505, 276000, 8505)
# the account: each column agrees on both sides
DR_INT, CR_INT = INT_IN49 + INC49, 25000 + I2 + 15000 + I4
DR_COST, CR_COST = COST49 + PROFIT49, NETSALE49 + FALL49 + MKT49
assert DR_INT == CR_INT and indd(DR_INT) == "54,166.67" and DR_COST == CR_COST == 478545

L1 = [
    dict(t="W.N. 1: Cost of 1,000 shares on 1.4.2021", b=True, a="u"),
    r2("Price: 1,000 × Rs. 120", PRICE43),
    r2("Add: Brokerage 2%", BRK43),
    r2("Add: Stamps, 50 paise per Rs. 100", STAMP43),
    r2("Total cost", COST43, a="tot", b=True),
    f"W.N. 2: Bonus 1 : 2 = {BONUS43} shares at nil cost; now 1,500 shares",
    dict(t=f"Average cost = {ind(COST43)} ÷ 1,500 = Rs. {AVG43} per share", a="i"),
    f"W.N. 3: Sale: 500 × 90 = 45,000 − brokerage 900 = {ind(NET43)}",
    dict(t=f"Cost of 500 sold = 500 × 82 = {ind(SOLD43)} → Profit = {ind(PROFIT43)}", a="i"),
    f"W.N. 4: 1,000 left: cost {ind(LEFT43)}; market 1,000 × 90 = {ind(MKT43)}",
    dict(t=f"Lower of cost and market = Rs. {ind(CLOSE43)}", a="i"),
    dict(t="Investment in Shares of TELCO Ltd Account", b=True, a="c"),
    r3("Particulars", "Nominal", "Cost", b=True),
    r3("Dr To Bank (1.4.2021)", 100000, COST43),
    r3("Dr To Bonus shares (31.1.2022)", 50000, "—"),
    r3("Dr To Profit and Loss (profit)", "—", PROFIT43),
    r3("Cr By Bank (sale, 31.3.2022)", 50000, NET43),
    r3("Cr By Balance c/d", 100000, CLOSE43),
    r3("Total (each side)", 150000, COST43 + PROFIT43, a="tot", b=True),
    dict(t=f"Ans: Balance 1,000 shares, Rs. {ind(CLOSE43)}; profit Rs. {ind(PROFIT43)}", a="box", b=True),
]
S1 = [
    (None, None, "The ten-mark investment question from your December 2025 paper. Mr Jagan bought one thousand TELCO shares of one hundred rupees each, at one hundred and twenty, paying two percent brokerage and stamps. Later a bonus of one for two came, and he sold the bonus shares at ninety. Prepare the investment account, valuing at cost or market, whichever is lower.",
     "Q43 Mr Jagan: 1,000 shares at 120; bonus 1 : 2; sold the bonus shares at 90.", None),
    (0, 4, "Working note one, the cost. The price is one thousand into one hundred and twenty, one lakh twenty thousand. Brokerage two percent is two thousand four hundred. Stamps at fifty paise per hundred rupees is six hundred. Every cost of buying is part of the cost: one lakh twenty-three thousand.",
     "Cost = 1,20,000 + 2,400 + 600 = 1,23,000.", (4, 4)),
    (5, 6, "Working note two, the bonus. One for two means one free share for every two held: five hundred shares. They cost nothing, so the same one lakh twenty-three thousand now covers fifteen hundred shares. Average cost: eighty-two rupees a share.",
     "Bonus 500 at nil cost → average Rs. 82.", (6, 6)),
    (7, 8, "Working note three, the sale. Five hundred shares at ninety is forty-five thousand, less two percent brokerage, forty-four thousand one hundred. Their cost was five hundred into eighty-two, forty-one thousand. Profit: three thousand one hundred.",
     "Net sale 44,100 − cost 41,000 = profit 3,100.", (8, 8)),
    (9, 10, "Working note four, the closing value. One thousand shares remain. Cost, eighty-two thousand. Market value at ninety, ninety thousand. Current investments take the lower, so eighty-two thousand. The price of one seventy-five was before the bonus; ignore it.",
     "Closing: lower of 82,000 and 90,000 = 82,000.", (10, 10)),
    (11, 12, "Now the account. Two columns of figures: nominal value and cost.", "The account: Nominal and Cost.", None),
    (13, 15, "Debit side: to bank, one lakh nominal, one lakh twenty-three thousand cost. To bonus shares, fifty thousand nominal and no cost. To profit and loss, the profit of three thousand one hundred.",
     "Dr: Bank, Bonus shares, Profit.", (13, 15)),
    (16, 17, "Credit side: by bank for the sale, fifty thousand nominal, forty-four thousand one hundred. By balance carried down, one lakh nominal at eighty-two thousand.",
     "Cr: Bank (sale), Balance c/d.", (16, 17)),
    (18, 19, "Both sides total one lakh fifty thousand nominal and one lakh twenty-six thousand one hundred cost. They agree. Box the answer.",
     "Totals agree: 1,50,000 and 1,26,100.", (19, 19)),
]

L2 = [
    dict(t="W.N. 1: Cost on 1.4.2024 (bought cum-interest)", b=True, a="u"),
    r2("Quotation: 5,000 × Rs. 96", QUOTE49),
    r2("Less: Interest included, 5,00,000 × 10% × 3/12", INT_IN49),
    r2("Ex-interest price", EX49),
    r2("Add: Brokerage 1%", BRK49),
    r2("Add: Stamp duty and transfer fees", 2000),
    r2("Cost", COST49, a="tot", b=True),
    dict(t="W.N. 2: Sale of 2,000 on 1.11.2024 (ex-interest)", b=True, a="u"),
    r2("2,000 × 98 = 1,96,000 − brokerage 1,960", NETSALE49),
    r2("Less: Cost, 4,74,175 × 2/5", SOLDCOST49),
    r2("Profit on sale", PROFIT49, a="tot", b=True),
    dict(t="W.N. 3: Interest earned to 31.3.2025", b=True, a="u"),
    r2("1.4 to 30.6, on 5,000: 5,00,000 × 10% × 3/12", I1),
    r2("1.7 to 1.11, on 2,000 sold: 2,00,000 × 10% × 4/12", I2),
    r2("1.7 to 31.12, on 3,000: 3,00,000 × 10% × 6/12", I3),
    r2("1.1 to 31.3, on 3,000 (accrued): × 3/12", I4),
    r2("Interest income", INC49, a="tot", b=True),
    f"W.N. 4: 3,000 left: cost {ind(LEFTCOST49)}; market {ind(MKT49)}",
    dict(t=f"Lower = Rs. {ind(MKT49)}; fall of {ind(FALL49)} to Profit and Loss", a="i"),
    dict(t="Investment in 10% Debentures Account", b=True, a="c"),
    r4("Particulars", "Nominal", "Interest", "Cost", b=True),
    r4("Dr To Bank (1.4)", 500000, INT_IN49, COST49),
    r4("Dr To P&L (profit)", "—", "—", PROFIT49),
    r4("Dr To P&L (interest)", "—", INC49, "—"),
    r4("Cr By Bank (int. 30.6)", "—", 25000, "—"),
    r4("Cr By Bank (sale 1.11)", 200000, I2, NETSALE49),
    r4("Cr By Bank (int. 31.12)", "—", 15000, "—"),
    r4("Cr By P&L (fall)", "—", "—", FALL49),
    r4("Cr By Balance c/d", 300000, I4, MKT49),
    r4("Total, each side", 500000, DR_INT, DR_COST, a="tot", b=True),
    dict(t=f"Ans: Profit {ind(PROFIT49)} · Interest {indd(INC49)} · Value {ind(MKT49)}", a="box", b=True),
]
S2 = [
    (None, None, "A ten-mark debenture question from college papers. Surya Limited bought five thousand ten percent debentures at ninety-six, cum-interest. Interest is paid on thirty June and thirty-one December. It sold two thousand on one November at ninety-eight, ex-interest. Find the cost, the profit, the interest income, the closing value, and the account.",
     "Q49 Surya Ltd: 5,000 debentures at 96 cum-interest; sold 2,000 at 98 ex-interest.", None),
    (0, 3, "Cum-interest means the price includes the interest earned since the last payment, here January to March, three months. That interest is twelve thousand five hundred. It is not part of the cost, so take it out: four lakh sixty-seven thousand five hundred.",
     "Cum-interest: take out 3 months' interest, 12,500.", (2, 3)),
    (4, 6, "Add brokerage at one percent of the ex-interest price, four thousand six hundred and seventy-five, and stamp duty, two thousand. Cost: four lakh seventy-four thousand one hundred and seventy-five.",
     "Cost = 4,67,500 + 4,675 + 2,000 = 4,74,175.", (6, 6)),
    (7, 10, "Working note two, the sale. Two thousand at ninety-eight, less one percent brokerage, gives one lakh ninety-four thousand and forty. The cost of two-fifths of the debentures is one lakh eighty-nine thousand six hundred and seventy. Profit: four thousand three hundred and seventy.",
     "Net sale 1,94,040 − cost 1,89,670 = profit 4,370.", (10, 10)),
    (11, 16, "Working note three, the interest we really earned this year. April to June on all five thousand: twelve thousand five hundred. July to November on the two thousand sold: six thousand six hundred and sixty-six rupees sixty-seven paise, received with the sale price. July to December on three thousand: fifteen thousand. January to March, accrued: seven thousand five hundred. Total: forty-one thousand six hundred and sixty-six rupees sixty-seven paise.",
     "Interest income = 41,666.67.", (16, 16)),
    (17, 18, "Working note four. Three thousand debentures remain, at a cost of two lakh eighty-four thousand five hundred and five. Their market value at ninety-two is two lakh seventy-six thousand. Lower of the two: two lakh seventy-six thousand, and the fall of eight thousand five hundred and five goes to profit and loss.",
     "Closing value = lower = 2,76,000.", (18, 18)),
    (19, 20, "Now the account, with three columns: nominal, interest and cost.", "The account: Nominal · Interest · Cost.", None),
    (21, 23, "Debit side: to bank on purchase, five lakh nominal, twelve thousand five hundred interest, and the cost. To profit and loss, the profit on sale. And to profit and loss, the interest income: interest earned is credited to profit and loss, so it sits on the debit side of this account.",
     "Dr: Bank, profit on sale, interest income to P&L.", (21, 23)),
    (24, 28, "Credit side: interest received on thirty June and thirty-one December, the sale with its accrued interest, the fall in value, and the balance carried down: three lakh nominal, seven thousand five hundred accrued interest, two lakh seventy-six thousand cost.",
     "Cr: interest received, sale, fall in value, balance c/d.", (24, 28)),
    (29, 30, "Each column agrees on both sides: five lakh, fifty-four thousand one hundred and sixty-six rupees sixty-seven paise, and four lakh seventy-eight thousand five hundred and forty-five. Box the answer.",
     "All three columns agree.", (30, 30)),
]

LESSONS = [dict(n=2, id="as-investments", file="accounting-standards-2-investments",
                title="Accounting Standards · Investments (AS 13)",
                map=["Idea", "Rules", "Mr Jagan", "Debentures", "Mistakes"],
                lang="en-IN", pace=0.9, slides=[
 dict(kind="scene", title="Investments: the 10-mark account", section="Idea", theme="sky", els=[
   dict(id="hd", kind="head", t="Investments (AS 13)", x=640, y=80, size=50),
   dict(id="c1", kind="card", title="10 marks · Dec 2025", body="Mr Jagan · shares with a bonus<br>Investment account", x=420, y=250, w=380, color=BLUE),
   dict(id="c2", kind="card", title="10 marks · college papers", body="Surya Ltd · debentures<br>cum-interest and ex-interest", x=860, y=250, w=380, color=RED),
   dict(id="t1", kind="text", t="Working notes first, then the account.", x=640, y=430, w=900, size=30, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")],
        say="Hello friends! Video two of Accounting Standards problems: investments, AS 13. This is a full ten-mark question, so we go slowly, one working note at a time.",
        en="Video 2: investments, AS 13."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop")],
        say="Your December 2025 paper asked Mr Jagan's shares with a bonus issue, for ten marks. College papers also ask debentures bought cum-interest. We solve both.",
        en="Dec 2025: Mr Jagan. College: Surya Ltd debentures."),
   dict(do=[("in", "t1", "up"), ("key", "Working notes, then the account")],
        say="The secret: write small working notes first. Then the account almost writes itself.",
        en="Working notes first, then the account."),
  ]),
 dict(kind="points", title="Five rules for investment problems", section="Rules", lines=[
   "🔑 **Cost** = price + brokerage + stamps (every cost of buying)",
   "• **Bonus shares** cost nil: the same cost is spread over more shares",
   "• **Current investment** at year end: lower of cost and market value",
   "• **Cum-interest** price: take the interest out; it is income, not cost",
   "• Account columns: **Nominal · (Interest) · Cost**"],
  beats=[
   dict(show=0, say="Rule one: cost means the price plus brokerage plus stamps. Every cost of buying.", en="Cost = price + brokerage + stamps."),
   dict(show=1, say="Rule two: bonus shares are free. The cost stays the same, but it is now spread over more shares, so the average cost falls.",
        en="Bonus shares: nil cost, lower average."),
   dict(show=2, say="Rule three: a current investment is shown at cost or market value, whichever is lower.", en="Lower of cost and market."),
   dict(show=3, say="Rule four: when debentures are bought cum-interest, the price includes interest already earned. Take it out: it is income, not cost.",
        en="Cum-interest: remove the interest."),
   dict(show=4, say="Rule five: the account has a nominal column and a cost column, and for debentures, an interest column in between.",
        en="Nominal, interest, cost."),
  ]),
 worked("Mr Jagan · TELCO shares (Dec 2025, 10 marks)", "Mr Jagan",
        qcard("Q43 · Mr Jagan", "1,000 shares of Rs. 100 bought at 120; brokerage 2%; stamps 50 paise per Rs. 100. Bonus 1 : 2. Bonus shares sold at 90, brokerage 2%. Value at lower of cost and market.",
              "December 2025 paper · 10 marks", BLUE),
        sheet(L1, "Answer sheet · Mr Jagan"), "", S1),
 quiz("Pause and think", "Debentures", "Debentures bought on 1 April at 96 <b>cum-interest</b>.<br>Interest is paid on 30 June and 31 December.<br>How many months' interest is inside the price?",
      "3 months (January to March)", "Before the next problem, think about this. Pause.", "Pause: months of interest in the price?",
      "Three months: January, February and March, since the last payment on thirty-one December.", "Answer: 3 months."),
 worked("Surya Ltd · debentures (10 marks)", "Debentures",
        qcard("Q49 · Surya Ltd", "5,000 10% debentures of Rs. 100 at 96 cum-interest on 1.4.2024; brokerage 1%; stamps 2,000. 2,000 sold on 1.11.2024 at 98 ex-interest. Market 92 on 31.3.2025.",
              "College paper · 10 marks", RED),
        sheet(L2, "Answer sheet · Surya Ltd"), "", S2),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Leaving brokerage or stamps out of the cost",
   "✗ Giving bonus shares a cost (they are **nil**)",
   "✗ Keeping cum-interest inside the cost",
   "✗ Using the cum-bonus price (175) as the market value",
   "✓ Working notes first; then check that both sides agree"],
  beats=[
   dict(show=0, say="Mistakes that lose marks. Brokerage and stamps are part of the cost.", en="Brokerage and stamps are cost."),
   dict(show=1, say="Bonus shares have no cost.", en="Bonus shares: nil cost."),
   dict(show=2, say="Take the interest out of a cum-interest price.", en="Remove cum-interest."),
   dict(show=3, say="Use the market price on the balance sheet date, not the old price before the bonus.", en="Year-end market price."),
   dict(show=4, say="And always check that both sides of the account agree. Next video: borrowing costs, AS 16!",
        en="Check both sides. Next: borrowing costs, AS 16."),
  ]),
])]
