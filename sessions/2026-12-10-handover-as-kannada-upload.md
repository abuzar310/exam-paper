# Handbook, 10 Dec 2026 (IST): add the Kannada audio tracks to the 5 Accounting Standards videos (local Claude, Chrome)

Written by the cloud "Exam paper" session for the Claude agent on Abuzar's laptop. His word (10 Dec 2026): we make only the
audio; each Kannada track is added to the same YouTube video as a new audio track, and his local Claude does it in Chrome.
The same job was done for the 6 Business Statistics videos on 9 Dec (`sessions/2026-12-09-handover-kannada-upload.md`).

## What to do

Put one Kannada audio track on each of these 5 videos. YouTube has no API for audio tracks: it is done in YouTube Studio,
in a desktop browser, signed in as the channel **EasyBComClass**. No new video is uploaded.

| # | Video | YouTube id | Studio page (Languages) | Video length |
|---|---|---|---|---|
| 1 | AS 2 Inventory, AS 10 Revaluation, AS 28 Impairment | Ht_TuFt8o9g | https://studio.youtube.com/video/Ht_TuFt8o9g/translations | 628.3 s |
| 2 | AS 15 Employee Benefits | XrJvs5x0EFQ | https://studio.youtube.com/video/XrJvs5x0EFQ/translations | 639.1 s |
| 3 | AS 9 Revenue, AS 7 Construction Contracts | UCsI0hG7NSI | https://studio.youtube.com/video/UCsI0hG7NSI/translations | 613.4 s |
| 4 | AS 13 Investments | 8rTE7paG2Zg | https://studio.youtube.com/video/8rTE7paG2Zg/translations | 630.4 s |
| 5 | AS 16 Borrowing Costs | fa5Vy44379I | https://studio.youtube.com/video/fa5Vy44379I/translations | 605.2 s |

The videos go public on 10 Dec 2026 at 4:00 PM IST. The tracks can go on before or after that.

### The audio files
- Repo `abuzar310/exam-paper`, branch **`claude/videos-business-statistics`**, folder
  `papers/accounting-standards-problems-animated/kannada/`: one `<video name>-kannada.m4a` per video (for example
  `accounting-standards-1-inventory-revaluation-impairment-kannada.m4a`). Each is exactly its video's length, -16 LUFS.
- Get them: `git fetch origin claude/videos-business-statistics` then
  `git checkout FETCH_HEAD -- papers/accounting-standards-problems-animated/kannada/` (or check out the branch).
- Upload only a track whose length matches its video (±0.1 s): `ffprobe -v error -show_entries format=duration -of csv=p=0 <file>`.
  If a video's track is not on the branch yet, it is still being made: skip that one and say so.
- **The browser upload takes files under 10 MB** (learned on 9 Dec). Make a smaller copy first, same length, and
  upload that copy; leave the repo files as they are:
  `ffmpeg -i <name>-kannada.m4a -c:a aac -b:a 96k -ac 1 <name>-kannada-upload.m4a`
  If Studio refuses .m4a: `ffmpeg -i <name>-kannada.m4a -c:a libmp3lame -b:a 128k -ac 1 <name>-kannada.mp3`

### Steps in Studio, for each video
1. Open the video's Studio page from the table (Languages / Subtitles).
2. If Studio asks for the video's language first, set it to **English**.
3. **Add language** → **Kannada**.
4. In the Kannada row, under **Audio** (dub): **Add** → choose the file → **Publish**. Then **Update** if Studio asks.
   Leave the Kannada title and description empty.
5. Studio may sit at "Processing… 95%" for 10–50 minutes before the track goes live (it did on 9 Dec). Start the next
   video meanwhile; don't upload the same file twice.
6. Check at the end: on each watch page (youtube.com/watch?v=<id>), Settings (gear) → **Audio track** offers Kannada,
   and the Kannada voice is in step with the picture (try about 2:00).

## Rules
- Only these 5 audio tracks. No change to titles, descriptions, thumbnails, playlists, privacy or the 4:00 PM schedule.
- No comments posted or deleted. Nothing else in Studio is changed.
- Studio uses his own browser sign-in; no key or token is needed. Never print or commit a secret.
- If anything is unclear (a button missing, an error, a track out of step), stop and ask him; don't work around it.
- When done: in `TASKS.md` on `claude/videos-business-statistics`, add a Done line with the date, the time it was checked
  and which videos have Kannada. Commit as `Abuzar <238496494+abuzar310@users.noreply.github.com>` (no AI co-author
  trailer) and push the same branch. Tell him which tracks are live and which are still processing.
