# Business Statistics "Quick Revision" videos, about 2 minutes each (his OK, 8 Dec 2026, after the channel analytics:
# the 2-minute revisions keep 50-76% of viewers). One per full problem video: a hook, the formula card, each question's
# key working line and boxed answer (Extra practice questions first, then the previous year paper), the biggest trap,
# and a pointer to the full video. Every figure comes from the asserted computations in the full videos' scripts.
from plays import bs_mean_median_mode as V1, bs_sd_cv as V2, bs_correlation as V3, bs_regression as V4, bs_gm_hm as V5
from plays import bs_tables_diagrams as V6
from plays.bs_common import (BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, f, hook, table_html, sheet_el, worked)


def formulas(title, pills, say, en):
    els = [dict(id=f"p{i}", kind="chip", t=t, x=640, y=110 + 95 * i, size=30, color=[RED, GREEN, PURPLE, TEAL][i % 4])
           for i, t in enumerate(pills)]
    return dict(kind="scene", title=title, section="Formulas", theme="sky", els=els,
                beats=[dict(do=[("in", f"p{i}", "left") for i in range(len(pills))] + [("key", "Formulas")], say=say, en=en)])


def q(title, section, card_title, card_body, color, src, lines, steps):
    """A question in brief: its key lines written on the answer sheet, the answer boxed."""
    st = []
    for a, b, say, en, *o in steps:
        st.append((a, b, say, en, o[0] if o else {}))
    return worked(title, section,
                  [dict(id="q", kind="card", title=card_title, body=card_body, x=220, y=220, w=380, color=color),
                   dict(id="src", kind="text", t=src, x=220, y=420, w=360, size=22, color=GREY)],
                  sheet_el(lines, "Answer sheet · key lines", x=870, w=740), st)


def trap(text, say, en):
    return dict(kind="scene", title="The biggest trap", section="Trap", theme="night", els=[
        dict(id="t", kind="text", t="⚠ " + text, x=640, y=230, w=1100, size=40, color="#ffd76a")],
        beats=[dict(do=[("in", "t", "zoom"), ("shake", "t")], say=say, en=en)])


def outro(full_title):
    return dict(kind="scene", title="Want every step?", section="Trap", theme="sky", els=[
        dict(id="c", kind="card", title="Full step-by-step video", body=f"{full_title}<br>Link in the description", x=640, y=180, w=640, color=TEAL),
        dict(id="s", kind="chip", t="🔔 Subscribe: the next one is even easier!", x=640, y=380, size=28, color=RED)],
        beats=[dict(do=[("in", "c", "pop"), ("pulse", "c")],
                    say="Want every single step, with the reason for each line? The full video is linked in the description.",
                    en="Full step-by-step video: link in the description."),
               dict(do=[("in", "s", "up"), ("ding",)], say="If this helped, hit subscribe. All the best!", en="🔔 Subscribe. All the best!")])


DING = dict(ding=True, mark=True)
B = lambda t: dict(t=t, b=True, a="box")

# ------------------------------------------------------------------------------------------------- 1 mean, median, mode
p1, p3 = V1.P1, V1.P3
Q1 = [hook("Mean, Median and Mode in 2 Minutes", "Start", V1.table_html([["Marks (above)", "20", "30", "40", "50", "60", "70"], ["Students", "5", "12", "20", "13", "20", "6"]], size=28),
           "Three answers. Two minutes.", "Quick revision: every answer, no waiting.",
           "Mean, median and mode in two minutes. Quick revision!", "Quick revision: mean, median, mode.",
           "Every formula, every answer, and the one trap.", "Formulas, answers, the trap.",
           "Ready? Let's go!", "Let's go!"),
      formulas("The 3 formulas", ["x̄ = A + (Σfd' / N) × c", "Median = L1 + ((L2 − L1) / f) × (m − c)",
                                  "Mode = L1 + (f1 − f0) / (2f1 − f0 − f2) × i", "Z = 3M − 2x̄"],
               "Three formulas. The mean with step deviation. The median with L one, L two, f and c. And the mode: the formula, or three M minus two x bar.",
               "Mean · median · mode."),
      q("Extra practice question 1 · in brief", "Extra practice", "Extra practice question 1", "Mean, median and mode<br>Marks above 20 … 70", BLUE, "10 marks", [
          "Above 20 → 20–30;  A = 55, c = 10;  N = 76, Σfd' = −27",
          f"x̄ = 55 + (−27 / 76) × 10 = {f(p1['mean'])}",
          f"Median: 38th item → 50–60;  50 + (10 / 13)(38 − 37) = {f(p1['median'])}",
          f"Two classes tie (f = 20) → Z = 3({f(p1['median'])}) − 2({f(p1['mean'])}) = {f(p1['mode'])}",
          B(f"x̄ = {f(p1['mean'])},  M = {f(p1['median'])},  Z = {f(p1['mode'])}")], [
          (0, 1, "Extra practice question one. Above twenty means twenty to thirty. A fifty-five, N seventy-six, sigma f d dash minus twenty-seven. Mean: fifty-one point four five.", "x̄ = 51.45."),
          (2, 2, "Median: the thirty-eighth item, in fifty to sixty. Fifty point seven seven.", "Median = 50.77."),
          (3, 4, "Two classes tie for the top, so use three M minus two x bar. Mode: forty-nine point four one.", "Mode = 49.41.", DING)]),
      q("Extra practice question 2 · in brief", "Extra practice", "Extra practice question 2", "Histogram and mode<br>8, 13, 16, 20, 15, 11, 5", GREEN, "5 marks", [
          "Modal class 40–50 (tallest bar);  f1 = 20, f0 = 16, f2 = 15",
          "Graph: join the corners, drop a perpendicular",
          f"Mode = 40 + (20 − 16) / (40 − 16 − 15) × 10 = {f(float(V1.MODE2))}",
          B(f"Mode = {f(float(V1.MODE2))} marks")], [
          (0, 1, "Extra practice question two. Tallest bar forty to fifty. Join the corners, drop a line.", "Modal class 40–50."),
          (2, 3, "Check by formula: forty plus four by nine into ten. Forty-four point four four.", "Mode = 44.44.", DING)]),
      q("Previous year paper · in brief", "Previous year", "Q.P. 54322 · Q10", "Mean, median and mode<br>Classes 10–19 … 80–89", RED, "10 marks", [
          "A = 14.5, c = 10;  N = 60, Σfd' = 157",
          f"x̄ = 14.5 + (157 / 60) × 10 = {f(p3['mean'])}",
          "Median: 30th item → 29.5–39.5;  29.5 + (10 / 8)(30 − 28) = 32",
          f"Z = 3(32) − 2({f(p3['mean'])}) = {f(p3['mode'])}",
          B(f"x̄ = {f(p3['mean'])},  M = 32,  Z = {f(p3['mode'])}")], [
          (0, 1, "The previous year paper. A fourteen point five, sigma f d dash one fifty-seven. Mean: forty point six seven.", "x̄ = 40.67."),
          (2, 2, "Median: true limits twenty-nine point five to thirty-nine point five. Thirty-two.", "Median = 32."),
          (3, 4, "Mode: three M minus two x bar. Fourteen point six seven.", "Mode = 14.67.", DING)]),
      trap("Two classes tie for the top frequency → use Z = 3M − 2x̄",
           "The biggest trap: when two classes tie for the highest frequency, don't force the mode formula. Use three M minus two x bar.",
           "Tie at the top → Z = 3M − 2x̄."),
      outro("Mean, median and mode: step by step")]

# ------------------------------------------------------------------------------------------------- 2 SD and CV
Q2 = [hook("Standard Deviation and CV in 2 Minutes", "Start", V2.Q13T, "SD, CV and range. Two minutes.", "Quick revision: every answer, no waiting.",
           "Standard deviation and C V in two minutes. Quick revision!", "Quick revision: SD and CV.",
           "Every formula, every answer, and the one trap.", "Formulas, answers, the trap.", "Let's go!", "Let's go!"),
      formulas("The formulas", ["σ = √(Σd² / n − (Σd / n)²)", "σ = √(Σfd'² / N − (Σfd' / N)²) × c", "CV = (σ / x̄) × 100", "Range = L − S · Coeff. = (L − S) / (L + S)"],
               "The formulas. Sigma for a simple series, sigma for a table with into c, C V, and range with its coefficient. Lower C V means more consistent.",
               "σ · CV · range."),
      q("Extra practice questions 1 and 3 · in brief", "Extra practice", "Extra practice 1 and 3", "SD of 8, 15, 17, 28, 30, 40<br>Range of two series", GREEN, "5 marks each", [
          "x̄ = 23;  Σd = 0,  Σd² = 688",
          f"σ = √(688 / 6) = √114.67 = {f(V2.s9)}",
          B(f"σ = {f(V2.s9)}"),
          "Range I = 100 − 10 = 90 (0.818);  II = 100 − 91 = 9 (0.047)",
          B("Series II is more uniform")], [
          (0, 2, "Extra practice question one. Mean twenty-three, sigma d square six eighty-eight. Sigma: ten point seven one.", "σ = 10.71.", DING),
          (3, 4, "Question three, range. Series one: ninety, coefficient zero point eight one eight. Series two: nine, zero point zero four seven. Series two is more uniform.", "Ranges 90 and 9.", DING)]),
      q("Extra practice question 2 · in brief", "Extra practice", "Extra practice question 2", "SD and CV<br>CI 0–10 … 60–70", BLUE, "10 marks", [
          "A = 35, c = 10;  N = 100,  Σfd' = 5,  Σfd'² = 273",
          "x̄ = 35 + (5 / 100) × 10 = 35.5",
          f"σ = √(2.73 − 0.0025) × 10 = {f(V2.sig13)}",
          f"CV = (16.52 / 35.5) × 100 = {f(V2.cv13)}%",
          B(f"σ = {f(V2.sig13)},  CV = {f(V2.cv13)}%")], [
          (0, 1, "Extra practice question two. A thirty-five. Mean thirty-five point five.", "x̄ = 35.5."),
          (2, 2, "Sigma: two point seven three, minus zero point zero zero two five, root, into ten. Sixteen point five two.", "σ = 16.52."),
          (3, 4, "C V: forty-six point five four percent.", "CV = 46.54%.", DING)]),
      q("Previous year paper · in brief", "Previous year", "Q.P. 54322 · Q11 and Q4", "SD and CV (10 marks)<br>Quartile deviation (5 marks)", RED, "Previous year paper", [
          "A = 15;  N = 60,  Σfd' = 102,  Σfd'² = 266,  Σfx = 1,920",
          f"σ = √(4.4333 − 2.89) × 10 = {f(V2.sig11)};  x̄ = 32",
          B(f"σ = {f(V2.sig11)},  CV = {f(V2.cv11)}%"),
          "Q1 = 60th item → 60;  Q3 = 180th item → 100",
          B("QD = 20,  Coeff. of QD = 0.25")], [
          (0, 2, "The previous year paper. Sigma twelve point four two, mean thirty-two, C V thirty-eight point eight two percent.", "σ = 12.42, CV = 38.82%.", DING),
          (3, 4, "And quartile deviation: Q one sixty, Q three one hundred. Q D twenty, coefficient zero point two five.", "QD = 20, 0.25.", DING)]),
      trap("Square (Σfd' / N): 0.05 → 0.0025",
           "The biggest trap: square sigma f d dash by N. Zero point zero five becomes zero point zero zero two five.",
           "Square (Σfd'/N)."),
      outro("Standard deviation and CV: step by step")]

# ------------------------------------------------------------------------------------------------- 3 correlation
Q3 = [hook("Correlation and Probable Error in 2 Minutes", "Start", V3.HOOKT, "r and PE. Two minutes.", "Quick revision: every answer, no waiting.",
           "Karl Pearson's correlation and probable error in two minutes. Quick revision!", "Quick revision: r and PE.",
           "Every formula, every answer, and the one trap.", "Formulas, answers, the trap.", "Let's go!", "Let's go!"),
      formulas("The formulas", ["r = Σxy / √(Σx² × Σy²)", "PE = 0.6745 × (1 − r²) / √n", "r > 6 PE → significant"],
               "r is sigma x y by root of sigma x square into sigma y square. P E is zero point six seven four five into one minus r square, by root n. And compare r with six P E.",
               "r · PE · 6 PE."),
      q("Extra practice question · in brief", "Extra practice", "Extra practice question", "r and probable error<br>8 pairs of x and y", BLUE, "10 marks", [
          "x̄ = 35, ȳ = 19.75;  Σxy = −253,  Σx² = 768,  Σy² = 337.5",
          "r = −253 / √(768 × 337.5) = −253 / 509.12 = −0.497",
          "PE = 0.6745 × 0.7530 / 2.828 = 0.1796;  6 PE = 1.0776",
          B("r = −0.497,  PE = 0.1796: not significant")], [
          (0, 1, "Extra practice question. Sigma x y minus two fifty-three. r: minus zero point four nine seven.", "r = −0.497."),
          (2, 3, "P E: zero point one seven nine six. r is less than six P E, so not significant.", "PE = 0.1796: not significant.", DING)]),
      q("Previous year paper · in brief", "Previous year", "Q.P. 54322 · Q12", "r and probable error<br>x 8 … 25, y 25 … 45", RED, "10 marks", [
          "x̄ ≈ 17.6, ȳ ≈ 35.7;  Σxy = 287.26,  Σx² = 277.88,  Σy² = 307.52",
          "r = 287.26 / 292.32 = 0.983",
          "PE = 0.6745 × 0.0343 / 2.828 = 0.0082;  6 PE = 0.0492",
          B("r = 0.983,  PE = 0.0082: significant")], [
          (0, 1, "The previous year paper. r: zero point nine eight three.", "r = 0.983."),
          (2, 3, "P E: zero point zero zero eight two. r is far above six P E: significant.", "PE = 0.0082: significant.", DING)]),
      trap("Always end with the 6 PE line: significant or not",
           "The biggest trap: stopping at P E. Always compare r with six P E, and write significant or not.",
           "Always the 6 PE line."),
      outro("Correlation and probable error: step by step")]

# ------------------------------------------------------------------------------------------------- 4 regression
Q4 = [hook("Regression Equations in 2 Minutes", "Start", V4.HOOK, "Equations and estimates. Two minutes.", "Quick revision: every answer, no waiting.",
           "Regression equations in two minutes. Quick revision!", "Quick revision: regression.",
           "Every formula, every answer, and the one trap.", "Formulas, answers, the trap.", "Let's go!", "Let's go!"),
      formulas("The formulas", ["bxy = r × σx / σy  ·  byx = r × σy / σx", "bxy = Σdxdy / Σdy²  ·  byx = Σdxdy / Σdx²", "x − x̄ = bxy (y − ȳ)  ·  y − ȳ = byx (x − x̄)"],
               "The coefficients from sigma and r, or from sums. Then the two equations. Want x? x on y. Want y? y on x.",
               "Coefficients · equations."),
      q("Extra practice question · in brief", "Extra practice", "Extra practice question", "x̄ 39.5, ȳ 47.5, σx 10.8,<br>σy 17.8, r 0.75; x when y = 50", BLUE, "5 marks", [
          "Want x → x on y;  bxy = 0.75 × 10.8 / 17.8 = 0.455",
          "x − 39.5 = 0.455 (y − 47.5) → x = 0.455y + 17.89",
          B("x = 0.455 (50) + 17.89 = 40.64")], [
          (0, 1, "Extra practice question. We want x, so x on y. b x y zero point four five five. x equals zero point four five five y, plus seventeen point eight nine.", "x = 0.455y + 17.89."),
          (2, 2, "Put y equals fifty: forty point six four.", "x = 40.64.", DING)]),
      q("Previous year paper · in brief", "Previous year", "Q.P. 54322 · Q7 and Q13", "From totals (5 marks)<br>From raw data (10 marks)", RED, "Previous year paper", [
          "bxy = 480 / 320 = 1.5;  byx = 480 / 1,680 = 0.29",
          B("x = 1.5y + 1;  y = 0.29x + 0.84;  y = 7 → x = 11.5"),
          "x̄ = 32, ȳ = 37;  byx = −93 / 140 = −0.6643,  bxy = −93 / 468 = −0.1987",
          B("y = −0.66x + 58.26;  x = −0.20y + 39.35")], [
          (0, 1, "The previous year paper, from totals. x equals one point five y plus one, and y equals zero point two nine x plus zero point eight four. When y is seven, x is eleven point five.", "x = 11.5.", DING),
          (2, 3, "And from raw data: y equals minus zero point six six x plus fifty-eight point two six, and x equals minus zero point two zero y plus thirty-nine point three five.", "The two equations.", DING)]),
      trap("Want x? Use x on y. Want y? Use y on x.",
           "The biggest trap: the wrong equation. Want x, use x on y. Want y, use y on x.",
           "Want x → x on y."),
      outro("Regression equations: step by step")]

# ------------------------------------------------------------------------------------------------- 5 GM and HM
Q5 = [hook("GM and HM with Logs in 2 Minutes", "Start", V5.HOOK, "GM and HM. Two minutes.", "Quick revision: every answer, no waiting.",
           "Geometric mean and harmonic mean with log tables, in two minutes. Quick revision!", "Quick revision: GM and HM.",
           "Every formula, every answer, and the one trap.", "Formulas, answers, the trap.", "Let's go!", "Let's go!"),
      formulas("The formulas", ["GM = Antilog (Σ log x / n)", "HM = n / Σ(1/x)", "Characteristic = digits before the point − 1"],
               "G M is the antilog of sigma log x by n. H M is n by sigma one by x. And the characteristic is the digits before the point, minus one.",
               "GM · HM · characteristic."),
      q("Extra practice question · in brief", "Extra practice", "Extra practice question", "3468, 648.5, 28.84,<br>0.8964, 0.000864", GREEN, "5 marks", [
          "Characteristics 3 + 2 + 1 − 1 − 4 = 1;  mantissae 3.7010",
          "GM = Antilog (4.7010 / 5) = Antilog 0.9402 = 8.714",
          B("GM = 8.714"),
          "HM = 5 / 1158.559484",
          B("HM = 0.004316")], [
          (0, 2, "Extra practice question. Sigma log x four point seven zero one zero. Antilog of zero point nine four zero two: G M eight point seven one four.", "GM = 8.714.", DING),
          (3, 4, "H M: five by eleven fifty-eight point five five nine four eight four. Zero point zero zero four three one six.", "HM = 0.004316.", DING)]),
      q("Previous year paper · in brief", "Previous year", "Q.P. 54322 · Q5", "GM of 20, 350, 450,<br>600, 861, 958", RED, "5 marks", [
          "Σ log x = 15.1929;  ÷ 6 = 2.5322",
          "Antilog .5322 → 3406;  characteristic 2 → 340.6",
          B("GM = 340.6")], [
          (0, 2, "The previous year paper. Sigma log x fifteen point one nine two nine, by six, two point five three two two. Antilog from the table: three forty point six.", "GM = 340.6.", DING)]),
      trap("0.000864 → characteristic −4 (zeros after the point + 1)",
           "The biggest trap: zero point zero zero zero eight six four has characteristic minus four. Count the zeros after the point, and add one.",
           "0.000864 → −4."),
      outro("GM and HM with log tables: step by step")]

# ------------------------------------------------------------------------------------------------- 6 tables and diagrams
Q6 = [hook("Tables and Diagrams in 2 Minutes", "Start", V6.Q11T, "Tables and bar diagrams. Two minutes.", "Quick revision: every answer, no waiting.",
           "Tables and diagrams in two minutes. Quick revision!", "Quick revision: tables and diagrams.",
           "Every rule, every answer, and the one trap.", "Rules, answers, the trap.", "Let's go!", "Let's go!"),
      formulas("The rules", ["% = item / total × 100", "Table: title · captions · stub · body · source", "Diagram: title · scale · index"],
               "Percent is item by total into hundred. A table has a title, captions, stub, body and source. A diagram needs a title, a scale and an index.",
               "% · table parts · diagram parts."),
      q("Extra practice questions · in brief", "Extra practice", "Extra practice 1 and 2", "Tabulate 147 students<br>Percentage bar diagram", GREEN, "5 and 10 marks", [
          "Missing: male left 28, female 63, female right 48",
          B("Totals: right 104, left 43, all 147"),
          "A: 30, 15, 12, 14, 16, 13 %   B: 35, 20, 15, 12, 10, 8 %",
          B("Both bars = 100; divide at the cumulative %")], [
          (0, 1, "Extra practice question one: the missing figures are twenty-eight, sixty-three and forty-eight. Totals one oh four, forty-three, one forty-seven. Add a title and source.", "Table: 104 · 43 · 147.", DING),
          (2, 3, "Question two: each item as a percent of its family's total. Both bars one hundred tall, divided at the cumulative percentages, with an index.", "Both bars = 100.", DING)]),
      q("Previous year paper · in brief", "Previous year", "Q.P. 54322 · Q9, Q8, Q6", "Frequency table · sub-divided<br>bars · blank table", RED, "5 marks each", [
          "Tally: 0–10: 4, 10–20: 8, 20–30: 10, 30–40: 4, 40–50: 4",
          B("Total = 30"),
          "Bars: A = 5,000;  B's items add to 7,400",
          B("Blank table: title, captions, stub, empty body")], [
          (0, 1, "The previous year paper. Tally bars, every fifth stroke across: four, eight, ten, four, four. Total thirty.", "Total = 30.", DING),
          (2, 3, "Sub-divided bars: family A five thousand, family B seven thousand four hundred. And the blank table: title, captions, stub, and an empty body.", "Bars and the blank table.", DING)]),
      trap("Percentage bars: BOTH bars are 100 tall",
           "The biggest trap: in a percentage diagram, both bars are one hundred tall. Not the rupee totals.",
           "Both bars = 100."),
      outro("Tables and diagrams: step by step")]

NAMES = [("bs-q1", "business-statistics-1-mean-median-mode-quick-revision", "Mean, Median and Mode in 2 Minutes: Quick Revision", Q1),
         ("bs-q2", "business-statistics-2-standard-deviation-cv-quick-revision", "Standard Deviation and CV in 2 Minutes: Quick Revision", Q2),
         ("bs-q3", "business-statistics-3-correlation-probable-error-quick-revision", "Correlation and Probable Error in 2 Minutes: Quick Revision", Q3),
         ("bs-q4", "business-statistics-4-regression-equations-quick-revision", "Regression Equations in 2 Minutes: Quick Revision", Q4),
         ("bs-q5", "business-statistics-5-gm-hm-logs-quick-revision", "GM and HM with Logs in 2 Minutes: Quick Revision", Q5),
         ("bs-q6", "business-statistics-6-tables-diagrams-quick-revision", "Tables and Diagrams in 2 Minutes: Quick Revision", Q6)]
MAP = ["Start", "Formulas", "Extra practice", "Previous year", "Trap"]
LESSONS = [dict(n=i + 1, id=lid, file=fn, title="Business Statistics · " + t, map=MAP, **VOICE, slides=sl)
           for i, (lid, fn, t, sl) in enumerate(NAMES)]
