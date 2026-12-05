# Corporate Accounting, problem video 6 of 6: Liquidation (his request, 5 Dec 2026).
# Problems from papers/corporate-accounting-predicted-questions: Q57 [Dec 2025, 5 marks, liquidator's remuneration],
# Q86 [predicted], Q102 [predicted, Liquidator's Final Statement of Account]. Figures computed below and checked
# against the answer sheets.
from fractions import Fraction as F
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY


def sheet(lines, label):
    return dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=500, rh=33, size=20, lines=lines)


def rs(x):
    x = F(x)
    if x.denominator == 1:
        return ind(int(x))
    p = round(x * 100)
    return f"{ind(p // 100)}.{p % 100:02d}"


# ---------------------------------------------------------------- Q57 (Dec 2025)
A57 = F(500000 * 5, 100)
LEFT57 = 500000 - 100000 - A57
D57 = LEFT57 * 4 / 104
assert (A57, LEFT57, rs(D57), rs(A57 + D57), rs(LEFT57 - D57)) == (25000, 375000, "14,423.08", "39,423.08", "3,60,576.92")
L1 = [
    dict(t="1. On assets realised: 5% × 5,00,000 = Rs. 25,000", b=True),
    "2. Cash left after secured creditors and the 5%:",
    dict(t=f"5,00,000 − 1,00,000 − 25,000 = Rs. {rs(LEFT57)}", a="i"),
    "3. Preferential + unsecured = 2,00,000 + 10,00,000 = 12,00,000",
    dict(t=f"Only {rs(LEFT57)} is available → paid in part", a="i"),
    "4. Let D = amount paid to them. D + 4% of D = 3,75,000",
    dict(t=f"Remuneration = 3,75,000 × 4/104 = Rs. {rs(D57)}", a="i", b=True),
    dict(t=f"(creditors receive 3,75,000 − {rs(D57)} = {rs(LEFT57 - D57)})", a="i"),
    f"5. Total = 25,000 + {rs(D57)} = Rs. {rs(A57 + D57)}",
    dict(t=f"Ans: Liquidator's remuneration Rs. {rs(A57 + D57)}", a="box", b=True),
]
S1 = [
    (None, None, "The five-mark question from December 2025. The liquidator gets five percent on the assets realised, and four percent on the amount paid to unsecured creditors, including preferential creditors. Assets realised five lakh. Secured creditors one lakh, unsecured ten lakh, preferential two lakh.",
     "Q57: 5% on assets, 4% on amount paid to unsecured (incl. preferential).", None),
    (0, 0, "Part one is easy: five percent of the five lakh realised, twenty-five thousand rupees.", "5% × 5,00,000 = 25,000.", (0, 0)),
    (1, 2, "Now, how much is there to pay the unsecured creditors? Secured creditors are paid first from their security, one lakh. And the liquidator's twenty-five thousand. Three lakh seventy-five thousand is left.",
     "Cash left = 3,75,000.", (2, 2)),
    (3, 4, "The preferential and unsecured creditors are owed twelve lakh in all. Only three lakh seventy-five thousand is there, so they are paid only in part.",
     "12,00,000 owed, 3,75,000 available → part payment.", (4, 4)),
    (5, 7, "Here is the trick. The four percent is on the amount actually paid, and the remuneration also comes out of the same three lakh seventy-five thousand. If D is paid, D plus four percent of D is three lakh seventy-five thousand. So the remuneration is three lakh seventy-five thousand into four by one hundred four: fourteen thousand four hundred twenty-three rupees eight paise.",
     "Remuneration = 3,75,000 × 4/104 = 14,423.08.", (6, 6)),
    (8, 9, "Total remuneration: twenty-five thousand plus fourteen thousand four hundred twenty-three rupees eight paise, thirty-nine thousand four hundred twenty-three rupees eight paise.",
     "Total = 39,423.08.", (9, 9)),
]

# ---------------------------------------------------------------- Q86
A86 = 800000 * 2 // 100
LEFT86 = 800000 - A86 - 200000 - 14000 - 60000
D86 = F(LEFT86 * 2, 102)
assert (A86, LEFT86, D86, A86 + D86) == (16000, 510000, 10000, 26000)
L2 = [
    dict(t="1. On assets: 2% × 8,00,000 = Rs. 16,000", b=True),
    "2. Paid first: secured 2,00,000 + expenses 14,000 + preferential 60,000",
    dict(t=f"Left = 8,00,000 − 16,000 − 2,74,000 = Rs. {rs(LEFT86)}", a="i"),
    f"3. Unsecured 6,00,000 > {rs(LEFT86)} → paid in part",
    dict(t=f"Remuneration = {rs(LEFT86)} × 2/102 = Rs. {rs(D86)}", a="i", b=True),
    dict(t=f"(unsecured receive {rs(LEFT86 - D86)})", a="i"),
    f"4. Total = 16,000 + {rs(D86)} = Rs. {rs(A86 + D86)}",
    dict(t=f"Ans: Rs. {rs(A86 + D86)}", a="box", b=True),
]
S2 = [
    (None, None, "Same type, new numbers. Two percent on assets realised, two percent on the amount paid to unsecured creditors. Assets eight lakh, expenses fourteen thousand, secured two lakh, preferential sixty thousand, unsecured six lakh.",
     "Q86: 2% on assets, 2% on amount paid to unsecured.", None),
    (0, 0, "Two percent of eight lakh: sixteen thousand.", "2% × 8,00,000 = 16,000.", (0, 0)),
    (1, 2, "Pay first the secured creditors, the liquidation expenses and the preferential creditors. Five lakh ten thousand is left for the unsecured.",
     "Left for unsecured = 5,10,000.", (2, 2)),
    (3, 5, "They are owed six lakh, so they are paid in part. Remuneration: five lakh ten thousand into two by one hundred two, ten thousand. The unsecured creditors get five lakh.",
     "5,10,000 × 2/102 = 10,000.", (4, 4)),
    (6, 7, "Total remuneration: twenty-six thousand.", "Total = 26,000.", (7, 7)),
]

# ---------------------------------------------------------------- Q102 Liquidator's Final Statement
R1, R2 = 900000 * 2 // 100, 300000 * 3 // 100
PAID = [("Liquidator's remuneration: 2% on assets", R1), ("Liquidation expenses", 10000), ("Secured creditors", 200000),
        ("Preferential creditors", 50000), ("Unsecured creditors", 300000), ("Liquidator's remuneration: 3% on unsecured", R2),
        ("Preference shareholders", 200000)]
EQ = 900000 - sum(a for _, a in PAID)
assert (R1, R2, EQ, F(EQ, 20000)) == (18000, 9000, 113000, F(565, 100))
L3 = [
    "Remuneration: 2% × 9,00,000 = 18,000 · 3% × 3,00,000 = 9,000",
    dict(t="Liquidator's Final Statement of Account", b=True, a="c"),
    dict(t="Particulars ¦ Rs.", b=True),
    dict(t="Receipts: Assets realised ¦ 9,00,000", b=True),
    dict(t="Payments:", b=True),
] + [dict(t=f"{l} ¦ {ind(a)}") for l, a in PAID] + [
    dict(t=f"Equity shareholders (balance) ¦ {ind(EQ)}"),
    dict(t="Total payments ¦ 9,00,000", a="tot", b=True),
    f"Equity: {ind(EQ)} ÷ 20,000 shares = Rs. {rs(F(EQ, 20000))} per share",
    dict(t=f"Ans: equity shareholders get Rs. {rs(F(EQ, 20000))} a share", a="box", b=True),
]
S3 = [
    (None, None, "Last problem: the liquidator's final statement of account. Assets realised nine lakh. Remuneration two percent on assets, three percent on the amount paid to unsecured creditors. Expenses ten thousand, secured two lakh, preferential fifty thousand, unsecured three lakh, preference capital two lakh, and twenty thousand equity shares of ten rupees.",
     "Q102: Liquidator's Final Statement of Account.", None),
    (0, 0, "First the remuneration. Two percent of nine lakh, eighteen thousand. Here there is enough money to pay the unsecured creditors in full, so three percent of three lakh, nine thousand.",
     "Remuneration 18,000 + 9,000.", (0, 0)),
    (1, 3, "The statement: on the receipts side, assets realised, nine lakh.", "Receipts: assets realised 9,00,000.", (3, 3)),
    (4, 8, "Payments, strictly in the legal order. The liquidator's remuneration on assets, and the liquidation expenses. Then the secured creditors. Then the preferential creditors, like taxes and employees' dues.",
     "Order: remuneration, expenses, secured, preferential …", (5, 8)),
    (9, 10, "Then the unsecured creditors, and the remuneration on what they were paid.", "… unsecured + remuneration on it …", (9, 10)),
    (11, 12, "Then the shareholders: preference shareholders first, two lakh. Whatever is left goes to the equity shareholders: one lakh thirteen thousand.",
     "… preference shareholders, then equity gets the balance 1,13,000.", (11, 12)),
    (13, 15, "Both sides total nine lakh. Equity shareholders get one lakh thirteen thousand for twenty thousand shares, five rupees sixty-five paise a share, against the ten rupees they paid.",
     "Equity: 1,13,000 ÷ 20,000 = Rs. 5.65 a share.", (15, 15)),
]

LESSONS = [dict(n=6, id="ca-liquidation", file="corporate-accounting-6-liquidation",
                title="Corporate Accounting · Liquidation",
                map=["Idea", "Remuneration", "Final statement", "Mistakes"],
                lang="en-IN", pace=1.05, speaker="shreya", temperature=0.8, slides=[
 dict(kind="scene", title="Liquidation: who gets paid first?", section="Idea", theme="gold", els=[
   dict(id="hd", kind="head", t="Liquidation", x=640, y=70, size=50),
   dict(id="o1", kind="chip", t="1 Liquidator's remuneration + expenses", x=640, y=150, color=GREY),
   dict(id="o2", kind="chip", t="2 Secured creditors", x=640, y=215, color=BLUE),
   dict(id="o3", kind="chip", t="3 Preferential creditors", x=640, y=280, color=TEAL),
   dict(id="o4", kind="chip", t="4 Unsecured creditors", x=640, y=345, color=GOLD),
   dict(id="o5", kind="chip", t="5 Preference shareholders", x=640, y=410, color=PURPLE),
   dict(id="o6", kind="chip", t="6 Equity shareholders (whatever is left)", x=640, y=475, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")], say="Hello friends! The last video: liquidation. When a company is wound up, a liquidator sells its assets and pays everyone, in a fixed order.",
        en="Liquidation: sell the assets, pay in a fixed order."),
   dict(do=[("in", "o1", "drop"), ("in", "o2", "drop"), ("in", "o3", "drop")],
        say="First, the liquidator's own remuneration and the liquidation expenses. Then the secured creditors. Then the preferential creditors, like government taxes and employees' dues.",
        en="Remuneration & expenses → secured → preferential."),
   dict(do=[("in", "o4", "drop"), ("in", "o5", "drop"), ("in", "o6", "drop"), ("key", "Order of payment")],
        say="Then the unsecured creditors. Then the preference shareholders. And last, the equity shareholders get whatever is left. December 2025 asked the liquidator's remuneration for five marks.",
        en="→ unsecured → preference → equity gets the rest."),
  ]),
 dict(kind="points", title="Liquidator's remuneration: the 104 trick", section="Remuneration", lines=[
   "• **On assets realised:** simply the % × assets realised",
   "• **On amount paid to unsecured creditors:**",
   "• enough cash to pay them in full? → % × unsecured creditors",
   "• not enough? → the remuneration also comes from the same cash:",
   "🔑 **Remuneration = cash left × r ÷ (100 + r)** (4% → × 4/104)"],
  beats=[
   dict(show=0, say="The liquidator's remuneration usually has two parts. On assets realised, it is just the percentage of the assets.", en="Part 1: % × assets realised."),
   dict(show=[1, 2], say="On the amount paid to unsecured creditors: if there is enough cash to pay them in full, it is the percentage of what they are owed.", en="Enough cash: % × unsecured."),
   dict(show=3, say="But if the cash is not enough, the liquidator's commission and the creditors' payment both come from the same cash.", en="Not enough: both come from the same cash."),
   dict(show=4, say="Then use this trick: the cash left into r, divided by one hundred plus r. For four percent, into four by one hundred four.", en="Remuneration = cash × r ÷ (100 + r)."),
  ]),
 worked("Q57 · Liquidator's remuneration (Dec 2025, 5 marks)", "Remuneration",
        qcard("Q57", "5% on assets realised and 4% on the amount paid to unsecured creditors (incl. preferential). Assets realised 5,00,000; secured 1,00,000; unsecured 10,00,000; preferential 2,00,000.",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L1, "Answer sheet · Q57"), "", S1),
 quiz("Pause and try", "Remuneration", "Cash left for unsecured 5,10,000 · they are owed 6,00,000 · remuneration 2% of amount paid.<br>Remuneration?",
      "Rs. 10,000 (5,10,000 × 2/102)", "Your turn. Pause and use the trick.", "Pause: remuneration?",
      "Ten thousand. Five lakh ten thousand into two by one hundred two.", "Rs. 10,000."),
 worked("Q86 · Liquidator's remuneration (5 marks)", "Remuneration",
        qcard("Q86", "2% on assets realised and 2% on amount paid to unsecured. Assets 8,00,000; expenses 14,000; secured 2,00,000; preferential 60,000; unsecured 6,00,000.",
              "Predicted question · 5 marks", GREEN),
        sheet(L2, "Answer sheet · Q86"), "", S2),
 worked("Q102 · Liquidator's Final Statement (10 marks)", "Final statement",
        qcard("Q102", "Assets 9,00,000. Remuneration 2% on assets, 3% on unsecured paid. Expenses 10,000; secured 2,00,000; preferential 50,000; unsecured 3,00,000; 8% preference capital 2,00,000; 20,000 equity shares of Rs. 10.",
              "Predicted question · 10 marks", RED),
        sheet(L3, "Answer sheet · Q102"), "", S3),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Paying in the wrong **order** (equity before creditors!)",
   "✗ Remuneration on the full debt when cash is short → use **r ÷ (100 + r)**",
   "✗ Forgetting the secured creditors or the expenses before the unsecured",
   "✓ End with the amount per equity share"],
  beats=[
   dict(show=0, say="The mistakes. Paying in the wrong order. Creditors always come before shareholders.", en="Creditors before shareholders."),
   dict(show=1, say="Taking the percentage of the full debt when the cash is short. Use the one hundred plus r trick.", en="Short of cash: r ÷ (100 + r)."),
   dict(show=2, say="Forgetting the secured creditors or the expenses before finding the cash for the unsecured.", en="Secured and expenses first."),
   dict(show=3, say="And end the final statement with what each equity share gets. That is all six topics of Corporate Accounting problems. Practise each video's problems once on paper, and you are ready. All the best!",
        en="That's all six topics. All the best!"),
  ]),
])]
