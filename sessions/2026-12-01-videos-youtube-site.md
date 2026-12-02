# 2026-12-01 to 12-02: animated video courses, YouTube channel, phone layout

**Asked:** detailed animated videos (at least 8 minutes each) for the 6 Hindi plays, then the Hindi essays and translation, then English (in pure, simple English, no Hinglish). "Made by Abuzar" small in a corner and on an end card. All videos on the website. Then: upload everything to YouTube in one go, in 1080p, with SEO titles and thumbnails for Davangere University students, rename and optimise the channel, and reorganise the website for phones.

**Made:**
- Video engine `tools/hindi-course/` (animate.py + scene.js + frames.js + brand.py): GSAP slides captured with Playwright, Sarvam bulbul:v3 voice (cached per line), sound effects, branding. Renders 1080p by default since 1 Dec (frames at 1.5×, `RENDER_SCALE`); `rerender_hd.py` re-renders lessons from the cached voices; frames.js can resume after a machine restart (`RESUME_AFTER`).
- Courses on the site: `papers/hindi-plays-animated` (6), `papers/hindi-essays-animated` (6), `papers/english-animated` (6), plus the older `papers/hindi-study-guide` (11 short lessons). The site plays the 720p files from `main`.
- Website (deployed to bcom3.vercel.app, `main` fast-forwarded): subjects on the first phone screen, video courses as a swipe row and on their subject page, camera button in the header, 44 px tap targets, contrast and heading fixes, English names over Devanagari lesson titles. Report: `research/site-mobile-ui-report-2026-12-01.md`.
- YouTube (`tools/youtube/`): `make_manifest.py` (SEO titles, descriptions, chapters from slide timings, tags), `thumbs.js` + `thumbs/*.jpg` (29 thumbnails), `upload.py` (resumable upload, thumbnails, playlists, channel description/keywords, `--video-dir`, `--login` for a one-time sign-in on a PC), `CHANNEL.md` (channel plan and the Studio steps), `SEO-BRIEF.md`, `state.json` (video and playlist ids).
- Channel: "Tech & Ai", to be renamed by hand to **Easy B.Com Classes** (`@EasyBComClasses`). Phone-verified on 1 Dec (videos over 15 minutes allowed). Description and keywords set by the uploader.
- Backup: branch `backup/media` holds the 1080p videos and every voice line (lossless FLAC + `restore_voice.py`), so a cloud machine being wiped loses nothing.

**State on the morning of 2 Dec:** all 29 videos are on YouTube in 1080p with thumbnails and chapters, in 4 playlists. The last 10 finished rendering overnight (02:19 UTC; each checked: 1920×1080, sound, same length as the 720p file), went up with one fresh token, and every lesson on the site links to its video (deployed, checked live). He renamed the channel to **EasyBComClass** (`@easybcomclass`).

**Left:** in YouTube Studio, the site link and end screens, and delete the 4 "Upload failed" leftovers; AI artwork for thumbnails later (Google AI Studio key saved, but image models need billing turned on); rotate the Google key he pasted in chat.
