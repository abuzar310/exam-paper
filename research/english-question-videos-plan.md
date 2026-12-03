# English question videos: plan (agreed 3 Dec 2026)

**Changed on 3 Dec 2026 (his word):** ONE long video that explains all 58 predicted questions (chapters per question),
and the 6 existing English lesson videos remade with proper illustrated animation (same narration, so no new voice).
Pictures come from Codex: the list is `research/english-art-shotlist.md`. The per-question plan below still describes
each question's segment inside the long video.

**What:** one short video (about 2 minutes, 1080p) for each of the 58 answers in
`papers/english-predicted-questions/answers.md` (22 short notes, 25 long answers, 10 letters, commercial terms).
His goal: "a reel that plays in my mind while writing the exam". Pilot first: **Q1 Akaki's office**; he approves the look,
then the rest. Later: 60-second vertical Shorts from the same assets, a night-before 10-minute replay, memory-map PDFs.

**Voice:** Sarvam bulbul:v3, en-IN, pace 0.82 (like the English lessons). On 3 Dec 2026 the key had "No credits available";
he chose to top it up (same account = same key works; a new key goes in the environment's Network secrets for
api.sarvam.ai, header api-subscription-key). edge-tts (Microsoft) cannot connect from the cloud machine (TLS through the proxy).

## The shape of every question video

1. **Question card** (3 s): the question as on the paper.
2. **Memory scene:** one illustrated place where every answer point is an object (memory palace). The camera walks
   object to object; each lights up, its key words appear, the voice says the point (from the answer, his wording).
3. **Cue chain:** the objects' names in order, read out ("Plate, Clock, Quill, Calm, Window, Ladder").
4. **Recall test** (8 s): the scene with labels hidden, a countdown, "say the points", then the labels come back.
5. **Exam replay:** the answer is handwritten on a ruled answer sheet, point by point, each point with its object's
   icon in the margin. This is the picture to remember in the exam hall.
6. End card "Made by Abuzar" (tools/hindi-course/brand.py).

Each story keeps one look: The Overcoat = snowy St Petersburg, blue-grey and lamp-orange; Kirubunkal = the village
under the stone, night and lantern; Goregaon = the dusty road and bullock cart, ochre; letters = a letter drawn as a
house (roof = sender's address, window = date, door = subject...).

## Pilot script: Q1 Akaki's office (source: the Q1 answer)

| # | Object in the room | Point (spoken) |
|---|---|---|
| 0 | — | "Question one. Write a short note on Akaki's office. Picture his office: six things in this room give you the whole answer." |
| 1 | Door plate "Government Department, St Petersburg" + a low step of a rank ladder | Akaki Akakievich is a low-ranking government clerk in St Petersburg. This office is where he spends most of his life. |
| 2 | Wall clock turning like machine gears | Gogol uses the office to show the dull, mechanical life of ordinary clerks. |
| 3 | Desk: ink pot, quill, a pile of papers | The office is simple. Akaki's only duty is copying official documents, and he does it with care and accuracy. |
| 4 | Akaki, calm, still writing | He stays patient and goes on with his work. |
| 5 | Window showing his small room at night, Akaki copying | He enjoys copying so much that he copies papers at home. For Akaki, the office is his whole world. |
| 6 | A tall ladder of ranks with a big chair at the top | The office also stands for the rigid Russian bureaucracy, where rank matters more than character. |
| — | Cue chain | "Plate, Clock, Quill, Calm, Window, Ladder." |
| — | Recall test | "Close your eyes and walk through the room. Can you say all six points?" (countdown) |
| — | Exam replay | "This is how you write it in the exam." The three paragraphs of the answer, handwritten. |

## How to build (existing tools)

- Engine: `tools/hindi-course/` (animate.py builds slides from a script, scene.js = GSAP scenes and camera moves,
  frames.js = Playwright frame capture, brand.py = corner label and end card). Renders 1080p (`RENDER_SCALE=1.5`),
  resumable (`RESUME_AFTER`); a cloud machine sleeps without a running background task, so keep a watchdog running.
- New pieces needed: illustrated scene backgrounds (SVG/HTML), the object-hotspot walk, the handwriting replay
  (a handwriting web font, ruled-paper page, text revealed stroke by stroke), the recall countdown.
- Site: a new course `papers/english-questions-animated/course.json` (subject english) in `site/subjects.json` courses.
- YouTube: add a playlist to `tools/youtube/make_manifest.py`, thumbnails in the illustrated style (tools/youtube/thumbs2.js),
  upload with `tools/youtube/upload.py` (needs a fresh token, EasyBComClass channel).
