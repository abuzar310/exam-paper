# Hindi video course

Builds the Hindi self-study videos and the guide text from `lessons.py`.

- `lessons.py`: 11 lessons; each slide has `title`, `lines` (shown on screen and in the guide) and `say` (Hinglish voice, written in Devanagari so the Hindi voice reads it).
- `build.py OUTDIR [lesson_id ...]`: slides as HTML, screenshots with Playwright (`shots.js`), voice from Sarvam `bulbul:v3` (Hindi, pace 1.08; the network proxy adds the api.sarvam.ai key, so no key is in the code), video with ffmpeg (1280×720, 5 fps stills), and `OUTDIR/guide.md`.
- `check.js`: reports any slide whose text runs past the bottom of the screen.

If Sarvam runs out of credits, the old free voice was gTTS (`gTTS(text, lang="hi")`); it sounds robotic.
The guide on the site (`papers/hindi-study-guide/answers.md`) is `guide.md` plus the six play summaries and four essays from `papers/hindi-theory-bank/answers.md`, with the arrow and emoji symbols replaced (the PDF font lacks them).
