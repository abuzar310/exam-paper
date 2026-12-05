# Corporate Accounting, problem video 4 of 6: Valuation of shares (his request, 5 Dec 2026).
# Problems from papers/corporate-accounting-predicted-questions: Q53 [Dec 2025, 5 marks, net assets with partly paid
# shares], Q85 [predicted], Q89 Spandu Ltd [Dec 2025, 10 marks: net asset, yield, fair value], Q100 [predicted].
# Figures computed below and checked against the answer sheets.
from fractions import Fraction as F
from plays.ca_underwriting import ind, worked, quiz, qcard, BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY


def sheet(lines, label):
    return dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=500, rh=33, size=20, lines=lines)


def rs(x):
    x = F(x)
    if x.denominator == 1:
        return ind(int(x))
    return f"{ind(int(x))}.{int(round((x - int(x)) * 100)):02d}"


def r2(label, amt, **kw):
    return dict(t=f"{label} ¦ {amt if isinstance(amt, str) else rs(amt)}", **kw)


# ---------------------------------------------------------------- Q53: A fully paid, B Rs. 75 paid (Dec 2025)
NA53 = 2200000 - 200000
CALL53 = 10000 * 25
FULL53 = F(NA53 + CALL53, 20000)
A53, B53 = FULL53, FULL53 - 25
assert (NA53, FULL53, B53) == (2000000, F(225, 2), F(175, 2)) and 10000 * A53 + 10000 * B53 == NA53
# ---------------------------------------------------------------- Q85
REAL85 = 1500000 - 50000; NET85 = REAL85 - 250000; EQ85 = NET85 - 300000; V85 = F(EQ85, 50000)
assert (EQ85, V85) == (900000, 18)
# ---------------------------------------------------------------- Q89 Spandu Ltd (Dec 2025)
def three(total, fict, ext, pref_cap, pref_rate, eq_n, eq_face, profit, gr_pct, nrr):
    real = total - fict; net = real - ext; eq = net - pref_cap; iv = F(eq, eq_n)
    gr = profit * gr_pct // 100; pdiv = pref_cap * pref_rate // 100; avail = profit - gr - pdiv
    rate = F(avail * 100, eq_n * eq_face); yv = rate / nrr * eq_face; fv = (iv + yv) / 2
    return dict(real=real, net=net, eq=eq, iv=iv, gr=gr, pdiv=pdiv, avail=avail, rate=rate, yv=yv, fv=fv)


S89 = three(1000000, 50000, 150000, 200000, 5, 40000, 10, 100000, 10, 10)
assert (S89["iv"], S89["rate"], S89["yv"], S89["fv"]) == (15, 20, 20, F(35, 2))
S100 = three(1200000, 40000, 200000, 200000, 8, 50000, 10, 145000, 20, 10)
assert (S100["iv"], S100["rate"], S100["yv"], S100["fv"]) == (F(76, 5), 20, 20, F(176, 10))

L1 = [
    "Net assets = Tangible assets − Creditors",
    dict(t=f"= 22,00,000 − 2,00,000 = Rs. {rs(NA53)}", a="i"),
    dict(t="B shares are Rs. 75 paid → add a notional call of Rs. 25", b=True),
    dict(t="Particulars ¦ Rs.", b=True),
    r2("Net tangible assets", NA53),
    r2("Add: Notional call (10,000 × 25)", CALL53),
    r2("Assets if all fully paid", NA53 + CALL53, a="tot", b=True),
    f"Value of a fully paid share = {rs(NA53 + CALL53)} ÷ 20,000 = Rs. {rs(FULL53)}",
    f"A share (Rs. 100 paid) = Rs. {rs(A53)}",
    f"B share (Rs. 75 paid) = {rs(FULL53)} − 25 = Rs. {rs(B53)}",
    f"Check: 10,000 × {rs(A53)} + 10,000 × {rs(B53)} = {rs(NA53)} ✓",
    dict(t=f"Ans: A share Rs. {rs(A53)} · B share Rs. {rs(B53)}", a="box", b=True),
]
SS1 = [
    (None, None, "The five-mark question from December 2025. Ten thousand A shares of a hundred rupees, fully paid. Ten thousand B shares of a hundred rupees, but only seventy-five paid. General reserve, creditors, and total tangible assets of twenty-two lakh. Value each type of share by the net assets method.",
     "Q53: A shares fully paid, B shares Rs. 75 paid; assets 22,00,000; creditors 2,00,000.", None),
    (0, 1, "Net assets means what belongs to the shareholders: the assets minus what we owe outsiders. Twenty-two lakh minus two lakh creditors is twenty lakh.",
     "Net assets = 22,00,000 − 2,00,000 = 20,00,000.", (1, 1)),
    (2, 2, "Now the trick of this question. The B shares are only seventy-five rupees paid, so we cannot simply divide by twenty thousand shares. We pretend the B holders pay the remaining twenty-five rupees. This is called a notional call.",
     "B shares partly paid → notional call of Rs. 25.", (2, 2)),
    (3, 6, "Twenty lakh, plus the notional call, ten thousand shares into twenty-five rupees, two lakh fifty thousand. If every share were fully paid, the assets would be twenty-two lakh fifty thousand.",
     "Assets if fully paid = 22,50,000.", (6, 6)),
    (7, 7, "Divide by all twenty thousand shares: one hundred twelve rupees fifty paise for a fully paid share.", "Fully paid share = Rs. 112.50.", (7, 7)),
    (8, 9, "The A share is fully paid, so it is worth one hundred twelve fifty. The B holder has not paid twenty-five rupees yet, so take that away: eighty-seven rupees fifty paise.",
     "A = 112.50 · B = 112.50 − 25 = 87.50.", (8, 9)),
    (10, 11, "Check: ten thousand into one hundred twelve fifty, plus ten thousand into eighty-seven fifty, gives back exactly twenty lakh, the net assets. Box both values.",
     "Check: the values add back to 20,00,000.", (11, 11)),
]
L2 = [dict(t="Particulars ¦ Rs.", b=True),
      r2("Total tangible assets", 1500000), r2("Less: Preliminary expenses (fictitious)", 50000), r2("Real assets", REAL85),
      r2("Less: External liabilities", 250000), r2("Net assets", NET85), r2("Less: Preference share capital", 300000),
      r2("Net assets for equity", EQ85, a="tot", b=True),
      f"Value of one equity share = {rs(EQ85)} ÷ 50,000 = Rs. {rs(V85)}",
      dict(t=f"Ans: Rs. {rs(V85)} per equity share", a="box", b=True)]
SS2 = [
    (None, None, "The plain net asset method, with preference shares. Tangible assets fifteen lakh, preliminary expenses fifty thousand, external liabilities two lakh fifty thousand, preference capital three lakh, and fifty thousand equity shares of ten rupees.",
     "Q85: assets 15,00,000; preliminary 50,000; liabilities 2,50,000; preference 3,00,000.", None),
    (0, 3, "Preliminary expenses are a fictitious asset. They cannot be sold for anything, so take them out: real assets fourteen lakh fifty thousand.",
     "Remove fictitious assets: 14,50,000.", (2, 3)),
    (4, 5, "Less the external liabilities: net assets twelve lakh.", "Net assets = 12,00,000.", (5, 5)),
    (6, 7, "Preference shareholders are paid back before equity, so take out their three lakh. Nine lakh is left for the equity shareholders.",
     "Less preference capital → 9,00,000 for equity.", (7, 7)),
    (8, 9, "Divide by fifty thousand equity shares: eighteen rupees a share.", "9,00,000 ÷ 50,000 = Rs. 18.", (9, 9)),
]


def l3(S, q):
    return [
        dict(t="(a) Net asset method", b=True, a="u"),
        r2("Total assets", q["total"]), r2("Less: Fictitious assets", q["fict"]), r2("Real assets", S["real"]),
        r2("Less: External liabilities", q["ext"]), r2("Net assets", S["net"]), r2("Less: Preference capital", q["pref"]),
        r2("Net assets for equity", S["eq"], a="tot", b=True),
        dict(t=f"Intrinsic value = {rs(S['eq'])} ÷ {ind(q['n'])} = Rs. {rs(S['iv'])}", b=True),
        dict(t="(b) Yield method", b=True, a="u"),
        r2("Expected profit after tax", q["profit"]), r2(f"Less: General reserve, {q['grp']}%", S["gr"]),
        r2(f"Less: Preference dividend, {q['pr']}%", S["pdiv"]), r2("Profit for equity", S["avail"], a="tot", b=True),
        f"Expected rate = {rs(S['avail'])} ÷ {ind(q['n'] * 10)} × 100 = {rs(S['rate'])}%",
        dict(t=f"Yield value = {rs(S['rate'])} ÷ 10 × Rs. 10 = Rs. {rs(S['yv'])}", b=True),
        dict(t="(c) Fair value method", b=True, a="u"),
        f"Fair value = ({rs(S['iv'])} + {rs(S['yv'])}) ÷ 2 = Rs. {rs(S['fv'])}",
        dict(t=f"Ans: IV Rs. {rs(S['iv'])} · YV Rs. {rs(S['yv'])} · FV Rs. {rs(S['fv'])}", a="box", b=True),
    ]


L3 = l3(S89, dict(total=1000000, fict=50000, ext=150000, pref=200000, n=40000, profit=100000, grp=10, pr=5))
SS3 = [
    (None, None, "The ten-mark question from December 2025, Spandu Limited. Twenty thousand five percent preference shares and forty thousand equity shares, all of ten rupees. External liability one lakh fifty thousand. Total assets ten lakh, including fifty thousand fictitious. Expected profit one lakh, ten percent to general reserve, normal return ten percent. Value an equity share by three methods.",
     "Spandu Ltd: three methods — net asset, yield, fair value.", None),
    (0, 3, "Method one, the net asset method. Total assets ten lakh, less fifty thousand fictitious assets: real assets nine lakh fifty thousand.",
     "(a) Real assets = 9,50,000.", (3, 3)),
    (4, 5, "Less the outside liability of one lakh fifty thousand: net assets eight lakh.", "Net assets = 8,00,000.", (5, 5)),
    (6, 8, "Less preference capital, twenty thousand into ten, two lakh. Six lakh for equity. Divided by forty thousand shares: fifteen rupees. This is the intrinsic value.",
     "Intrinsic value = 6,00,000 ÷ 40,000 = Rs. 15.", (8, 8)),
    (9, 12, "Method two, the yield method. It values a share by what it earns. Expected profit one lakh. Less ten percent to general reserve, ten thousand. Less the preference dividend, five percent of two lakh, ten thousand.",
     "(b) Profit 1,00,000 − reserve 10,000 − pref. dividend 10,000.", (11, 12)),
    (13, 14, "Eighty thousand is left for the equity shareholders. On equity capital of four lakh, that is a twenty percent rate of return.",
     "80,000 ÷ 4,00,000 = 20%.", (14, 14)),
    (15, 15, "The normal rate is ten percent. This share earns twenty, twice the normal, so it is worth twice its face value: twenty rupees.",
     "Yield value = 20 ÷ 10 × 10 = Rs. 20.", (15, 15)),
    (16, 18, "Method three, the fair value: simply the average of the two. Fifteen plus twenty, divided by two: seventeen rupees fifty paise. Box all three.",
     "(c) Fair value = (15 + 20) ÷ 2 = Rs. 17.50.", (18, 18)),
]
L4 = l3(S100, dict(total=1200000, fict=40000, ext=200000, pref=200000, n=50000, profit=145000, grp=20, pr=8))
SS4 = [
    (None, None, "One more, the same three methods. Total assets twelve lakh with forty thousand fictitious, external liabilities two lakh, preference capital two lakh at eight percent, fifty thousand equity shares of ten rupees. Profit one lakh forty-five thousand, twenty percent to reserve.",
     "Q100: the same three methods.", None),
    (0, 8, "Net asset method: twelve lakh, less forty thousand, less two lakh, less two lakh preference. Seven lakh sixty thousand for fifty thousand shares: fifteen rupees twenty paise.",
     "Intrinsic value = Rs. 15.20.", (8, 8)),
    (9, 13, "Yield method: one lakh forty-five thousand, less twenty-nine thousand reserve, less sixteen thousand preference dividend. One lakh for equity.",
     "Profit for equity = 1,00,000.", (13, 13)),
    (14, 15, "One lakh on five lakh of equity capital is twenty percent, twice the normal ten. Yield value twenty rupees.",
     "Rate 20% → yield value Rs. 20.", (15, 15)),
    (16, 18, "Fair value: fifteen twenty plus twenty, divided by two, seventeen rupees sixty paise.", "Fair value = Rs. 17.60.", (18, 18)),
]

LESSONS = [dict(n=4, id="ca-shares", file="corporate-accounting-4-valuation-of-shares",
                title="Corporate Accounting · Valuation of Shares",
                map=["Idea", "Net assets", "Spandu Ltd", "Try it", "Mistakes"],
                lang="en-IN", pace=1.05, speaker="shreya", temperature=0.8, slides=[
 dict(kind="scene", title="Valuation of shares: 5 and 10 marks", section="Idea", theme="sky", els=[
   dict(id="hd", kind="head", t="Valuation of Shares", x=640, y=80, size=50),
   dict(id="m1", kind="card", title="Net asset (intrinsic)", body="what the share OWNS<br>net assets ÷ shares", x=260, y=260, w=340, color=BLUE),
   dict(id="m2", kind="card", title="Yield", body="what the share EARNS<br>rate ÷ normal rate × face", x=640, y=260, w=340, color=GREEN),
   dict(id="m3", kind="card", title="Fair value", body="the middle way<br>(intrinsic + yield) ÷ 2", x=1020, y=260, w=340, color=PURPLE),
   dict(id="t1", kind="text", t="December 2025: 5 marks (net assets) + 10 marks (all three)", x=640, y=440, w=1100, size=26, color=RED),
  ], beats=[
   dict(do=[("in", "hd", "zoom")], say="Hello friends! Video four: valuation of shares.", en="Video 4: valuation of shares."),
   dict(do=[("in", "m1", "pop")], say="There are three methods. The net asset method values a share by what it owns: the net assets for each share. This is also called the intrinsic value.",
        en="Net asset method: what the share owns."),
   dict(do=[("in", "m2", "pop")], say="The yield method values it by what it earns, compared with the normal rate of return.", en="Yield method: what the share earns."),
   dict(do=[("in", "m3", "pop"), ("in", "t1", "up"), ("key", "Own · Earn · Average")],
        say="And the fair value is simply the average of the two. December 2025 asked a five-mark net assets question and a ten-mark question on all three.",
        en="Fair value = average of the two."),
  ]),
 dict(kind="points", title="The net asset method in 4 steps", section="Net assets", lines=[
   "1. Total assets **− fictitious assets** (preliminary exp., discount on issue) = real assets",
   "2. **− external liabilities** (creditors, loans, debentures) = net assets",
   "3. **− preference capital** = net assets for equity",
   "4. **÷ number of equity shares** = intrinsic value",
   "🔑 Partly paid shares? Add a **notional call**, value as fully paid, then **subtract** the unpaid part"],
  beats=[
   dict(show=0, say="The net asset method in four steps. One: take out fictitious assets, like preliminary expenses. They are not worth anything.", en="1. Remove fictitious assets."),
   dict(show=1, say="Two: take out everything owed to outsiders: creditors, loans, debentures.", en="2. Remove external liabilities."),
   dict(show=2, say="Three: take out the preference capital, because preference shareholders are paid first.", en="3. Remove preference capital."),
   dict(show=3, say="Four: divide what is left by the number of equity shares.", en="4. Divide by equity shares."),
   dict(show=4, say="And if some shares are partly paid, add a notional call to make all of them fully paid, value them, then subtract the unpaid part. The December paper used exactly this.",
        en="Partly paid: notional call, then subtract."),
  ]),
 worked("Q53 · Net assets, partly paid (Dec 2025, 5 marks)", "Net assets",
        qcard("Q53", "10,000 A equity shares of Rs. 100, fully paid; 10,000 B equity shares of Rs. 100, Rs. 75 paid. General reserve 2,50,000; creditors 2,00,000; tangible assets 22,00,000.",
              "December 2025 paper · 5 marks", BLUE),
        sheet(L1, "Answer sheet · Q53"), "", SS1),
 worked("Q85 · Net asset method (5 marks)", "Net assets",
        qcard("Q85", "Tangible assets 15,00,000; preliminary expenses 50,000; external liabilities 2,50,000; 8% preference capital 3,00,000; 50,000 equity shares of Rs. 10.",
              "Predicted question · 5 marks", GREEN),
        sheet(L2, "Answer sheet · Q85"), "", SS2),
 dict(kind="points", title="The yield method", section="Spandu Ltd", lines=[
   "1. Profit after tax **− transfer to reserve − preference dividend** = profit for equity",
   "2. **Expected rate** = profit for equity ÷ paid-up equity capital × 100",
   "3. **Yield value** = expected rate ÷ normal rate × paid-up value of a share",
   "🔑 **Fair value** = (intrinsic value + yield value) ÷ 2"],
  beats=[
   dict(show=0, say="Now the yield method. Start with the profit after tax. Take out the transfer to reserve, and the preference dividend. What is left belongs to the equity shareholders.",
        en="Profit − reserve − pref. dividend = profit for equity."),
   dict(show=1, say="Turn it into a rate: profit for equity, divided by the paid-up equity capital, into a hundred.", en="Expected rate = profit for equity ÷ equity capital × 100."),
   dict(show=2, say="Compare with the normal rate. If the share earns twice the normal rate, it is worth twice its paid-up value.", en="Yield value = rate ÷ normal rate × paid-up value."),
   dict(show=3, say="And fair value is the average of the intrinsic value and the yield value.", en="Fair value = average of the two."),
  ]),
 worked("Spandu Ltd · three methods (Dec 2025, 10 marks)", "Spandu Ltd",
        qcard("Q89 · Spandu Ltd", "20,000 5% pref. shares and 40,000 equity shares, all Rs. 10. External liability 1,50,000. Total assets 10,00,000 incl. 50,000 fictitious. Expected profit 1,00,000; 10% to reserve; normal return 10%.",
              "December 2025 paper · 10 marks", RED),
        sheet(L3, "Answer sheet · Spandu Ltd"), "", SS3),
 quiz("Pause and try", "Try it", "Profit for equity 1,00,000 · equity capital 5,00,000 · normal rate 10% · face Rs. 10.<br>Yield value?",
      "Rs. 20 (rate 20%)", "Your turn. Pause and find the yield value.", "Pause: yield value?",
      "Twenty rupees. The rate is twenty percent, twice the normal ten.", "Rs. 20."),
 worked("Q100 · three methods (10 marks)", "Try it",
        qcard("Q100", "20,000 8% pref. and 50,000 equity shares of Rs. 10. External liabilities 2,00,000. Total assets 12,00,000 incl. 40,000 fictitious. Profit 1,45,000; 20% to reserve; normal return 10%.",
              "Predicted question · 10 marks", PURPLE),
        sheet(L4, "Answer sheet · Q100"), "", SS4),
 dict(kind="points", title="Mistakes that lose marks", section="Mistakes", lines=[
   "✗ Leaving fictitious assets in (preliminary expenses are worth nothing)",
   "✗ Forgetting to take out **preference capital** before dividing",
   "✗ Yield: forgetting the **reserve** or the **preference dividend**",
   "✗ Partly paid shares divided straight → use the **notional call**",
   "✓ Write a heading for each method and box all three values"],
  beats=[
   dict(show=0, say="The mistakes. Leaving fictitious assets in.", en="Remove fictitious assets."),
   dict(show=1, say="Forgetting the preference capital before dividing.", en="Remove preference capital."),
   dict(show=2, say="In the yield method, forgetting the reserve or the preference dividend.", en="Yield: reserve and pref. dividend first."),
   dict(show=3, say="Dividing partly paid shares straight away, instead of using the notional call.", en="Partly paid: notional call."),
   dict(show=4, say="And always write a heading for each method and box every value. Next video: company final accounts!", en="Headings and boxes. Next: final accounts."),
  ]),
])]
