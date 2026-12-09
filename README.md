# Exam Paper

Solved question papers in one fixed look: blue question numbers, bold point labels,
navy tables. Every paper comes out as a **PDF** and as **high-quality PNG pages**
(300 DPI, 2481 × 3508 px on A4).

**Answer text is 10 pt** (your original pages used 8.5 pt), in the original two-column
layout. Everything else keeps its original size. The HRM answers take 5 pages
(`samples/hrm-question-bank/output/numbers-only.pdf`), one sheet when printed 9-in-1.

The look was copied from the HRM pages in
[samples/hrm-question-bank/reference](samples/hrm-question-bank/reference); the same
answers rebuilt by this project are in
[samples/hrm-question-bank/output](samples/hrm-question-bank/output).

## How it works (the flow)

1. **You send your notes** (photos, PDFs, typed notes, links) for a subject.
   They are saved in `notes/<subject>/`.
2. **You send the question paper.** It is saved in `papers/<subject>-<exam>/`.
3. **Claude writes the answers** in `papers/<subject>-<exam>/answers.md`:
   - first from your notes,
   - then from older solved papers in this repo,
   - and only when your notes don't cover a question, from the internet.

   Each answer is headed by its number only (`Q1.`, `Q2.`), not the question text.
4. **`render.py` makes the PDF and PNGs** in `papers/<subject>-<exam>/output/`.
5. Everything is committed and pushed to GitHub (`abuzar310/exam-paper`), and
   the session is written up in `sessions/`.

## Website

All solved papers and question papers, by subject: **https://bcom3.vercel.app/**
(also at https://exam-paper-bcom.vercel.app/ and https://abuzar310.github.io/exam-paper/)

GitHub Pages deploys `main` on every push. Vercel does not: since 2026-11-10 the project
`exam-paper-bcom` lives on the second Vercel account (`abuzar26`, which has no GitHub
connection), so after pushing, deploy from the repo root with that account's token
(`token/vercel-new.env` in the parent folder, never committed):

    npx -y vercel deploy --prod --yes --scope abuzar26 --token "$VERCEL_TOKEN"

From a Claude cloud session (no token file; the proxy adds the credential for api.vercel.com),
deploy with the project ids and any dummy token without hyphens:

    VERCEL_ORG_ID=team_UXTI8zLTRWuXk7Q8ZNUQ2b0R VERCEL_PROJECT_ID=prj_90AxcrKYSDJmZuUjAEVIqbsEegEg npx -y vercel deploy --prod --yes --token dummytoken0123456789

**Light and offline (24 Nov 2026).** The font is stored in `site/fonts/` (no Google Fonts call).
Photographed question papers get small previews and a screen copy in `site/thumbs/<folder>-photos/`
(the originals are up to 5 MB). `sw.js` (root) plus `site/manifest.webmanifest` make the site
installable ("Install app" / iPhone: Share → Add to Home Screen) and let it open offline: the site
itself is kept, and every paper file a reader opens is saved on the phone (nothing is downloaded in
advance, his choice). Changed papers get new `?v=` links, and old saved copies are removed. When
changing `sw.js`, bump its cache names (`shell-v1`, `files-v1`).

`.vercelignore` uploads only `index.html`, `sw.js`, `site/`, `papers/` and `vercel.json`. The page reads `site/catalog.json`,
which `python site/build.py` writes from the `papers/` folder (subjects and question papers
are set in `site/subjects.json`). Run it after rendering a paper, then commit, push and deploy.

### Adding a question paper from the phone

The round camera button on the site opens the camera: photograph each page, pick the subject,
tap Upload. The paper appears under "Just landed" until it is solved. The photos go to a small
upload service in `upload-api/` (its own Vercel project, `exam-paper-upload`, with Blob storage);
`python site/inbox.py` lists and downloads them.

## Folders

| Folder | What goes there |
|---|---|
| `notes/<subject>/` | Your notes and sources for that subject |
| `papers/<subject>-<exam>/` | One exam: the question paper, `answers.md`, and `output/` (PDF + PNGs) |
| `samples/hrm-question-bank/` | The format sample: your 4 reference pages and the rebuilt copy |
| `sessions/` | What was done in each Claude session |

## Make the PDF and images yourself

Needs Python 3 with `pip install -r requirements.txt` (reportlab, pymupdf).

```
python render.py papers/hrm-sem3-2026/answers.md
```

Options: `--scale 1.6` (draws everything 1.6× bigger, more pages), `--columns 1`
(default 2), `--paper letter` (default A4), `--dpi 200` (default 300),
`--out some/folder`, `--name <folder>-single` (with `--columns 1`, the single-column version).

A typed question paper printed the way the university prints it (centred header, Time and Max. Marks,
section titles, a) b) parts, data rows in columns, tables with a grid, page numbers):

```
python tools/question_paper.py papers/<folder>/question-paper.md
```

It writes `question-paper.pdf` beside it and `output/<folder>-question-paper-page-N.png`. The syntax is in the
tool's opening comment; `papers/business-statistics-sample-dec-2026/question-paper.md` is the example.

## Answer file format

Plain text, one answer file per paper:

```
# 2 MARKS                                   ← section title with the thick blue line
## Q1.                                      ← question number with the thin grey line
**Human Resource Management (HRM)** is the process of ...   ← paragraph

## Q2.
1. **High attrition:** Employees leave quickly for higher pay.   ← numbered point
2. **Work-life balance:** Long working hours ...

## Q3.
| Basis | HRM | Personnel Management |       ← table: first row = navy header
|---|---|---|
| Nature | Modern and proactive | Traditional and reactive |

# 10 MARKS
## Q1.
### Managerial functions                    ← small blue sub-heading
1. **Planning:** ...
### Operative functions
6. **Procurement:** ...

<!-- anything in here is never printed -->
```

`**bold**` and `*italic*` work inside any line. `- ` makes a bullet point.

Pictures: `![caption](figure.png)` alone on a line is a figure, as wide as the column. Inside a line,
`![](f/mean.png)` is a formula written the exam way (a stacked fraction, a root, subscripts) at the
answer text's size. Make those with `python tools/formulas.py papers/<folder>/formulas.txt`: one
`name = math` a line (LaTeX style, e.g. `mean = \bar{x} = A + \dfrac{\Sigma fd'}{N} \times c`), drawn to
`papers/<folder>/f/<name>.png`. Example: `papers/business-statistics-sample-dec-2026-formulas/`.
