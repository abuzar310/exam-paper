# Corporate Accounting, problem video 5 of 6: Company final accounts, Schedule III (his request, 5 Dec 2026).
# Problems from papers/corporate-accounting-predicted-questions: Q56 ABC Ltd [Dec 2025, 5 marks, Statement of Profit and
# Loss] (Q87 is the same figures), Q91 Rohit Ltd [Dec 2025, 10 marks, Balance Sheet], Q101 Rohit Ltd [predicted].
# Figures computed below and checked against the answer sheets.
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY


def sheet(lines, label):
    return dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=500, rh=33, size=20, lines=lines)


def r2(label, amt, **kw):
    return dict(t=f"{label} ¦ {amt if isinstance(amt, str) else ind(amt)}", **kw)


# ---------------------------------------------------------------- Q56 ABC Ltd
COGS = 130000 + 647000 - 3500 + 21000 - 137000
OTHER = 34680 + 8200 + 3400 + 2000 + 13320
REV, OI = 983500 - 4700, 11400
EXP = COGS + 10000 + 6000 + 70000 + OTHER
PBT = REV + OI - EXP
assert (COGS, OTHER, REV + OI, EXP, PBT) == (657500, 61600, 990200, 805100, 185100)
L1 = [
    dict(t="W1: Cost of goods sold", b=True, a="u"),
    r2("Opening stock", 130000), r2("Add: Purchases − returns (6,47,000 − 3,500)", 643500), r2("Add: Manufacturing wages", 21000),
    r2("Less: Closing stock", 137000), r2("Cost of goods sold", COGS, a="tot", b=True),
    "W2: Other exp. = Admin 34,680 + Selling 8,200 + Bad debts 3,400",
    dict(t=f"+ Sundry 2,000 + Preliminary 13,320 = {ind(OTHER)}", a="i", b=True),
    dict(t="Statement of Profit and Loss of ABC Ltd. for the year ended 31.3.2025", b=True, a="c"),
    r2("I. Revenue from operations (9,83,500 − 4,700)", REV), r2("II. Other income (interest on investment)", OI),
    r2("III. Total income", REV + OI, a="tot", b=True),
    "IV. Expenses:",
    r2("Cost of goods sold (W1)", COGS), r2("Employee benefits (salaries)", 10000), r2("Finance cost (debenture interest)", 6000),
    r2("Depreciation", 70000), r2("Other expenses (W2)", OTHER), r2("Total expenses", EXP, a="tot", b=True),
    r2("V. Profit before tax (III − IV)", PBT, b=True),
    dict(t=f"Ans: Profit for the year Rs. {ind(PBT)} (no tax given)", a="box", b=True),
]
S1 = [
    (None, None, "The five-mark question from December 2025: prepare the statement of profit and loss of ABC Limited in the vertical form. We are given purchases, sales, returns, stock, wages, salaries, and a list of expenses and incomes.",
     "ABC Ltd: Statement of Profit and Loss, vertical form.", None),
    (0, 5, "First a working note for cost of goods sold. Opening stock one lakh thirty thousand. Add purchases less returns, six lakh forty-three thousand five hundred. Add manufacturing wages, because wages to make the goods are part of their cost. Less closing stock. Cost of goods sold: six lakh fifty-seven thousand five hundred.",
     "W1: cost of goods sold = 6,57,500.", (5, 5)),
    (6, 7, "Working note two, other expenses: administration, selling, bad debts, sundry, and preliminary expenses. Together sixty-one thousand six hundred.",
     "W2: other expenses = 61,600.", (6, 7)),
    (8, 11, "Now the statement itself, in Schedule Three order. One, revenue from operations: sales less sales returns, nine lakh seventy-eight thousand eight hundred. Two, other income: interest on investment, because it is not from the main business. Three, total income.",
     "Revenue + other income = total income 9,90,200.", (11, 11)),
    (12, 18, "Four, expenses, under the Schedule Three heads. Cost of goods sold. Employee benefits, that is salaries. Finance cost, that is debenture interest. Depreciation. And other expenses from working note two. Total, eight lakh five thousand one hundred.",
     "Expenses by Schedule III heads = 8,05,100.", (18, 18)),
    (19, 20, "Five, profit before tax: total income minus total expenses, one lakh eighty-five thousand one hundred. No tax is given, so that is the profit for the year.",
     "Profit = 1,85,100.", (20, 20)),
]


# ---------------------------------------------------------------- Balance sheets
def bs(name, eq, liab, assets, works):
    """eq/liab/assets: [(group, [(label, amount)])]; returns sheet lines and the total."""
    tl = sum(a for _, items in eq + liab for _, a in items)
    ta = sum(a for _, items in assets for _, a in items)
    assert tl == ta, (tl, ta)
    out = [dict(t=f"Balance Sheet of {name} as on 31.3.2025", b=True, a="c"), dict(t="Particulars ¦ Rs.", b=True),
           dict(t="I. EQUITY AND LIABILITIES", b=True)]
    for g, items in eq + liab:
        out.append(g)
        out += [r2(dict_l, a) for dict_l, a in items]
    out.append(r2("Total", tl, a="tot", b=True))
    out.append(dict(t="II. ASSETS", b=True))
    for g, items in assets:
        out.append(g)
        out += [r2(l, a) for l, a in items]
    out.append(r2("Total", ta, a="tot", b=True))
    out.append(dict(t="Working notes", b=True, a="u"))
    out += works
    return out, tl


B91, T91 = bs("Rohit Ltd.",
              [("(1) Shareholders' funds", [("(a) Share capital", 1000000), ("(b) Reserves and surplus (W1)", 100000 - 30000)])],
              [("(2) Non-current liabilities", [("(a) Long-term borrowings (W2)", 400000 + 50000)]),
               ("(3) Current liabilities", [("(a) Trade payables", 200000), ("(b) Other current liab. (unclaimed div.)", 10000),
                                            ("(c) Short-term provisions (prop. div.)", 50000)])],
              [("(1) Non-current assets", [("(a) Property, plant & equipment (W3)", 600000 + 100000 + 200000), ("(b) Intangible assets (patents)", 40000),
                                           ("(c) Non-current investments (govt. bonds)", 400000), ("(d) Other non-current assets (W5)", 20000)]),
               ("(2) Current assets", [("(a) Inventories (W4)", 100000 + 260000 + 40000), ("(b) Trade receivables", 20000)])],
              ["W1: Securities premium 1,00,000 − P&L debit 30,000 = 70,000",
               "W2: 12% debentures 4,00,000 + public deposits 50,000 = 4,50,000",
               "W3: Plant 6,00,000 + furniture 1,00,000 + office eq. 2,00,000",
               "W4: WIP 1,00,000 + stock 2,60,000 + stores 40,000 = 4,00,000",
               "W5: Expenses on issue of debentures (not yet written off)"])
assert T91 == 1780000
B101, T101 = bs("Rohit Ltd.",
                [("(1) Shareholders' funds", [("(a) Share capital", 1000000), ("(b) Reserves and surplus (W1)", 200000 + 150000 + 40000)])],
                [("(2) Non-current liabilities", [("(a) Long-term borrowings (10% deb.)", 500000)]),
                 ("(3) Current liabilities", [("(a) Trade payables", 250000), ("(b) Short-term provisions (W2)", 50000 + 60000)])],
                [("(1) Non-current assets", [("(a) Property, plant & equipment (W3)", 800000 + 600000 + 100000), ("(b) Intangible assets (goodwill)", 150000),
                                             ("(c) Non-current investments", 200000)]),
                 ("(2) Current assets", [("(a) Inventories", 200000), ("(b) Trade receivables", 150000), ("(c) Cash and bank", 50000)])],
                ["W1: Sec. premium 2,00,000 + gen. reserve 1,50,000 + surplus 40,000",
                 "W2: Provision for tax 50,000 + proposed dividend 60,000",
                 "W3: Land & building 8,00,000 + plant 6,00,000 + furniture 1,00,000"])
assert T101 == 2250000


def at(lines, text):
    return next(i for i, x in enumerate(lines) if (x["t"] if isinstance(x, dict) else x).startswith(text))


S2 = [
    (None, None, "The ten-mark question from December 2025: Rohit Limited's balances. Prepare the balance sheet. Eighteen items, and our job is to put each one under its correct Schedule Three head.",
     "Rohit Ltd: 18 balances → Balance Sheet (Schedule III).", None),
    (0, 2, "Write the heading with the date, and the two big parts. Part one, equity and liabilities. Part two, assets.", "Heading · I. Equity and liabilities · II. Assets.", None),
    (3, at(B91, "(b) Reserves"), "Shareholders' funds first. Share capital ten lakh. Reserves and surplus: securities premium one lakh, but the statement of profit and loss has a debit balance, a loss, of thirty thousand. A loss is deducted under reserves and surplus. So seventy thousand.",
     "Share capital 10,00,000 · Reserves & surplus 1,00,000 − 30,000 = 70,000.", (at(B91, "(b) Reserves"), at(B91, "(b) Reserves"))),
    (at(B91, "(2) Non-current"), at(B91, "(a) Long-term"), "Non-current liabilities, money we repay after many years: long-term borrowings, the twelve percent debentures and the public deposits. Four lakh fifty thousand.",
     "Long-term borrowings = debentures + public deposits = 4,50,000.", (at(B91, "(a) Long-term"), at(B91, "(a) Long-term"))),
    (at(B91, "(3) Current"), at(B91, "(c) Short-term"), "Current liabilities, due within a year: trade payables two lakh, unclaimed dividend as other current liabilities, and proposed dividend as a short-term provision.",
     "Trade payables · unclaimed dividend · proposed dividend.", (at(B91, "(3) Current"), at(B91, "(c) Short-term"))),
    (at(B91, "(c) Short-term") + 1, None, "Total of the liabilities side: seventeen lakh eighty thousand.", "Total = 17,80,000.", (at(B91, "(c) Short-term") + 1, at(B91, "(c) Short-term") + 1)),
    (at(B91, "II. ASSETS"), at(B91, "(d) Other"), "Assets. Non-current: property, plant and equipment, that is plant, furniture and office equipment, nine lakh. Intangible assets, patents. Non-current investments, the government bonds. And other non-current assets, the expenses on issue of debentures not yet written off.",
     "PPE 9,00,000 · patents · govt. bonds · debenture issue expenses.", (at(B91, "(a) Property"), at(B91, "(d) Other"))),
    (at(B91, "(2) Current assets"), at(B91, "(b) Trade receivables"), "Current assets: inventories, which are work in progress, stock in trade and stores and spares, four lakh. And trade receivables.",
     "Inventories = WIP + stock + stores = 4,00,000.", (at(B91, "(a) Inventories"), at(B91, "(a) Inventories"))),
    (at(B91, "(b) Trade receivables") + 1, None, "Total assets: seventeen lakh eighty thousand. Both sides agree. That is your check.",
     "Assets total = 17,80,000 = liabilities total. ✓", (at(B91, "(b) Trade receivables") + 1, at(B91, "(b) Trade receivables") + 1)),
    (at(B91, "Working notes"), len(B91) - 1, "Finish with the working notes, so the examiner sees where every grouped figure came from.",
     "Working notes for every grouped figure.", None),
]
S3 = [
    (None, None, "One more balance sheet, Rohit Limited again with new figures. This time there are three reserves, provision for tax, goodwill, and cash.",
     "Q101: another Rohit Ltd balance sheet.", None),
    (0, at(B101, "(b) Reserves"), "Share capital ten lakh. Reserves and surplus: securities premium plus general reserve plus the profit surplus, three lakh ninety thousand.",
     "Reserves & surplus = 3,90,000.", (at(B101, "(b) Reserves"), at(B101, "(b) Reserves"))),
    (at(B101, "(2) Non-current"), at(B101, "(b) Short-term") + 1, "Ten percent debentures are long-term borrowings. Trade payables. And provision for tax plus proposed dividend are short-term provisions. Total twenty-two lakh fifty thousand.",
     "Debentures · payables · provisions → 22,50,000.", (at(B101, "(b) Short-term") + 1, at(B101, "(b) Short-term") + 1)),
    (at(B101, "II. ASSETS"), at(B101, "(c) Non-current"), "Assets: land and building, plant and furniture together are property, plant and equipment, fifteen lakh. Goodwill is an intangible asset. Then the investments.",
     "PPE 15,00,000 · goodwill (intangible) · investments.", (at(B101, "(a) Property"), at(B101, "(b) Intangible"))),
    (at(B101, "(2) Current assets"), at(B101, "(c) Cash") + 1, "Current assets: inventories, receivables, cash and bank. Total twenty-two lakh fifty thousand. Both sides agree.",
     "Current assets → total 22,50,000. ✓", (at(B101, "(c) Cash") + 1, at(B101, "(c) Cash") + 1)),
    (at(B101, "Working notes"), len(B101) - 1, "And the working notes. Done!", "Working notes.", None),
]

LESSONS = [dict(n=5, id="ca-final-accounts", file="corporate-accounting-5-final-accounts",
                title="Corporate Accounting · Company Final Accounts (Schedule III)",
                map=["Idea", "P&L", "Balance Sheet", "Try it", "Mistakes"],
                lang="en-IN", pace=1.05, speaker="shreya", temperature=0.8, slides=[
 dict(kind="scene", title="Company final accounts: 5 and 10 marks", section="Idea", theme="sky", els=[
   dict(id="hd", kind="head", t="Final Accounts · Schedule III", x=640, y=80, size=48),
   dict(id="c1", kind="card", title="5 marks", body="Statement of Profit and Loss<br>ABC Ltd (December 2025)", x=420, y=250, w=380, color=BLUE),
   dict(id="c2", kind="card", title="10 marks", body="Balance Sheet<br>Rohit Ltd (December 2025)", x=860, y=250, w=380, color=RED),
   dict(id="t1", kind="text", t="The secret: every item has one fixed head", x=640, y=430, w=900, size=30, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")], say="Hello friends! Video five: company final accounts in the Schedule Three format.", en="Video 5: final accounts, Schedule III."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop")],
        say="December 2025 asked a statement of profit and loss for five marks, and a balance sheet for ten marks.", en="P&L for 5 marks, Balance Sheet for 10."),
   dict(do=[("in", "t1", "up"), ("key", "Item → head")],
        say="The secret is simple. Every item has one fixed head in Schedule Three. Know the heads, and the problem is just sorting.", en="Every item has one fixed head."),
  ]),
 dict(kind="points", title="Statement of Profit and Loss: the order", section="P&L", lines=[
   "I. **Revenue from operations** = sales − sales returns",
   "II. **Other income** = interest, dividend received, rent received",
   "III. Total income (I + II)",
   "IV. **Expenses:** cost of goods sold · employee benefits · finance cost · depreciation · other expenses",
   "V. **Profit before tax** (III − IV) → less tax → profit for the year"],
  beats=[
   dict(show=0, say="The statement of profit and loss always follows this order. One, revenue from operations: sales less returns.", en="I. Revenue from operations."),
   dict(show=1, say="Two, other income: income not from the main business, like interest or dividend received.", en="II. Other income."),
   dict(show=2, say="Three, total income.", en="III. Total income."),
   dict(show=3, say="Four, expenses, under five heads: cost of goods sold, employee benefits for salaries and wages, finance cost for interest paid, depreciation, and other expenses for everything else.",
        en="IV. Expenses: five heads."),
   dict(show=4, say="Five, profit before tax: total income minus expenses. Less tax, if given, for the profit for the year.", en="V. Profit before tax."),
  ]),
 worked("ABC Ltd · Statement of P&L (Dec 2025, 5 marks)", "P&L",
        qcard("Q56 · ABC Ltd", "Prepare the Statement of Profit and Loss in vertical form from 16 balances: purchases, sales, returns, stock, wages, salaries, interest, depreciation and expenses.",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L1, "Answer sheet · ABC Ltd"), "", S1),
 dict(kind="points", title="Balance Sheet: where each item goes", section="Balance Sheet", lines=[
   "| Item | Head |",
   "| Share capital · Securities premium, reserves, P&L balance | Shareholders' funds |",
   "| Debentures · long-term loans · public deposits | Long-term borrowings |",
   "| Trade payables · unclaimed dividend · provisions (tax, proposed dividend) | Current liabilities |",
   "| Land, buildings, plant, furniture, office equipment · goodwill, patents | Non-current assets |",
   "| Inventories (stock, WIP, stores) · receivables · cash and bank | Current assets |",
   "🔑 P&L **debit** balance (a loss) is **deducted** under reserves and surplus"],
  beats=[
   dict(show=[0, 1], say="Now the balance sheet. Share capital, and all reserves, including securities premium and the profit and loss balance, go under shareholders' funds.", en="Capital + reserves → shareholders' funds."),
   dict(show=2, say="Debentures, long-term loans and public deposits are long-term borrowings.", en="Debentures, loans → long-term borrowings."),
   dict(show=3, say="Trade payables, unclaimed dividend, and provisions like tax and proposed dividend are current liabilities.", en="Payables, provisions → current liabilities."),
   dict(show=4, say="Land, buildings, plant, furniture and equipment, and intangibles like goodwill and patents are non-current assets.", en="Fixed and intangible → non-current assets."),
   dict(show=5, say="Inventories, receivables and cash are current assets.", en="Inventories, receivables, cash → current assets."),
   dict(show=6, say="And remember: a debit balance in profit and loss is a loss. It is deducted under reserves and surplus, never shown as an asset.", en="A P&L debit balance is deducted from reserves."),
  ]),
 worked("Rohit Ltd · Balance Sheet (Dec 2025, 10 marks)", "Balance Sheet",
        qcard("Q91 · Rohit Ltd", "18 balances as on 31.3.2025: capital, securities premium, debentures, payables, dividends, a P&L debit balance, bonds, stock, plant, patents and more. Prepare the Balance Sheet.",
              "December 2025 paper · 10 marks", RED),
        sheet(B91, "Answer sheet · Rohit Ltd"), "", S2),
 quiz("Pause and think", "Try it", "Provision for tax: which head in the Balance Sheet?", "Current liabilities → short-term provisions",
      "Quick check. Provision for tax: which head? Pause and think.", "Provision for tax: which head?",
      "Short-term provisions, under current liabilities.", "Short-term provisions."),
 worked("Rohit Ltd · Balance Sheet (10 marks)", "Try it",
        qcard("Q101 · Rohit Ltd", "16 balances: capital, three reserves, 10% debentures, payables, tax provision, proposed dividend, fixed assets, goodwill, investments, stock, receivables, cash. Prepare the Balance Sheet (Schedule III).",
              "Predicted question · 10 marks", PURPLE),
        sheet(B101, "Answer sheet · Q101"), "", S3),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Showing a P&L **debit** balance as an asset → deduct it from reserves",
   "✗ Wages under employee benefits when they are **manufacturing** wages → cost of goods sold",
   "✗ Interest received as revenue → it is **other income**",
   "✗ Totals that don't agree → check every item is used once",
   "✓ Working notes for every grouped figure"],
  beats=[
   dict(show=0, say="The mistakes. A debit balance in profit and loss shown as an asset. Deduct it from reserves.", en="P&L debit: deduct from reserves."),
   dict(show=1, say="Manufacturing wages belong in the cost of goods sold.", en="Manufacturing wages → cost of goods sold."),
   dict(show=2, say="Interest or dividend received is other income, not revenue from operations.", en="Interest received → other income."),
   dict(show=3, say="If the totals do not agree, tick off every item in the question. One is missing or used twice.", en="Tick off every item."),
   dict(show=4, say="And always give working notes. Next video, the last one: liquidation!", en="Working notes. Next: liquidation."),
  ]),
])]
