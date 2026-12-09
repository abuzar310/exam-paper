# Handover, 9 Dec 2026 (IST): upload the Kannada audio tracks to YouTube (local desktop session)

Written by the cloud session for the session Abuzar opens in the Claude desktop app on his laptop. Branch with
everything: `claude/exam-paper-repo-recovery-jwjvsg` of `abuzar310/exam-paper`. His word for this job (9 Dec 2026):
"open a new local session so you can upload the new audio files of Kannada".

## What to do

Put one Kannada audio track on each of the 6 **full** Business Statistics videos (not the quick revisions).
YouTube has no API for this: it is done in YouTube Studio on a desktop browser ("Advanced features" are on for the
channel, EasyBComClass).

| # | Video | YouTube id | Studio page (Languages) | File |
|---|---|---|---|---|
| 1 | Mean, median, mode | EVVlyMdjwGA | https://studio.youtube.com/video/EVVlyMdjwGA/translations | `business-statistics-1-mean-median-mode-kannada.m4a` (718.6 s) |
| 2 | Standard deviation, CV | v2CR6yNmRgg | https://studio.youtube.com/video/v2CR6yNmRgg/translations | `business-statistics-2-standard-deviation-cv-kannada.m4a` (693.5 s) |
| 3 | Correlation, probable error | Kd7wMN529vU | https://studio.youtube.com/video/Kd7wMN529vU/translations | `business-statistics-3-correlation-probable-error-kannada.m4a` (518.5 s) |
| 4 | Regression equations | DAwm4y9Bmzs | https://studio.youtube.com/video/DAwm4y9Bmzs/translations | `business-statistics-4-regression-equations-kannada.m4a` (554.7 s) |
| 5 | GM, HM with logs | yIlaMtSUHIM | https://studio.youtube.com/video/yIlaMtSUHIM/translations | `business-statistics-5-gm-hm-logs-kannada.m4a` (515.7 s) |
| 6 | Tables and diagrams | fyTblYMHgXM | https://studio.youtube.com/video/fyTblYMHgXM/translations | `business-statistics-6-tables-diagrams-kannada.m4a` (554.5 s) |

Files: `papers/business-statistics-problems-animated/videos/kannada/` (AAC mono 48 kHz, each exactly its video's
length, -16 LUFS). Get them with `git fetch origin claude/exam-paper-repo-recovery-jwjvsg` and a checkout of that branch.

If Studio refuses .m4a, make MP3s first (same audio as the MP3s sent to him in chat on 9 Dec):
`ffmpeg -i <name>.m4a -c:a libmp3lame -b:a 192k <name>.mp3`

### Steps in Studio, for each video
1. Open the Studio page from the table (Languages / Subtitles page of that video).
2. If Studio asks for the video's language first, set it to **English**.
3. **Add language** → **Kannada**.
4. In the Kannada row, under **Audio** (dub), click **Add** → upload the file → **Publish**.
5. Check: Studio shows the Kannada audio as published. After processing, on the watch page, Settings (gear) → Audio
   track → Kannada plays the Kannada voice in sync with the video.

## Rules (from CLAUDE.md, and his calls)
- Only these 6 uploads. No change to titles, descriptions, thumbnails or privacy. "English & Kannada" in titles or
  descriptions only on his word.
- No comments posted or deleted without his word on the text.
- The YouTube sign-in (`secrets/youtube-login.json` in the private repo `abuzar310/abuzar-video-studio`) is for the
  API and is not needed here: Studio uses his own browser sign-in. Never commit or print a secret.
- When done: mark it in `TASKS.md` (Videos session entry, "Next: ... the tracks go on the 6 full videos"), commit as
  `Abuzar <238496494+abuzar310@users.noreply.github.com>` (no AI co-author trailer) and push the same branch.

## Also open (not for the upload session unless he asks)
- **Lessons for Ma'am's paper, 5 and 10 marks** (his ask, 9 Dec: "Teach me all the questions, all the problems, 5 marks
  and 10 marks"), paused on his word ("We will do it later"). Started in `papers/business-statistics-sample-dec-2026-lessons/`:
  `formulas.txt` and the drawn formulas in `f/` (general and with the paper's numbers, all checked by script). Still to
  write: `answers.md` with one lesson per question Q2–Q14 (what it asks, formula, steps with the reason for each, answer,
  trap; memory lines for the theory questions Q2, Q3, Q10; which questions to choose), using the same numbers as
  `papers/business-statistics-sample-dec-2026/answers.md`; render both layouts, site build, hand over.
- The blank-pages question is unanswered for the formula sheet, the selected answers and the typed question paper.
