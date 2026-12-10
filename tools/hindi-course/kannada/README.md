# Kannada audio tracks for the 6 full Business Statistics videos (9 Dec 2026)

Each English line keeps its picture; a Kannada line is spoken from the moment the English line starts and ends before the
next one. The tracks are in `papers/business-statistics-problems-animated/videos/kannada/*-kannada.m4a`, each exactly as long as
its video (main part, then the silent 3.2 s end card), -16 LUFS like the English sound. They are meant for YouTube Studio:
Languages, Add audio track (desktop only, no API; YouTube is opening it to channels gradually).

Steps (run from this folder; `source ../../../.env.sarvam`-style keys as for build.py):
1. `python3 beats.py <video.mp4> work/strip-<n>.json`: the caption strip (y 996-1076) of every frame (ink, frame difference).
2. `python3 titles.py <video.mp4> beats/titles-<n>.json`: slide starts, from the title bar changing.
3. `python3 mapbeats.py <lesson module> <video basename>`: every line's start = the caption cross-fade (a burst of frame
   difference) inside its slide; with more bursts than lines, the biggest ones. Writes `beats/<basename>.beats.json`
   (start, next start, slot). Checked on 18 random lines: the caption changes to that line's caption at that time.
4. `python3 prep.py` writes `in/<n>.json` (each English line with `limit_s`); the Kannada was written from those, by the
   rules in `BRIEF.md`, into `text/<n>.json`. `python3 est.py text/<n>.json` checks the rules and estimates the length.
5. `python3 build_kn.py <n>`: Sarvam bulbul:v4-flash, kn-IN, speaker shubh_en_numbers, pace 1.0, temperature 0.8 (the
   trial he approved), every line cached in `work/<n>/` by its text; fitted to its slot (sped up at most x1.10), the
   engine's sound effects at the engine's moments, loudnorm -16 / -1.5. Writes `out/<base>-kannada.{wav,m4a}` and
   `out/<base>-kannada-preview.mp4`. It lists any line still too long.
6. `python3 fix.py <n> '<slide>-<line>=<new Kannada>' ...` voices a new version of a line and keeps it only if it fits.
Accounting Standards (10 Dec 2026): the same steps with `as-` names: `work/strip-as-<n>-….json`, `beats/titles-as-<n>-….json`,
`python3 prep.py as` → `in/as-<n>.json`, `text/as-<n>.json`, `build_kn.py as-<n>`, `fix.py as-<n> …`; videos are read from
`papers/accounting-standards-problems-animated/`, tracks go to `out/accounting-standards-<n>-…-kannada.*`.
Video 1's 8 trial lines (0-0..0-2, 3-2..3-6, `approved_keep`) use the trial's own voice files.
