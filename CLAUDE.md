# Exam Paper: how to work in this repo

The user sends notes, then a question paper. You answer the paper in their fixed format
and hand back a PDF plus PNG pages. Read README.md for the folder layout and the
answer-file syntax.

Start every session by reading PROJECT_CONTEXT.md (the standing context) and TASKS.md
(what is open). Before you finish, update TASKS.md with what you did and what is left.

## Autosave (the user's call, 2026-12-06)

`.claude/settings.json` runs `tools/autosave.py` after every reply. Every 5 replies, or 30 minutes after the last save, it writes the
conversation so far to `sessions/live/<date>-<session>-transcript.md`, commits it with every changed file and new files under 2 MB, and
pushes the current branch (log: `.git/autosave.log`; off with `AUTOSAVE=0`). A new session that continues lost work: list the branches
by last commit, then read the newest `sessions/live/` transcript and TASKS.md on that branch.

## Sarvam voice keys

This repo is public: never commit a key. The working keys are in the private repo `abuzar310/abuzar-video-studio`, branch
`claude/exam-paper-repo-recovery-jwjvsg`, file `secrets/sarvam-keys.txt`. Attach that repo, copy its `SARVAM_KEYS=` line into
`.env.sarvam` here (gitignored); `tools/hindi-course/build.py` reads it.

## YouTube sign-in (set up 2026-12-08)

Uploads need no token from the user any more. The sign-in (his own OAuth client, app "In production", and a refresh token) is in the
same private repo and branch as the Sarvam keys, file `secrets/youtube-login.json`. Copy it to `~/.config/exam-paper-youtube/login.json`
(chmod 600); `tools/youtube/upload.py` then makes fresh access tokens by itself (`--whoami` should print EasyBComClass). Permissions:
`youtube` (uploads, details, playlists), `youtube.force-ssl` (comments, subtitles), `yt-analytics.readonly` (YouTube Analytics API v2).
Post or delete a comment only with his word on its text. Never commit it here. Upload only when the user says so. He can cancel it at myaccount.google.com/permissions.

## Videos: storyboard and trial before any render (the user's rule, 2026-12-09)

Before rendering any video, show him (1) a **storyboard**: every scene in order with its time, the exact voice words, what is on screen,
and how each answer-sheet table is written, and (2) a **trial**: a short sample render (about 30-60 s) of the opening and one
answer-sheet table, with the real voice. Render the full video only after he approves both. This holds even when he is asleep or
wants it by morning: then wait for his OK. Answer-sheet tables are written column by column, as in the exam (the whole given
columns first, then each worked column top to bottom with its total), never row by row.
For a batch of videos (his call, 2026-12-09): one session writes all the scripts, the storyboard and the trial; after his
approval, start one render session per video (create_session, same repo and branch), each rendering only its own video, and
merge their results here. About 40-45 min for 6 videos instead of about 2 hours on one machine. The voice is made once, in the
script session (his idea, 2026-12-09): it voices every line, packs the voice cache (the work/<lesson>/v*.wav files and their .say
keys, FLAC-compressed) and attaches it as a release asset on the private abuzar-video-studio repo, never in this public repo; each
render session downloads and unpacks it, so render sessions need no Sarvam keys and every video uses the same audio.

## The flow, every time

1. **Notes arrive** → save the originals untouched in `notes/<subject>/` (kebab-case
   subject, e.g. `hrm`, `financial-accounting`). For photos or scanned PDFs, also write
   a text copy next to them (`unit-2.jpg` → `unit-2.md`) so later sessions can search
   the notes without re-reading images.
2. **Question paper arrives** → make `papers/<subject>-<exam>/` (e.g.
   `papers/hrm-sem3-nov-2026/`), save the paper there as `question-paper.<ext>`.
   Read every question; keep the paper's own question numbers and section order.
3. **Write `answers.md`** in that folder (rules below).
4. **Render**: `python render.py papers/<folder>/answers.md` → `output/<folder>.pdf`
   and `output/<folder>-page-N.png` (A4, 300 DPI). Look at every PNG before handing
   it over: no heading stranded at a page bottom, no table cut badly, no missing
   question.
4a. **Single-column version, every time**: `python render.py papers/<folder>/answers.md --columns 1 --name <folder>-single` (the user's rule, 2026-11-09: each paper is solved in both layouts, each with high-quality PNGs).
4b. **Website**: run `python site/build.py` so the new paper appears on https://bcom3.vercel.app/ (and the GitHub Pages copy). GitHub Pages updates when it reaches `main`; bcom3 needs a deploy after the push (the site moved to the second Vercel account on 2026-11-10 and is not linked to GitHub): from the repo root, load `../token/vercel-new.env` into the environment and run `npx -y vercel deploy --prod --yes --scope abuzar26 --token "$VERCEL_TOKEN"` (README.md, Website). A new subject folder must start with one of the prefixes in `site/subjects.json`; a new question paper goes in that file's `question_papers` list.
5. **Hand over** with SendUserFile: the PDF and the PNGs. Before that, ask whether to add 3 blank pages (the rule below). Do not skip the question.
6. **Save**: write `sessions/<date>-<topic>.md` (what was asked, what was made).
   For the full step list, export this session (export_transcript "self"),
   unzip it to the scratchpad and run
   `python sessions/to_md.py <unzipped>/transcript.jsonl sessions/<date>-<topic>-transcript.md "<title>"`.
   Never commit the raw export (it holds images and private system text).
   Then commit and push to `origin main` (`abuzar310/exam-paper`, private).
   Commit as `Abuzar <238496494+abuzar310@users.noreply.github.com>` (GitHub no-reply; GitHub has refused pushes that show the Gmail since mid-November 2026) via GIT_AUTHOR_*/GIT_COMMITTER_* env
   vars, no AI co-author trailer.

## "Solve the paper that just landed"

**Paused since 2026-12-02 (the user's call: nobody uploads).** `UPLOADS = false` in `site/app.js` hides the camera
button, "Just landed", alerts and admin sign-in, and the site no longer calls the upload service (its check every
minute had used 75% of the free Vercel Blob allowance). Papers hidden from classmates are now listed in
`site/hidden.json` (build.py copies it into catalog.json): edit that file to hide or show a paper. The steps below
apply only if the user turns uploads back on.

Question papers photographed with the site's camera button land in the upload service
(`upload-api/`, project `exam-paper-upload` on the second Vercel account, Blob storage).

1. `python site/inbox.py` lists what is waiting (id, subject, photos, note).
2. `python site/inbox.py fetch <id> <subject>-<exam>` saves the photos as
   `papers/<folder>/question-paper-N.jpg` (with `upload.json`). Read every photo; type the
   paper into `question-paper.md`.
3. Solve and render as usual: both versions, then `python site/build.py`.
4. `python site/inbox.py done <id>` hides it from "Just landed". Commit and push everything.

The user can also remove a "Just landed" paper, or hide any paper, from the site itself: they sign
in at `https://bcom3.vercel.app/#/admin` (owner only, set up 2026-11-09; details in
`upload-api/README.md`). The password is never written in this repo or in transcripts:
`sessions/to_md.py` blanks every line of the gitignored `sessions/.redact`.

## Where answers come from (in this order)

1. The user's notes in `notes/<subject>/`. Use their wording and their points.
2. Earlier answers in this repo (`papers/*/answers.md`, `samples/*/answers.md`).
3. Only if neither covers the question: the internet (standard Indian university
   textbook answers). Never invent facts, sections or case laws.

Don't mark or mention sources, on the page or in chat (the user's call, 2026-11-02).

## How answers look (copy samples/hrm-question-bank/answers.md)

- **2 marks**: a 2–3 sentence definition that opens with the **bold term**
  ("**Recruitment** is the process of ..."). If the question says "any two", give
  exactly 2 numbered points instead.
- **5 marks**: exactly 5 numbered points, each `N. **Short label:** one sentence`
  (one or two printed lines).
- **10 marks**: exactly 10 numbered points. When the topic splits naturally
  (internal/external, causes/settlement, traditional/modern, on-the-job/off-the-job),
  put a `###` sub-heading over each half and keep counting 1–10 across both.
- **Differences / distinguish / compare**: a table with a `Basis` first column.
  2 marks → 2 rows, 5 marks → 5 rows, 10 marks → 8–10 rows. Add an `Example` row when
  the question asks for examples.
- Simple exam English, short sentences, British spelling (organisation, labour,
  programme). No filler intros or conclusions; the page is meant to be crammed.
- Section titles: only the paper's own section label: `# I`, `# SECTION A`, `# PART I`. Never the section's
  instruction or its marks ("एक शब्द या वाक्य में उत्तर लिखिए", "(10 × 1 = 10)", "– 2 MARKS"); when the question
  numbers run on across a part (English Q1 short notes, Q2 long answers), one `# PART I` heading (the user's rule,
  2026-12-02). A paper with no section labels: `# 2 MARKS`, `# 5 MARKS`, `# 10 MARKS`. Question banks keep their
  topic headings (`# MODULE 1: … – 2 MARKS`).
- Hindi one-mark section (one word / one sentence answers): a numbered list `1. …` under `# I`, not a
  `## Q` line per answer (saves a line each; the user's call, 2026-12-02, Hindi only).
- Question line = the number only: `## Q3.` (parts as on the paper, `## Q3. (a)`).
  Never copy the question text; the user matches answers to the paper by number.
  (The sample has full question text only because it rebuilds the user's old pages.)
  Choice questions ("answer any 10 of 12", "any 6 of 8"): answer **only the first N**
  in paper order and skip the rest (the user's rule, 2026-11-02).

## Which shape, by subject (the user's call, 2026-11-06)

The 2 / 5 / 10 point layout above is for HRM-style theory papers. Two subjects differ:

- **Accounting standards:** follow the notes. A theory answer opens with a short paragraph, then points where the standard itself lists items (benefits, types, conditions, methods, levels). A problem is a working and a table, with one line for the result. Do not force exactly 5 or exactly 10 points.
- **English:** paragraphs. Short notes and long answers are written in prose, the way the English notes are written. Do not turn them into numbered points.
- **English business letters (Part II):** every letter has all the parts in the workbook (`notes/english/harvest-ii-workbook.md`,
  Unit II) and the teacher's models (`notes/english/model-business-letters.md`): a letterhead of four lines, one under the other
  as the printed textbook sets them (`notes/english/textbook-letters-unit.pdf`): `Web: …`, `E-mail: …`, `Telephone: …`, `Mobile: …`
  (make sensible ones up; the user's call, 2026-12-03, replacing the teacher's two-line form), then the firm's name
  and address, `Ref. No.: CODE/ENQ|QUO|ORD|COM|REP/nn/year`, the date, `To` and the receiver's address, `Dear Sir,`, `Sub:`, the body,
  `Yours faithfully,` and the signature. A circular has no `To`: `CIRCULAR`, `Date: …`, `Circular No.: …`, `Dear Customers,`
  (the user's call, 2026-12-03, after the letters had been missing these parts).
- **Hindi, सप्रसंग व्याख्या (4 marks):** the teacher's three parts (`notes/hindi/vyakhya-4-marks-format.md`, the user's rule, 2026-12-02), each its own paragraph:
  (a) **प्रसंग:** पाठ का नाम, लेखक का नाम ("प्रस्तुत अवतरण '…' एकांकी से लिया गया है। इसके लेखक … हैं।");
  (b) **संदर्भ:** किसने, किससे कहा? कब? (one sentence); (c) **स्पष्टीकरण:** क्यों? (3–4 sentences: the moment in the play and what the line means).
  No विशेषता part, and प्रसंग/संदर्भ are not the other way round.
- **Hindi section order:** Section I (one-word answers, as a numbered list) is printed last, after VI (अनुवाद);
  the other sections keep the paper's order (the user's call, 2026-12-02).

## Size: the user prints 9-in-1

The user prints 9 pages per A4 sheet (each page shrinks to ~0.31). History, all on
2026-11-02: 1× (8.5 pt answers) printed at 2.8 pt, blurred. 2.2× was "too big, more
pages"; 1.8× readable but 12–14 pages for what was 4; 1.6× gave 9 pages. One column was
rejected: two columns per page is the user's rule ("1 sheet divided into 2"). The user
then said only the answers matter (question numbers and section titles just need to be
identifiable) and chose **10 pt answer text in the original layout** (`SCALE` 1): the
HRM answers take 5 pages, about 3.2 pt on the 9-in-1 sheet, sent for a test print.
Don't change the size or columns without asking.

## Three blank pages (the user's call, 2026-11-06)

When a PDF is ready, ask in the same message: "Add 3 blank white pages at the end for printing?" Add them only after the user says yes. The blanks are empty A4 pages so one print job is easy to tell apart from the next. Never add them silently. Leave the type size, columns, and the answer pages as they are. The PNG previews stay of the answer pages only.

## Hindi papers

Write Hindi answers in Devanagari as usual. `render.py` sees the Devanagari, switches to
Windows' Nirmala UI font (Arial has no Hindi letters) and turns on HarfBuzz shaping
(`uharfbuzz` in requirements.txt). Without shaping, vowel signs land in the wrong place
("किसी" prints as "कसिी"), so check that `uharfbuzz` imports before rendering Hindi.

## Don't change the look by accident

Colours, sizes and spacing in `render.py` were measured off the reference pages in
`samples/hrm-question-bank/reference/` (Letter, 1236 × 1600 px). Deliberate changes
since: answer text 10 pt with 12.05 pt lines and 12.8 pt hanging indent (was 8.5 /
10.25 / 10.9), the question line 8.5 pt (it holds only the number now), table text
7.4 pt (was 6.45), and a table's first column widens to fit its longest word. Since 2026-12-02, **Hindi papers only** (the user's call; render.py turns it on when the
paper has Devanagari): a short section title shares the line with what follows (`II  Q1.`, `I  1. …`), and there are
no horizontal rules under titles or question numbers. Other subjects keep the rules and their own title lines. After any
change to `render.py`, re-render `samples/hrm-question-bank/numbers-only.md` (the real
format) and `answers.md`, look at the pages, and make sure no column ends with a
question number or sub-heading. To judge the 9-in-1 print, put the PDF pages 3×3 on A4
at 300 DPI and read a crop at 1:1.
