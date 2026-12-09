# Accounting Standards, problem video 4 (his rules, 9 Dec 2026; previous year paper Q.P. 54323 only): Q11 Mr Jagan,
# investment in TELCO shares with a bonus issue, under AS 13 (10 marks). Every figure asserted against the solved
# answer sheet (accounting-standards-predicted-questions Q43). The ledger is written side by side: the debit side's
# columns, then the credit side's columns.
from fractions import Fraction as Fr
from plays.bs_common import (BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, col, sheet_el, worked, quiz)
from plays.as_common import welcome, rules, qcard, mistakes, revision

N, FACE, PRICE = 1_000, 100, 120
GROSS = N * PRICE
BROK = GROSS * 2 // 100
STAMP = GROSS * Fr(50, 100) / 100            # 50 paise per Rs. 100
COST = GROSS + BROK + STAMP
BONUS = N // 2
AVG = COST / (N + BONUS)
SALE = BONUS * 90
NET = SALE - SALE * 2 // 100
CSOLD = BONUS * AVG
PROFIT = NET - CSOLD
CLOSE_COST, CLOSE_MV = (N + BONUS - BONUS) * AVG, (N + BONUS - BONUS) * 90
assert (GROSS, BROK, STAMP, COST) == (1_20_000, 2_400, 600, 1_23_000)
assert (BONUS, AVG, NET, CSOLD, PROFIT) == (500, 82, 44_100, 41_000, 3_100)
assert (CLOSE_COST, CLOSE_MV, min(CLOSE_COST, CLOSE_MV)) == (82_000, 90_000, 82_000)
DR = (1_00_000 + 50_000, COST + PROFIT)
CR = (50_000 + 1_00_000, NET + CLOSE_COST)
assert DR == CR == (1_50_000, 1_26_100)                              # both sides agree (= the answer sheet)
assert 2_000 // 2 == 1_000                                           # the quick check: 1:2 bonus on 2,000 shares
assert Fr(60_000, 1_000 + 500) == 40                                 # the pause-and-try: average cost after a bonus
assert 500 * 200 * 101 // 100 == 1_01_000 and 9_500 - 100 * 82 == 1_300   # two more pause-and-try questions
assert min(82_000, 78_000) == 78_000 and 1_26_100 - 44_100 == 82_000        # and two in the revision

COL6 = "1.35fr .8fr .8fr 1.35fr .8fr .8fr"
LED = lambda cells, **kw: dict(t=" ¦ ".join(cells), cols=COL6, **kw)
L11 = [
    dict(t="W.N. 1: Cost of 1,000 shares bought on 1.4.2021", b=True, a="u"),
    dict(t="Particulars ¦ Rs.", b=True),
    dict(t="Price: 1,000 × Rs. 120 ¦ 1,20,000"),
    dict(t="Brokerage: 2% of 1,20,000 ¦ 2,400"),
    dict(t="Stamps: 50 paise per Rs. 100 of 1,20,000 ¦ 600"),
    dict(t="Total cost ¦ 1,23,000", b=True, a="tot"),
    dict(t="W.N. 2: Bonus shares and average cost", b=True, a="u"),
    "Bonus 1:2 → 1,000 × 1/2 = 500 shares, at nil cost; now 1,500 shares",
    "Average cost = 1,23,000 / 1,500 = Rs. 82 a share",
    dict(t="W.N. 3: Sale of the 500 bonus shares on 31.3.2022", b=True, a="u"),
    "Sale 500 × Rs. 90 = 45,000; less brokerage 2% (900) = Rs. 44,100",
    "Cost of shares sold = 500 × 82 = 41,000 → profit = Rs. 3,100",
    dict(t="W.N. 4: Value of the 1,000 shares left", b=True, a="u"),
    "Cost 1,000 × 82 = 82,000; market 1,000 × 90 = 90,000 → lower = Rs. 82,000",
    dict(t="Investment in equity shares of TELCO Ltd. Account", b=True, a="c"),
    LED(["Dr", "Nominal", "Cost", "Cr", "Nominal", "Cost"], b=True),
    LED(["To Bank (1.4.21)", "1,00,000", "1,23,000", "By Bank (sale)", "50,000", "44,100"]),
    LED(["To Bonus shares", "50,000", "—", "By Balance c/d", "1,00,000", "82,000"]),
    LED(["To Profit & loss", "—", "3,100", "", "", ""]),
    LED(["", "1,50,000", "1,26,100", "", "1,50,000", "1,26,100"], b=True, a="tot"),
    dict(t="Ans: Balance b/d on 1.4.2022: 1,000 shares, cost Rs. 82,000", b=True, a="box"),
]
S11 = [
    (None, None, "Here is question eleven. On first April twenty twenty-one, Mr Jagan buys one thousand equity shares of TELCO Limited, face value one hundred, at one hundred twenty each. The broker charges two percent, and stamps cost fifty paise for every hundred rupees. On thirty-first January, a bonus of one for two is declared. Before the record date the shares were quoted at one seventy-five, and after it at ninety. On thirty-first March he sells the bonus shares at ninety, less two percent brokerage. He holds them as current assets, at cost or market value, whichever is lower. Show the investment account.",
     "Q11 Mr Jagan: 1,000 TELCO shares at 120; bonus 1:2; sells the bonus shares at 90.", {}),
    (0, 0, "We will make four working notes first, then the account. Working note one: the cost of the shares.", "W.N. 1: the cost of the shares.", dict(zoom=True)),
    col(1, 5, 0, "Column one: price, brokerage, stamps, and the total cost.", "Column 1: what makes up the cost."),
    col(1, 2, 1, "Column two. The price: one thousand shares into one hundred twenty, one lakh twenty thousand.", "1,000 × 120 = 1,20,000."),
    col(3, 3, 1, "Brokerage: two percent of one lakh twenty thousand, two thousand four hundred. It is part of the cost, because we paid it to get the shares.",
        "Brokerage 2% = 2,400: part of the cost.", mark=True),
    col(4, 4, 1, "Stamps: fifty paise for every hundred rupees. One lakh twenty thousand has one thousand two hundred hundreds. Into fifty paise: six hundred rupees.",
        "Stamps: 1,200 × 0.50 = 600.", mark=True),
    col(5, 5, 1, "Total cost: one lakh twenty-three thousand.", "Total cost = 1,23,000.", mark=True),
    (6, 7, "Working note two, the bonus. One for two means one free share for every two held. One thousand shares bring five hundred bonus shares. They are free, so their cost is nil. Now he holds one thousand five hundred shares, for the same one lakh twenty-three thousand.",
     "Bonus 1:2 → 500 free shares; 1,500 shares in all.", dict(zoom=True, mark=(7, 7))),
    (8, 8, "So the average cost falls. One lakh twenty-three thousand by one thousand five hundred: eighty-two rupees a share. We need this to find the profit on the sale.",
     "Average cost = 82 a share.", dict(zoom=True, mark=True)),
    (9, 10, "Working note three, the sale. Five hundred bonus shares at ninety: forty-five thousand. The broker takes two percent, nine hundred. So he receives forty-four thousand one hundred.",
     "Net sale = 45,000 − 900 = 44,100.", dict(zoom=True, mark=(10, 10))),
    (11, 11, "What did those five hundred shares cost? Five hundred into the average cost of eighty-two: forty-one thousand. Forty-four thousand one hundred minus forty-one thousand: a profit of three thousand one hundred.",
     "Cost sold 41,000 → profit 3,100.", dict(zoom=True, mark=True)),
    (12, 13, "Working note four, the shares left. One thousand shares, at eighty-two, cost eighty-two thousand. Their market value at ninety is ninety thousand. Current investments are shown at the lower of the two: eighty-two thousand. And the one seventy-five? That was the price before the bonus. After the bonus the price is ninety, so one seventy-five is not used.",
     "Lower of cost 82,000 and market 90,000 = 82,000.", dict(zoom=True, mark=(13, 13))),
    (14, 14, "Now the investment account. It has two money columns on each side: nominal, the face value of the shares, and cost, the actual rupees.",
     "The account: nominal and cost columns.", dict(zoom=True, z=1.2, zx=800)),
    col(15, 19, 0, "Debit side first. Column one, the particulars: to bank, to bonus shares, to profit and loss.", "Debit: the particulars.", zx=800, z=1.2),
    col(15, 19, 1, "The nominal column. One thousand shares of one hundred: one lakh. The five hundred bonus shares: fifty thousand. Total nominal: one lakh fifty thousand.",
        "Debit nominal: 1,00,000 + 50,000.", zx=800, z=1.2),
    col(15, 19, 2, "The cost column. The cost from working note one, one lakh twenty-three thousand. Bonus shares, nil. And the profit on sale, three thousand one hundred, is added here. Total: one lakh twenty-six thousand one hundred.",
        "Debit cost: 1,23,000 + 3,100 = 1,26,100.", zx=800, z=1.2),
    col(15, 19, 3, "Now the credit side. Particulars: by bank, for the sale, and by balance carried down.", "Credit: the particulars.", zx=800, z=1.2),
    col(15, 19, 4, "Nominal: the five hundred shares sold, fifty thousand. The one thousand left, one lakh. Total, one lakh fifty thousand: the same as the debit side.",
        "Credit nominal: 50,000 + 1,00,000.", zx=800, z=1.2),
    col(15, 19, 5, "Cost: the net sale proceeds, forty-four thousand one hundred. The balance at the lower value, eighty-two thousand. Total, one lakh twenty-six thousand one hundred. Both sides agree!",
        "Credit cost: 44,100 + 82,000 = 1,26,100 ✓.", zx=800, z=1.2, mark=(19, 19)),
    (20, 20, "Write the balance brought down on first April twenty twenty-two: one thousand shares, at a cost of eighty-two thousand. Box it. Ten marks.",
     "Balance b/d: 1,000 shares, Rs. 82,000.", dict(zoom=True, zx=800, ding=True, mark=True)),
]

SLIDES = [
    welcome([("Q11 · AS 13", "Investment in TELCO shares<br>with a bonus issue")],
            [("Today we solve one big problem from your previous year question paper, Q P five four three two three. Question eleven, ten marks: Mr Jagan's investment in TELCO shares, with a bonus issue, under AS 13, investments.",
              "Today: Q11 Mr Jagan's TELCO shares (AS 13)."),
             ("We make four short working notes and then the investment account. I will explain every figure, so you can write it the same way in the exam. Let's start.",
              "Four working notes, then the account.")],
            "Q11: 10 marks"),
    rules("AS 13: the rules for this problem", "The rules", [
        ("Cost", "price + brokerage<br>+ stamps"),
        ("Bonus shares", "no cost: the average<br>cost per share falls"),
        ("Current investment", "carried at the lower of<br>cost and market value"),
        ("Ex-bonus price", "after the record date;<br>the cum-bonus price is not used")],
        [("Four rules from AS 13. One: the cost of an investment includes the price and every charge to buy it, like brokerage and stamp duty.", "Cost = price + brokerage + stamps."),
         ("Two: bonus shares cost nothing. So the same total cost is now spread over more shares, and the average cost per share falls.", "Bonus: nil cost; average cost falls."),
         ("Three: a current investment is shown at the lower of cost and market value.", "Current: lower of cost and market."),
         ("Four: after a bonus, the share price falls. Use the price after the record date, called the ex-bonus price.", "Use the ex-bonus price."),
         ("That's all we need. Now the problem.", "Now the problem.")]),
    dict(kind="scene", title="What is a bonus issue?", section="The rules", theme="sky", els=[
        dict(id="a", kind="card", title="Before", body="1,000 shares<br>total cost Rs. 1,23,000", x=235, y=170, w=360, color=BLUE),
        dict(id="b", kind="card", title="Bonus 1:2", body="+ 500 free shares<br>no money paid", x=640, y=170, w=290, color=GOLD),
        dict(id="c", kind="card", title="After", body="1,500 shares<br>total cost still Rs. 1,23,000", x=1045, y=170, w=360, color=GREEN),
        dict(id="t", kind="text", t="Same cost, more shares → lower cost per share", x=640, y=400, w=1100, size=32, color=RED)],
     beats=[dict(do=[("in", "a", "left")], say="What is a bonus issue? A company gives free shares to its shareholders out of its reserves. Mr Jagan has one thousand shares that cost one lakh twenty-three thousand.", en="Bonus: free shares from reserves."),
            dict(do=[("in", "b", "pop"), ("arrow", "a", "b")], say="A bonus of one for two gives him five hundred free shares. He pays nothing for them.", en="1:2 → 500 free shares."),
            dict(do=[("in", "c", "right"), ("arrow", "b", "c")], say="So now he has one thousand five hundred shares, but his total cost is still one lakh twenty-three thousand.", en="1,500 shares, same cost."),
            dict(do=[("in", "t", "up"), ("pulse", "t")], say="Same cost, more shares. That's why the cost of one share falls, and why the market price also falls after the bonus.", en="Cost per share falls.")]),
    dict(kind="scene", title="Cum-bonus and ex-bonus prices", section="The rules", theme="gold", els=[
        dict(id="a", kind="card", title="Cum-bonus: Rs. 175", body="before the record date<br>the buyer will also get<br>the bonus shares", x=400, y=190, w=430, color=BLUE),
        dict(id="b", kind="card", title="Ex-bonus: Rs. 90", body="after the record date<br>the bonus is already given<br>use this price", x=880, y=190, w=430, color=GREEN),
        dict(id="t", kind="text", t="At the year end the shares are ex-bonus → market value Rs. 90", x=640, y=420, w=1150, size=28, color=RED)],
     beats=[dict(do=[("in", "a", "left")], say="The question gives two prices, one seventy-five and ninety. Which one do we use? Before the record date, a buyer of the share also gets the bonus shares. So the price is high: one seventy-five. This is called the cum-bonus price.", en="Cum-bonus 175: the buyer also gets the bonus."),
            dict(do=[("in", "b", "right")], say="After the record date, the bonus has already been given away, so the price drops: ninety. This is the ex-bonus price.", en="Ex-bonus 90: after the record date."),
            dict(do=[("in", "t", "up"), ("pulse", "t")], say="On thirty-first March the bonus is long over. So the market value is ninety, and one seventy-five is not used at all.", en="Use 90 at the year end.")]),
    dict(kind="scene", title="Why two columns: nominal and cost", section="The rules", theme="gold", els=[
        dict(id="a", kind="card", title="Nominal", body="face value of the shares<br>1,000 × Rs. 100 = 1,00,000<br>counts the shares", x=400, y=190, w=440, color=BLUE),
        dict(id="b", kind="card", title="Cost", body="the rupees actually paid<br>Rs. 1,23,000<br>gives the profit and the balance", x=880, y=190, w=440, color=GREEN)],
     beats=[dict(do=[("in", "a", "left")], say="The investment account has two money columns on each side. The nominal column shows the face value of the shares. One thousand shares of one hundred: one lakh. It simply keeps count of the shares.", en="Nominal: face value; counts the shares."),
            dict(do=[("in", "b", "right")], say="The cost column shows the rupees actually paid or received. This is the column that gives the profit on sale and the closing balance. Bonus shares go in the nominal column, but nothing in the cost column.", en="Cost: the real rupees; bonus = nominal only.")]),
    worked("Q11 · Mr Jagan: investment account (AS 13)", "Q11 Investment",
           qcard("Q11 · Mr Jagan", "1,000 TELCO shares (Rs. 100) at 120; brokerage 2%; stamps 50 paise per 100. Bonus 1:2 on 31.1.22 (175 cum, 90 ex). Bonus shares sold at 90 less 2%. Lower of cost and market.", BLUE, 10),
           sheet_el(L11, "Answer sheet · Q11 (Q.P. 54323)", x=800, w=900, size=18), S11),
    quiz("Pause and try", "Q11 Investment", "500 shares bought at Rs. 200 each<br>brokerage 1%.<br>Cost of the investment?", "1,00,000 + 1,000 = Rs. 1,01,000",
         "Pause and try. Five hundred shares at two hundred each, and the broker charges one percent. What is the cost of the investment?",
         "Pause: cost?", "Five hundred into two hundred is one lakh. One percent brokerage, one thousand. Cost: one lakh one thousand.", "Rs. 1,01,000."),
    quiz("Pause and try", "Q11 Investment", "100 shares sold; net proceeds Rs. 9,500<br>average cost Rs. 82 a share.<br>Profit on sale?", "9,500 − 8,200 = Rs. 1,300",
         "And one on the sale. One hundred shares sold for nine thousand five hundred, net. The average cost is eighty-two. Pause: what is the profit?",
         "Pause: profit on sale?", "Cost of the shares sold is one hundred into eighty-two, eight thousand two hundred. Profit: one thousand three hundred.", "Rs. 1,300."),
    quiz("Pause and try", "Q11 Investment", "1,000 shares cost Rs. 60,000.<br>Bonus 1:2 is received.<br>Average cost per share?", "60,000 / 1,500 = Rs. 40",
         "Pause and try. One thousand shares cost sixty thousand, and a bonus of one for two comes in. What is the average cost per share now?",
         "Pause: average cost?", "One thousand five hundred shares for sixty thousand: forty rupees each.", "Rs. 40 a share."),
    quiz("Pause and try", "Revision", "Closing shares: cost Rs. 82,000<br>market value Rs. 78,000.<br>Value in the books?", "Lower of the two = Rs. 78,000",
         "What if the market fell? The shares left cost eighty-two thousand, but their market value is only seventy-eight thousand. Pause: at what value do we carry them?",
         "Pause: value in the books?", "Seventy-eight thousand: the lower of cost and market. Here the market is lower, so the market value is used.", "Rs. 78,000."),
    quiz("Pause and try", "Revision", "Debit side cost total Rs. 1,26,100.<br>By Bank (sale) Rs. 44,100.<br>Balance c/d at cost?", "1,26,100 − 44,100 = Rs. 82,000",
         "And a check you can use in the exam. The debit cost column totals one lakh twenty-six thousand one hundred, and the sale brought forty-four thousand one hundred. Pause: what must the balance carried down be?",
         "Pause: balance c/d?", "Eighty-two thousand, exactly our working note four. When both agree, your account is right.", "Rs. 82,000."),
    quiz("Quick check", "Revision", "2,000 shares held; bonus declared 1:2.<br>How many bonus shares?", "2,000 × 1/2 = 1,000 shares",
         "Quick check. He holds two thousand shares, and a bonus of one for two is declared. Pause: how many bonus shares?",
         "Quick check: bonus shares?", "One for every two: one thousand bonus shares.", "1,000 shares."),
    mistakes([
        "✗ Leaving **brokerage** and **stamps** out of the cost",
        "✗ Giving bonus shares a **cost** → they come at **nil cost**",
        "✗ Profit on sale with the **old** cost (123) → use the **average** cost (82)",
        "✗ Valuing the closing shares at **175** (cum-bonus) → **ex-bonus 90**, then the lower of cost and market",
        "✗ One money column → **nominal and cost** columns on both sides",
        "✓ Check: both sides total the same (**1,50,000** nominal · **1,26,100** cost)"],
        [("The mistakes that lose marks. One: leaving brokerage and stamps out of the cost.", "Brokerage and stamps are cost."),
         ("Two: bonus shares come at nil cost.", "Bonus: nil cost."),
         ("Three: the profit on sale uses the average cost after the bonus, eighty-two.", "Use the average cost."),
         ("Four: the one seventy-five is the price before the bonus. Use ninety, and take the lower of cost and market.", "Ex-bonus price; lower of cost and market."),
         ("Five: the account needs both nominal and cost columns.", "Nominal and cost columns."),
         ("And always check that both sides total the same.", "Both sides must agree.")]),
    revision([("W.N.", "cost 1,23,000 · bonus 500 at nil<br>average **82** · profit **3,100**"),
              ("Account", "Dr 1,50,000 / 1,26,100<br>Cr 1,50,000 / 1,26,100 · balance **82,000**")],
             "Let's revise. Cost one lakh twenty-three thousand. Five hundred bonus shares at nil cost, so the average cost is eighty-two. The sale gives a profit of three thousand one hundred. The one thousand shares left are carried at eighty-two thousand, the lower of cost and market. Both sides of the account total one lakh fifty thousand nominal and one lakh twenty-six thousand one hundred cost.",
             "Average 82 · profit 3,100 · balance 82,000.",
             "Next video", "Borrowing costs (AS 16): Q12, First Ltd",
             "Ten marks done. In the next video: borrowing costs under AS 16, question twelve, First Limited. If this helped, subscribe. Thank you, and all the best!",
             "Next: Q12 borrowing costs. All the best!"),
]
LESSONS = [dict(n=4, id="as-pyq-4", file="accounting-standards-4-investments",
                title="Accounting Standards · Investments (AS 13)", map=["Welcome", "The rules", "Q11 Investment", "Revision"], **VOICE, slides=SLIDES)]
