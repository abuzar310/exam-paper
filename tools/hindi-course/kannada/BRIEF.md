# Writing the Kannada voice lines for one Business Statistics video

The channel EasyBComClass has 6 English animated videos (B.Com 3rd sem, Davangere University). Each video is a list of
spoken lines; each line starts at a fixed moment, while a caption and an animation are on screen. We are adding a
Kannada audio track: every English line gets one Kannada line, spoken by a TTS voice (Sarvam bulbul, kn-IN, speaker
`shubh_en_numbers`, which reads digits in English). The Kannada line starts where the English line starts and must
finish within `limit_s` seconds, so the picture and the voice stay together.

## Your files
- Input: `tools/hindi-course/kannada/in/<N>.json`: `lines`, each with `id` (slide-line), `slide_title`,
  `caption` (the text on screen during the line), `en` (what the English voice says), `limit_s`, `quiz_pause_after`, `kn` ("").
- The lesson itself, for context (what is on screen, the table, the working):
  `/home/user/exam-paper/tools/hindi-course/plays/<module>.py` (read it; `bs_common.py` in the same folder has shared helpers).
- Output: `tools/hindi-course/kannada/text/<N>.json`: the same JSON with every `kn` filled in
  (write it with Python, `json.dump(..., ensure_ascii=False, indent=1)`). Keep every other field and the order as is.
- Checker: `python3 tools/hindi-course/kannada/est.py tools/hindi-course/kannada/text/<N>.json`.
  Run it until no line is EMPTY, TOO LONG, has LATIN LETTERS or breaks the NAMING RULE. "caption numbers not heard" is
  a hint only: fix it when the number really is said in the English line, ignore it otherwise.
- Do not touch any other file. Do not call any TTS or network service.

## How the Kannada should sound
Spoken classroom Kannada, the way a friendly B.Com lecturer in Davangere explains a problem to students: simple,
colloquial (ಅಂದ್ರೆ, ಮಾಡ್ತೀರ, ತಗೊಳ್ಳಿ, ಆಮೇಲೆ, ಹೀಗೇ, ನೋಡಿ), short sentences. Not bookish or formal Kannada. These lines
were approved by the channel owner; copy their style:
- "ಈ ಟೇಬಲ್ ನೋಡಿ. ಒಂದೇ ಪ್ರಶ್ನೆ, ಮೂರು ಉತ್ತರ: ಮೀನ್, ಮೀಡಿಯನ್, ಮೋಡ್. 10 ಮಾರ್ಕ್ಸ್."
- "ವಿಡಿಯೋ ಮುಗಿಯೋಷ್ಟರಲ್ಲಿ, ಇದನ್ನ 5 ಸ್ಟೆಪ್‌ನಲ್ಲಿ ಸಾಲ್ವ್ ಮಾಡ್ತೀರ. ಟೆನ್ಷನ್ ಬೇಡ!"
- "ಕೊನೆವರೆಗೂ ನೋಡಿ. ಇದೇ ಟೇಬಲ್‌ನ ಮೋಡ್‌ನಲ್ಲಿ ಒಂದು ಟ್ರ್ಯಾಪ್ ಇದೆ, ಅದರಿಂದ ಮಾರ್ಕ್ಸ್ ಹೋಗಬಹುದು. ಅದು ಎಲ್ಲಿದೆ ಅಂತ ತೋರಿಸ್ತೀನಿ."
- "ಸ್ಟೆಪ್ 2. ಅಸ್ಯೂಮ್ಡ್ ಮೀನ್ ಎ ಆರಿಸಿ. ಎ ಅಂದ್ರೆ ನಾವೇ ತಗೊಳ್ಳೋ ಒಂದು ಮಿಡ್ ವ್ಯಾಲ್ಯೂ, ಟೇಬಲ್ ಮಧ್ಯದ ಹತ್ತಿರ: 55. ಕ್ಲಾಸ್ ವಿಡ್ತ್ ಸಿ, 10. ಯಾಕೆ? ಸಣ್ಣ ನಂಬರ್ಸ್, ಕಮ್ಮಿ ಮಿಸ್ಟೇಕ್ಸ್."
- "ಈಗ ಟೇಬಲ್. ಎಕ್ಸಾಮ್‌ನಲ್ಲಿ ಬರೆಯೋ ಹಾಗೆ, ಒಂದೊಂದೇ ಕಾಲಮ್. ಮೊದಲು ಕ್ಲಾಸ್‌ಗಳನ್ನ ಕಾಪಿ ಮಾಡಿ: 20 ರಿಂದ 30, 30 ರಿಂದ 40, ಹೀಗೇ 70 ರಿಂದ 80."
- "ಆಮೇಲೆ ಫ್ರೀಕ್ವೆನ್ಸಿ, ಇದೂ ಪ್ರಶ್ನೆಯಿಂದಾನೇ: 5, 12, 20, 13, 20, 6. ಕೆಳಗಡೆ ಟೋಟಲ್: ಎನ್ ಈಕ್ವಲ್ಸ್ 76."
- "ಈಗ ಮಿಡ್ ವ್ಯಾಲ್ಯೂ ಎಕ್ಸ್. ಲಿಮಿಟ್ ಕೂಡಿಸಿ, ಅರ್ಧ ಮಾಡಿ: 20 ಪ್ಲಸ್ 30, ಬೈ 2, 25. ಆಮೇಲೆ 35, 45, 55, 65, 75."
- "ಡಿ ಡ್ಯಾಶ್ ಅಂದ್ರೆ, ಎಕ್ಸ್, ಎ ಇಂದ ಎಷ್ಟು ಕ್ಲಾಸ್ ದೂರ ಇದೆ ಅಂತ: ಎಕ್ಸ್ ಮೈನಸ್ 55, ಬೈ 10. 25 ಮೈನಸ್ 55, ಮೈನಸ್ 30. ಬೈ 10, ಮೈನಸ್ 3. ಆಮೇಲೆ ಮೈನಸ್ 2, ಮೈನಸ್ 1, 0, 1, 2. ಎ ಗಿಂತ ಕೆಳಗೆ ಮೈನಸ್, ಮೇಲೆ ಪ್ಲಸ್."

## Rules
1. **Same content, same order.** Each Kannada line says what its English line says, in the same order, because the
   animation shows each figure as it is said. Every number and every step in the English line stays. You may drop
   English filler ("Okay", "Right", "So") to fit. Add nothing that is not in the lesson: no new facts, numbers or claims.
2. **Make it clearer where there is room.** The owner once complained that a video didn't say where the assumed mean A
   came from or how d′ is worked out. When a symbol or step is first used in a problem (A, c, d′, fd′, N, cf, L, h, x̄,
   small x and y, Σ, log, reciprocal ...) and the line has spare time, say in a few words what it is or how it is got,
   as in the approved lines above, using only what the lesson itself shows.
3. **Script.** Kannada script only, plus digits and punctuation (. , : ? !). No Latin letters at all: English words and
   letters are written in Kannada letters (see the glossary). Use the zero-width non-joiner as in "ಸ್ಟೆಪ್‌ನಲ್ಲಿ" when a
   Kannada ending is joined to an English word.
4. **Numbers.** The voice reads digits in English, so write numbers as digits, said the way the English line says them
   (the `en` text spells them in words):
   - whole numbers: "seventy-six" → 76; "ten marks" → 10 ಮಾರ್ಕ್ಸ್.
   - decimals: digit by digit after ಪಾಯಿಂಟ್: "forty point six seven" → 40 ಪಾಯಿಂಟ್ 6 7; "zero point six seven four five" →
     0 ಪಾಯಿಂಟ್ 6 7 4 5. Never write 40.67 or 40 ಪಾಯಿಂಟ್ 67.
   - numbers read digit by digit in English ("five four three two two", "log three four six eight") → 5 4 3 2 2.
   - minus: ಮೈನಸ್ 3; fractions and division: 10 ಬೈ 13; per cent: 25 ಪರ್ಸೆಂಟ್.
   - Spell symbols as words, as the English says them: ಪ್ಲಸ್, ಮೈನಸ್, ಇಂಟು (into, ×), ಬೈ (by, ÷), ಈಕ್ವಲ್ಸ್, ಸಿಗ್ಮಾ,
     ಸ್ಕ್ವೇರ್, ರೂಟ್, ಎಕ್ಸ್ ಬಾರ್, ಡಿ ಡ್ಯಾಶ್.
5. **Time.** The checker estimates the spoken time (1/14.5 s per character, digits left out, plus 0.6 s per number) and
   compares it with `limit_s`. Fill most of the time when the English line is full of content (aim for 75-100% of the
   limit), but never go over it. Lines with `quiz_pause_after` (a "Pause and think" countdown follows) must end in time,
   so keep those at 90% of the limit or less. Very short limits (under about 4 s) need very short lines.
6. **Naming rule (strict).** Questions from the class's own question set are always "Extra practice question" →
   "ಎಕ್ಸ್‌ಟ್ರಾ ಪ್ರ್ಯಾಕ್ಟೀಸ್ ಕ್ವೆಶ್ಚನ್". Never say ma'am, teacher, madam, sample paper, model paper, college paper, or
   any date for them. The previous year paper is "ಪ್ರೀವಿಯಸ್ ಇಯರ್ ಪೇಪರ್" (with its Q.P. code read as the English line does).
7. Calls to action as in English: subscribe → "ಸಬ್‌ಸ್ಕ್ರೈಬ್ ಮಾಡಿ", screenshot → "ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ತಗೊಳ್ಳಿ",
   pause the video → "ವಿಡಿಯೋ ಪಾಸ್ ಮಾಡಿ". The channel is "ಈಸಿ ಬಿ ಕಾಮ್ ಕ್ಲಾಸಸ್".
8. Lines with `"approved_keep": true` (video 1 only) were approved by the owner: copy them unchanged.

## Glossary (use these spellings in every video)
ಮೀನ್ mean · ಮೀಡಿಯನ್ median · ಮೋಡ್ mode · ಅಸ್ಯೂಮ್ಡ್ ಮೀನ್ assumed mean · ಆಕ್ಚುಯಲ್ ಮೀನ್ actual mean · ಕ್ಲಾಸ್ class ·
ಕ್ಲಾಸ್ ಇಂಟರ್ವಲ್ class interval · ಕ್ಲಾಸ್ ವಿಡ್ತ್ class width · ಫ್ರೀಕ್ವೆನ್ಸಿ frequency · ಕ್ಯುಮುಲೇಟಿವ್ ಫ್ರೀಕ್ವೆನ್ಸಿ cumulative frequency ·
ಮಿಡ್ ವ್ಯಾಲ್ಯೂ mid-value · ಲೋವರ್ ಲಿಮಿಟ್ lower limit · ಮೀಡಿಯನ್ ಕ್ಲಾಸ್ median class · ಮೋಡಲ್ ಕ್ಲಾಸ್ modal class · ಕಾಲಮ್ column ·
ರೋ row · ಟೋಟಲ್ total · ಫಾರ್ಮುಲಾ formula · ಸ್ಟೆಪ್ step · ಆನ್ಸರ್ answer · ಸಿಂಪಲ್ ಸೀರೀಸ್ simple series · ಸ್ಟ್ಯಾಂಡರ್ಡ್ ಡೀವಿಯೇಶನ್ standard deviation ·
ಡೀವಿಯೇಶನ್ deviation · ಸ್ಕ್ವೇರ್ square · ಸ್ಕ್ವೇರ್ ರೂಟ್ square root · ಕೋಎಫಿಶಿಯಂಟ್ ಆಫ್ ವೇರಿಯೇಶನ್ coefficient of variation · ಸಿ ವಿ CV ·
ಕನ್ಸಿಸ್ಟೆಂಟ್ consistent · ಕೊರಿಲೇಶನ್ correlation · ಕೋಎಫಿಶಿಯಂಟ್ coefficient · ಪ್ರಾಬಬಲ್ ಎರರ್ probable error · ಪಿ ಇ PE ·
ಸಿಗ್ನಿಫಿಕೆಂಟ್ significant · ರಿಗ್ರೆಶನ್ regression · ರಿಗ್ರೆಶನ್ ಈಕ್ವೇಶನ್ regression equation · ರಿಗ್ರೆಶನ್ ಕೋಎಫಿಶಿಯಂಟ್ regression coefficient ·
ಜಿಯೋಮೆಟ್ರಿಕ್ ಮೀನ್ geometric mean · ಹಾರ್ಮೋನಿಕ್ ಮೀನ್ harmonic mean · ಲಾಗ್ log · ಆಂಟಿಲಾಗ್ antilog · ಲಾಗ್ ಟೇಬಲ್ log table ·
ಕ್ಯಾರೆಕ್ಟರಿಸ್ಟಿಕ್ characteristic · ಮ್ಯಾಂಟಿಸಾ mantissa · ಮೀನ್ ಡಿಫರೆನ್ಸ್ mean difference · ರೆಸಿಪ್ರೋಕಲ್ reciprocal · ಟೇಬಲ್ table ·
ಡಯಾಗ್ರಾಮ್ diagram · ಬಾರ್ ಡಯಾಗ್ರಾಮ್ bar diagram · ಸಬ್-ಡಿವೈಡೆಡ್ ಬಾರ್ sub-divided bar · ಪರ್ಸೆಂಟೇಜ್ ಬಾರ್ percentage bar ·
ಮಲ್ಟಿಪಲ್ ಬಾರ್ multiple bar · ಹಿಸ್ಟೋಗ್ರಾಮ್ histogram · ಪೈ ಡಯಾಗ್ರಾಮ್ pie diagram · ಪರ್ಸೆಂಟ್ per cent · ಪರ್ಸೆಂಟೇಜ್ percentage ·
ಟೈಟಲ್ title · ಕ್ಯಾಪ್ಶನ್ caption · ಸ್ಟಬ್ stub · ಬಾಡಿ body · ಸೋರ್ಸ್ source · ಫುಟ್‌ನೋಟ್ footnote · ಸ್ಕೇಲ್ scale · ಇಂಡೆಕ್ಸ್ index ·
ಮಾರ್ಕ್ಸ್ marks · ಎಕ್ಸಾಮ್ exam · ಟ್ರ್ಯಾಪ್ trap · ರೂಲ್ rule · ಚೆಕ್ check · ಶಾರ್ಟ್‌ಕಟ್ shortcut · ಕ್ಯಾಲ್ಕುಲೇಟರ್ calculator.
Letters: ಎ ಬಿ ಸಿ ಡಿ ಇ ಎಫ್ ಜಿ ಎಚ್ ಐ ಜೆ ಕೆ ಎಲ್ ಎಮ್ ಎನ್ ಒ ಪಿ ಕ್ಯೂ ಆರ್ ಎಸ್ ಟಿ ಯು ವಿ ಡಬ್ಲ್ಯೂ ಎಕ್ಸ್ ವೈ ಜೆಡ್
(small x → ಸ್ಮಾಲ್ ಎಕ್ಸ್, capital X → ಕ್ಯಾಪಿಟಲ್ ಎಕ್ಸ್ where the English makes the difference; b x y → ಬಿ ಎಕ್ಸ್ ವೈ; σ → ಸಿಗ್ಮಾ).

## Report back
When the checker is clean: the number of lines, the total Kannada characters, any line you were unsure about (its id
and why), and anything in the English that looked wrong to you (do not fix the English; just report it).
