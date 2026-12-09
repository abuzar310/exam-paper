# Accounting Standards, problem video 3 (his rules, 9 Dec 2026; previous year paper Q.P. 54323 only): Q9 Meghana Ltd,
# revenue under AS 9 (5 marks); Q14 Yodha Ltd, a loss-making construction contract under AS 7 (10 marks). Every figure
# asserted against the solved answer sheet (accounting-standards-predicted-questions Q30, Q46).
from fractions import Fraction as Fr
from plays.bs_common import (BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, col, sheet_el, worked, quiz)
from plays.as_common import welcome, rules, qcard, mistakes, revision

# ---------------------------------------------------------------- Q9 Meghana Ltd
R1 = 60_000
R2 = 1_50_000 * 80 // 100
R3 = 1_20_000 * 75 // 100 + 1_20_000 * 25 // 100      # approved 90,000 + period over 30,000
R4 = 7_80_000 - 7_80_000 * 5 // 100
assert (R2, R3, R4) == (1_20_000, 1_20_000, 7_41_000) and R1 + R2 + R3 + R4 == 10_41_000   # = the answer sheet
# the approval period: 1.12.2021 + 3 months = 1.3.2022, before the year end 31.3.2022
# ---------------------------------------------------------------- Q14 Yodha Ltd
PRICE = 1_50_00_000
COSTS = [71_00_000, 36_00_000, 2_00_000, 10_00_000, 15_00_000]
TODO = sum(COSTS)
FURTHER = 33_50_000
TOTAL = TODO + FURTHER
LOSS = TOTAL - PRICE
STAGE = Fr(TODO, TOTAL)
REV = PRICE * STAGE
DONE_LOSS = REV - TODO
PROV = LOSS + DONE_LOSS
assert (TODO, TOTAL, LOSS, STAGE, REV) == (1_34_00_000, 1_67_50_000, 17_50_000, Fr(4, 5), 1_20_00_000)
assert DONE_LOSS == -14_00_000 and PROV == 3_50_000                 # = the answer sheet
assert 6_00_000 * 50 // 100 == 3_00_000                              # the quick check
assert 2_00_000 - 2_00_000 * 10 // 100 == 1_80_000 and 5 - 3 == 2   # the two pause-and-try questions

L9 = [
    "(i) Sold 20.3.2022; delivered 10.4.2022 at the buyer's request",
    "→ sale complete, delay is the buyer's choice: revenue Rs. 60,000",
    "(ii) Consignment Rs. 1,50,000; 20% unsold with the consignee",
    "→ only goods the consignee sold: 80% × 1,50,000 = Rs. 1,20,000",
    "(iii) On approval Rs. 1,20,000; 75% approved (Rs. 90,000)",
    "→ 3 months ended 1.3.2022, no rejection: rest 30,000 also sold = 1,20,000",
    "(iv) Cash sales 7,80,000 less 5% trade discount (39,000)",
    "→ revenue net of trade discount = Rs. 7,41,000",
    dict(t="Revenue to recognise for 2021-22", b=True, a="c"),
    dict(t="Item ¦ Rs.", b=True),
    dict(t="(i) Sale, delivery delayed by the buyer ¦ 60,000"),
    dict(t="(ii) Consignment, 80% sold ¦ 1,20,000"),
    dict(t="(iii) Sale on approval ¦ 1,20,000"),
    dict(t="(iv) Cash sales less trade discount ¦ 7,41,000"),
    dict(t="Total revenue ¦ 10,41,000", b=True, a="tot"),
    dict(t="Ans: Revenue to recognise = Rs. 10,41,000", b=True, a="box"),
]
S9 = [
    (None, None, "Question nine, Meghana Limited. Four transactions, and the accountant asks: how much revenue should be recognised this year under AS 9? We must advise him, with reasons. The year ends on thirty-first March twenty twenty-two.",
     "Q9 Meghana Ltd: four items; year ends 31.3.2022.", {}),
    (0, 1, "Item one. Goods sold on twentieth March, but delivered on tenth April, because the buyer asked for late delivery. The sale is complete: the buyer has accepted the goods and the bill. Only the delivery waits, by his own choice. So sixty thousand is revenue this year.",
     "(i) Sale complete; delay by buyer → 60,000.", dict(zoom=True, mark=(1, 1))),
    (2, 3, "Item two. Goods of one lakh fifty thousand sent on consignment. Sending goods to a consignee is not a sale: they still belong to us. Revenue arises only when the consignee sells them. Twenty percent is still unsold, so eighty percent was sold. Eighty percent of one lakh fifty thousand: one lakh twenty thousand.",
     "(ii) Only goods sold by the consignee: 80% → 1,20,000.", dict(zoom=True, mark=(3, 3))),
    (4, 5, "Item three. Goods sent on approval on first December, with three months to decide. Seventy-five percent was approved: ninety thousand. For the rest, no answer came. Three months from first December ends on first March, before our year end. Silence after the period means the goods are treated as sold. So the whole one lakh twenty thousand is revenue.",
     "(iii) Period ended 1.3.2022 with no rejection → 1,20,000.", dict(zoom=True, mark=(5, 5))),
    (6, 7, "Item four. Cash sales of seven lakh eighty thousand, gross, with a trade discount of five percent. A trade discount is never revenue. Five percent of seven lakh eighty thousand is thirty-nine thousand. Revenue is seven lakh forty-one thousand.",
     "(iv) Net of trade discount: 7,80,000 − 39,000 = 7,41,000.", dict(zoom=True, mark=(7, 7))),
    (None, None, "Notice the pattern in all four items. We don't ask, has the cash come in? We ask, has the sale really happened? Item one, yes. Item two, only for the part the consignee sold. Item three, yes, because the time to reject is over. Item four, yes, but only the amount after trade discount.",
     "The question each time: has the sale really happened?", {}),
    (8, 8, "Now put it together in a small table.", "The summary table.", dict(zoom=True)),
    col(9, 14, 0, "Column one, the items: one, two, three, four, and the total.", "Column 1: the items."),
    col(9, 14, 1, "Column two, the revenue: sixty thousand, one lakh twenty thousand, one lakh twenty thousand, seven lakh forty-one thousand. Total: ten lakh forty-one thousand.",
        "Total revenue = 10,41,000.", mark=(14, 14)),
    (15, 15, "Box it. Revenue to recognise: ten lakh forty-one thousand rupees. Five marks.", "Rs. 10,41,000.", dict(zoom=True, ding=True, mark=True)),
]

L14 = [
    dict(t="Total estimated cost and expected loss", b=True, a="c"),
    dict(t="Particulars ¦ Rs.", b=True),
    dict(t="Materials used ¦ 71,00,000"),
    dict(t="Labour charges paid ¦ 36,00,000"),
    dict(t="Add: Labour outstanding on 31.3.2022 ¦ 2,00,000"),
    dict(t="Hire charges of plant ¦ 10,00,000"),
    dict(t="Other contract cost ¦ 15,00,000"),
    dict(t="Cost incurred to date ¦ 1,34,00,000", b=True, a="tot"),
    dict(t="Add: Estimated further cost ¦ 33,50,000"),
    dict(t="Total estimated cost ¦ 1,67,50,000", b=True, a="tot"),
    dict(t="Contract price ¦ 1,50,00,000"),
    dict(t="Expected loss (cost − price) ¦ 17,50,000", b=True, a="tot"),
    "Stage of completion = 1,34,00,000 / 1,67,50,000 = 80%",
    "Revenue for the year = 80% × 1,50,00,000 = Rs. 1,20,00,000",
    "Loss on work done = 1,20,00,000 − 1,34,00,000 = (14,00,000)",
    "Provision for foreseeable loss = 17,50,000 − 14,00,000 = 3,50,000",
    dict(t="Ans: Loss to P&L Rs. 17,50,000 = 14,00,000 + provision 3,50,000", b=True, a="box"),
]
S14 = [
    (None, None, "Question fourteen, ten marks. Yodha Limited signed a construction contract for one crore fifty lakh rupees. For the year, we are given the materials, labour paid, labour still outstanding, hire charges and other costs. And a further thirty-three lakh fifty thousand will be needed to finish the work. Find the profit or loss for the year, and any provision for a foreseeable loss.",
     "Q14 Yodha Ltd: contract price 1,50,00,000.", {}),
    (0, 0, "The plan: first find the total cost of the whole contract, and compare it with the price.", "Step 1: total estimated cost vs price.", dict(zoom=True)),
    (None, None, "A quick word on the big numbers. One crore is one hundred lakh. So one crore fifty lakh is one hundred fifty lakh, and one crore thirty-four lakh is one hundred thirty-four lakh. Thinking in lakhs makes every step easy.",
     "1 crore = 100 lakh: 1,50,00,000 = 150 lakh.", {}),
    col(1, 11, 0, "Column one, the particulars, top to bottom: the five costs, cost to date, the further cost, the total estimated cost, the contract price, and the expected loss.",
        "Column 1: the particulars."),
    col(1, 3, 1, "Column two. Materials used, seventy-one lakh. Labour paid, thirty-six lakh.", "71,00,000 · 36,00,000."),
    col(4, 4, 1, "Labour outstanding, two lakh. Why add it? The work was done this year, even though the wages are unpaid. A cost belongs to the year in which the work is done.",
        "Outstanding labour is a cost of this year.", mark=True),
    col(5, 7, 1, "Hire charges, ten lakh. Other costs, fifteen lakh. Cost incurred to date: one crore thirty-four lakh.", "Cost to date = 1,34,00,000.", mark=(7, 7)),
    col(8, 9, 1, "Add the further cost to finish, thirty-three lakh fifty thousand. Total estimated cost: one crore sixty-seven lakh fifty thousand.",
        "Total estimated cost = 1,67,50,000.", mark=(9, 9)),
    col(10, 11, 1, "But the contract price is only one crore fifty lakh. The cost is more than the price! Expected loss: seventeen lakh fifty thousand.",
        "Expected loss = 17,50,000.", mark=(11, 11)),
    (12, 12, "Now, how much of the work is done? AS 7 measures it by cost: cost to date by total estimated cost. One crore thirty-four lakh by one crore sixty-seven lakh fifty thousand is exactly eighty percent.",
     "Stage of completion = 80%.", dict(zoom=True, mark=True)),
    (None, None, "Check it in lakhs: eighty percent of one hundred sixty-seven and a half lakh is one hundred thirty-four lakh. That's exactly our cost to date, so the stage is right.",
     "Check: 80% × 167.5 lakh = 134 lakh ✓.", {}),
    (13, 14, "So revenue for the year is eighty percent of the price: one crore twenty lakh. The cost of the year is one crore thirty-four lakh. That is a loss of fourteen lakh on the work already done.",
     "Revenue 1,20,00,000 − cost 1,34,00,000 = loss 14,00,000.", dict(zoom=True, mark=(14, 14))),
    (15, 15, "Now listen carefully: this is the key rule of AS 7. When the whole contract is expected to make a loss, the entire loss is recognised at once, not little by little. The whole loss is seventeen lakh fifty thousand. Fourteen lakh is already in the accounts. So we make a provision for the remaining three lakh fifty thousand.",
     "Provision = 17,50,000 − 14,00,000 = 3,50,000.", dict(zoom=True, mark=True)),
    (16, 16, "Answer: the loss charged to profit and loss this year is seventeen lakh fifty thousand, made of fourteen lakh on the work done and a provision of three lakh fifty thousand. Box it. Ten marks.",
     "Loss to P&L = 17,50,000.", dict(zoom=True, ding=True, mark=True)),
]

SLIDES = [
    welcome([("Q9 · AS 9", "Revenue: Meghana Ltd"), ("Q14 · AS 7", "Construction contract: Yodha Ltd")],
            [("Today we solve two problems from your previous year question paper, Q P five four three two three. Question nine: how much revenue to recognise, under AS 9, for Meghana Limited. And question fourteen: a construction contract that makes a loss, under AS 7, for Yodha Limited.",
              "Today: Q9 revenue (AS 9) and Q14 contract (AS 7)."),
             ("Question nine is five marks, and question fourteen is ten marks. I will give the reason for every figure. Let's start.",
              "5 + 10 marks. A reason for every figure.")],
            "Q9: 5 marks · Q14: 10 marks"),
    rules("AS 9: when is it revenue?", "Q9 Revenue", [
        ("Sale of goods", "risks and rewards passed<br>to the buyer"),
        ("Consignment", "revenue only when<br>the consignee sells"),
        ("Sale on approval", "when approved, or when<br>the time to reject is over")],
        [("Before question nine, three rules from AS 9. A sale of goods is revenue when the risks and rewards of ownership have passed to the buyer, even if the delivery comes later.", "Sale: when risks and rewards pass."),
         ("Goods sent on consignment are not sold. They are revenue only when the consignee sells them.", "Consignment: when the consignee sells."),
         ("Goods sent on approval are revenue when the buyer approves, or when the time to reject them is over.", "On approval: approved, or the time is over."),
         ("And revenue is always shown after trade discount.", "Revenue is net of trade discount.")],
        bottom="Revenue is always net of trade discount"),
    worked("Q9 · Meghana Ltd: revenue (AS 9)", "Q9 Revenue",
           qcard("Q9 · Meghana Ltd", "(i) Sold 20.3.22, delivered 10.4.22. (ii) Consignment 1,50,000, 20% unsold. (iii) On approval 1,20,000, 75% approved, 3 months. (iv) Cash sales 7,80,000, 5% trade discount.", BLUE, 5),
           sheet_el(L9, "Answer sheet · Q9 (Q.P. 54323)", x=870, w=760, size=18), S9),
    quiz("Pause and try", "Q9 Revenue", "Goods of Rs. 2,00,000 sent on consignment.<br>30% still unsold at the year end.<br>Revenue?", "70% × 2,00,000 = Rs. 1,40,000",
         "Your turn. Goods of two lakh sent on consignment, thirty percent still unsold. Pause: how much is revenue?",
         "Pause: revenue?", "Seventy percent of two lakh: one lakh forty thousand. Only what the consignee sold.", "Rs. 1,40,000."),
    quiz("Pause and try", "Q9 Revenue", "Cash sales Rs. 2,00,000 (gross)<br>trade discount 10%.<br>Revenue?", "2,00,000 − 20,000 = Rs. 1,80,000",
         "One more on revenue. Cash sales of two lakh, gross, with a trade discount of ten percent. Pause: how much is revenue?",
         "Pause: revenue?", "Ten percent of two lakh is twenty thousand. Revenue: one lakh eighty thousand, after the trade discount.", "Rs. 1,80,000."),
    rules("AS 7: construction contracts", "Q14 Contract", [
        ("Stage of completion", "cost to date ÷<br>total estimated cost"),
        ("Revenue", "stage × contract price"),
        ("Expected loss", "recognised in full,<br>at once")],
        [("Question fourteen uses AS 7. A contract runs over years, so we recognise revenue as the work progresses. The stage of completion is cost to date divided by the total estimated cost.", "Stage = cost to date ÷ total cost."),
         ("Revenue for the year is that stage, multiplied by the contract price.", "Revenue = stage × price."),
         ("And the most important rule: if the total cost will be more than the price, the whole expected loss is recognised immediately.", "Expected loss: recognised at once."),
         ("Profit can wait, but a loss is never postponed. That's the prudence idea.", "Prudence: never postpone a loss.")],
        bottom="If total cost > contract price → recognise the whole expected loss now"),
    dict(kind="scene", title="Profit contract or loss contract?", section="Q14 Contract", theme="sky", els=[
        dict(id="a", kind="card", title="Price > total cost", body="a profit contract<br>recognise profit<br>by the stage of completion", x=400, y=190, w=430, color=GREEN),
        dict(id="b", kind="card", title="Total cost > price", body="a loss contract<br>recognise the WHOLE loss<br>at once", x=880, y=190, w=430, color=RED)],
     beats=[dict(do=[("in", "a", "left")], say="Every contract question starts with one comparison: the contract price against the total estimated cost. If the price is more, it is a profit contract, and profit is taken bit by bit, by the stage of completion.", en="Price > cost → profit by stages."),
            dict(do=[("in", "b", "right"), ("shake", "b")], say="If the total cost is more than the price, it is a loss contract. Then the whole loss goes to profit and loss at once. Yodha's contract is the second kind. Let's see.", en="Cost > price → the whole loss at once.")]),
    worked("Q14 · Yodha Ltd: loss-making contract (AS 7)", "Q14 Contract",
           qcard("Q14 · Yodha Ltd", "Price 1,50,00,000. Materials 71,00,000; labour paid 36,00,000 (+2,00,000 outstanding); hire 10,00,000; other 15,00,000. Further cost 33,50,000.", RED, 10),
           sheet_el(L14, "Answer sheet · Q14 (Q.P. 54323)", x=870, w=760, size=19), S14),
    quiz("Pause and try", "Q14 Contract", "Expected loss on the whole contract Rs. 5 lakhs<br>loss on the work done so far Rs. 3 lakhs.<br>Provision for foreseeable loss?", "5 − 3 = Rs. 2 lakhs",
         "Pause and try. The whole contract is expected to lose five lakhs, and the loss on the work done so far is three lakhs. What is the provision for the foreseeable loss?",
         "Pause: provision?", "Five minus three: two lakhs. The provision covers the part of the loss not yet in the accounts.", "Rs. 2 lakhs."),
    quiz("Quick check", "Revision", "Cost to date Rs. 6,00,000 · total estimated cost Rs. 12,00,000.<br>Stage of completion?", "6,00,000 / 12,00,000 = 50%",
         "Quick check. Cost to date six lakh, total estimated cost twelve lakh. Pause: what is the stage of completion?",
         "Quick check: stage of completion?", "Six by twelve: fifty percent. Easy!", "50%."),
    mistakes([
        "✗ Treating **consignment** goods sent as sales → only what the **consignee sold**",
        "✗ Waiting for approval after the **time is over** → treat it as **sold**",
        "✗ Showing revenue **before trade discount** → always **net**",
        "✗ Leaving out **outstanding labour** from the cost to date",
        "✗ Recognising only the loss on work done → the **whole expected loss** now",
        "✓ Write the **reason** for each item: AS 9 asks you to **advise with reasons**"],
        [("The mistakes that lose marks. One: goods sent on consignment are not sales. Only what the consignee sold.", "Consignment: only what is sold."),
         ("Two: once the approval period is over with no rejection, treat the goods as sold.", "Period over → sold."),
         ("Three: revenue is always net of trade discount.", "Net of trade discount."),
         ("Four: outstanding labour is part of the cost to date.", "Include outstanding labour."),
         ("Five: under AS 7, recognise the whole expected loss at once, with a provision for the rest.", "Whole loss now, with a provision."),
         ("And always write the reason for each item. The question says, advise with reasons.", "Give a reason for every item.")]),
    revision([("Q9 · Meghana Ltd", "60,000 + 1,20,000 + 1,20,000 + 7,41,000<br>= **10,41,000**"),
              ("Q14 · Yodha Ltd", "80% done · revenue 1,20,00,000<br>loss **17,50,000** (14,00,000 + 3,50,000)")],
             "Let's revise. Question nine: sixty thousand, one lakh twenty thousand, one lakh twenty thousand and seven lakh forty-one thousand, total ten lakh forty-one thousand. Question fourteen: eighty percent done, revenue one crore twenty lakh, loss of fourteen lakh plus a provision of three lakh fifty thousand: seventeen lakh fifty thousand.",
             "Q9 10,41,000 · Q14 loss 17,50,000.",
             "Next video", "Investments (AS 13): Q11, Mr Jagan",
             "Fifteen marks done. In the next video: investments under AS 13, question eleven, Mr Jagan's TELCO shares. If this helped, subscribe. Thank you, and all the best!",
             "Next: Q11 investments. All the best!"),
]
LESSONS = [dict(n=3, id="as-pyq-3", file="accounting-standards-3-revenue-construction-contracts",
                title="Accounting Standards · Revenue (AS 9) and Construction Contracts (AS 7)", map=["Welcome", "Q9 Revenue", "Q14 Contract", "Revision"], **VOICE, slides=SLIDES)]
