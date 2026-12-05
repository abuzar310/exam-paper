# Accounting Standards, problem video 3 of 6: Borrowing costs (AS 16) (his request, 5 Dec 2026).
# Problems from papers/accounting-standards-predicted-questions: Q44 First Ltd [Dec 2025 Q12, 10 marks], Q35 [college],
# Q38 [predicted]. Every figure is computed below and checked against the answer sheets.
from fractions import Fraction
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY
from plays.as_investments import indd, sheet, r2, r3, r4

# ---------------------------------------------------------------- Q38: whole year on a specific loan
CAP38 = 5000000 * 12 // 100
assert CAP38 == 600000
# ---------------------------------------------------------------- Q35: 9 months, less income on temporary investment
INT35 = Fraction(5000000 * 10, 100) * Fraction(9, 12)
CAP35 = INT35 - 50000
AFTER35 = Fraction(5000000 * 10, 100) * Fraction(3, 12)
assert (INT35, CAP35, AFTER35) == (375000, 325000, 125000)
# ---------------------------------------------------------------- Q44 First Ltd (Dec 2025, 10 marks)
GEN = [(400000, 9), (500000, 12), (300000, 10)]
GEN_INT = sum(l * r // 100 for l, r in GEN)
GEN_RATE = Fraction(GEN_INT * 100, sum(l for l, _ in GEN))
EXP = [("01.04.2017", 300000, 12), ("31.05.2017", 240000, 10), ("01.08.2017", 400000, 8), ("31.12.2017", 360000, 3)]
WEIGHTED = sum(Fraction(a * m, 12) for _, a, m in EXP)
SPEC = 200000
SPEC_INT = SPEC * 8 // 100
GEN_PART = WEIGHTED - SPEC
GEN_CAP = GEN_PART * GEN_RATE / 100
CAP44 = SPEC_INT + GEN_CAP
SPENT = sum(a for _, a, _ in EXP)
assert (GEN_INT, GEN_RATE, SPENT, indd(WEIGHTED), indd(GEN_PART)) == (126000, Fraction(21, 2), 1300000, "8,56,666.67", "6,56,666.67")
assert (SPEC_INT, GEN_CAP, CAP44, SPENT + CAP44) == (16000, 68950, 84950, 1384950)

L1 = [
    "Construction: 1.4.2024 to 31.12.2024 = 9 months",
    r2("Interest: 50,00,000 × 10% × 9/12", INT35),
    r2("Less: Income on temporary investment", 50000),
    r2("Borrowing cost to be capitalised", CAP35, a="tot", b=True),
    "After completion, 1.1.2025 to 31.3.2025:",
    dict(t=f"50,00,000 × 10% × 3/12 = {ind(AFTER35)} → Profit and Loss", a="i"),
    dict(t=f"Ans: Capitalise Rs. {ind(CAP35)}", a="box", b=True),
]
S1 = [
    (None, None, "A five-mark question from college papers. X Limited borrowed fifty lakh rupees at ten percent on one April 2024 to build a factory. Construction finished on thirty-one December 2024. The unused money was invested for a while and earned fifty thousand rupees.",
     "Q35: loan 50,00,000 at 10%; construction 1.4.2024 to 31.12.2024; income 50,000.", None),
    (0, 1, "First, the construction period: April to December, nine months. Interest for those nine months: fifty lakh into ten percent into nine by twelve, three lakh seventy-five thousand.",
     "Interest for 9 months = 3,75,000.", (1, 1)),
    (2, 3, "The unused loan earned fifty thousand while it waited. AS 16 says: deduct that income. So we capitalise three lakh twenty-five thousand.",
     "Less income 50,000 → capitalise 3,25,000.", (3, 3)),
    (4, 5, "And the interest after the building was ready, January to March, one lakh twenty-five thousand, is not capitalised. It goes to profit and loss.",
     "After completion: 1,25,000 to P&L.", (5, 5)),
    (6, 6, "Box the answer: three lakh twenty-five thousand rupees.", "Ans: Rs. 3,25,000.", (6, 6)),
]

L2 = [
    dict(t="W.N. 1: Interest on general borrowings", b=True, a="u"),
    r3("Loan (Rs.)", "Rate", "Interest", b=True),
    *[r3(ind(l), f"{r}%", l * r // 100) for l, r in GEN],
    r3("Total 12,00,000", "", GEN_INT, a="tot", b=True),
    dict(t=f"Weighted average rate = 1,26,000 ÷ 12,00,000 × 100 = {float(GEN_RATE)}%", a="i"),
    dict(t="W.N. 2: Weighted expenditure up to 31.3.2018", b=True, a="u"),
    r4("Date", "Amount", "Months", "Weighted", b=True),
    *[r4(d, a, f"{m}/12", Fraction(a * m, 12)) for d, a, m in EXP],
    r4("Total", SPENT, "", WEIGHTED, a="tot", b=True),
    dict(t="W.N. 3: Interest to be capitalised", b=True, a="u"),
    r2("Specific loan: 2,00,000 × 8%", SPEC_INT),
    r2("General: (8,56,666.67 − 2,00,000) × 10.5%", GEN_CAP),
    r2("Borrowing cost to capitalise", CAP44, a="tot", b=True),
    f"Cost of the building = 13,00,000 + 84,950 = Rs. {ind(SPENT + CAP44)}",
    dict(t="Journal entry", b=True, a="u"),
    r3("Particulars", "Dr.", "Cr.", b=True),
    r3("Building A/c ... Dr.", SPENT + CAP44, ""),
    r3("To Bank A/c", "", SPENT, a="i"),
    r3("To Interest (borrowing cost) A/c", "", CAP44, a="i"),
    dict(t="(Building and borrowing cost capitalised)", a="i"),
    dict(t=f"Ans: Interest capitalised Rs. {ind(CAP44)}; building Rs. {ind(SPENT + CAP44)}", a="box", b=True),
]
S2 = [
    (None, None, "The ten-mark question from your December 2025 paper. First Limited built a factory from one April 2017 to thirty-one March 2018. It took a special loan of two lakh at eight percent, and the rest came from three general loans. Money was spent on four dates. Find the interest to capitalise and pass the journal entry.",
     "Q44 First Ltd: special loan 2,00,000 at 8%; three general loans; four payments.", None),
    (0, 5, "Working note one: the rate on the general loans. Four lakh at nine percent is thirty-six thousand. Five lakh at twelve percent, sixty thousand. Three lakh at ten percent, thirty thousand. Together, twelve lakh of loans cost one lakh twenty-six thousand.",
     "General loans: 12,00,000 cost 1,26,000.", (5, 5)),
    (6, 6, "Divide: one lakh twenty-six thousand by twelve lakh, into one hundred. The weighted average rate is ten point five percent.",
     "Weighted average rate = 10.5%.", (6, 6)),
    (7, 8, "Working note two: how long each payment was out before 31 March 2018. Money spent early was locked in the building longer, so it carries more interest. We weight each amount by its months.",
     "Weight each payment by its months.", None),
    (9, 10, "Three lakh on one April: the full twelve months, three lakh. Two lakh forty thousand on thirty-one May: ten months, two lakh.",
     "3,00,000 × 12/12; 2,40,000 × 10/12.", (9, 10)),
    (11, 13, "Four lakh on one August: eight months, two lakh sixty-six thousand six hundred and sixty-six rupees sixty-seven paise. Three lakh sixty thousand on thirty-one December: three months, ninety thousand. Total weighted expenditure: eight lakh fifty-six thousand six hundred and sixty-six rupees sixty-seven paise.",
     "Weighted total = 8,56,666.67.", (13, 13)),
    (14, 15, "Working note three. The special loan of two lakh was used first, for the whole year: two lakh into eight percent, sixteen thousand.",
     "Specific loan interest = 16,000.", (15, 15)),
    (16, 17, "The rest of the weighted spending, six lakh fifty-six thousand six hundred and sixty-six rupees sixty-seven paise, came from general loans at ten point five percent: sixty-eight thousand nine hundred and fifty. Add the two: eighty-four thousand nine hundred and fifty rupees to capitalise.",
     "68,950 + 16,000 = 84,950.", (17, 17)),
    (18, 18, "The building is recorded at its spending of thirteen lakh plus the interest, thirteen lakh eighty-four thousand nine hundred and fifty.",
     "Building = 13,84,950.", (18, 18)),
    (19, 24, "The journal entry: Building account debit, thirteen lakh eighty-four thousand nine hundred and fifty. To bank, thirteen lakh. To interest, the borrowing cost, eighty-four thousand nine hundred and fifty. Write the narration in brackets.",
     "Building Dr; To Bank; To Interest.", (21, 23)),
    (25, 25, "Box the answer, and these ten marks are yours.", "Ans: 84,950; building 13,84,950.", (25, 25)),
]

LESSONS = [dict(n=3, id="as-borrowing", file="accounting-standards-3-borrowing-costs",
                title="Accounting Standards · Borrowing Costs (AS 16)",
                map=["Idea", "Rules", "Try it", "X Ltd", "First Ltd", "Mistakes"],
                lang="en-IN", pace=0.9, slides=[
 dict(kind="scene", title="Borrowing costs: 5 and 10 marks", section="Idea", theme="gold", els=[
   dict(id="hd", kind="head", t="Borrowing Costs (AS 16)", x=640, y=80, size=50),
   dict(id="fac", kind="icon", t="🏗️", x=360, y=200),
   dict(id="fl", kind="text", t="A factory takes a year to build", x=360, y=300, w=420, size=24),
   dict(id="loan", kind="icon", t="🏦", x=920, y=200),
   dict(id="ll", kind="text", t="It is built with borrowed money", x=920, y=300, w=420, size=24),
   dict(id="t1", kind="pill", t="Interest during construction → cost of the factory", x=640, y=420, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")],
        say="Hello friends! Video three: borrowing costs, AS 16. Your December 2025 paper asked it for ten marks.",
        en="Video 3: borrowing costs, AS 16."),
   dict(do=[("in", "fac", "pop"), ("in", "fl", "up"), ("in", "loan", "pop"), ("in", "ll", "up")],
        say="Picture a company building a factory. It takes a year, and it is built with borrowed money. Every month, interest is paid on that loan.",
        en="A factory, built over a year, with a loan."),
   dict(do=[("in", "t1", "pop"), ("key", "Interest → cost of the asset")],
        say="AS 16 says: the interest paid while the factory is being built is part of the factory's cost. It is capitalised, not charged as an expense.",
        en="Interest during construction is capitalised."),
  ]),
 dict(kind="points", title="AS 16: the rules", section="Rules", lines=[
   "🔑 **Qualifying asset**: takes a long time to get ready (a factory, a building)",
   "• Capitalise interest **only during construction**",
   "• **Less** income earned by investing the unused loan for a while",
   "• After completion, interest goes to **Profit and Loss**",
   "• General loans: use their **weighted average rate**"],
  beats=[
   dict(show=0, say="A qualifying asset is one that takes a long time to get ready, like a factory building.", en="Qualifying asset: long to get ready."),
   dict(show=[1, 2], say="Capitalise the interest only for the construction period, and deduct any income earned by investing the unused money for a while.",
        en="Construction period only; less temporary income."),
   dict(show=3, say="Once the asset is ready, the interest is an expense again: it goes to profit and loss.", en="After completion: P&L."),
   dict(show=4, say="And when general loans are used, apply their weighted average rate. We will see that in the ten-mark problem.",
        en="General loans: weighted average rate."),
  ]),
 quiz("Pause and try", "Try it", "A company borrowed 50,00,000 at 12% only to build a qualifying asset.<br>Construction went on for the whole year.<br>Borrowing cost to capitalise?",
      "Rs. 6,00,000", "Start with an easy one. Pause the video and find the answer.", "Pause: borrowing cost?",
      "Six lakh rupees: fifty lakh into twelve percent, for the whole year, all of it during construction.", "Answer: 50,00,000 × 12% = 6,00,000."),
 worked("X Ltd · 9 months of construction (5 marks)", "X Ltd",
        qcard("Q35 · X Ltd", "Borrowed 50,00,000 at 10% on 1.4.2024 to build a factory. Construction 1.4.2024 to 31.12.2024. Unused funds earned 50,000.",
              "College paper · 5 marks", GREEN),
        sheet(L1, "Answer sheet · X Ltd"), "", S1),
 worked("First Ltd · specific and general loans (Dec 2025, 10 marks)", "First Ltd",
        qcard("Q44 · First Ltd", "Factory built 1.4.2017 to 31.3.2018. Special loan 2,00,000 at 8%. General loans: 4,00,000 at 9%, 5,00,000 at 12%, 3,00,000 at 10%. Spent: 3,00,000 (1.4), 2,40,000 (31.5), 4,00,000 (1.8), 3,60,000 (31.12).",
              "December 2025 paper · 10 marks", BLUE),
        sheet(L2, "Answer sheet · First Ltd"), "", S2),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Capitalising interest **after** the asset is ready",
   "✗ Forgetting to deduct income on temporary investment",
   "✗ A simple average rate instead of the **weighted** one",
   "✗ Weighting every payment for 12 months",
   "✓ Three working notes, then the journal entry"],
  beats=[
   dict(show=0, say="Mistakes to avoid. Interest after completion is an expense, not cost.", en="After completion: expense."),
   dict(show=1, say="Deduct any income earned on the unused loan.", en="Deduct temporary income."),
   dict(show=2, say="For general loans, use the weighted average rate: total interest divided by total loans.", en="Weighted average rate."),
   dict(show=3, say="Weight each payment only for the months it was really spent.", en="Months from each payment."),
   dict(show=4, say="And write three clear working notes before the journal entry. Next video: revaluation and impairment!",
        en="Working notes, then the entry. Next: revaluation and impairment."),
  ]),
])]
