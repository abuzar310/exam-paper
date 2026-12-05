# Accounting Standards, problem video 6 of 6: Construction contracts (AS 7) and Revenue (AS 9) (his request, 5 Dec 2026).
# Problems from papers/accounting-standards-predicted-questions: Q46 Yodha Ltd [Dec 2025 Q14, 10 marks], Q54 [predicted,
# 10 marks], Q30 Meghana Ltd [Dec 2025 Q9, 5 marks]. Every figure is computed below and checked against the answer sheets.
from fractions import Fraction as F
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY
from plays.as_investments import sheet, r2

# ---------------------------------------------------------------- Q54 (Rs. lakhs)
TOT54 = 48 + 32
STAGE54 = F(48, TOT54)
REV54 = STAGE54 * 100
assert (TOT54, STAGE54, REV54, REV54 - 48, STAGE54 * (100 - TOT54)) == (80, F(3, 5), 60, 12, 12)
# ---------------------------------------------------------------- Q46 Yodha Ltd (Dec 2025, 10 marks)
COSTS46 = [("Materials used", 7100000), ("Labour charges paid", 3600000), ("Add: Labour outstanding", 200000),
           ("Hire charges of plant", 1000000), ("Other contract cost", 1500000)]
TODATE46 = sum(a for _, a in COSTS46)
TOTAL46 = TODATE46 + 3350000
PRICE46 = 15000000
LOSS46 = TOTAL46 - PRICE46
STAGE46 = F(TODATE46, TOTAL46)
REV46 = STAGE46 * PRICE46
WORKLOSS46 = REV46 - TODATE46
PROV46 = -LOSS46 - WORKLOSS46
assert (TODATE46, TOTAL46, LOSS46, STAGE46, REV46) == (13400000, 16750000, 1750000, F(4, 5), 12000000)
assert (WORKLOSS46, PROV46, WORKLOSS46 + PROV46) == (-1400000, -350000, -1750000)
# ---------------------------------------------------------------- Q30 Meghana Ltd (Dec 2025, 5 marks)
R30 = [("(i) Sale; delivery delayed by buyer", 60000),
       ("(ii) Consignment: 80% of 1,50,000 sold", 150000 * 80 // 100),
       ("(iii) On approval: 3 months over, all sold", 120000),
       ("(iv) Cash 7,80,000 − 5% trade discount", 780000 - 780000 * 5 // 100)]
TOT30 = sum(a for _, a in R30)
assert [a for _, a in R30] == [60000, 120000, 120000, 741000] and TOT30 == 1041000

L1 = [
    r2("Particulars", "Rs. lakhs", b=True),
    r2("Contract price", "100"),
    r2("Cost incurred to date", "48"),
    r2("Add: Estimated further cost", "32"),
    r2("Total estimated cost", str(TOT54), a="tot", b=True),
    f"Stage of completion = 48 ÷ 80 = {int(STAGE54 * 100)}%",
    f"Revenue = 60% × 100 = Rs. {REV54} lakhs",
    "Expense = cost incurred to date = Rs. 48 lakhs",
    "Profit = 60 − 48 = Rs. 12 lakhs (= 60% of the total profit 20)",
    dict(t="Billings 55 and cash 50 do not change the revenue", a="i"),
    dict(t="Ans: Revenue 60 · Expense 48 · Profit 12 (Rs. lakhs)", a="box", b=True),
]
S1 = [
    (None, None, "Let's start with a simple contract. Contract price one hundred lakhs. Cost incurred so far forty-eight lakhs, and thirty-two lakhs more will finish it. Progress bills of fifty-five lakhs were raised, and fifty lakhs received in cash. Find the revenue, expense and profit.",
     "Q54: price 100; cost to date 48; further 32; billed 55; cash 50.", None),
    (0, 4, "Write the price and the costs. Cost to date forty-eight plus further cost thirty-two: the total estimated cost is eighty lakhs.",
     "Total estimated cost = 80.", (4, 4)),
    (5, 5, "How much of the job is done? Cost to date divided by total cost: forty-eight by eighty, sixty percent. This is the stage of completion.",
     "Stage = 48 ÷ 80 = 60%.", (5, 5)),
    (6, 8, "Revenue is sixty percent of the price: sixty lakhs. The expense is the cost to date, forty-eight. So the profit is twelve lakhs, which is also sixty percent of the total profit of twenty.",
     "Revenue 60, expense 48, profit 12.", (6, 8)),
    (9, 10, "And the bills and the cash? They do not change the revenue at all. Examiners add them only to test you.",
     "Billings and cash: ignore for revenue.", (9, 10)),
]

L2 = [
    r2("Particulars", "Rs.", b=True),
    *[r2(l, a) for l, a in COSTS46],
    r2("Cost incurred to date", TODATE46, a="tot", b=True),
    r2("Add: Estimated further cost", 3350000),
    r2("Total estimated cost", TOTAL46, a="tot", b=True),
    r2("Contract price", PRICE46),
    r2("Expected loss on the contract", LOSS46, b=True),
    f"Stage = 1,34,00,000 ÷ 1,67,50,000 = {int(STAGE46 * 100)}%",
    f"Revenue = 80% × 1,50,00,000 = Rs. {ind(REV46)}",
    r2("Revenue recognised", REV46),
    r2("Less: Cost of the year", TODATE46),
    r2("Loss on work done", WORKLOSS46),
    r2("Provision for foreseeable loss", PROV46),
    r2("Total loss to Profit and Loss", WORKLOSS46 + PROV46, a="tot", b=True),
    dict(t=f"Ans: Loss Rs. {ind(LOSS46)}, incl. provision Rs. {ind(-PROV46)}", a="box", b=True),
]
S2 = [
    (None, None, "The ten-mark question from your December 2025 paper. Yodha Limited took a contract for one crore fifty lakhs. Costs this year are given, with two lakh of labour still unpaid, and thirty-three lakh fifty thousand more is needed to finish. Find the profit or loss for the year, and any provision for a foreseeable loss.",
     "Q46 Yodha Ltd: price 1,50,00,000; costs this year; further cost 33,50,000.", None),
    (0, 6, "First, the cost incurred to date. Materials seventy-one lakhs, labour paid thirty-six lakhs, plus the outstanding labour of two lakhs, because it belongs to this year's work. Plant hire ten lakhs, other costs fifteen lakhs. Total: one crore thirty-four lakhs.",
     "Cost to date = 1,34,00,000 (include outstanding labour).", (6, 6)),
    (7, 8, "Add the further cost of thirty-three lakh fifty thousand: the total estimated cost is one crore sixty-seven lakh fifty thousand.",
     "Total estimated cost = 1,67,50,000.", (8, 8)),
    (9, 10, "Compare with the price of one crore fifty lakhs. The contract will cost seventeen lakh fifty thousand more than it brings in. This is a loss-making contract.",
     "Expected loss = 17,50,000.", (10, 10)),
    (11, 12, "Stage of completion: one crore thirty-four lakhs by one crore sixty-seven lakh fifty thousand, eighty percent. Revenue for the year: eighty percent of the price, one crore twenty lakhs.",
     "Stage 80%; revenue 1,20,00,000.", (11, 12)),
    (13, 15, "Revenue one crore twenty lakhs, less this year's cost one crore thirty-four lakhs: a loss of fourteen lakhs on the work done so far.",
     "Loss on work done = 14,00,000.", (15, 15)),
    (16, 17, "But the whole contract will lose seventeen lakh fifty thousand. AS 7 says: recognise the entire expected loss now. So make a provision for the remaining three lakh fifty thousand. Total loss for the year: seventeen lakh fifty thousand.",
     "Provision 3,50,000; total loss 17,50,000.", (16, 17)),
    (18, 18, "Box the answer.", "Ans: loss 17,50,000.", (18, 18)),
]

L3 = [
    r2("Item", "Revenue (Rs.)", b=True),
    *[r2(l, a) for l, a in R30],
    r2("Total revenue for 2021-22", TOT30, a="tot", b=True),
    dict(t=f"Ans: Revenue to recognise = Rs. {ind(TOT30)}", a="box", b=True),
]
S3 = [
    (None, None, "The five-mark revenue question from your December 2025 paper. Meghana Limited has four items. For each, decide how much is revenue for the year.",
     "Q30 Meghana Ltd: four items, revenue under AS 9.", None),
    (0, 1, "Item one. Goods sold on twenty March, but delivered in April because the buyer asked for it. The sale is complete; only the delivery waits for him. Revenue: sixty thousand.",
     "(i) Delayed at the buyer's request: still revenue.", (1, 1)),
    (2, 2, "Item two. Goods sent on consignment are not sold until the agent sells them. Twenty percent are still unsold, so only eighty percent of one lakh fifty thousand: one lakh twenty thousand.",
     "(ii) Consignment: only what was sold, 80%.", (2, 2)),
    (3, 3, "Item three. Goods sent on approval: seventy-five percent were approved. For the rest, the three-month approval period ended on one March with no reply, so they count as sold too. All one lakh twenty thousand.",
     "(iii) Approval period over: all sold.", (3, 3)),
    (4, 4, "Item four. Cash sales of seven lakh eighty thousand, less five percent trade discount. Revenue is shown after trade discount: seven lakh forty-one thousand.",
     "(iv) Net of trade discount: 7,41,000.", (4, 4)),
    (5, 6, "Add them: ten lakh forty-one thousand rupees of revenue. Box it.", "Total = 10,41,000.", (5, 6)),
]

LESSONS = [dict(n=6, id="as-construction", file="accounting-standards-6-construction-and-revenue",
                title="Accounting Standards · Construction Contracts (AS 7) and Revenue (AS 9)",
                map=["Idea", "AS 7", "Yodha Ltd", "AS 9", "Mistakes"],
                lang="en-IN", pace=0.9, slides=[
 dict(kind="scene", title="Contracts and revenue: 10 and 5 marks", section="Idea", theme="sky", els=[
   dict(id="hd", kind="head", t="Construction Contracts · Revenue", x=640, y=80, size=48),
   dict(id="c1", kind="card", title="AS 7 · 10 marks · Dec 2025", body="Yodha Ltd · a contract that<br>will make a loss", x=420, y=250, w=380, color=RED),
   dict(id="c2", kind="card", title="AS 9 · 5 marks · Dec 2025", body="Meghana Ltd · how much<br>revenue to recognise", x=860, y=250, w=380, color=BLUE),
   dict(id="t1", kind="text", t="Fifteen marks, two simple ideas.", x=640, y=430, w=900, size=30, color=GREEN),
  ], beats=[
   dict(do=[("in", "hd", "zoom")],
        say="Hello friends! The last video of this series: construction contracts, AS 7, and revenue, AS 9.",
        en="Video 6: AS 7 and AS 9."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop")],
        say="Your December 2025 paper asked a ten-mark contract problem, Yodha Limited, and a five-mark revenue problem, Meghana Limited.",
        en="Dec 2025: Yodha Ltd (10) and Meghana Ltd (5)."),
   dict(do=[("in", "t1", "up"), ("key", "Two simple ideas")],
        say="Fifteen marks, from two simple ideas. Let's go.", en="Two simple ideas."),
  ]),
 dict(kind="points", title="AS 7: percentage of completion", section="AS 7", lines=[
   "🔑 **Stage of completion** = cost to date ÷ total estimated cost",
   "• Revenue = stage × contract price",
   "• Profit = revenue − cost to date",
   "• Expected **loss**? Recognise the **whole** loss at once",
   "• Progress billings and cash received do not change revenue"],
  beats=[
   dict(show=0, say="AS 7 measures how much of the job is done: cost to date divided by total estimated cost.", en="Stage = cost to date ÷ total cost."),
   dict(show=[1, 2], say="Revenue is that stage times the contract price, and profit is revenue minus the cost to date.", en="Revenue = stage × price."),
   dict(show=3, say="But if the contract will make a loss, AS 7 is strict: recognise the whole expected loss immediately.", en="Expected loss: all of it, now."),
   dict(show=4, say="And bills or cash received do not change revenue.", en="Billings and cash: no effect."),
  ]),
 worked("Q54 · revenue, expense and profit (10 marks)", "AS 7",
        qcard("Q54", "Contract price 100 lakhs. Cost to date 48 lakhs; further cost 32 lakhs. Progress billings 55 lakhs; cash received 50 lakhs.",
              "Predicted question · 10 marks", GREEN),
        sheet(L1, "Answer sheet · Q54"), "", S1),
 quiz("Pause and think", "Yodha Ltd", "Contract price 150 lakhs.<br>Total estimated cost 167.5 lakhs.<br>Profit or loss? When is it recognised?",
      "Loss of 17.5 lakhs, all of it now", "Before the ten-mark problem, think about this. Pause.", "Pause: profit or loss?",
      "A loss of seventeen and a half lakhs, and AS 7 makes us recognise all of it this year.", "Answer: loss 17.5 lakhs, now."),
 worked("Yodha Ltd · loss-making contract (Dec 2025, 10 marks)", "Yodha Ltd",
        qcard("Q46 · Yodha Ltd", "Contract 1,50,00,000. Materials 71 lakhs; labour paid 36 lakhs (+2 lakhs outstanding); plant hire 10 lakhs; other 15 lakhs. Further cost 33,50,000.",
              "December 2025 paper · 10 marks", RED),
        sheet(L2, "Answer sheet · Yodha Ltd"), "", S2),
 dict(kind="points", title="AS 9: when is it revenue?", section="AS 9", lines=[
   "🔑 Revenue when the **risks and rewards** pass to the buyer",
   "• Delivery delayed at the **buyer's request**: still a sale",
   "• Consignment: only the goods **sold by the consignee**",
   "• Sale on approval: when approved, or when the time limit ends",
   "• Show revenue **net of trade discount**"],
  beats=[
   dict(show=0, say="AS 9: a sale is revenue when the risks and rewards of the goods pass to the buyer.", en="Risks and rewards pass → revenue."),
   dict(show=[1, 2], say="If delivery waits only because the buyer asked, it is still a sale. Goods on consignment become revenue only when the agent sells them.",
        en="Buyer's request: sale. Consignment: when sold."),
   dict(show=[3, 4], say="Goods on approval are sold when approved, or when the approval time runs out. And revenue is always shown after trade discount.",
        en="Approval or time limit; net of trade discount."),
  ]),
 worked("Meghana Ltd · revenue (Dec 2025, 5 marks)", "AS 9",
        qcard("Q30 · Meghana Ltd", "(i) Sold 60,000, delivered later at the buyer's request. (ii) Consignment 1,50,000, 20% unsold. (iii) On approval 1,20,000. (iv) Cash sales 7,80,000, 5% trade discount.",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L3, "Answer sheet · Meghana Ltd"), "", S3),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Leaving **outstanding labour** out of the cost to date",
   "✗ Recognising only part of an expected loss",
   "✗ Using progress billings as revenue",
   "✗ Counting unsold consignment goods as sales",
   "✓ A reason for every item, then the total"],
  beats=[
   dict(show=0, say="Mistakes to avoid. Outstanding labour belongs to this year's cost.", en="Include outstanding labour."),
   dict(show=1, say="An expected loss is recognised in full, at once.", en="The whole loss, now."),
   dict(show=[2, 3], say="Billings are not revenue, and unsold consignment goods are not sales.", en="Billings and unsold goods: not revenue."),
   dict(show=4, say="And give a reason for every item. That completes all six Accounting Standards problem videos. All the best for your exam!",
        en="A reason for every item. All the best!"),
  ]),
])]
