# 2026-12-09: all formulas of the Business Statistics sample paper ("Ma'am's paper")

Asked: "a full list of formula used in the Mam question paper", first in chat, then "Yes" to a one-page PDF.
Made: `papers/business-statistics-sample-dec-2026-formulas/answers.md`, every formula used in
`papers/business-statistics-sample-dec-2026/` grouped by topic (mean/median/mode, GM/HM with log characteristics,
dispersion, correlation with PE, regression, tables and diagrams), each with the question that uses it. Rendered in both
layouts (1 page each); site catalog rebuilt (not deployed). Same day, earlier: Kannada audio tracks for the 6 full
Business Statistics videos (see TASKS.md).

Later the same day: "png and pdf ... only answers with question number": Section A 1(a)-(j), Section B Q3, 4, 5, 7, 8, 9,
Section C Q10, 12, 13 from the same paper, copied unchanged from its answers.md with the question numbers only (no question
text, no given data tables) in `papers/business-statistics-sample-dec-2026-selected/`. Q5's formula and text come before the
histogram so its heading is not stranded at a page bottom. Two columns: 2 pages; single column: 3 pages.

Then: "One small change in formula sheet ... a/b can you give like a below line and b" (every a / b written as in the
exam, top over a line over bottom); an example picture was sent first, and his "Yes do it". Every formula with a
fraction, root, bar or subscript is now a picture drawn at the answer text's size (10 pt, Liberation Sans, STIX Sans
for big brackets and roots) by the new `tools/formulas.py` from `formulas.txt` into `f/`, and sits inside the line.
render.py learnt pictures inside a line (`![](f/x.png)`): they keep their own size from the PNG's dpi, sit on the
baseline (the PNG stores how far they hang below), and the line opens up to fit with 1.5 pt clear above. ReportLab
measured such lines wrongly (a wrapped picture line kept the text's height, and the first baseline sits one font size
down whatever the line holds), so a PictureParagraph measures each line itself. Only paragraphs holding a picture
use it: the HRM samples and the other Business Statistics papers render pixel-identical to the old render.py.
Both layouts still 1 page each.
