"""Builds manifest.json (what upload.py uploads) from the courses' course.json files.

python3 tools/youtube/make_manifest.py                     -> tools/youtube/manifest.json
python3 tools/youtube/make_manifest.py --thumbs DIR        (thumbnails DIR/<video basename>.png; default tools/youtube/thumbs)

One playlist per course, the lessons in course order. Searchable metadata for Davangere University B.Com/BBA 3rd sem:
- Title: the main keyword first (lesson name; Hindi lessons in Devanagari + Roman), then "B.Com 3rd Sem <subject>",
  the SEP scheme and "Davangere University", dropping the tail parts that do not fit YouTube's 100 characters.
- Description: two keyword lines (what it is, what the viewer gets), the 2025-paper note, chapters (chapters.json,
  from chapters.py), the playlist line ({playlist} is filled in by upload.py), the site link, "Made by Abuzar", 3 hashtags.
- Tags: the course's and the lesson's keywords, plus spellings students really use, kept under YouTube's 500 characters.
English lessons stay pure English (checked below). Nothing claims to be official or promises marks.
"""
import argparse, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SITE = "https://bcom3.vercel.app/"
SIGN = "Made by Abuzar"
WHO = "For B.Com and BBA 3rd semester students of Davangere University colleges (Davanagere, Chitradurga)."
TAIL = {  # title endings, best first; the first that keeps the title within 100 characters wins
    "Hindi": [" | B.Com 3rd Sem Hindi SEP | Davangere University", " | B.Com 3rd Sem Hindi | Davangere University",
              " | B.Com 3rd Sem Hindi SEP", " | B.Com 3rd Sem Hindi"],
    "English": [" | B.Com 3rd Sem English SEP | Davangere University", " | B.Com 3rd Sem English | Davangere University",
                " | B.Com 3rd Sem English SEP", " | B.Com 3rd Sem English"],
    "Revision": [" | B.Com 3rd Sem Hindi | Davangere University", " | B.Com 3rd Sem Hindi", ""],
    "Overview": [" | Davangere University SEP", " | Davangere University", ""],
    # the subject comes first in these titles (his call, 9 Dec 2026: phones cut a title's end), so the tail skips it
    "Business Statistics": [" | B.Com 3rd Sem | Davangere University", " | B.Com 3rd Sem SEP", " | B.Com 3rd Sem"],
    "Corporate Accounting": [" | B.Com 3rd Sem Corporate Accounting | Davangere University",
                             " | B.Com 3rd Sem Corporate Accounting", " | B.Com 3rd Sem SEP", " | B.Com 3rd Sem"],
    "Accounting Standards": [" | B.Com 3rd Sem | Davangere University", " | B.Com 3rd Sem SEP", " | B.Com 3rd Sem"],
}
COMMON = ["Davangere University", "Davangere University B.Com 3rd Sem", "B.Com 3rd Sem SEP syllabus",
          "Davanagere University", "BBA 3rd sem"]
PLAY_EXAM = ("Inside: the whole play scene by scene as an animation (Hindi voice, a simple English line on screen), then "
             "the exam part: सप्रसंग व्याख्या lines, one-word answers, टिप्पणी on the characters and how to write the "
             "10-mark सारांश.")
ESSAY_END = "then the full essay exactly as you write it in the exam (headings and a model answer), with quick quizzes."
DEV = re.compile(r"[ऀ-ॿ]")

COURSES = {
    "papers/hindi-plays-animated": dict(
        subject="Hindi", lang="hi", page="hindi-plays",
        old_titles=["B.Com 3rd Sem Hindi — All 6 Plays (एकांकी कुंज) Explained, Animated"],
        playlist="B.Com 3rd Sem Hindi: Ekanki Kunj (एकांकी कुंज) All 6 Plays Summary | Davangere University SEP",
        playlist_lines=[
            "All 6 एकांकी of एकांकी कुंज (Ekanki Kunj) explained in Hindi for B.Com and BBA 3rd semester Hindi, SEP, "
            "Davangere University: दो कलाकार, राजरानी सीता, शिवाजी का सच्चा स्वरूप, सूखी डाली, एक दिन, माँ.",
            "Each video: the full story as an animation with a simple English line on screen, then व्याख्या lines, "
            "one-word answers, टिप्पणी and how to write the 10-mark summary. Chapters in every video."],
        hashtags="#BCom3rdSem #DavangereUniversity #EkankiKunj",
        tags=["B.Com 3rd Sem Hindi", "Ekanki Kunj", "एकांकी कुंज", "Hindi ekanki summary", "BCom 3rd semester Hindi"],
        lessons=[
            dict(head="दो कलाकार (Do Kalakar) Ekanki Summary & Exam Answers",
                 lines=["Do Kalakar (दो कलाकार) एकांकी by Bhagwati Charan Verma (भगवतीचरण वर्मा), from एकांकी कुंज: full "
                        "summary in Hindi for B.Com 3rd Sem Hindi, SEP, Davangere University.", PLAY_EXAM,
                        "In the 2025 paper it came in all four parts: I, II, III and IV.",
                        "This is the one-act play from एकांकी कुंज, not the ICSE story 'Do Kalakar' by Mannu Bhandari."],
                 tags=["Do Kalakar ekanki", "दो कलाकार एकांकी", "Do Kalakar summary", "Bhagwati Charan Verma",
                       "दो कलाकार सारांश", "Do Kalakar Bhagwaticharan Verma"]),
            dict(head="राजरानी सीता (Rajrani Sita) Ekanki Summary & Answers",
                 lines=["Rajrani Sita (राजरानी सीता) एकांकी by Dr Ramkumar Verma (डॉ. रामकुमार वर्मा), from एकांकी कुंज: "
                        "full summary in Hindi for B.Com 3rd Sem Hindi, SEP, Davangere University.", PLAY_EXAM,
                        "In the 2025 paper it came in parts I, III and IV (टिप्पणी: मन्दोदरी)."],
                 tags=["Rajrani Sita ekanki", "राजरानी सीता एकांकी", "Rajrani Sita summary", "Ramkumar Verma",
                       "Raj Rani Sita", "राजरानी सीता सारांश"]),
            dict(head="शिवाजी का सच्चा स्वरूप (Shivaji) Summary & Exam Answers",
                 lines=["Shivaji ka Sachcha Swaroop (शिवाजी का सच्चा स्वरूप) एकांकी by Seth Govind Das (सेठ गोविन्ददास), "
                        "from एकांकी कुंज: full summary in Hindi for B.Com 3rd Sem Hindi, SEP, Davangere University.",
                        PLAY_EXAM, "In the 2025 paper it came in parts I, II and III."],
                 tags=["Shivaji ka Sachcha Swaroop", "शिवाजी का सच्चा स्वरूप", "Shivaji ka Saccha Swaroop",
                       "Shivaji ka Sacha Swarup", "Seth Govind Das", "Shivaji ekanki summary"]),
            dict(head="सूखी डाली (Sukhi Dali) Ekanki Summary & Exam Answers",
                 lines=["Sukhi Dali (सूखी डाली) एकांकी by Upendranath Ashk (उपेन्द्रनाथ ‘अश्क’), from एकांकी कुंज: full "
                        "summary in Hindi for B.Com 3rd Sem Hindi, SEP, Davangere University.", PLAY_EXAM,
                        "In the 2025 paper it came in parts I, III and IV (टिप्पणी: बेला)."],
                 tags=["Sukhi Dali ekanki", "सूखी डाली एकांकी", "Sukhi Dali summary", "Sookhi Daali",
                       "Upendranath Ashk", "सूखी डाली सारांश"]),
            dict(head="एक दिन (Ek Din) Ekanki Summary & Exam Answers",
                 lines=["Ek Din (एक दिन) एकांकी by Lakshminarayan Mishra (लक्ष्मीनारायण मिश्र), from एकांकी कुंज: full "
                        "summary in Hindi for B.Com 3rd Sem Hindi, SEP, Davangere University.", PLAY_EXAM,
                        "In the 2025 paper it came in parts I, II and IV."],
                 tags=["Ek Din ekanki", "एक दिन एकांकी", "Ek Din summary", "Lakshminarayan Mishra", "एक दिन सारांश"]),
            dict(head="माँ (Maa) Ekanki Summary & Exam Answers",
                 lines=["Maa (माँ) एकांकी by Vishnu Prabhakar (विष्णु प्रभाकर), from एकांकी कुंज: full summary in Hindi "
                        "for B.Com 3rd Sem Hindi, SEP, Davangere University.", PLAY_EXAM,
                        "In the 2025 paper it came in parts I and II."],
                 tags=["Maa ekanki", "माँ एकांकी", "Maa ekanki Vishnu Prabhakar", "Vishnu Prabhakar", "माँ एकांकी सारांश"]),
        ]),
    "papers/hindi-essays-animated": dict(
        subject="Hindi", lang="hi", page="hindi-essays",
        old_titles=["B.Com 3rd Sem Hindi — Essays (निबन्ध) & Translation (अनुवाद), Animated"],
        playlist="B.Com 3rd Sem Hindi Nibandh & Anuvad: Bank, Kar, Bima, Kutir Udyog, NEP | Davangere University SEP",
        playlist_lines=[
            "The five syllabus essays (निबंध) and अनुवाद (translation) for B.Com and BBA 3rd semester Hindi, SEP, "
            "Davangere University: बैंक, कर (Tax), बीमा (Insurance), कुटीर तथा लघु उद्योग, नई शिक्षा नीति 2020.",
            "Each essay: meaning, points and the full model essay as you write it in the exam. The अनुवाद lesson "
            "solves both 2025 passages sentence by sentence."],
        hashtags="#BCom3rdSem #DavangereUniversity #HindiNibandh",
        tags=["B.Com 3rd Sem Hindi", "Hindi nibandh", "हिंदी निबंध", "निबन्ध", "BCom 3rd semester Hindi essay"],
        lessons=[
            dict(head="बैंक पर निबंध (Bank Essay in Hindi): अर्थ, कार्य, प्रकार",
                 lines=["बैंक पर निबंध (Bank essay in Hindi) for B.Com 3rd Sem Hindi, SEP, Davangere University, "
                        "explained in Hindi with moving diagrams.",
                        "Inside: प्रस्तावना, बैंक का अर्थ, कार्य, बैंकों के प्रकार, महत्व और उपसंहार, " + ESSAY_END,
                        "Asked in the 2025 paper (निबंध: बैंक)."],
                 tags=["Bank essay in Hindi", "बैंक पर निबंध", "bank par nibandh", "बैंक के कार्य", "बैंकों के प्रकार"]),
            dict(head="कर पर निबंध (Tax Essay in Hindi): प्रत्यक्ष और अप्रत्यक्ष कर",
                 lines=["कर पर निबंध (Kar / Tax essay in Hindi) for B.Com 3rd Sem Hindi, SEP, Davangere University, "
                        "explained in Hindi with moving diagrams.",
                        "Inside: कर का अर्थ और उद्देश्य, प्रत्यक्ष कर, अप्रत्यक्ष कर, दोनों में अंतर और उपसंहार, " + ESSAY_END,
                        "Asked in the 2025 paper (निबंध: कर)."],
                 tags=["Kar essay in Hindi", "कर पर निबंध", "tax essay in Hindi", "प्रत्यक्ष कर अप्रत्यक्ष कर",
                       "kar par nibandh"]),
            dict(head="बीमा पर निबंध (Insurance Essay in Hindi): अर्थ, प्रकार, सिद्धांत",
                 lines=["बीमा पर निबंध (Bima / Insurance essay in Hindi) for B.Com 3rd Sem Hindi, SEP, Davangere "
                        "University, explained in Hindi with moving diagrams.",
                        "Inside: बीमा का अर्थ, प्रकार, बीमा के छः सिद्धांत, महत्व और उपसंहार, " + ESSAY_END,
                        "Asked in the 2025 paper (निबंध: बीमा)."],
                 tags=["Bima essay in Hindi", "बीमा पर निबंध", "insurance essay in Hindi", "बीमा के सिद्धांत",
                       "bima par nibandh", "Beema nibandh"]),
            dict(head="कुटीर तथा लघु उद्योग निबंध (Cottage & Small Industries Essay)",
                 lines=["कुटीर तथा लघु उद्योग पर निबंध (Kutir tatha Laghu Udyog, cottage and small industries essay in "
                        "Hindi) for B.Com 3rd Sem Hindi, SEP, Davangere University, explained with moving diagrams.",
                        "Inside: अर्थ, कुटीर और लघु उद्योग में अंतर, महत्व, समस्याएँ, सरकार के प्रयास और उपसंहार, " + ESSAY_END,
                        "Asked in the 2025 paper (निबंध: कुटीर तथा लघु उद्योग)."],
                 tags=["Kutir tatha Laghu Udyog", "कुटीर तथा लघु उद्योग निबंध", "cottage industries essay in Hindi",
                       "laghu udyog nibandh", "कुटीर उद्योग"]),
            dict(head="नई शिक्षा नीति 2020 निबंध (NEP 2020 Essay in Hindi)",
                 lines=["नई शिक्षा नीति 2020 पर निबंध (Nai Shiksha Niti, NEP 2020 essay in Hindi) for B.Com 3rd Sem "
                        "Hindi, SEP, Davangere University, explained with moving diagrams.",
                        "Inside: आवश्यकता, 10+2 से 5+3+3+4, कौशल-आधारित और बहुविषयक शिक्षा, मूल्यांकन में सुधार, "
                        "Multiple Entry-Exit और उपसंहार, " + ESSAY_END,
                        "One of the five essays on the SEP 2024-25 syllabus (Unit III)."],
                 tags=["Nai Shiksha Niti essay", "नई शिक्षा नीति 2020 निबंध", "NEP 2020 essay in Hindi",
                       "nai shiksha niti nibandh", "New Education Policy essay Hindi"]),
            dict(head="अनुवाद (Anuvad): Hindi-English Translation, 2025 Paper Solved",
                 lines=["अनुवाद (Anuvad, translation) for B.Com 3rd Sem Hindi, SEP, Davangere University: the rules and "
                        "both 2025 passages solved sentence by sentence.",
                        "Inside: rules (भाव, कर्ता-कर्म-क्रिया, काल, लिंग, में-को-से), useful words, the 2025 VI अ "
                        "(English to Hindi) and VI आ (Hindi to English) answers, common mistakes and exam tips."],
                 tags=["Anuvad Hindi", "अनुवाद", "Hindi to English translation", "English to Hindi translation",
                       "Hindi anuvad B.Com"]),
        ]),
    "papers/english-animated": dict(
        subject="English", lang="en", page="english-lessons",
        # On YouTube and in the playlist, but no longer lessons on the site: --prune-playlists must not remove them.
        keep=["papers/english-animated/videos/english-4-letters-layout-enquiry-quotation.mp4",
              "papers/english-animated/videos/english-5-letters-order-complaint-circular.mp4"],
        old_titles=["B.Com 3rd Sem English — Stories, Business Letters & Commercial Terms, Animated"],
        playlist="B.Com 3rd Sem English: The Overcoat, Kirubunkal, Goregaon, Letters, Commercial Terms | Davangere University",
        playlist_lines=[
            "The whole B.Com and BBA 3rd semester English paper (SEP, Davangere University) in simple English: "
            "The Overcoat, Kirubunkal and On the Way to Goregaon with short notes and long answers, business letters "
            "with the 2025 questions solved, and all 39 commercial terms.",
            "Animated lessons with chapters and quick quizzes in every video."],
        hashtags="#BCom3rdSem #DavangereUniversity #BComEnglish",
        tags=["B.Com 3rd Sem English", "BCom 3rd semester English", "B.Com English SEP"],
        lessons=[
            dict(head="The Overcoat by Nikolai Gogol: Summary & Exam Answers",
                 lines=["The Overcoat by Nikolai Gogol: full summary in simple English for B.Com 3rd Sem English, SEP, "
                        "Davangere University.",
                        "Inside: the story scene by scene as an animation, characters, themes, the symbol of the coat, a "
                        "character sketch of Akaki Akakievich, long answers (Akaki's poverty and class struggle, both "
                        "asked in 2025; justify the title) and short-note outlines."],
                 tags=["The Overcoat summary", "The Overcoat Nikolai Gogol", "Akaki Akakievich", "The Overcoat short story",
                       "The Overcoat character sketch"]),
            dict(head="The Overcoat by Gogol: Full Story, Scene by Scene",
                 lines=["The Overcoat by Nikolai Gogol: the whole story, scene by scene, from the textbook, for B.Com "
                        "3rd Sem English, SEP, Davangere University.",
                        "Inside: Gogol and his Russia, how Akakii got his name, the office and \"I am thy brother\", "
                        "Petrovich and the 150 roubles, a year of saving, the 60-rouble bonus, the cat-fur collar, the "
                        "name-day party, the robbery in the endless square, the watchman, the prominent personage, the "
                        "storm and his death, the ghost at Kalinkin Bridge and the Obukhoff Bridge ending, then the "
                        "character sketch, themes, symbols and the exam answers.",
                        "Short 15-minute version for quick revision: {video:papers/english-animated/videos/english-1-the-overcoat.mp4}"],
                 tags=["The Overcoat full story", "The Overcoat summary", "The Overcoat Nikolai Gogol",
                       "Akaki Akakievich", "The Overcoat explained"]),
            dict(head="Kirubunkal by Ravikumar Neha: Summary & Exam Answers",
                 lines=["Kirubunkal (also spelt Kirubankal) by Ravikumar Neha: full summary in simple English for B.Com "
                        "3rd Sem English, SEP, Davangere University.",
                        "Inside: the story as an animation, the village tales, themes, the long answer on the two "
                        "traditions (2025) and short notes: Eeri's life after Mudli's death (2025), the Indian tradition "
                        "of telling tales (2025), the attack on Mudli, Seena's obsession, Sahukar Chandranna."],
                 tags=["Kirubunkal summary", "Kirubunkal", "Kirubankal", "Kirabunkal", "Ravikumar Neha",
                       "Kirubunkal short notes"]),
            dict(head="Kirubunkal by Ravikumar Neha: Story in 20 Minutes",
                 lines=["Kirubunkal (also spelt Kirubankal) by Ravikumar Neha: the whole story in 20 minutes, in the "
                        "textbook's own words, for B.Com 3rd Sem English, SEP, Davangere University.",
                        "Inside: who's who, Eeri and Seena, Mudli's family and the new-moon night, the fort of tales, "
                        "Hirikateyajji's meeting and the Three Night Tale, Seena and Vimli, the attack on Mudli, the "
                        "secret burial, the three rumours, Kirubunkal's sorrow and the themes. Hard words from the book "
                        "are explained in plain English on screen.",
                        "The complete 39-minute lesson with every exam answer: {video:papers/english-animated/videos/english-2-kirubunkal-full-story.mp4}"],
                 tags=["Kirubunkal full story", "Kirubunkal summary", "Kirubunkal", "Kirubankal", "Ravikumar Neha",
                       "Kirubunkal in 20 minutes"]),
            dict(head="Kirubunkal by Ravikumar Neha: Full Story Explained",
                 lines=["Kirubunkal (also spelt Kirubankal) by Ravikumar Neha: the whole story, part by part, in the "
                        "textbook's own words, for B.Com 3rd Sem English, SEP, Davangere University.",
                        "Inside: who's who, Eeri and Seena, Mudli's family and the new-moon night, the fort of tales, "
                        "Hirikateyajji's meeting and the Three Night Tale, the attack on Mudli, the secret burial, the "
                        "three rumours, Hirikateyajji at Kirubunkal, the hard words from the book and the themes, is it "
                        "a folktale, and which part answers which exam question. Every hard word is explained in plain "
                        "English on screen.",
                        "The same story in 20 minutes: {video:papers/english-animated/videos/english-2-kirubunkal-20-minutes.mp4}\n"
                        "Short 15-minute version for quick revision: {video:papers/english-animated/videos/english-2-kirubunkal.mp4}"],
                 tags=["Kirubunkal full story", "Kirubunkal summary", "Kirubunkal", "Kirubankal", "Ravikumar Neha",
                       "Kirubunkal explained"]),
            dict(head="On the Way to Goregaon by Ambedkar: Summary & Answers",
                 lines=["On the Way to Goregaon (also spelt Koregaon) by Dr B. R. Ambedkar: full summary in simple "
                        "English for B.Com 3rd Sem English, SEP, Davangere University.",
                        "Inside: the journey from Satara to Masur and Goregaon as an animation, the theme of "
                        "untouchability, short notes (the station master at Masur, Ambedkar's father, water, the cart "
                        "driver, the aunt) and long answers (caste discrimination at Masur, the bullock-cart journey, "
                        "circumstances leading to the journey)."],
                 tags=["On the Way to Goregaon summary", "On the Way to Goregaon", "On the Way to Koregaon",
                       "Ambedkar Goregaon", "Waiting for a Visa"]),
            dict(head="On the Way to Goregaon by Ambedkar: Full Story",
                 lines=["On the Way to Goregaon (also spelt Koregaon) by Dr B. R. Ambedkar: the whole story, part by "
                        "part, from the textbook, for B.Com 3rd Sem English, SEP, Davangere University.",
                        "Inside: Ambedkar's life, the family at Satara in 1901, the journey by train, Masur station and "
                        "the station master, no cart for Mahars, the dry river and the night, the toll hut, Goregaon at "
                        "last, the indelible impression (school, water, the peon), and which part answers which exam "
                        "question.",
                        "Short 15-minute version for quick revision: {video:papers/english-animated/videos/english-3-on-the-way-to-goregaon.mp4}"],
                 tags=["On the Way to Goregaon full story", "On the Way to Goregaon summary", "On the Way to Goregaon",
                       "On the Way to Koregaon", "Ambedkar Goregaon"]),
            dict(head="Business Letters: All 6 Types Written Out (Enquiry to Circular)",
                 lines=["How to write all 6 business letters for B.Com 3rd Sem English, SEP, Davangere University: "
                        "enquiry, quotation, order, complaint, reply to a complaint and circular, in the textbook's format.",
                        "Inside: the letter house (one layout for every letter: letterhead, Ref. No. and date, To, Dear Sir "
                        "and Sub, body, Yours faithfully), the small rules that win format marks, then each type's theory "
                        "and memory chain with the full exam letter handwritten line by line (Dec 2025 paper and the "
                        "Nov 2026 model paper).",
                        "PDF with 18 solved letters, 3 of each type: "
                        "https://bcom3.vercel.app/papers/english-business-letters/output/english-business-letters-single.pdf"],
                 tags=["business letters B.Com", "letter of enquiry", "quotation letter", "order letter",
                       "complaint letter", "reply to complaint", "circular letter", "business letter format"]),
            dict(head="All 39 Commercial Terms with Meanings & Memory Tricks",
                 lines=["All 39 commercial terms with meanings for B.Com 3rd Sem English, SEP, Davangere University, "
                        "from the Harvest II workbook, as animated flashcards with memory tricks.",
                        "Terms: catalogue, quotation, firm offer, invoice, dispatch note, COD, agenda, status enquiry, "
                        "dunning letters, warranty, bill of lading, FOB, FOR, demurrage, tariff, bill of exchange, hundi, "
                        "bullion, liquid assets, repo rate, credit score, CIBIL score, crypto currency, blockchain, demat "
                        "account, bull, bear, stag, Sensex, blue chips, dividend, scrip, slump, arbitrage, bucket shop, "
                        "futures, hedging, hammering, wash sales.",
                        "Asked in the 2025 paper: catalogue, invoice, agenda, warranty, tariff, demat account, bull, Sensex."],
                 tags=["commercial terms", "commercial terms B.Com", "commercial terms meaning", "business terms",
                       "Harvest II workbook"]),
        ]),
    "papers/hindi-study-guide": dict(
        subject="Revision", lang="hi", page="hindi-preparation",
        old_titles=["B.Com 3rd Sem Hindi — Quick Revision (short lessons)"],
        playlist="B.Com 3rd Sem Hindi Quick Revision: 11 Short Lessons | Davangere University SEP",
        playlist_lines=[
            "The whole B.Com and BBA 3rd semester Hindi paper (SEP, Davangere University) in 11 short lessons of 2 to "
            "3 minutes, explained in simple Hinglish: what to study, the six एकांकी, how to write व्याख्या and "
            "टिप्पणी, the essays and अनुवाद.",
            "For the full story and every exam answer, watch the animated Ekanki Kunj and Nibandh playlists."],
        hashtags="#BCom3rdSem #DavangereUniversity #HindiRevision",
        tags=["B.Com 3rd Sem Hindi", "Hindi quick revision", "BCom 3rd semester Hindi", "Ekanki Kunj"],
        lessons=[
            dict(head="B.Com 3rd Sem Hindi Paper: What to Study, What to Skip", tail="Overview",
                 lines=["What is in the B.Com 3rd Sem Hindi paper (SEP, Davangere University): the sections, the marks "
                        "and what to study first, in {minutes} minutes of simple Hinglish."],
                 tags=["B.Com 3rd Sem Hindi paper pattern", "Hindi question paper pattern", "Hindi syllabus SEP"]),
            dict(head="दो कलाकार (Do Kalakar) in {minutes} Minutes: Quick Revision",
                 lines=["Do Kalakar (दो कलाकार) एकांकी by Bhagwati Charan Verma, revised in {minutes} minutes for B.Com "
                        "3rd Sem Hindi (SEP, Davangere University)."], full="hindi-plays-animated/videos/hindi-play-1-do-kalakar.mp4",
                 tags=["Do Kalakar ekanki", "दो कलाकार एकांकी", "Do Kalakar summary"]),
            dict(head="राजरानी सीता (Rajrani Sita) in {minutes} Minutes: Quick Revision",
                 lines=["Rajrani Sita (राजरानी सीता) एकांकी by Dr Ramkumar Verma, revised in {minutes} minutes for B.Com "
                        "3rd Sem Hindi (SEP, Davangere University)."], full="hindi-plays-animated/videos/hindi-play-2-rajrani-sita.mp4",
                 tags=["Rajrani Sita ekanki", "राजरानी सीता", "Rajrani Sita summary"]),
            dict(head="शिवाजी का सच्चा स्वरूप (Shivaji) in {minutes} Minutes: Quick Revision",
                 lines=["Shivaji ka Sachcha Swaroop (शिवाजी का सच्चा स्वरूप) by Seth Govind Das, revised in {minutes} "
                        "minutes for B.Com 3rd Sem Hindi (SEP, Davangere University)."],
                 full="hindi-plays-animated/videos/hindi-play-3-shivaji.mp4",
                 tags=["Shivaji ka Sachcha Swaroop", "शिवाजी का सच्चा स्वरूप", "Shivaji ka Saccha Swaroop"]),
            dict(head="सूखी डाली (Sukhi Dali) in {minutes} Minutes: Quick Revision",
                 lines=["Sukhi Dali (सूखी डाली) by Upendranath Ashk, revised in {minutes} minutes for B.Com 3rd Sem Hindi "
                        "(SEP, Davangere University)."], full="hindi-plays-animated/videos/hindi-play-4-sukhi-dali.mp4",
                 tags=["Sukhi Dali ekanki", "सूखी डाली", "Sookhi Daali"]),
            dict(head="एक दिन (Ek Din) in {minutes} Minutes: Quick Revision",
                 lines=["Ek Din (एक दिन) by Lakshminarayan Mishra, revised in {minutes} minutes for B.Com 3rd Sem Hindi "
                        "(SEP, Davangere University)."], full="hindi-plays-animated/videos/hindi-play-5-ek-din.mp4",
                 tags=["Ek Din ekanki", "एक दिन एकांकी"]),
            dict(head="माँ (Maa) Ekanki in {minutes} Minutes: Quick Revision",
                 lines=["Maa (माँ) by Vishnu Prabhakar, revised in {minutes} minutes for B.Com 3rd Sem Hindi (SEP, "
                        "Davangere University)."], full="hindi-plays-animated/videos/hindi-play-6-maa.mp4",
                 tags=["Maa ekanki", "माँ एकांकी", "Vishnu Prabhakar"]),
            dict(head="How to Write व्याख्या, टिप्पणी & the 10-Mark Summary",
                 lines=["How to write सप्रसंग व्याख्या (annotation), टिप्पणी (short notes) and the 10-mark एकांकी summary "
                        "in the B.Com 3rd Sem Hindi exam (SEP, Davangere University), in {minutes} minutes."],
                 tags=["saprasang vyakhya", "सप्रसंग व्याख्या", "Hindi tippani", "how to write annotation Hindi"]),
            dict(head="कर और बीमा निबंध (Tax & Insurance Essay): Quick Revision",
                 lines=["कर (Tax) and बीमा (Insurance) essays revised in {minutes} minutes for B.Com 3rd Sem Hindi (SEP, "
                        "Davangere University)."], full="hindi-essays-animated/videos/hindi-essay-2-kar.mp4",
                 tags=["Kar essay in Hindi", "Bima essay in Hindi", "कर पर निबंध", "बीमा पर निबंध"]),
            dict(head="बैंक और कुटीर उद्योग निबंध (Bank & Cottage Industry): Quick Revision",
                 lines=["बैंक (Bank) and कुटीर तथा लघु उद्योग essays revised in {minutes} minutes for B.Com 3rd Sem Hindi "
                        "(SEP, Davangere University)."], full="hindi-essays-animated/videos/hindi-essay-1-bank.mp4",
                 tags=["Bank essay in Hindi", "बैंक पर निबंध", "Kutir tatha Laghu Udyog"]),
            dict(head="अनुवाद (Anuvad) and Last-Minute Hindi Exam Tips",
                 lines=["अनुवाद (translation) and last-minute revision tips for the B.Com 3rd Sem Hindi exam (SEP, "
                        "Davangere University), in {minutes} minutes."],
                 full="hindi-essays-animated/videos/hindi-6-anuvad-translation.mp4",
                 tags=["Anuvad Hindi", "अनुवाद", "Hindi exam tips"]),
        ]),
    "papers/business-statistics-problems-animated": dict(
        subject="Business Statistics", lang="en", page="business-statistics-problems",
        who="For B.Com 3rd semester students of Davangere University colleges (Davanagere, Chitradurga).",
        old_titles=[],
        playlist="B.Com 3rd Sem Business Statistics: Problems Solved Step by Step | Davangere University",
        playlist_lines=[
            "Every type of Business Statistics problem for B.Com 3rd semester (SEP, Davangere University), solved step "
            "by step on an answer sheet in simple English: mean, median and mode; standard deviation and CV; "
            "correlation and probable error; regression; GM and HM with log tables; tables and diagrams.",
            "Extra practice questions first, then the previous year question paper (Q.P. 54322), with pause-and-try "
            "moments and the traps that lose marks. Chapters in every full video, and a 2-minute quick revision of each."],
        hashtags="#BCom3rdSem #DavangereUniversity #BusinessStatistics",
        tags=["B.Com 3rd Sem Business Statistics", "Business Statistics problems", "Business Statistics B.Com",
              "BCom 3rd semester business statistics", "Business Statistics SEP", "Business Statistics previous year question paper"],
        lessons=[
            dict(head='Business Statistics (English + Kannada): Mean, Median and Mode Problems Solved',
                 lines=['Mean, median and mode from a frequency table, solved step by step on an answer sheet for B.Com 3rd Sem Business Statistics, SEP, Davangere University.',
                        "Inside: the 5 steps and 3 formulas (step deviation mean, median formula, mode formula and Z = 3M − 2x̄), two extra practice questions (mean, median and mode from 'marks above' classes; a histogram with the mode located graphically and checked by formula), then the previous year question paper (Q.P. 54322, 10 marks), with pause-and-try moments and the traps that lose marks.",
                        "2-minute quick revision of this video: {video:papers/business-statistics-problems-animated/videos/business-statistics-1-mean-median-mode-quick-revision.mp4}"],
                 tags=['mean median mode', 'mean median mode problems', 'mean median mode continuous series', 'histogram mode', 'step deviation method', 'empirical formula mode']),
            dict(head='Business Statistics (English + Kannada): Standard Deviation and CV Problems Solved',
                 lines=['Standard deviation, coefficient of variation, range and quartile deviation problems solved step by step for B.Com 3rd Sem Business Statistics, SEP, Davangere University.',
                        'Inside: the 5 steps and the formulas, three extra practice questions (SD of a simple series, SD and CV from a frequency table by step deviation, range and coefficient of range), then the previous year question paper (Q.P. 54322: SD and CV, 10 marks; quartile deviation, 5 marks), with pause-and-try moments and the traps that lose marks.',
                        "2-minute quick revision of this video: {video:papers/business-statistics-problems-animated/videos/business-statistics-2-standard-deviation-cv-quick-revision.mp4}"],
                 tags=['standard deviation', 'coefficient of variation', 'standard deviation problems', 'which series is more consistent', 'quartile deviation', 'coefficient of range']),
            dict(head="Business Statistics (English + Kannada): Karl Pearson's Correlation & Probable Error",
                 lines=["Karl Pearson's coefficient of correlation and probable error problems solved step by step for B.Com 3rd Sem Business Statistics, SEP, Davangere University.",
                        'Inside: the 5 steps and 3 formulas, what r tells you, an extra practice question (r and probable error, 10 marks), then the previous year question paper (Q.P. 54322, 10 marks), with the 6 PE significance test, pause-and-try moments and the traps that lose marks.',
                        "2-minute quick revision of this video: {video:papers/business-statistics-problems-animated/videos/business-statistics-3-correlation-probable-error-quick-revision.mp4}"],
                 tags=['Karl Pearson coefficient of correlation', 'probable error', 'correlation problems', 'coefficient of correlation', 'Karl Pearson correlation']),
            dict(head='Business Statistics (English + Kannada): Regression Equations to Estimate x or y',
                 lines=['Regression equations problems solved step by step for B.Com 3rd Sem Business Statistics, SEP, Davangere University.',
                        'Inside: the 5 steps and 3 formulas, the one-second rule for choosing x on y or y on x, an extra practice question (estimate x from the means, standard deviations and r), then the previous year question paper (Q.P. 54322: from totals, 5 marks; two equations from raw data, 10 marks), with pause-and-try moments and the traps that lose marks.',
                        "2-minute quick revision of this video: {video:papers/business-statistics-problems-animated/videos/business-statistics-4-regression-equations-quick-revision.mp4}"],
                 tags=['regression equations', 'regression problems', 'regression equation x on y', 'regression coefficient', 'line of regression']),
            dict(head='Business Statistics (English + Kannada): Geometric Mean & Harmonic Mean Using Logs',
                 lines=['Geometric mean and harmonic mean problems with log and antilog tables, solved step by step for B.Com 3rd Sem Business Statistics, SEP, Davangere University.',
                        'Inside: how to read the log table (characteristic, mantissa, mean difference, negative characteristics), an extra practice question (GM and HM with decimals), then the previous year question paper (Q.P. 54322, GM by logs, 5 marks), with pause-and-try moments and the traps that lose marks.',
                        "2-minute quick revision of this video: {video:papers/business-statistics-problems-animated/videos/business-statistics-5-gm-hm-logs-quick-revision.mp4}"],
                 tags=['geometric mean', 'harmonic mean', 'geometric mean using log', 'log table', 'antilog table', 'how to read log table']),
            dict(head='Business Statistics (English + Kannada): Tabulation and Bar Diagrams Problems Solved',
                 lines=['Tables and diagrams problems solved step by step for B.Com 3rd Sem Business Statistics, SEP, Davangere University.',
                        'Inside: the five parts of a table, two extra practice questions (tabulation; a percentage sub-divided bar diagram drawn step by step), then the previous year question paper (Q.P. 54322: frequency distribution with tally bars, sub-divided bar diagram, blank table), with pause-and-try moments and the traps that lose marks.',
                        "2-minute quick revision of this video: {video:papers/business-statistics-problems-animated/videos/business-statistics-6-tables-diagrams-quick-revision.mp4}"],
                 tags=['tabulation', 'sub divided bar diagram', 'percentage bar diagram', 'frequency distribution', 'blank table', 'parts of a table']),
            dict(head='Business Statistics: Mean, Median and Mode in 2 Minutes (Quick Revision)',
                 lines=['Mean, median and mode revised in 2 minutes for B.Com 3rd Sem Business Statistics (SEP, Davangere University): the formulas, every answer of the extra practice questions and the previous year question paper (Q.P. 54322), and the biggest trap.'], full="business-statistics-problems-animated/videos/business-statistics-1-mean-median-mode.mp4",
                 tags=['mean median mode', 'mean median mode problems', 'mean median mode continuous series']),
            dict(head='Business Statistics: Standard Deviation and CV in 2 Minutes (Quick Revision)',
                 lines=['Standard deviation and CV revised in 2 minutes for B.Com 3rd Sem Business Statistics (SEP, Davangere University): the formulas, every answer of the extra practice questions and the previous year question paper (Q.P. 54322), and the biggest trap.'], full="business-statistics-problems-animated/videos/business-statistics-2-standard-deviation-cv.mp4",
                 tags=['standard deviation', 'coefficient of variation', 'standard deviation problems']),
            dict(head='Business Statistics: Correlation and Probable Error in 2 Minutes (Quick Revision)',
                 lines=["Karl Pearson's correlation and probable error revised in 2 minutes for B.Com 3rd Sem Business Statistics (SEP, Davangere University): the formulas, every answer of the extra practice question and the previous year question paper (Q.P. 54322), and the biggest trap."], full="business-statistics-problems-animated/videos/business-statistics-3-correlation-probable-error.mp4",
                 tags=['Karl Pearson coefficient of correlation', 'probable error', 'correlation problems']),
            dict(head='Business Statistics: Regression Equations in 2 Minutes (Quick Revision)',
                 lines=['Regression equations revised in 2 minutes for B.Com 3rd Sem Business Statistics (SEP, Davangere University): the formulas, every answer of the extra practice question and the previous year question paper (Q.P. 54322), and the biggest trap.'], full="business-statistics-problems-animated/videos/business-statistics-4-regression-equations.mp4",
                 tags=['regression equations', 'regression problems', 'regression equation x on y']),
            dict(head='Business Statistics: GM and HM with Logs in 2 Minutes (Quick Revision)',
                 lines=['GM and HM with log tables revised in 2 minutes for B.Com 3rd Sem Business Statistics (SEP, Davangere University): the formulas, every answer of the extra practice question and the previous year question paper (Q.P. 54322), and the biggest trap.'], full="business-statistics-problems-animated/videos/business-statistics-5-gm-hm-logs.mp4",
                 tags=['geometric mean', 'harmonic mean', 'geometric mean using log']),
            dict(head='Business Statistics: Tables and Diagrams in 2 Minutes (Quick Revision)',
                 lines=['Tables and diagrams revised in 2 minutes for B.Com 3rd Sem Business Statistics (SEP, Davangere University): the rules, every answer of the extra practice questions and the previous year question paper (Q.P. 54322), and the biggest trap.'], full="business-statistics-problems-animated/videos/business-statistics-6-tables-diagrams.mp4",
                 tags=['tabulation', 'sub divided bar diagram', 'percentage bar diagram']),
        ]),
    "papers/corporate-accounting-problems-animated": dict(
        subject="Corporate Accounting", lang="en", page="corporate-accounting-problems",
        who="For B.Com 3rd semester students of Davangere University colleges (Davanagere, Chitradurga).",
        old_titles=[],
        playlist="B.Com 3rd Sem Corporate Accounting: Problems Solved Step by Step | Davangere University",
        playlist_lines=[
            "Every type of Corporate Accounting problem for B.Com 3rd semester (SEP, Davangere University), solved step "
            "by step on an answer sheet in simple English: underwriting, profit prior to incorporation, goodwill, "
            "valuation of shares, company final accounts and liquidation.",
            "The 2025 paper's problems and predicted ones, with pause-and-try questions and the mistakes that lose "
            "marks. Chapters in every video."],
        hashtags="#BCom3rdSem #DavangereUniversity #CorporateAccounting",
        tags=["B.Com 3rd Sem Corporate Accounting", "Corporate Accounting problems", "Corporate Accounting B.Com",
              "BCom 3rd semester corporate accounting", "Corporate Accounting SEP"],
        lessons=[
            dict(head="Underwriting of Shares Problems: Net Liability Solved",
                 lines=["Underwriting of shares problems solved step by step for B.Com 3rd Sem Corporate Accounting, "
                        "SEP, Davangere University.",
                        "Inside: what underwriting is, the 5-step method with a check, gross liability, marked and "
                        "unmarked applications, firm underwriting and surplus, then four problems on the answer sheet: "
                        "Arun Ltd (2025 paper, 5 marks), Q82, Surya Ltd (2025 paper, 10 marks) and Q98."],
                 tags=["Underwriting of shares problems", "Underwriting problems", "liability of underwriters",
                       "net liability of underwriters", "firm underwriting", "marked and unmarked applications"]),
            dict(head="Profit Prior to Incorporation Problems: Time & Sales Ratio",
                 lines=["Profit prior to incorporation problems solved step by step for B.Com 3rd Sem Corporate "
                        "Accounting, SEP, Davangere University.",
                        "Inside: the pre- and post-incorporation periods, which items go by time ratio, sales ratio or "
                        "post only, then Q55 (2025 paper, 5 marks, with its misprint explained), Q83, Sources Ltd "
                        "(2025 paper, 10 marks) and Sunrise Ltd, each statement in the exam format."],
                 tags=["Profit prior to incorporation problems", "profit prior to incorporation", "time ratio sales ratio",
                       "pre incorporation profit", "post incorporation profit"]),
            dict(head="Valuation of Goodwill Problems: Super Profit & Average Profit",
                 lines=["Valuation of goodwill problems solved step by step for B.Com 3rd Sem Corporate Accounting, SEP, "
                        "Davangere University.",
                        "Inside: what goodwill is, the super profit method and the average profit method, XYZ Ltd "
                        "(2025 paper, 5 marks) and Q84, and the mistakes that lose marks."],
                 tags=["Valuation of goodwill problems", "goodwill super profit method", "goodwill average profit method",
                       "valuation of goodwill", "years purchase of super profit"]),
            dict(head="Valuation of Shares Problems: Net Asset, Yield & Fair Value",
                 lines=["Valuation of shares problems solved step by step for B.Com 3rd Sem Corporate Accounting, SEP, "
                        "Davangere University.",
                        "Inside: net asset (intrinsic) value, partly paid shares with a notional call, yield value and "
                        "fair value: Q53 (2025 paper, 5 marks), Q85, Spandu Ltd (2025 paper, 10 marks, all three "
                        "methods) and Q100."],
                 tags=["Valuation of shares problems", "net asset method", "intrinsic value of shares",
                       "yield method valuation of shares", "fair value of shares"]),
            dict(head="Company Final Accounts Problems: P&L and Balance Sheet (Schedule III)",
                 lines=["Company final accounts problems solved step by step for B.Com 3rd Sem Corporate Accounting, "
                        "SEP, Davangere University.",
                        "Inside: the Statement of Profit and Loss and the Balance Sheet in the Schedule III vertical "
                        "form, where each item goes, working notes, ABC Ltd (2025 paper, 5 marks) and Rohit Ltd (2025 "
                        "paper, 10 marks), plus one more Balance Sheet to try."],
                 tags=["Company final accounts problems", "Schedule III balance sheet", "statement of profit and loss",
                       "final accounts of companies", "vertical balance sheet"]),
            dict(head="Liquidation Problems: Liquidator's Remuneration & Final Statement",
                 lines=["Liquidation of companies problems solved step by step for B.Com 3rd Sem Corporate Accounting, "
                        "SEP, Davangere University.",
                        "Inside: the order of payment, the liquidator's remuneration on assets realised and on "
                        "unsecured creditors (the 104 trick), Q57 (2025 paper, 5 marks), Q86 and a full Liquidator's "
                        "Final Statement of Account (Q102, 10 marks)."],
                 tags=["Liquidation problems", "liquidator's remuneration", "liquidator's final statement of account",
                       "liquidation of companies", "order of payment in liquidation"]),
        ]),
    "papers/accounting-standards-problems-animated": dict(
        subject="Accounting Standards", lang="en", page="accounting-standards-problems",
        who="For B.Com 3rd semester students of Davangere University colleges (Davanagere, Chitradurga).",
        old_titles=[],
        playlist="B.Com 3rd Sem Accounting Standards: Previous Year Problems Solved | Davangere University",
        playlist_lines=[
            "Every problem of the Accounting Standards previous year question paper (Q.P. 54323) for B.Com 3rd semester "
            "(SEP, Davangere University), solved step by step on an answer sheet in simple English: inventory (AS 2), "
            "revaluation (AS 10), impairment (AS 28), employee benefits (AS 15), revenue (AS 9), construction contracts "
            "(AS 7), investments (AS 13) and borrowing costs (AS 16).",
            "Each video: the rule you need first, then the working and the table column by column, pause-and-try "
            "questions, a quick check and the mistakes that lose marks. Chapters in every video."],
        hashtags="#BCom3rdSem #DavangereUniversity #AccountingStandards",
        tags=["B.Com 3rd Sem Accounting Standards", "Accounting Standards problems", "Accounting Standards B.Com",
              "BCom 3rd semester accounting standards", "Accounting Standards SEP",
              "Accounting Standards previous year question paper"],
        lessons=[
            dict(head="Accounting Standards (English + Kannada): AS 2 Inventory, AS 10, AS 28 Impairment",
                 lines=["Accounting Standards problems from the previous year question paper (Q.P. 54323) solved step by "
                        "step for B.Com 3rd Sem, SEP, Davangere University: AS 2 inventory, AS 10 revaluation and AS 28 "
                        "impairment.",
                        "Inside: what goes into the cost of inventory (fixed overhead on normal capacity), Q5 value of "
                        "closing inventory (Rs. 10,80,000), Q6 Janatha Ltd revaluation and depreciation after revaluation "
                        "(Rs. 2,250 and 1,800 lakhs), Q7 S.S. Ltd value in use (Rs. 121.92 lakhs, no impairment loss), "
                        "with pause-and-try moments and the mistakes that lose marks."],
                 tags=["AS 2 inventory valuation problems", "AS 10 revaluation", "AS 28 impairment of assets problems",
                       "value in use", "fixed production overhead normal capacity", "revaluation surplus"]),
            dict(head="Accounting Standards (English + Kannada): AS 15 Employee Benefits & Gratuity",
                 lines=["Accounting Standards problems on AS 15 employee benefits from the previous year question paper "
                        "(Q.P. 54323), solved step by step for B.Com 3rd Sem, SEP, Davangere University.",
                        "Inside: plan assets and Q8 Shri Ltd, actual return on plan assets (Rs. 2,60,000, 5 marks); the "
                        "projected unit credit method and why each year has its own PV factor; then Q13 Sharath, gratuity "
                        "year by year (charges Rs. 4,41,000 to 7,77,771, 10 marks), with pause-and-try moments and the "
                        "mistakes that lose marks."],
                 tags=["AS 15 employee benefits", "projected unit credit method", "actual return on plan assets",
                       "gratuity problem", "current service cost interest cost", "defined benefit obligation"]),
            dict(head="Accounting Standards (English + Kannada): AS 9 Revenue & AS 7 Construction Contracts",
                 lines=["Accounting Standards problems on AS 9 revenue recognition and AS 7 construction contracts from the "
                        "previous year question paper (Q.P. 54323), solved step by step for B.Com 3rd Sem, SEP, Davangere "
                        "University.",
                        "Inside: when a sale is revenue (delayed delivery, consignment, sale on approval, trade discount) "
                        "and Q9 Meghana Ltd (Rs. 10,41,000, 5 marks); stage of completion and loss contracts, then Q14 "
                        "Yodha Ltd (loss Rs. 17,50,000 = 14,00,000 + provision 3,50,000, 10 marks), with pause-and-try "
                        "moments and the mistakes that lose marks."],
                 tags=["AS 9 revenue recognition", "AS 7 construction contracts", "construction contract problems",
                       "provision for foreseeable loss", "stage of completion", "sale on approval consignment"]),
            dict(head="Accounting Standards (English + Kannada): AS 13 Investments & Investment Account",
                 lines=["Accounting Standards problem on AS 13 investments from the previous year question paper (Q.P. "
                        "54323), solved step by step for B.Com 3rd Sem, SEP, Davangere University.",
                        "Inside: the cost of an investment (brokerage and stamps), bonus shares at nil cost and the average "
                        "cost, cum-bonus and ex-bonus prices, why the account has nominal and cost columns, then Q11 Mr "
                        "Jagan's investment account (profit on sale Rs. 3,100, balance Rs. 82,000, 10 marks), with five "
                        "pause-and-try questions and the mistakes that lose marks."],
                 tags=["AS 13 investments", "investment account problems", "bonus shares accounting",
                       "cum bonus ex bonus", "nominal and cost columns", "investment account B.Com"]),
            dict(head="Accounting Standards (English + Kannada): AS 16 Borrowing Costs Problems Solved",
                 lines=["Accounting Standards problem on AS 16 borrowing costs from the previous year question paper (Q.P. "
                        "54323), solved step by step for B.Com 3rd Sem, SEP, Davangere University.",
                        "Inside: qualifying assets, specific and general loans, the weighted average rate (10.5%), counting "
                        "the months to 31 March, then Q12 First Ltd: weighted expenditure Rs. 8,56,666.67, interest to "
                        "capitalise Rs. 84,950 and the journal entry (building Rs. 13,84,950, 10 marks), with five "
                        "pause-and-try questions and the mistakes that lose marks."],
                 tags=["AS 16 borrowing costs", "borrowing cost capitalisation", "weighted average rate of borrowing",
                       "qualifying asset", "capitalisation of interest", "borrowing costs problems"]),
        ]),
}


def tag_chars(tags):
    """YouTube's 500-character tag limit: each tag counts, plus 2 quotes if it has a space, plus a separator."""
    return sum(len(t) + (2 if " " in t else 0) + 1 for t in tags)


def fit_tags(*groups, limit=480):
    out, seen = [], set()
    for t in (t for g in groups for t in g):
        if t.lower() not in seen and tag_chars(out + [t]) <= limit:
            out.append(t); seen.add(t.lower())
    return out


def title_for(head, tails):
    for t in (head + x for x in tails):
        if len(t) <= 100:
            return t
    raise SystemExit(f"title too long even without its tail ({len(head)}): {head}")


def stamp(s):
    return f"{s // 3600}:{s // 60 % 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"


def check(text, english, what):
    assert "<" not in text and ">" not in text, f"YouTube refuses < and > in {what}"
    assert not (english and DEV.search(text)), f"Devanagari in an English lesson's {what}: {text[:80]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--thumbs", default=os.path.join(HERE, "thumbs"), help="folder with <video basename>.jpg (or .png) thumbnails")
    a = ap.parse_args()
    chp = os.path.join(HERE, "chapters.json")
    chapters = json.load(open(chp, encoding="utf-8")) if os.path.exists(chp) else {}
    out = {"playlists": []}
    for folder, cfg in COURSES.items():
        c = json.load(open(os.path.join(ROOT, folder, "course.json"), encoding="utf-8"))
        n, eng, page = len(c["lessons"]), cfg["lang"] == "en", f"{SITE}#/{cfg['page']}"
        assert n == len(cfg["lessons"]), f"{folder}: {n} lessons in course.json, {len(cfg['lessons'])} here"
        links = f"Notes, solved papers and all video lessons: {SITE}\nThis course on the website: {page}"
        pl = {"id": c["id"], "title": cfg["playlist"][:150], "old_titles": cfg["old_titles"],
              "description": "\n".join(cfg["playlist_lines"]) + f"\n\n{links}\n\n{SIGN}\n{cfg['hashtags']}", "videos": []} | ({"keep": cfg["keep"]} if cfg.get("keep") else {})
        check(pl["title"] + pl["description"], eng, f"{c['id']} playlist")
        for i, (l, m) in enumerate(zip(c["lessons"], cfg["lessons"])):
            base = os.path.splitext(os.path.basename(l["file"]))[0]
            mins = str(max(1, round(l.get("minutes", 2))))
            head = m["head"].replace("{minutes}", mins)
            title = title_for(head, TAIL[m.get("tail", cfg["subject"])])
            ch = chapters.get(base, [])
            parts = ["\n".join(x.replace("{minutes}", mins) for x in m["lines"]),
                     f"Lesson {i + 1} of {n} · {cfg.get('who', WHO)}"]
            if m.get("full"):
                parts.append(f"Full animated lesson with every exam answer: {{video:papers/{m['full']}}}")
            if ch:
                parts.append("Chapters\n" + "\n".join(f"{stamp(t)} {name}" for t, name in ch))
            parts += [f"All {n} lessons in order (playlist): {{playlist}}", links, f"{SIGN}\n{cfg['hashtags']}"]
            desc = "\n\n".join(parts)
            tags = fit_tags(m["tags"], cfg["tags"], COMMON)
            check(title + desc + " ".join(tags), eng, base)
            assert len(desc) <= 4800, (base, len(desc))
            v = {"file": f"{folder}/{l['file']}", "title": title, "description": desc, "tags": tags, "lang": cfg["lang"]}
            if ch:
                v["chapters"] = [{"t": t, "title": name} for t, name in ch]
            thumb = next((t for t in (os.path.join(a.thumbs, base + e) for e in (".jpg", ".png")) if os.path.exists(t)), "")
            if thumb:
                v["thumbnail"] = os.path.relpath(thumb, ROOT) if thumb.startswith(ROOT + os.sep) else thumb
            pl["videos"].append(v)
        out["playlists"].append(pl)
    p = os.path.join(HERE, "manifest.json")
    json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    vids = [v for x in out["playlists"] for v in x["videos"]]
    print(f"wrote {p}: {len(vids)} videos in {len(out['playlists'])} playlists, "
          f"{sum('chapters' in v for v in vids)} with chapters, {sum('thumbnail' in v for v in vids)} with thumbnails")


if __name__ == "__main__":
    main()
