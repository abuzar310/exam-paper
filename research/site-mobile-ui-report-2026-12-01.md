# bcom3.vercel.app on a phone: findings and what to change

Tested live on Pixel 5 (393×727) and iPhone SE (375×608): screenshots, page length, tap-target sizes, axe accessibility scan. No page errors in the console.

## Errors

1. **Every course card says "· study guide"**, even the three new courses that have none (app.js `courseTile` hard-codes it).
2. **The camera button covers content.** It is a fixed 60×60 circle bottom-right on every page. It hides the lesson length ("15.1 min") on course pages, card arrows on home, and the "Answers" tag on subject pages. Most visitors are classmates who never upload, so it is clutter for them.
3. **Videos are not reachable from their subject.** Opening *Hindi* shows 4 papers and no link to the Hindi Plays, Essays or Preparation videos; *English* doesn't link the English course. A student who goes by subject never finds them.
4. **Contrast (axe, serious):** white text on orange `#bf6600` is 4.1:1 (needs 4.5:1). 4 "Start learning" pills on home and the lesson numbers 10–11 on the Preparation page.
5. **Heading order (axe, moderate):** the study-guide blocks jump from h2 to h4.
6. **Hindi course lessons are titled only in Devanagari** ("दो कलाकार — भगवतीचरण वर्मा"), which is hard for you to read. The older Preparation course already adds English ("Two Artists").

## Mobile layout problems (measured)

| Page | Length | Note |
|---|---|---|
| Home, Pixel 5 | 4.1 screens | first subject at 1,402 px, about 1.9 screens down |
| Home, iPhone SE | 5.6 screens | first subject at 1,604 px, 2.6 screens down; the first screen is only the headline and the print tip |
| Course page | 1.8–2.4 screens | fine |
| Hindi Preparation | 3.4–4.6 screens | the study-guide thumbnails make it long |

- **Home order:** a big headline, intro and print tip (about 420 px), then **4 tall course cards (about 820 px)**, and only then search and subjects. The thing people come for, a subject's papers, is the furthest down.
- **Small tap targets (under 44 px):** the header logo link (28 px tall), "Install app" and the bell (40 px), every Open/Download PDF button (40 px), the PNG download links (32 px).
- **Video list:** no picture per lesson, no "watched" mark, no "continue where you left off", and nothing points to the next lesson after one ends.

## Recommendations (highest value first)

| # | Change | Effort | Why it helps on a phone |
|---|---|---|---|
| 1 | Fix the "study guide" text; darken the orange to about `#a35400`; h4 → h3 | S | Removes the wrong label and both axe failures |
| 2 | **Home: search and subjects first.** Shrink the headline to one line, move the print tip to subject pages (it is about PDFs), and put the 4 courses in **one horizontal swipe row** of small cards under the subjects (or a single "Video lessons" card that opens a list) | S–M | First subject moves from about 2 screens down to the first screen; home goes from 4–5.6 screens to about 2 |
| 3 | **Segmented control at the top of home: Papers \| Videos**, sticky while scrolling | M | One tap switches between the two things people want; nothing is buried |
| 4 | **Link videos inside each subject:** a "Video lessons" row on Hindi (Plays, Essays, Preparation) and English | S | Students who browse by subject find the videos |
| 5 | Camera button: show it only after admin sign-in, or make it a small header icon; add bottom padding so nothing sits under it | S | Stops it covering lesson lengths and tags |
| 6 | Make every tap target at least 44 px (header items, PDF buttons, PNG links) | S | Fewer mis-taps at the print-shop counter |
| 7 | Hindi lesson titles in two lines: Roman/English first ("Do Kalakar — Two Artists"), Devanagari smaller under it | S | You can read the list at a glance |
| 8 | **Video list upgrades:** a poster frame per lesson (made from each video), a ✓ on watched lessons and a "Continue: Lesson 3 at 6:20" card on home (saved on the phone), 1× / 1.25× / 1.5× speed buttons, and "Next lesson ▶" when a video ends | M | Feels like a real course; resumes where you stopped |
| 9 | Optional bottom bar on phones: Papers · Videos · Search | M | Thumb-reach navigation; replaces scrolling back to the top |
| 10 | Study-guide pages: show page thumbnails collapsed behind "Show 7 pages" | S | Cuts the Preparation page from 3.4–4.6 screens to under 2 |

**Suggested first batch:** 1, 2, 4, 5, 6, 7 (all small). That fixes every error and makes the home page about half as long. Then 3 and 8.
