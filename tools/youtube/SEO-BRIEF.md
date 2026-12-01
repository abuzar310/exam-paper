# YouTube SEO brief: B.Com 3rd Sem lessons (Davangere University, SEP)

Checked in the repo: the Hindi paper is **SEP 2024-25** (official syllabus, page 12) and the English paper is
**SEP 2025-26** (Q.P. 54302). Both papers are for **B.Com and BBA** 3rd semester (`notes/hindi/syllabus-and-paper-pattern.md`,
`notes/english/harvest-ii-workbook.md`).

## Findings, and what we do about each

1. **Title, thumbnail and description drive discovery. Tags barely matter, except for misspellings** (YouTube Help, tags).
   We do: tags hold the real local phrases and the spellings students use (Kirubankal, Kirabunkal, Koregaon,
   Davanagere, Saccha/Sachcha Swaroop, Sookhi Daali). Each video stays under 480 of the 500 characters.
2. **Put the important words first, and episode numbers and branding at the end. Phones show about the first 50-70 characters.**
   We do: lesson name first (Devanagari, then Roman for Hindi), then "Summary & Exam Answers", then
   "B.Com 3rd Sem Hindi/English", then "SEP | Davangere University" where it fits in 100 characters. The lesson number
   goes only on the thumbnail and in the description.
3. **The niche is small and local, so precise keywords win.** The channels that rank (SBN Learning zone, Horizon Classes,
   "Question papers channel") get hundreds to about 4k views with "Davangere University", "SEP" and "3rd sem B.Com".
   Broad searches are owned by others: "Do Kalakar" by ICSE videos of Mannu Bhandari's story (600k+ views), and
   "The Overcoat" by Osmania University Telugu channels.
   We do: titles say "Ekanki" and the author, plus B.Com 3rd Sem and Davangere University. The Do Kalakar description
   says plainly that it is not the ICSE story, so ICSE students don't click and leave.
4. **To most of YouTube, "DU" means Delhi University.**
   We do: titles and descriptions spell out "Davangere University". "DU" appears only on the thumbnail badge, which local
   students will read correctly.
5. **Viewers see the first lines of a description before "more". Each description should be unique and repeat 1-2 main words from the title** (YouTube Help, descriptions).
   We do: line 1 says what the video is (keywords). Line 2 says what's inside. Then a 2025-paper note ("came in parts I, II, III, IV"),
   "Lesson N of M", chapters, the playlist link, the site link, "Made by Abuzar" and 3 hashtags.
6. **Chapters need a first timestamp of 0:00, at least 3 chapters and at least 10 s each** (YouTube Help). They appear as key moments, and
   since late 2025 search results jump to the chapter that matches the search (r/youtube, Nov 2025).
   We do: the 18 long lessons get 8-20 chapters each. They are timed from the slides (`chapters.py`) and named the way students search
   (व्याख्या (Annotation), टिप्पणी, "Short note: The station master at Masur", "2025 paper Q3.4: complaint letter solved").
   The 11 short revision lessons get none.
7. **Hashtags:** up to 3 show above the title. With more than 60, YouTube ignores all of them, and over-tagging can get a video removed.
   We do: exactly 3 per video, e.g. `#BCom3rdSem #DavangereUniversity #EkankiKunj`.
8. **Thumbnails:** 90% of the best-performing videos use custom thumbnails (YouTube Help). Use a readable font and a simple, consistent
   style. Keep text to 3-5 words. Leave the bottom-right clear for the duration stamp. Upload at 1280x720 or larger.
   We do: 29 thumbnails, one colour per course (plays red, essays green, English blue, revision purple). The name is huge and
   auto-fitted. Each has a "DU · B.Com 3rd Sem · SEP" badge, the lesson number, and the lessons' own character-disc art.
   No faces or logos. 0.64-0.76 MB each.
9. **Spam and misleading-metadata policy:** no malicious clickbait. Excessive tags in a description are a violation. There is a new
   clause against mass-produced, near-identical videos.
   We do: no "100% pass", "official" or "guaranteed questions". There is one honest spelling note per story. Every description is
   unique and lists that lesson's own content. The channel description says it is a student's channel, not the university's.
10. **Playlists are searchable and keep viewers watching.**
    We do: the 4 playlists get keyword titles and descriptions. `upload.py` reuses the existing playlist IDs (by course ID, or by
    old title) and renames them with `playlists.update`, so no duplicates.
11. **Exam season:** last year's papers were sat in Dec 2025 / Jan 2026, so this year's exams are likely weeks away (no 2026 timetable found).
    YouTube's advice is a steady schedule that fits notable dates.
    We do: publish the 1080p set now, in course order. Then add Shorts through the exam weeks.
12. **Shorts as a funnel:** a Short can link to a long video ("related video", Studio only, needs advanced features). Shorts are
    distributed by the feed, so the hook and captions matter.
    We do (next step, not built): cut each lesson's existing "1 मिनट Recap" slide (30-47 s) into a vertical Short, and set the
    full lesson as its related video.
13. **Test & Compare** (Studio, desktop, advanced features) A/B-tests up to 3 titles and/or thumbnails, and the winner is decided by watch time.
    We do: after a week, test the two most-viewed lessons (e.g. Devanagari-first vs Roman-first title, or a red vs a dark thumbnail).
14. **AI disclosure** is required for realistic synthetic content (a real person, place or event). The lessons are animated and the
    narrator (Sarvam voice) is not a real person, so disclosure isn't required. YouTube may still auto-label AI audio.
    We do: leave `containsSyntheticMedia` unset. The decision is the user's ("AI use" in Studio).
15. **Search reads text, and burned-in subtitles are pixels.** The English lines in the Hindi videos are not searchable.
    Optional: upload the beat scripts as caption tracks (`captions.insert`, 400 units each). Not built.

Limits: `videos.insert` now has its own 100-per-day bucket. Everything else in a full run costs roughly 3,000 to 3,800 of the 10,000 daily units.
The real cap is the channel's own daily upload limit (the first run stopped after 10 uploads).

## Sources used

- YouTube Help (read 2026-12-01): Video chapters (answer 9884579), Add tags (146402), Spam policy (2801973),
  Custom thumbnails (72431), Thumbnail & title tips (12340300), Tips for video descriptions (12948449),
  Hashtags (6390658), A/B test titles & thumbnails (13861714), Handles (11585688) and changing them (15920820),
  Manage channel profile (2657964), Channel layout (3219384), Add a related video to Shorts (14075157),
  Upload schedule tips (13616979), Explore trends / research (11962757), Disclosing GenAI content (14328491).
- YouTube Data API v3 docs: channels.update, channels resource, thumbnails.set, playlists.update, videos.update,
  quota costs (developers.google.com/youtube/v3).
- vidIQ, "YouTube SEO in 2026", and "YouTube Thumbnail Design Tips: Best Practices for 2026" (500-video study, June 2026).
- Reddit, through Agent Reach search (snippets only, because the threads were blocked): r/youtube "skipping to chapters … based off of search" (Nov 2025);
  r/SmallYoutubers "Does the education niche break the rules of catchy thumbnails?" (Sep 2025); r/NewTubers "Will
  educational channels get demonetized for identical format?" (Oct 2026).
- `seo/competitors.json`: YouTube API search, India region, 10 queries.
