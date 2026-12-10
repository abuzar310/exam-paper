#!/usr/bin/env python3
"""Print a typed question paper the way the university prints it (the layout of Q.P. 54322): a centred
header, "Time" and "Max. Marks" on one line, centred section titles, the instruction in bold with its
marks on the right, numbered questions with a), b) parts, data rows lined up in columns, real tables
with a grid, "* * *" at the end and a page number at the foot of each page.

    python tools/question_paper.py papers/<folder>/question-paper.md

It reads the typed copy itself (one copy of the paper). Everything before the first "## " heading is
notes and is not printed. The header comes from a comment in the file:

    <!-- print:
    center: Third Semester B.Com. | BUSINESS STATISTICS
    time: 3 Hrs
    marks: 80
    -->

Inside the paper:
    ## SECTION – A                                  section title
    Answer any 10 sub questions. ... (10 × 2 = 20)   instruction; the last (...) goes to the right
    1. a) What is Statistics?                        question 1, part a)
       b) What is classification?                    part b)
    4. In a School there are ...                     question text (indented lines carry on)
       x: 8 15 17 28 30 40                           data row (label: numbers), rows in a run line up
       x: 3468, 648.5, 28.84                         commas or spaces between the numbers
       | Marks | 10–20 | 20–30 |                     a wide table (more columns than rows) prints as
       |---|---|---|                                  data rows; a tall one gets a grid. Rows above
       | No. of Students | 8 | 13 |                   |---| are headings: an empty cell joins the one
                                                     to its left, or above in the first column
       Given: $\\bar{x} = 39.5$                       $...$ = a formula, drawn by tools/formulas.py
Output: papers/<folder>/question-paper.pdf and output/<folder>-question-paper-page-N.png (300 dpi).
"""
import hashlib
import re
import sys
from pathlib import Path

import pymupdf
from reportlab.lib.colors import black
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
import render  # noqa: E402  (fonts, **bold**, pictures inside a line)
import formulas  # noqa: E402

SIZE, LEAD = 11.5, 15.5           # question text, pt
MARGIN_X, MARGIN_Y = 56, 48       # pt (about 2 cm and 1.7 cm)
NUM_W, SUB_W = 26, 22             # number column, a) column
NUMBER = re.compile(r"^-?\d[\d.]*(?:\s*[–-]\s*\d[\d.]*)?$")


def is_numbers(values):
    return all(NUMBER.match(v) for v in re.split(r"[,\s]+", values.strip()) if v)


def parse(text):
    """Header settings and a list of blocks: ("section", title), ("instr", text, marks),
    ("q", number, parts); parts are ("text", s), ("sub", letter, s), ("data", rows), ("table", rows, n_head)."""
    head = {}
    m = re.search(r"<!--\s*print:(.*?)-->", text, re.S)
    for line in (m[1].splitlines() if m else []):
        k, _, v = line.partition(":")
        if v.strip():
            head[k.strip()] = v.strip()
    lines = re.sub(r"<!--.*?-->", "", text, flags=re.S).splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("## "))
    blocks, q, last = [], None, None   # last = the part a following line may continue
    for raw in lines[start:]:
        s = raw.strip()
        if not s:
            last = None
            continue
        if raw.startswith("## "):
            blocks.append(("section", s[3:].strip()))
            q = last = None
            continue
        m = re.match(r"(\d+)\.\s+(.*)", raw)
        if m:
            q = ("q", m[1], [])
            blocks.append(q)
            s, last = m[2], None
        elif q is None:                                           # a section's instruction
            m = re.match(r"(.*?)\s*(\([^()]*=[^()]*\))\s*$", s)
            blocks.append(("instr", m[1], m[2]) if m else ("instr", s, ""))
            continue
        parts = q[2]
        m = re.match(r"([a-z])\)\s+(.*)", s)
        d = re.match(r"([^:|$]{1,24}):\s+(.+)$", s)
        if m:
            last = ("sub", m[1], m[2])
            parts.append(last)
        elif s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not (last and last[0] == "table"):
                last = ("table", [], [0])
                parts.append(last)
            if all(re.fullmatch(r":?-+:?", c) for c in cells):
                last[2][0] = len(last[1])                         # rows so far are headings
            else:
                last[1].append(cells)
        elif d and is_numbers(d[2]):
            if not (last and last[0] == "data"):
                last = ("data", [])
                parts.append(last)
            last[1].append((d[1].strip(), [v for v in re.split(r"[,\s]+", d[2].strip()) if v]))
        elif last and last[0] in ("text", "sub") and not d:     # "Given: ..." starts a line of its own
            parts[-1] = last = (*last[:-1], last[-1] + " " + s)
        else:
            last = ("text", s)
            parts.append(last)
    return head, blocks


class Paper:
    def __init__(self, folder):
        self.folder = folder
        font, bold = render.register_fonts(False)
        self.font, self.bold = font, bold
        st = lambda name, **kw: ParagraphStyle(name, **{"fontName": font, "fontSize": SIZE, "leading": LEAD, **kw})
        self.st = {
            "text": st("text"),
            "head": st("head", fontName=bold, fontSize=13, leading=17, alignment=TA_CENTER),
            "title": st("title", fontName=bold, fontSize=14, leading=19, alignment=TA_CENTER),
            "section": st("section", fontName=bold, fontSize=13, leading=17, alignment=TA_CENTER,
                          spaceBefore=10, spaceAfter=3),
            "bold": st("bold", fontName=bold),
            "right": st("right", fontName=bold, alignment=TA_RIGHT),
            "cell": st("cell", fontSize=SIZE - 0.5, leading=LEAD - 1),
            "cellr": st("cellr", fontSize=SIZE - 0.5, leading=LEAD - 1, alignment=TA_RIGHT),
            "cellh": st("cellh", fontName=bold, fontSize=SIZE - 0.5, leading=LEAD - 1, alignment=TA_CENTER),
        }

    def para(self, s, style="text"):
        """A paragraph; $...$ becomes a formula picture at the text's size."""
        def pic(m):
            name = "qp-" + hashlib.md5(m[1].encode()).hexdigest()[:10] + ".png"
            out = self.folder / "f" / name
            if not out.exists():
                out.parent.mkdir(exist_ok=True)
                formulas.draw(m[1], out, size=SIZE)
            return f"![](f/{name})"
        s = re.sub(r"\$(.+?)\$", pic, s)
        text, sty = render.with_pictures(s, self.folder, self.st[style])
        return (render.PictureParagraph if sty is not self.st[style] else Paragraph)(text, sty)

    def data_rows(self, rows, width):
        """Label : values, every row's values in the same columns (the university's "X : 20 60 80")."""
        n = max(len(v) for _, v in rows)
        label_w = max(stringWidth(f"{l} :", self.font, SIZE) for l, _ in rows) + 10
        col = min((width - label_w) / n, max(46, max(stringWidth(x, self.font, SIZE) for _, v in rows for x in v) + 12))
        t = Table([[f"{l} :"] + v + [""] * (n - len(v)) for l, v in rows], colWidths=[label_w] + [col] * n, hAlign="LEFT")
        t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), self.font, SIZE), ("ALIGN", (1, 0), (-1, -1), "CENTER"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                               ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5)]))
        return t

    def grid(self, rows, n_head, width):
        """A table with lines, as the university prints a real table: headings bold and centred,
        numbers on the right, a Total row in bold. Empty heading cells join their neighbour."""
        ncol = max(len(r) for r in rows)
        rows = [r + [""] * (ncol - len(r)) for r in rows]
        style = [("GRID", (0, 0), (-1, -1), 0.7, black), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                 ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                 ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
        for r in range(n_head):
            for c in range(ncol):
                if rows[r][c]:
                    continue
                if c == 0 and r > 0:                       # first column: join the cell above
                    top = max(i for i in range(r) if rows[i][0])
                    style.append(("SPAN", (0, top), (0, r)))
                elif c > 0:                                # join the cell to the left
                    left = max(i for i in range(c) if rows[r][i])
                    style.append(("SPAN", (left, r), (c, r)))
        cells = []
        for i, r in enumerate(rows):
            total = r[0].lower().startswith("total")
            line = []
            for j, c in enumerate(r):
                if i < n_head:
                    line.append(Paragraph(render.inline(c), self.st["cellh"]))
                else:
                    sty = self.st["cellr"] if j and is_numbers(c) else self.st["cell"]
                    line.append(Paragraph(f"<b>{render.inline(c)}</b>" if total else render.inline(c), sty))
            cells.append(line)
        first = max(stringWidth(r[0], self.bold, SIZE) for r in rows) + 18
        rest = min(120, (width - first) / (ncol - 1))
        t = Table(cells, colWidths=[first] + [rest] * (ncol - 1), hAlign="LEFT")
        t.setStyle(TableStyle(style))
        return t

    def question(self, num, parts, width):
        inner = width - NUM_W
        flow = []
        for p in parts:
            if p[0] == "text":
                flow.append(self.para(p[1]))
            elif p[0] == "sub":
                t = Table([[f"{p[1]})", self.para(p[2])]], colWidths=[SUB_W, inner - SUB_W])
                t.setStyle(TableStyle([("FONT", (0, 0), (0, 0), self.font, SIZE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                       ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                       ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
                flow.append(t)
            elif p[0] == "data":
                flow += [Spacer(0, 3), self.data_rows(p[1], inner - 14), Spacer(0, 2)]
            elif p[0] == "table":
                rows, n_head = p[1], p[2][0]
                wide = max(len(r) for r in rows) > len(rows)
                if wide:                                   # Marks | 10–20 | 20–30 ... as data rows
                    flow += [Spacer(0, 3), self.data_rows([(r[0], r[1:]) for r in rows], inner - 14), Spacer(0, 2)]
                else:
                    flow += [Spacer(0, 4), self.grid(rows, n_head, inner - 14), Spacer(0, 3)]
        t = Table([[f"{num}.", flow]], colWidths=[NUM_W, inner])
        t.setStyle(TableStyle([("FONT", (0, 0), (0, 0), self.font, SIZE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                               ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                               ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
        return t

    def build(self, head, blocks, pdf):
        width = A4[0] - 2 * MARGIN_X
        story = []
        if head.get("right"):
            story.append(self.para(f"<b>{head['right']}</b>", "right"))
        for i, line in enumerate(head.get("center", "").split("|")):
            if line.strip():
                story.append(Paragraph(line.strip(), self.st["title" if i == len(head["center"].split("|")) - 1 else "head"]))
        if head.get("time") or head.get("marks"):
            t = Table([[Paragraph(f"Time : {head.get('time', '')}", self.st["text"]),
                        Paragraph(f"Max. Marks : {head.get('marks', '')}", ParagraphStyle("r", parent=self.st["text"], alignment=TA_RIGHT))]],
                      colWidths=[width / 2] * 2)
            t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                   ("TOPPADDING", (0, 0), (-1, -1), 6)]))
            story.append(t)
        for b in blocks:
            if b[0] == "section":
                story.append(Paragraph(b[1], self.st["section"]))
            elif b[0] == "instr":
                t = Table([[Paragraph(render.inline(b[1]), self.st["bold"]), Paragraph(b[2], self.st["right"])]],
                          colWidths=[width - 90, 90])
                t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                       ("VALIGN", (0, 0), (-1, -1), "BOTTOM"), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
                story.append(t)
            else:
                story.append(self.question(b[1], b[2], width))
        story.append(Paragraph("* &nbsp; * &nbsp; *", self.st["head"]))

        def foot(canvas, doc):
            canvas.saveState()
            canvas.setFont(self.font, 10.5)
            canvas.drawCentredString(A4[0] / 2, 26, str(doc.page))
            canvas.restoreState()

        doc = SimpleDocTemplate(str(pdf), pagesize=A4, leftMargin=MARGIN_X, rightMargin=MARGIN_X,
                                topMargin=MARGIN_Y, bottomMargin=MARGIN_Y, title=head.get("center", "").replace("|", ","))
        doc.build(story, onFirstPage=foot, onLaterPages=foot)


def main(md):
    md = Path(md).resolve()
    folder = md.parent
    head, blocks = parse(md.read_text(encoding="utf-8"))
    pdf = folder / "question-paper.pdf"
    Paper(folder).build(head, blocks, pdf)
    out = folder / "output"
    out.mkdir(exist_ok=True)
    for old in out.glob(f"{folder.name}-question-paper-page-*.png"):
        old.unlink()
    with pymupdf.open(pdf) as d:
        for i, page in enumerate(d, 1):
            png = out / f"{folder.name}-question-paper-page-{i}.png"
            page.get_pixmap(dpi=300).save(png)
            print(png.relative_to(ROOT))
    print(f"{pdf.relative_to(ROOT)}  ({len(list(out.glob(f'{folder.name}-question-paper-page-*.png')))} pages)")


if __name__ == "__main__":
    main(sys.argv[1])
