# Accounting Standards, problem video 1 of 6: Inventory (AS 2) and cost of PPE (AS 10) (his request, 5 Dec 2026).
# Problems from papers/accounting-standards-predicted-questions: Q26 [Dec 2025 Q5, 5 marks], Q37, Q33, Q32, Q34, Q47.
# Every figure is computed below and checked against the answer sheets.
from fractions import Fraction
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY


def sheet(lines, label, h=500):
    return dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=h, rh=33, size=20, lines=lines)


def r2(label, amt, **kw):
    return dict(t=f"{label} ¦ {amt if isinstance(amt, str) else ind(amt)}", **kw)


# ---------------------------------------------------------------- Q26 (Dec 2025, 5 marks): cost per kg on normal capacity
FOH26 = Fraction(2000000, 200000)
COST26 = 200 + 40 + 20 + FOH26
VAL26 = 4000 * COST26
assert (FOH26, COST26, VAL26) == (10, 270, 1080000)
# ---------------------------------------------------------------- Q37: the same type
FOH37 = Fraction(2400000, 300000)
COST37 = 150 + 50 + 30 + FOH37
VAL37 = 5000 * COST37
assert (FOH37, COST37, VAL37) == (8, 238, 1190000)
# ---------------------------------------------------------------- Q33: lower of cost and NRV
SE33 = 480000 * 5 // 100
NRV33 = 480000 - SE33
assert (SE33, NRV33, min(NRV33, 500000)) == (24000, 456000, 456000)
# ---------------------------------------------------------------- Q32 / Q34: cost of machinery under AS 10
IN32 = [("Purchase price", 2000000), ("Add: Non-refundable import duty", 200000), ("Add: Freight and handling", 80000),
        ("Add: Installation and site preparation", 120000)]
COST32 = sum(a for _, a in IN32)
assert COST32 == 2400000
COST34 = 2000000 + 200000 + 100000 + 150000 + 50000
assert COST34 == 2500000
# ---------------------------------------------------------------- Q47: components (Rs. crore)
DEP_BODY, DEP_ENG = Fraction(70, 20), Fraction(30, 5)
CA_BODY, CA_ENG = 70 - 5 * DEP_BODY, 30 - 5 * DEP_ENG
assert (DEP_BODY, DEP_ENG, CA_BODY, CA_ENG, CA_BODY + 45) == (Fraction(7, 2), 6, Fraction(105, 2), 0, Fraction(195, 2))

L1 = [
    dict(t="Working note: fixed overhead per kg", b=True, a="u"),
    "= Fixed production charges ÷ Normal capacity",
    dict(t=f"= 20,00,000 ÷ 2,00,000 kg = Rs. {FOH26} per kg", a="i"),
    dict(t="Statement of cost per kg of finished goods", b=True, a="c"),
    r2("Particulars", "Rs. per kg", b=True),
    r2("Material cost", 200),
    r2("Direct labour", 40),
    r2("Direct variable overhead", 20),
    r2("Fixed production overhead (W.N.)", int(FOH26)),
    r2("Cost of finished goods per kg", int(COST26), a="tot", b=True),
    f"Value of closing inventory = 4,000 kg × Rs. {COST26}",
    dict(t=f"= Rs. {ind(VAL26)}", a="i"),
    dict(t=f"Ans: Closing inventory = Rs. {ind(VAL26)}", a="box", b=True),
]
S1 = [
    (None, None, "Here is the five-mark question from your December 2025 paper. Material costs two hundred rupees a kg, direct labour forty, direct variable overhead twenty. Fixed production charges are twenty lakh rupees for the year, on a normal capacity of two lakh kg. Four thousand kg are in stock. Value the inventory.",
     "Dec 2025: material 200, labour 40, variable OH 20 per kg; fixed 20 lakh on 2 lakh kg.", None),
    (0, 2, "Start with a working note for the fixed overhead. AS 2 says: spread it over the normal capacity, not over whatever was actually produced. Twenty lakh divided by two lakh kg is ten rupees per kg.",
     "Fixed overhead = 20,00,000 ÷ 2,00,000 = Rs. 10 per kg.", (2, 2)),
    (3, 4, "Now the statement of cost per kg. Write the heading, and two columns: particulars, and rupees per kg.",
     "Statement of cost per kg.", None),
    (5, 7, "Material two hundred, direct labour forty, direct variable overhead twenty. All of these are costs of making the goods, so all of them go in.",
     "Material 200 + labour 40 + variable OH 20.", (5, 7)),
    (8, 9, "Add the fixed overhead of ten rupees from the working note. The cost of one kg of finished goods is two hundred and seventy rupees.",
     "Cost per kg = Rs. 270.", (9, 9)),
    (10, 12, "Last step, the value of the stock: four thousand kg into two hundred and seventy rupees is ten lakh eighty thousand rupees. Box the answer.",
     "4,000 × 270 = Rs. 10,80,000.", (12, 12)),
]

L2 = [
    f"Fixed overhead = 24,00,000 ÷ 3,00,000 kg = Rs. {FOH37} per kg",
    r2("Particulars", "Rs. per kg", b=True),
    r2("Material cost", 150),
    r2("Direct labour", 50),
    r2("Direct variable overhead", 30),
    r2("Fixed production overhead", int(FOH37)),
    r2("Cost per kg", int(COST37), a="tot", b=True),
    f"Value = 5,000 kg × Rs. {COST37} = Rs. {ind(VAL37)}",
    dict(t=f"Ans: Closing inventory = Rs. {ind(VAL37)}", a="box", b=True),
]
S2 = [
    (None, None, "Let's write it. Same steps, new numbers.", "Q37: the same steps.", None),
    (0, 0, "Fixed overhead: twenty-four lakh divided by three lakh kg, eight rupees per kg.", "Fixed OH = Rs. 8 per kg.", (0, 0)),
    (1, 6, "Material one hundred and fifty, labour fifty, variable overhead thirty, fixed overhead eight. Cost per kg, two hundred and thirty-eight rupees.",
     "150 + 50 + 30 + 8 = Rs. 238.", (6, 6)),
    (7, 8, "Five thousand kg into two hundred and thirty-eight: eleven lakh ninety thousand rupees.", "5,000 × 238 = Rs. 11,90,000.", (8, 8)),
]

L3 = [
    r2("Estimated selling price", 480000),
    r2("Less: Selling expenses (5% of 4,80,000)", SE33),
    r2("Net realisable value (NRV)", NRV33, a="tot", b=True),
    r2("Historical cost", 500000),
    f"Lower of cost ({ind(500000)}) and NRV ({ind(NRV33)}) = {ind(NRV33)}",
    dict(t=f"Ans: Inventory shown at Rs. {ind(NRV33)}", a="box", b=True),
]
S3 = [
    (None, None, "Now the second rule: lower of cost and net realisable value. The inventory cost five lakh rupees. Prices fell, and it can now be sold for four lakh eighty thousand, with selling expenses of five percent.",
     "Q33: cost 5,00,000; selling price 4,80,000; selling expenses 5%.", None),
    (0, 2, "Net realisable value is what you will really get: the selling price less the selling expenses. Five percent of four lakh eighty thousand is twenty-four thousand. So NRV is four lakh fifty-six thousand.",
     "NRV = 4,80,000 − 24,000 = 4,56,000.", (2, 2)),
    (3, 4, "Compare it with the cost of five lakh. NRV is lower, so we take NRV. AS 2 never lets inventory sit in the books above what it can fetch.",
     "Take the lower: NRV 4,56,000.", (4, 4)),
    (5, 5, "The inventory is shown at four lakh fifty-six thousand rupees.", "Ans: Rs. 4,56,000.", (5, 5)),
]

L4 = [
    r2("Particulars", "Rs.", b=True),
    *[r2(l, a) for l, a in IN32],
    r2("Cost to be capitalised", COST32, a="tot", b=True),
    dict(t="Not included:", b=True, a="u"),
    dict(t="Refundable GST 2,40,000 (input tax credit is recovered)", a="i"),
    dict(t="Inauguration 50,000 · Staff training 40,000", a="i"),
    dict(t="Initial operating losses 1,00,000", a="i"),
    dict(t=f"Ans: Machinery capitalised at Rs. {ind(COST32)}", a="box", b=True),
]
S4 = [
    (None, None, "ABC Limited bought machinery from abroad for twenty lakh rupees and paid seven different expenses. Our job: decide which ones are part of the cost of the machine.",
     "Q32: machinery 20,00,000 and seven expenses.", None),
    (0, 1, "Start with the purchase price, twenty lakh.", "Purchase price 20,00,000.", (1, 1)),
    (2, 4, "Add the non-refundable import duty, two lakh: we can never get it back, so it is part of the cost. Add freight and handling, eighty thousand, and installation and site preparation, one lakh twenty thousand. These bring the machine to its place and make it ready to work.",
     "Add: import duty, freight, installation.", (2, 4)),
    (5, 5, "Total: twenty-four lakh rupees. This is the cost we capitalise.", "Cost = Rs. 24,00,000.", (5, 5)),
    (6, 9, "Then show what you left out, with the reason. The GST is refundable as input tax credit, so it is not a cost. Inauguration, staff training and the losses before full production do not make the machine ready to work. They go to profit and loss.",
     "Left out: refundable GST, inauguration, training, operating losses.", (6, 9)),
    (10, 10, "The machinery is capitalised at twenty-four lakh rupees. Box it.", "Ans: Rs. 24,00,000.", (10, 10)),
]

L5 = [
    dict(t="Component ¦ Cost ¦ Life ¦ Dep. a year", b=True),
    "Body ¦ 70 ¦ 20 years ¦ 3.50",
    "Engine ¦ 30 ¦ 5 years ¦ 6.00",
    dict(t="(Rs. crore, straight-line, no residual value)", a="i"),
    dict(t="On 31.3.2025, after 5 years:", b=True, a="u"),
    "Body: 70 − (3.50 × 5) = Rs. 52.50 crore",
    "Old engine: 30 − (6.00 × 5) = Nil",
    dict(t="→ derecognise it: no gain or loss", a="i"),
    "New engine: capitalise at Rs. 45 crore,",
    dict(t="depreciated over its own useful life from 1.4.2025", a="i"),
    "Body: Rs. 3.50 crore a year for 15 more years",
    dict(t="Ans: Aircraft = 52.50 + 45 = Rs. 97.50 crore", a="box", b=True),
]
S5 = [
    (None, None, "A ten-mark question from college papers. SkyWays Airlines bought an aircraft for one hundred crore: the body cost seventy crore and lasts twenty years; the engine cost thirty crore and lasts five years. After five years, the engine is replaced with a new one costing forty-five crore.",
     "Q47: body 70 crore (20 yrs), engine 30 crore (5 yrs); new engine 45 crore.", None),
    (0, 3, "AS 10 says: when parts of an asset have different lives, depreciate each part separately. The body: seventy crore over twenty years, three crore fifty lakh a year. The engine: thirty crore over five years, six crore a year.",
     "Depreciate each component separately.", (1, 2)),
    (4, 5, "After five years, the body has lost three crore fifty lakh five times, seventeen crore fifty lakh. Its carrying amount is fifty-two crore fifty lakh.",
     "Body: 70 − 17.50 = 52.50 crore.", (5, 5)),
    (6, 7, "The old engine has lost six crore five times, the full thirty crore. Its carrying amount is nil. We remove it from the books, and since it is already nil, there is no gain or loss.",
     "Old engine: nil, derecognised, no gain or loss.", (6, 7)),
    (8, 10, "The new engine is a new component: capitalise it at forty-five crore and depreciate it over its own useful life. The body is not touched; it keeps losing three crore fifty lakh a year for fifteen more years.",
     "New engine 45 crore; body unchanged.", (8, 10)),
    (11, 11, "So the aircraft now stands at fifty-two crore fifty lakh plus forty-five crore, ninety-seven crore fifty lakh.",
     "Aircraft = Rs. 97.50 crore.", (11, 11)),
]

LESSONS = [dict(n=1, id="as-inventory-ppe", file="accounting-standards-1-inventory-and-ppe",
                title="Accounting Standards · Inventory (AS 2) and Cost of PPE (AS 10)",
                map=["Idea", "AS 2", "Try it", "AS 10", "Components", "Mistakes"],
                lang="en-IN", pace=0.9, slides=[
 dict(kind="scene", title="Inventory and machinery: 5 and 10 marks", section="Idea", theme="sky", els=[
   dict(id="hd", kind="head", t="Inventory (AS 2) · Cost of PPE (AS 10)", x=640, y=80, size=46),
   dict(id="c1", kind="card", title="AS 2 · 5 marks", body="Value the inventory per kg<br>(December 2025 paper)", x=420, y=250, w=380, color=BLUE),
   dict(id="c2", kind="card", title="AS 10 · 5 and 10 marks", body="Cost of machinery to capitalise<br>Components of an aircraft", x=860, y=250, w=380, color=GREEN),
   dict(id="t1", kind="text", t="A few clear rules. Learn them once.", x=640, y=430, w=900, size=30, color=PURPLE),
  ], beats=[
   dict(do=[("in", "hd", "zoom")],
        say="Hello friends! Welcome to Accounting Standards problems. In this first video we solve every problem on inventory, AS 2, and on the cost of machinery, AS 10, step by step, the way you write it in the exam.",
        en="Accounting Standards problems: AS 2 and AS 10."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop")],
        say="Your December 2025 paper asked the inventory problem for five marks. College papers ask the cost of machinery for five marks, and a ten-mark question on the parts of an aircraft.",
        en="Dec 2025: inventory for 5 marks. Machinery: 5 and 10 marks."),
   dict(do=[("in", "t1", "up"), ("key", "A few clear rules")],
        say="Each one needs only a few clear rules. Learn them once, and these marks are easy.",
        en="A few clear rules."),
  ]),
 dict(kind="points", title="AS 2: valuing inventory", section="AS 2", lines=[
   "🔑 **Inventory = lower of cost and net realisable value (NRV)**",
   "• **Cost** = material + labour + variable overhead + fixed overhead",
   "• Fixed overhead per unit = fixed charges ÷ **normal capacity**",
   "• **NRV** = estimated selling price − selling expenses",
   "• Compare cost with NRV and take the **lower** one"],
  beats=[
   dict(show=0, say="The main rule of AS 2: inventory is valued at cost or net realisable value, whichever is lower.", en="Lower of cost and NRV."),
   dict(show=1, say="Cost means every cost of making the goods: material, labour, variable overhead, and a fair share of fixed overhead.",
        en="Cost = material + labour + overheads."),
   dict(show=2, say="The fixed overhead per unit is the fixed charges divided by the normal capacity. Not the actual production. That is the trick examiners test.",
        en="Fixed OH ÷ normal capacity."),
   dict(show=[3, 4], say="Net realisable value is the selling price less the selling expenses. Compare it with cost, and take the lower one.",
        en="NRV = price − selling expenses; take the lower."),
  ]),
 worked("Inventory per kg (Dec 2025, 5 marks)", "AS 2",
        qcard("Dec 2025 · Value the inventory", "Material 200, labour 40, variable overhead 20 per kg. Fixed charges 20,00,000 on a normal capacity of 2,00,000 kg. Stock 4,000 kg.",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L1, "Answer sheet · Inventory"), "", S1),
 quiz("Pause and try", "Try it", "Material 150 · labour 50 · variable overhead 30 per kg.<br>Fixed charges 24,00,000 on normal capacity 3,00,000 kg.<br>Value 5,000 kg?",
      "Rs. 238 a kg → Rs. 11,90,000", "Your turn. Pause the video and value this stock.", "Pause: value the stock.",
      "Two hundred and thirty-eight rupees a kg, eleven lakh ninety thousand in all. Let's write it.", "Answer: 238 × 5,000 = 11,90,000."),
 worked("Q37 · the same type (5 marks)", "Try it",
        qcard("Q37", "Material 150, labour 50, variable overhead 30 per kg. Fixed charges 24,00,000 on a normal capacity of 3,00,000 kg. Stock 5,000 kg.",
              "Predicted question · 5 marks", GREEN),
        sheet(L2, "Answer sheet · Q37"), "", S2),
 worked("Q33 · lower of cost and NRV (5 marks)", "Try it",
        qcard("Q33", "Historical cost of inventory 5,00,000. Estimated selling price 4,80,000; selling expenses 5% of the selling price. Value as per AS 2.",
              "College paper · 5 marks", TEAL),
        sheet(L3, "Answer sheet · Q33"), "", S3),
 dict(kind="points", title="AS 10: what is the cost of a machine?", section="AS 10", lines=[
   "🔑 **Cost** = purchase price + every cost to make it **ready to work**",
   "✓ Non-refundable import duty and taxes",
   "✓ Freight, handling, installation, site preparation",
   "✗ Refundable taxes (GST with input tax credit)",
   "✗ Inauguration, staff training, initial operating losses"],
  beats=[
   dict(show=0, say="Now AS 10. The cost of a machine is its purchase price plus every cost needed to bring it to its place and make it ready to work.",
        en="Cost = price + costs to make it ready to work."),
   dict(show=[1, 2], say="So non-refundable duties and taxes go in, and so do freight, handling, installation and site preparation.",
        en="In: non-refundable duty, freight, installation."),
   dict(show=[3, 4], say="But refundable taxes stay out, because you get them back. Inauguration, staff training and the losses before full production also stay out: the machine was already ready to work.",
        en="Out: refundable taxes, inauguration, training, losses."),
  ]),
 worked("ABC Ltd · cost of machinery (5 marks)", "AS 10",
        qcard("Q32 · ABC Ltd", "Imported machinery 20,00,000. Import duty 2,00,000; refundable GST 2,40,000; freight 80,000; installation 1,20,000; inauguration 50,000; operating losses 1,00,000; training 40,000.",
              "College paper · 5 marks", PURPLE),
        sheet(L4, "Answer sheet · ABC Ltd"), "", S4),
 quiz("Pause and try", "AS 10", "Machine 20,00,000 · import duty 2,00,000 · non-refundable taxes 1,00,000<br>· installation 1,50,000 · site preparation 50,000 · inauguration 30,000.<br>Cost to capitalise?",
      "Rs. 25,00,000 (inauguration stays out)", "One more. Pause and find the cost of this machine.", "Pause: cost to capitalise?",
      "Twenty-five lakh rupees: everything except the inauguration of thirty thousand, which goes to profit and loss.", "Answer: 25,00,000."),
 worked("SkyWays · components (10 marks)", "Components",
        qcard("Q47 · SkyWays Airlines", "Aircraft 100 crore: body 70 crore (life 20 years), engine 30 crore (life 5 years). After 5 years the engine is replaced by a new one costing 45 crore.",
              "College paper · 10 marks", RED),
        sheet(L5, "Answer sheet · SkyWays"), "", S5),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Fixed overhead on **actual** production instead of **normal capacity**",
   "✗ Forgetting to compare cost with **NRV**",
   "✗ Adding **refundable** GST or inauguration to the cost",
   "✓ Show what you left out, with the reason, then box the answer"],
  beats=[
   dict(show=0, say="Mistakes to avoid. Spread fixed overhead over the normal capacity, never the actual production.", en="Normal capacity, not actual."),
   dict(show=1, say="Always compare cost with net realisable value, and take the lower.", en="Compare with NRV."),
   dict(show=2, say="Keep refundable taxes and inauguration costs out of the cost of the machine.", en="Refundable GST and inauguration stay out."),
   dict(show=3, say="And show what you left out, with the reason. That line earns marks too. Next video: investments, AS 13!",
        en="Show what is left out. Next: investments, AS 13."),
  ]),
])]
