# Hand-over: where everything stands (4 December 2026)

For any AI agent (ChatGPT, Codex, Cursor, a new Claude session) that continues this work. Read this first, then
`AGENTS.md`, `PROJECT_CONTEXT.md`, `TASKS.md` and `CLAUDE.md` (the rules apply to every agent).

## The branch

**5 Dec 2026:** the newest work is on `claude/inspiring-brown-95x7a0` (it includes `claude/stoic-newton-wbb6b2`: the owner dashboard at #/admin and the new Kirubunkal videos). Deploy only from a branch that has everything live: check the current production deployment's `meta.githubCommitRef` first.

`main` has everything (fast-forwarded to `claude/hindi-detailed-lessons` on 4 Dec 2026, at the user's request). Start new
work on your own branch from `main`; merge into `main` only when the user says so. GitHub Pages serves `main`;
bcom3.vercel.app needs its own deploy; last deployed 5 Dec 2026 afternoon (the Corporate Accounting problem videos course, from `claude/inspiring-brown-95x7a0`).

## Done and live

- **YouTube channel EasyBComClass** (@easybcomclass): 33 videos. English playlist order: The Overcoat (short,
  jItjuTLbiDI), The Overcoat full story (Hi5uYI7NiV4), Kirubunkal (DTkblynnNh4), Kirubunkal full story (c0V6oJVmApM),
  Goregaon (eRX1Xnl3Cks), Goregaon full story (_LPaCfSYOsQ), Business Letters all 6 types (aDyvkblDJf8), Commercial
  Terms (r2XK3xPMWZI). Ids for every video: `tools/youtube/state.json`.
- **Full-story thumbnails** are the user's own designs (`tools/youtube/thumbs/*-full-story.jpg`); `thumbs2.js` does not
  draw them, so never regenerate them.
- **Notes:** the English textbook typed word for word: `notes/english/the-overcoat-textbook.md` (book pp. 9-30, whole
  story), `kirubunkal-textbook.md`, `on-the-way-to-goregaon-textbook.md`, `textbook-letters-unit.md`.
- **Part II letters PDF** (18 letters): `papers/english-business-letters/`. All English letters use the four-line
  letterhead (rule in CLAUDE.md).

## Waiting for the user

1. **Website:** deployed 4 Dec 2026 night (his word): the three full-story videos and their YouTube buttons are live.
2. **Old Letters 1 and 2** (m0KgUJIpgow, fGICOl89T3E) were deleted from YouTube by the user long ago. Their ids stay in
   `tools/youtube/state.json` only so `upload.py` never uploads them again.
3. **Letters thumbnail:** aDyvkblDJf8 has a stand-in thumbnail; he may send a picture (same style as the full-story ones).
4. **Branch `codex/thumbnails-v2`** has 2 commits (an illustrated thumbnail series) not merged anywhere; ask him.
5. **Sarvam voice keys:** checked 4 Dec 2026: keys 1-4 answer "No credits available"; keys 5-12 work (5 ...ulvZ, 6 ...IrNh, 7-12 ...TAVN ...Fg07 ...GEpg ...Cd0s ...JZlI ...rqVy, all added and tested the same night). He keeps the keys; they go
   only in the `SARVAM_KEYS` environment variable (comma-separated), never in a file or commit.

## Next job: problem-solving videos (Corporate Accounting: all 6 done 5 Dec 2026; next Statistics, Accounting Standards)

His rule (5 Dec 2026): keep full quality, 1080p and every frame at 25 fps; do not drop frames to render faster. Render several videos side by side instead (one render uses about one core).


His request (4 Dec 2026): videos for **Business Statistics, Corporate Accounting and Accounting Standards**, **problems
only, no theory lectures**: "most people don't know how to solve the questions, like me; explain how to solve them".
He asked to decide the list first; it is below. He has not said go yet. Suggested first: Statistics 1.

Each video, 10-15 min, English voice (Sarvam bulbul:v3, speaker "shreya", pace 1.05, as the letters video):
1. what the problem looks like in the paper and its marks;
2. one card with the steps (4-6) and the formula, nothing more;
3. the Dec 2025 question solved line by line **on an answer sheet, the way he writes it in the exam** (table columns,
   working notes, boxed answer), the voice saying why each step comes next. The handwriting-on-answer-sheet scenes of
   `tools/hindi-course/plays/eng_letters_all.py` are the model;
4. a second problem of the same type, faster, with "pause and try" moments;
5. the mistakes that lose marks, and a checklist.
Every number is recomputed in code before voicing. Solutions already exist in the answer sheets below; use them.

Question numbers are from `papers/<subject>-predicted-questions/question-paper.md` (answers in `answers.md` there).
[PYQ] = asked in the Dec 2025 university paper.

**Business Statistics** (`papers/business-statistics-predicted-questions/`)
| # | Video | Questions |
|---|---|---|
| 1 | Mean, median and mode from a frequency table | Q39 [PYQ, 10 m], Q44, Q35 (median), Q36 (histogram + mode) |
| 2 | Standard deviation, CV, which is more consistent | Q40 [PYQ, 10 m], Q45, Q5/Q17 (range), Q25 [PYQ] (quartile deviation) |
| 3 | Karl Pearson's correlation and probable error | Q41 [PYQ, 10 m], Q46 (assumed means) |
| 4 | Regression equations | Q42 [PYQ, 10 m], Q28 [PYQ] (from totals), Q37, Q47 |
| 5 | Geometric and harmonic mean using logs | Q26 [PYQ], Q34 (notes: `notes/business-statistics/log-and-antilog*.md`) |
| 6 | Tables and diagrams | Q30 [PYQ] (frequency distribution), Q29 [PYQ] (subdivided bar), Q38, Q36, Q27 [PYQ], Q33 (blank tables) |

**Corporate Accounting** (`papers/corporate-accounting-predicted-questions/`)
| # | Video | Questions |
|---|---|---|
| 1 | Underwriting: liability of underwriters | Q58 [PYQ] Arun Ltd, Q90 [PYQ, 10 m] Surya Ltd (firm underwriting), Q82, Q98 |
| 2 | Profit prior to incorporation | Q55 [PYQ] Mr Kumar, Q92 [PYQ, 10 m] Sources Ltd, Q83, Q99 |
| 3 | Valuation of goodwill | Q54 [PYQ] XYZ Ltd (super profit), Q84 |
| 4 | Valuation of shares | Q53 [PYQ], Q89 [PYQ, 10 m] Spandu Ltd, Q85, Q100 (net asset, yield, fair value) |
| 5 | Company final accounts (Schedule III) | Q56 [PYQ] (Statement of P&L), Q91 [PYQ, 10 m] Rohit Ltd (Balance Sheet), Q87, Q101 |
| 6 | Liquidation | Q57 [PYQ] (remuneration), Q86, Q102 (Liquidator's Final Statement) |

**Accounting Standards** (`papers/accounting-standards-predicted-questions/`)
| # | Video | Questions |
|---|---|---|
| 1 | Inventory (AS 2) and cost of machinery (AS 10) | Q26 [PYQ], Q37, Q33 (NRV), Q32, Q34, Q47 (aircraft components) |
| 2 | Investments (AS 13) | Q43 [PYQ, 10 m] Mr Jagan / TELCO, Q49 (debentures cum-interest) |
| 3 | Borrowing costs (AS 16) | Q44 [PYQ, 10 m] First Ltd, Q35, Q38 |
| 4 | Impairment (AS 28) | Q27 [PYQ] Janatha Ltd, Q28 [PYQ] S.S. Ltd, Q39, Q53 |
| 5 | Employee benefits (AS 15) | Q29 [PYQ] (actual return), Q45 [PYQ, 10 m] Sharath (gratuity) |
| 6 | Construction contracts (AS 7) and revenue (AS 9) | Q46 [PYQ, 10 m] Yodha Ltd, Q54, Q30 [PYQ] Meghana Ltd |

18 videos, about 3½-4 hours, roughly 200,000+ characters of voice (needs more Sarvam keys than 3-5 hold).
Site: one new course card per subject (`papers/<subject>-problems-animated/course.json`, added to `courses` in
`site/subjects.json`); YouTube: one playlist per subject (add the course to `tools/youtube/make_manifest.py`).

## How to

- **Video engine** (`tools/hindi-course/`): one script per lesson in `plays/`. Render from `tools/hindi-course`:
  `RENDER_SCALE=1.5 python3 -u animate.py <outdir> plays.<module>` (needs ffmpeg, Node with Playwright/Chromium,
  `SARVAM_KEYS`). Check frames before the full render; output 1080p mp4. Site copies must stay under 100 MB (GitHub);
  keep the full-quality original for YouTube outside git.
- **YouTube** (`tools/youtube/`): add the lesson to `make_manifest.py` (and `chapters.py`, `thumbs2.js`), then
  `python3 tools/youtube/make_manifest.py`, `python3 tools/youtube/upload.py --only <course id> --dry-run`, then
  `YT_TOKEN=<OAuth Playground token> python3 tools/youtube/upload_token.py --only <course id> --privacy public
  [--video-dir <folder of full-quality files>]`. The token lasts an hour and is passed only on the command line.
  Then `python3 tools/youtube/link_site.py` and `python3 site/build.py`. `chapters.py --work <dir> --only <names>`
  rebuilds chosen lessons' chapters from the render's `shots.json`.
- **Website:** `python3 site/build.py`, commit, then deploy bcom3.vercel.app (README.md, Website; Vercel team
  abuzar26, project exam-paper-bcom).
- **Commits:** as `Abuzar <238496494+abuzar310@users.noreply.github.com>` (GIT_AUTHOR_*/GIT_COMMITTER_* env vars), no
  AI co-author line. Never commit tokens or keys.
