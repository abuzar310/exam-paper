# Corporate Accounting, problem video 3 of 6: Valuation of goodwill (his request, 5 Dec 2026).
# Problems from papers/corporate-accounting-predicted-questions: Q54 XYZ Ltd [Dec 2025, 5 marks, super profit method],
# Q84 [predicted, average profit method]. Figures computed below and checked against the answer sheets.
from fractions import Fraction
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, GREY


def sheet(lines, label):
    return dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=500, rh=33, size=20, lines=lines)


def r2(label, amt, **kw):
    return dict(t=f"{label} ¦ {amt if isinstance(amt, str) else ind(amt)}", **kw)


# ---------------------------------------------------------------- Q54 XYZ Ltd: 3 years' purchase of super profit
P54 = [400000, 425000, 460000, 525000, 590000]
AVG54 = Fraction(sum(P54), 5); NORM54 = 4000000 * 10 // 100; SUP54 = AVG54 - NORM54; GW54 = SUP54 * 3
assert (sum(P54), AVG54, NORM54, SUP54, GW54) == (2400000, 480000, 400000, 80000, 240000)
# ---------------------------------------------------------------- Q84: 3 years' purchase of average profit
P84 = [90000, 110000, 100000, 130000, 120000]
AVG84 = Fraction(sum(P84), 5); GW84 = AVG84 * 3
assert (sum(P84), AVG84, GW84) == (550000, 110000, 330000)

L1 = [dict(t="Year ¦ Profit after tax (Rs.)", b=True)] + [r2(f"Year {i + 1}", p) for i, p in enumerate(P54)] + [
    r2("Total", sum(P54), a="tot", b=True),
    f"1. Average profit = {ind(sum(P54))} ÷ 5 = Rs. {ind(AVG54)}",
    f"2. Normal profit = 10% × 40,00,000 = Rs. {ind(NORM54)}",
    f"3. Super profit = {ind(AVG54)} − {ind(NORM54)} = Rs. {ind(SUP54)}",
    f"4. Goodwill = Super profit × 3 years' purchase",
    dict(t=f"= {ind(SUP54)} × 3 = Rs. {ind(GW54)}", a="i"),
    dict(t=f"Ans: Goodwill = Rs. {ind(GW54)}", a="box", b=True),
]
S1 = [
    (None, None, "The five-mark goodwill question from December 2025. XYZ Limited's profits after tax for five years are given. Capital employed is forty lakh, the normal rate of return is ten percent. Find goodwill at three years' purchase of super profit.",
     "XYZ Ltd: five years' profits; capital 40,00,000; normal return 10%; 3 years' purchase.", None),
    (0, 6, "First, list the five profits in a small table and add them. Four lakh, four lakh twenty-five thousand, four lakh sixty thousand, five lakh twenty-five thousand, five lakh ninety thousand. Total, twenty-four lakh.",
     "Total of five years = 24,00,000.", (6, 6)),
    (7, 7, "Step one, average profit. Twenty-four lakh divided by five years is four lakh eighty thousand. This is what the business really earns in a year.",
     "Average profit = 4,80,000.", (7, 7)),
    (8, 8, "Step two, normal profit. Any ordinary business with forty lakh of capital would earn the normal ten percent, which is four lakh.",
     "Normal profit = 10% of 40,00,000 = 4,00,000.", (8, 8)),
    (9, 9, "Step three, super profit: what this business earns above normal. Four lakh eighty thousand minus four lakh is eighty thousand. That extra is the reason a buyer pays for goodwill.",
     "Super profit = 80,000.", (9, 9)),
    (10, 12, "Step four. Three years' purchase means the buyer pays for three years of that extra profit. Eighty thousand into three is two lakh forty thousand. Box it.",
     "Goodwill = 80,000 × 3 = 2,40,000.", (12, 12)),
]
L2 = [dict(t="Year ¦ Profit (Rs.)", b=True)] + [r2(f"Year {i + 1}", p) for i, p in enumerate(P84)] + [
    r2("Total", sum(P84), a="tot", b=True),
    f"1. Average profit = {ind(sum(P84))} ÷ 5 = Rs. {ind(AVG84)}",
    f"2. Goodwill = Average profit × 3 years' purchase",
    dict(t=f"= {ind(AVG84)} × 3 = Rs. {ind(GW84)}", a="i"),
    dict(t=f"Ans: Goodwill = Rs. {ind(GW84)}", a="box", b=True),
]
S2 = [
    (None, None, "Now the simpler method, average profit. Five years' profits: ninety thousand, one lakh ten thousand, one lakh, one lakh thirty thousand, one lakh twenty thousand. Goodwill at three years' purchase of the average profit.",
     "Q84: five profits; 3 years' purchase of average profit.", None),
    (0, 6, "Table and total: five lakh fifty thousand.", "Total = 5,50,000.", (6, 6)),
    (7, 7, "Average: five lakh fifty thousand divided by five, one lakh ten thousand.", "Average = 1,10,000.", (7, 7)),
    (8, 10, "Here there is no normal profit and no super profit. Goodwill is simply the average profit into three: three lakh thirty thousand.",
     "Goodwill = 1,10,000 × 3 = 3,30,000.", (10, 10)),
]

LESSONS = [dict(n=3, id="ca-goodwill", file="corporate-accounting-3-goodwill",
                title="Corporate Accounting · Valuation of Goodwill",
                map=["Idea", "Super profit", "Average profit", "Mistakes"],
                lang="en-IN", pace=1.05, speaker="shreya", temperature=0.8, slides=[
 dict(kind="scene", title="What is goodwill worth?", section="Idea", theme="gold", els=[
   dict(id="hd", kind="head", t="Valuation of Goodwill", x=640, y=80, size=50),
   dict(id="a", kind="card", title="Shop A", body="capital 40 lakh<br>earns 4 lakh (normal 10%)", x=360, y=250, w=380, color=GREY),
   dict(id="b", kind="card", title="Shop B", body="capital 40 lakh<br>earns 4.8 lakh", x=920, y=250, w=380, color=GREEN),
   dict(id="ex", kind="pill", t="extra 80,000 a year = super profit", x=640, y=410, color=GOLD),
   dict(id="def", kind="text", t="Goodwill = the price of that extra earning power", x=640, y=490, w=1000, size=28, color=BLUE),
  ], beats=[
   dict(do=[("in", "hd", "zoom")], say="Hello friends! Video three: valuation of goodwill. December 2025 asked it for five marks.",
        en="Video 3: valuation of goodwill."),
   dict(do=[("in", "a", "left"), ("in", "b", "right")],
        say="Picture two shops with the same forty lakh of capital. Shop A earns four lakh, the normal ten percent. Shop B earns four lakh eighty thousand, because of its name, its customers, its location.",
        en="Same capital; shop B earns more."),
   dict(do=[("in", "ex", "pop"), ("in", "def", "up"), ("key", "Goodwill = extra earning power")],
        say="That extra eighty thousand every year is called super profit. Goodwill is the price a buyer pays for that extra earning power. Now let's calculate it.",
        en="Super profit → goodwill."),
  ]),
 dict(kind="points", title="Two methods, two formulas", section="Super profit", lines=[
   "🔑 **Average profit** = Total profit ÷ number of years",
   "• **Super profit method:** Normal profit = Capital employed × Normal rate",
   "• Super profit = Average profit − Normal profit",
   "• **Goodwill = Super profit × years' purchase**",
   "• **Average profit method: Goodwill = Average profit × years' purchase**"],
  beats=[
   dict(show=0, say="Both methods start with the average profit: add the profits, divide by the number of years.", en="Average profit = total ÷ years."),
   dict(show=[1, 2], say="In the super profit method, find the normal profit, capital employed into the normal rate. Super profit is the average minus the normal.",
        en="Super profit = average − normal."),
   dict(show=3, say="Goodwill is the super profit into the number of years' purchase.", en="Goodwill = super profit × years' purchase."),
   dict(show=4, say="And in the average profit method, goodwill is simply the average profit into the years' purchase. Read the question carefully to see which one it asks.",
        en="Average profit method: average × years' purchase."),
  ]),
 worked("XYZ Ltd · super profit (Dec 2025, 5 marks)", "Super profit",
        qcard("Q54 · XYZ Ltd", "Profits after tax: 4,00,000; 4,25,000; 4,60,000; 5,25,000; 5,90,000. Capital employed 40,00,000. Normal return 10%. Goodwill at 3 years' purchase of super profit.",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L1, "Answer sheet · XYZ Ltd"), "", S1),
 quiz("Pause and try", "Average profit", "Profits: 90,000 · 1,10,000 · 1,00,000 · 1,30,000 · 1,20,000.<br>Goodwill at 3 years' purchase of average profit?",
      "Rs. 3,30,000", "Your turn. Pause and find the goodwill.", "Pause: goodwill?",
      "Three lakh thirty thousand rupees. Let's write it.", "Answer: 3,30,000."),
 worked("Q84 · average profit (5 marks)", "Average profit",
        qcard("Q84", "Profits for five years: 90,000; 1,10,000; 1,00,000; 1,30,000; 1,20,000. Goodwill at 3 years' purchase of the average profit.",
              "Predicted question · 5 marks", GREEN),
        sheet(L2, "Answer sheet · Q84"), "", S2),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Dividing by the wrong number of years",
   "✗ Multiplying **average** profit when the question says **super** profit",
   "✗ Normal profit on profit instead of on **capital employed**",
   "✓ Write each step with its formula, then box the goodwill"],
  beats=[
   dict(show=0, say="Mistakes to avoid. Count the years before you divide.", en="Count the years."),
   dict(show=1, say="Read the method: super profit or average profit. They give very different answers.", en="Super or average? Read the question."),
   dict(show=2, say="Normal profit is the normal rate on the capital employed, not on the profit.", en="Normal profit = rate × capital employed."),
   dict(show=3, say="And write every step with its formula. The steps carry marks even if a figure slips. Next video: valuation of shares!",
        en="Formula for every step. Next: valuation of shares."),
  ]),
])]
