# Channel: from "Tech & Ai" to a B.Com study channel

**Chosen (2026-12-02): Easy B.Com Classes, handle `@EasyBComClasses`; set by him as "EasyBComClass", `@easybcomclass` (the fallback)** (fallbacks if taken: `@EasyBComClass`, `@EasyBCom.Classes`, `@EasyBComClassesDVG`). He wanted a "___ Classes" study brand without his name.

## Name options (first round, not chosen) (each 30 characters or fewer, plain, searchable, honest)

| # | Channel name | Chars | Handle idea | Why |
|---|---|---|---|---|
| 1 (recommended) | **B.Com Davangere · Abuzar** | 24 | `@BComDavangere` | Carries the two words students type ("B.Com", "Davangere"). "Abuzar" shows it's a person, not the university. It also still fits in 4th semester. |
| 2 | **Abuzar's B.Com Lessons** | 22 | `@AbuzarBCom` | A personal brand that's easy to say aloud in class. It's less searchable, so the titles have to carry "Davangere University". |
| 3 | **B.Com Study Davangere** | 21 | `@BComStudyDavangere` | The most search-shaped. Its weak spot: someone could read it as an institution, so the "not official" line in the description matters most for this one. |

I couldn't check whether the handles are free: youtube.com is blocked from this session. Check at youtube.com/handle. Fallbacks:
`@BComDavangereAbuzar`, `@bcom.davangere`, `@AbuzarStudies`. Handles must be 3-30 characters (letters, numbers, `_ - .` and `·`),
can't start or end with a separator, and can be changed twice in 14 days. The old handle stays reserved for 14 days.
Avoid "DU" in the name, because to most of YouTube it means Delhi University. Never use the university's logo, and never write "Official".

## Channel description (810 / 1000 characters; the keywords sit in the first 150)

> Animated B.Com and BBA 3rd semester lessons for Davangere University students (SEP syllabus): Hindi Ekanki Kunj plays, Hindi essays and anuvad, English stories, business letters and commercial terms, with exam answers.
>
> Made by Abuzar, a B.Com student at a college affiliated to Davangere University, for classmates who missed classes or need a quick revision before the exam. Each lesson follows the syllabus and the 2025 question paper: first the story or topic, then how to write the answers (annotations, short notes, 10-mark answers, letters).
>
> Playlists: Ekanki Kunj (all 6 plays), Hindi Nibandh and Anuvad, B.Com 3rd Sem English, Hindi Quick Revision.
>
> Notes, solved question papers and all lessons: https://bcom3.vercel.app/
>
> A student's own study channel, not an official Davangere University channel.

## Channel keywords (228 / 500 characters)

`"B.Com 3rd Sem" "Davangere University" "B.Com SEP syllabus" "BBA 3rd sem" "Ekanki Kunj" "Hindi nibandh" "B.Com English" "business letters" "commercial terms" "B.Com notes" Davanagere Chitradurga "exam answers" "animated lessons"`

The description, keywords, language (en), country (IN) and trailer are all in `seo/channel.json`. Apply them with
`python3 tools/youtube/upload.py --channel /tmp/claude-0/-home-user/2176a045-3f5c-5fc8-930b-9ea7f1caa4fe/scratchpad/seo/channel.json`
(copy the file to `tools/youtube/channel.json` first if you want to keep it).

## Home page (Studio > Customization > Layout)

1. **Trailer for people who haven't subscribed:** "B.Com 3rd Sem Hindi Paper: What to Study, What to Skip" (2 min). `--channel` sets it once it's uploaded.
2. **Featured video for returning subscribers:** दो कलाकार (Do Kalakar), the play asked in all four parts of the 2025 paper.
3. Sections, in this order:
   1. Playlist: **Ekanki Kunj, all 6 plays** (Hindi parts I-IV = 50 of 80 marks)
   2. Playlist: **B.Com 3rd Sem English** (stories, letters, commercial terms)
   3. Playlist: **Hindi Nibandh & Anuvad** (30 marks)
   4. Playlist: **Hindi Quick Revision** (11 short lessons, for the night before)
   5. **Shorts**, once the recap Shorts exist
   6. **Popular videos**

## What the API can and can't do (YouTube Data API v3 docs, read 2026-12-01)

`channels.update` takes **one part per call** (`brandingSettings`, `localizations` or `invideoPromotion`). It **overwrites every
mutable property of that part that you don't send**, so `upload.py --channel` fetches the current brandingSettings first and
changes only these fields.

- **Can set:** `brandingSettings.channel.description` (max 1000 characters), `.keywords` (space-separated, multi-word keywords in quotes, max 500 characters
  in total), `.defaultLanguage`, `.country`, `.unsubscribedTrailer` (a video ID), `.trackingAnalyticsAccountId`.
  It can also set `localizations.<lang>.title/.description` (translated name and description; needs defaultLanguage) and
  `status.selfDeclaredMadeForKids`.
- **Can't set:** the **channel name**. `brandingSettings.channel.title` must stay the current title or be left out, otherwise the call
  fails with `400 channelTitleUpdateForbidden`. It also can't set the **handle** or URL (not writable), the **profile picture**, the **links** on the channel
  page, the contact email, or the home-page layout. The banner goes through a separate call, `channelBanners.insert`, which isn't built.
- Per video, the API has no way to set end screens, cards, the Shorts "related video", Test & Compare, or a pinned comment.

## By hand in YouTube Studio

1. **Customization > Basic info:** set the **Name** to *Easy B.Com Classes* and the **Handle** to `@EasyBComClasses`. Under **Links**, put `https://bcom3.vercel.app/` first,
   because the first link shows next to the Subscribe button. Name and handle can each change only twice in 14 days.
2. **Customization > Profile:** profile picture and banner (your own art, e.g. the "Made by Abuzar" card style; no university logo).
3. **Customization > Layout:** trailer, featured video and the sections above.
4. **Settings > Channel > Feature eligibility:** intermediate features are already on (long uploads were allowed). That covers custom
   thumbnails. For the Shorts related-video link and Test & Compare, check whether **advanced features** are on.
5. **Settings > Upload defaults:** category Education. Keep "Allow automatic chapters" on; our own chapters override it.
6. **After the upload, for each lesson:** an end screen pointing to the next lesson and the playlist; a pinned comment with the playlist
   link; the "AI use" answer (see brief point 14).
7. **Old 720p copies:** the repo log says they were removed. Check in Studio > Content that none are left, because duplicates split views.
   `upload.py --prune-playlists` also clears playlist items that aren't the new uploads.
8. **A week later:** use Analytics > Trends (research) to see what students searched, and Analytics > Reach for CTR per video. Then
   run Test & Compare on the two most-watched lessons.
