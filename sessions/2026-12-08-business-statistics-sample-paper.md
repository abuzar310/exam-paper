# 2026-12-08: Business Statistics sample paper solved

**Asked:** He sent four photos of a handwritten Business Statistics paper (3rd Sem B.Com, 80 marks) and said "Solve this
paper and give pdf and png. Solve on the basis of what all resources you have."

**Made:** `papers/business-statistics-sample-dec-2026/`: the four photos in question order (`question-paper-1.jpg` to
`-4.jpg`), the paper typed in `question-paper.md`, `answers.md`, the two diagrams (`q5-histogram.png`, `q11-bar-diagram.png`,
matplotlib, same style as the expected paper's), and both layouts in `output/` (two columns 2 pages, single column 4 pages).

**Choice rule (first N):** A 1(a)–(j), B Q2–Q7, C Q10–Q12. Not answered: 1(k) probable error formula, 1(l) mode, Q8
(regression, x when y = 50), Q9 (SD of 8, 15, 17, 28, 30, 40), Q13 (SD and CV), Q14 (Karl Pearson r and PE).

**Where the answers come from:** teacher's notes (functions of statistics, T pp. 6–8, 11 functions → 10 points with 10 and 11
joined; components of a table, T p. 37 → 5 points), the teacher's Module 4 (classification), the module notes (diagram, HM,
types of dispersion, merits of median, GM formula), earlier answers (statistics, correlation, histogram, regression, the five
methods of primary data from 54322 Q3; Q11 is the expected paper's Q9 data).

**Key figures (checked by script):** Q4 table: male 56 / 28 / 84, female 48 / 15 / 63, total 104 / 43 / 147. Q5 mode 44.44
(graph and formula agree). Q6 GM = Antilog 0.9402 = 8.714 (four-figure tables; exact 8.7136), HM = 5 / 1158.5595 = 0.004316.
Q7 Series I range 90, coefficient 0.818; Series II range 9, coefficient 0.047. Q11 percentages A 30/15/12/14/16/13,
B 35/20/15/12/10/8. Q12 ("Marks (Above) 20" = class 20–30, his notebook's "> 40 = 40–50"): N = 76, mean 51.45, median
50.77, mode bimodal (40–50 and 60–70 both 20) → Z = 3M − 2x̄ = 49.41.

**Rendering note:** a bar over a log characteristic (1̄.9525) prints off-centre with render.py's fonts, so the negative logs are
written −1 + 0.9525 and −4 + 0.9365.

**Then (his call, for this paper only):** "add question and resend it with question only single side", then "solve all the question
only for this time". The question text is now printed with every answer (data tables under the question line for Q5, Q11, Q12,
Q13), all 25 questions are answered, and only the single-column version was sent (5 pages; the two-column copy in `output/` was
re-rendered to match, 3 pages, not sent). Added: 1(k) PE = 0.6745 (1 − r²) / √N; 1(l) mode; Q8 bxy = 0.455, x = 0.455y + 17.89,
x (y = 50) = 40.64; Q9 x̄ 23, Σd² 688, σ = √114.67 = 10.71; Q13 A = 35, Σfd' 5, Σfd'² 273, x̄ 35.5, σ 16.52, CV 46.54%; Q14 x̄ 35,
ȳ 19.75, Σxy −253, Σx² 768, Σy² 337.5, r = −0.497, PE 0.1796 (r < 6 PE, not significant).

Not on the website (sample paper; asked him). Blank pages: asked, no answer yet.
