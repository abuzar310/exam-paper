"""Writes chapters.json (YouTube chapters for the 18 long lessons) from each lesson's slide timing.

python3 tools/youtube/chapters.py --work <scratchpad of the lesson build>

<work>/<dir>/shots.json lists the slides in order; `offset` is where a slide starts in the final video (the end card
comes after the last slide). CHAPTERS below groups slides into short, searchable chapter names: (first slide index, name).
YouTube's rules are checked here: the first chapter at 0:00, at least 3, each at least 10 s, in order.
The 11 short revision lessons get no chapters. Re-run after a lesson's slides change, then run make_manifest.py.
"""
import argparse, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

# video file basename -> (work dir under --work, [(slide index, chapter name), ...])
CHAPTERS = {
    "hindi-play-1-do-kalakar": ("plays/work/do-kalakar", [
        (0, "परिचय: दो कलाकार (Intro)"), (1, "लेखक परिचय: भगवतीचरण वर्मा"), (2, "पात्र (Characters)"),
        (3, "स्थान और समय (Setting)"), (4, "सीन 1: खाली हाथ और सोने की घड़ी"), (7, "सीन 2: दरवाज़े पर दस्तक"),
        (8, "सीन 3: छः महीने का किराया"), (10, "सीन 4: परमानन्द-पुराण"), (11, "सीन 5: लाला रामनाथ और गायब नाक"),
        (12, "अंत: बुलाकीदास फिर हारा"), (13, "भाग II: व्याख्या (Annotation)"), (14, "भाग I: एक शब्द के उत्तर"),
        (15, "भाग IV: टिप्पणी (Short notes)"), (16, "10 अंक का सारांश कैसे लिखें"), (17, "1 मिनट में पूरा नाटक (Recap)")]),
    "hindi-play-2-rajrani-sita": ("plays/work/rajrani-sita", [
        (0, "परिचय: राजरानी सीता (Intro)"), (1, "लेखक परिचय: डॉ. रामकुमार वर्मा"), (2, "पृष्ठभूमि (Background)"),
        (3, "पात्र (Characters)"), (5, "अशोक वाटिका, सीन 1: राम की जय"), (7, "सीन 2: दासियाँ और सीता के जवाब"),
        (10, "सीन 3: रावण और मन्दोदरी"), (13, "सीन 4: रावण का प्रस्ताव"), (15, "सीन 5: “चुप रह दुष्ट!”"),
        (17, "सीन 6: चन्द्रहास तलवार"), (19, "सीन 7: त्रिजटा का स्वप्न"), (21, "सीन 8: सीता का विलाप"),
        (22, "सीन 9: राम की मुद्रिका, हनुमान"), (24, "अंत: प्रभात की मंगल वेला"), (25, "भाग II: व्याख्या (Annotation)"),
        (27, "भाग I: एक शब्द के उत्तर"), (29, "भाग IV: टिप्पणी: मन्दोदरी, सीता, रावण"), (31, "10 अंक का सारांश कैसे लिखें"),
        (32, "1 मिनट में पूरा नाटक (Recap)")]),
    "hindi-play-3-shivaji": ("plays/work/shivaji", [
        (0, "परिचय: शिवाजी का सच्चा स्वरूप"), (1, "लेखक परिचय: सेठ गोविन्ददास"), (2, "पृष्ठभूमि (Background)"),
        (3, "पात्र (Characters)"), (4, "स्थान और समय (Setting)"), (5, "सीन 1: मोरोपंत की शुभ खबर"),
        (6, "सीन 2: आबाजी लौटे, बंद मेणा"), (7, "सीन 3: सैनिकों की वीरता"), (8, "सीन 4-5: कल्याण का खज़ाना"),
        (10, "सीन 6: शिवाजी का गुस्सा"), (11, "सीन 7: “माँ”, शिवाजी माफ़ी माँगते हैं"), (12, "सीन 8: सब धर्मों का आदर"),
        (13, "सीन 9: पर-स्त्री माता के समान"), (14, "सीन 10 और अंत"), (16, "भाग II: व्याख्या (Annotation)"),
        (18, "भाग I: एक शब्द के उत्तर"), (20, "भाग IV: टिप्पणी (Short notes)"), (21, "10 अंक का सारांश, विशेषता, संदेश"),
        (23, "1 मिनट में पूरा नाटक (Recap)")]),
    "hindi-play-4-sukhi-dali": ("plays/work/sukhi-dali", [
        (0, "परिचय: सूखी डाली (Intro)"), (1, "लेखक परिचय: उपेन्द्रनाथ ‘अश्क’"), (2, "पात्र: दादा मूलराज का परिवार"),
        (6, "पहला दृश्य: इन्दु नाराज़ है"), (8, "बेला, रजवा और छोटी भाभी"), (11, "ऊपर का कमरा: फ़र्नीचर बाहर"),
        (13, "दूसरा दृश्य: दादा और बरगद"), (15, "परेश की माँग: बाग वाला मकान"), (17, "दादा की सभा"),
        (19, "तीसरा दृश्य: सब बदल गये"), (22, "बेला और इन्दु: दिल मिल गये"), (25, "अंत: सूखी डाली"),
        (26, "शीर्षक का अर्थ (Title)"), (27, "भाग II: व्याख्या (Annotation)"), (29, "भाग I: एक शब्द के उत्तर"),
        (30, "भाग IV: टिप्पणी: बेला, दादा मूलराज"), (32, "10 अंक का सारांश कैसे लिखें"), (33, "1 मिनट में पूरा नाटक (Recap)")]),
    "hindi-play-5-ek-din": ("plays/work/ek-din", [
        (0, "परिचय: एक दिन (Intro)"), (1, "लेखक परिचय: लक्ष्मीनारायण मिश्र"), (2, "पात्र (Characters)"),
        (3, "स्थान, सीन 1: राजनाथ का दुख"), (5, "सीन 1: मर्यादा और स्वयंवर"), (8, "सीन 1: समय का पहिया"),
        (12, "सीन 1: “प्रगति आँख वालों की होती है”"), (13, "सीन 1: दोस्ती और “मेरा नमक”"),
        (15, "फ़्लैशबैक: मुंशी रघुनन्दन"), (18, "सीन 2: शीला और पिता"), (20, "सीन 3: “घृणा भी एक संबंध है”"),
        (21, "सीन 4: भाई-बहन"), (22, "सीन 5: निरंजन आता है"), (25, "सीन 5: “अभी आप नहीं जायेंगे”"),
        (27, "अंत: “इस एक दिन में…”"), (28, "भाग II: व्याख्या (Annotation)"), (30, "भाग I: एक शब्द के उत्तर"),
        (31, "भाग IV: टिप्पणी (Short notes)"), (32, "10 अंक का सारांश, विशेषता, संदेश"), (33, "1 मिनट में पूरा नाटक (Recap)")]),
    "hindi-play-6-maa": ("plays/work/maa", [
        (0, "परिचय: माँ (Intro)"), (1, "लेखक परिचय: विष्णु प्रभाकर"), (2, "पात्र (Characters)"),
        (3, "सीन 1: डॉक्टर की जाँच"), (6, "सीन 2-3: मौसी कमला आती है"), (8, "सीन 4-5: मनीषी का डर"),
        (10, "सीन 6-7: सखी मंजु"), (13, "सीन 8-9: मौसी का कड़वा सच"), (16, "सीन 10-11: पछतावा"),
        (18, "सीन 12-13: “माँ आ गयी!”"), (20, "अंत: सबसे बड़ा राज़"), (22, "भाग II: व्याख्या (Annotation)"),
        (24, "भाग I: एक शब्द के उत्तर"), (26, "भाग IV: टिप्पणी (Short notes)"), (28, "10 अंक का सारांश, विशेषता, संदेश"),
        (30, "1 मिनट में पूरा नाटक (Recap)")]),
    "hindi-essay-1-bank": ("essays/work/essay-bank", [
        (0, "प्रस्तावना (Introduction)"), (2, "बैंक का अर्थ (Meaning)"), (4, "बैंक के कार्य (Functions)"),
        (9, "बैंकों के प्रकार (Types)"), (10, "बैंक का महत्व (Importance)"), (12, "उपसंहार (Conclusion)"),
        (14, "परीक्षा में ऐसे लिखो: पूरा निबंध"), (19, "1 मिनट में पूरा निबंध (Recap)")]),
    "hindi-essay-2-kar": ("essays/work/essay-kar", [
        (0, "प्रस्तावना (Introduction)"), (2, "कर का अर्थ और उद्देश्य (Meaning)"), (4, "प्रत्यक्ष कर (Direct tax)"),
        (8, "अप्रत्यक्ष कर (Indirect tax)"), (12, "प्रत्यक्ष बनाम अप्रत्यक्ष कर (Difference)"), (13, "उपसंहार (Conclusion)"),
        (15, "परीक्षा में ऐसे लिखो: पूरा निबंध"), (20, "1 मिनट में पूरा निबंध (Recap)")]),
    "hindi-essay-3-bima": ("essays/work/essay-bima", [
        (0, "प्रस्तावना: जोखिम (Risk)"), (1, "बीमा का अर्थ (Meaning)"), (3, "बीमा के प्रकार (Types)"),
        (5, "बीमा के छः सिद्धांत (Principles)"), (7, "बीमा का महत्व (Importance)"), (8, "उपसंहार (Conclusion)"),
        (9, "परीक्षा में ऐसे लिखो: पूरा निबंध"), (14, "1 मिनट में पूरा निबंध (Recap)")]),
    "hindi-essay-4-kutir-laghu-udyog": ("essays/work/essay-kutir", [
        (0, "प्रस्तावना: भारत, गाँवों का देश"), (1, "कुटीर और लघु उद्योग का अर्थ"), (4, "कुटीर बनाम लघु उद्योग (Difference)"),
        (6, "महत्व (Importance)"), (8, "समस्याएँ (Problems)"), (9, "सरकार के प्रयास"), (11, "उपसंहार (Conclusion)"),
        (12, "परीक्षा में ऐसे लिखो: पूरा निबंध"), (17, "1 मिनट में पूरा निबंध (Recap)")]),
    "hindi-essay-5-nai-shiksha-niti": ("essays/work/essay-nep", [
        (0, "प्रस्तावना: NEP 2020 का उद्देश्य"), (3, "आवश्यकता: रटना बनाम समझना"), (4, "10+2 से 5+3+3+4"),
        (6, "कौशल-आधारित शिक्षा (Skills)"), (7, "बहुविषयक शिक्षा (Multidisciplinary)"), (8, "परीक्षा और मूल्यांकन में सुधार"),
        (9, "Multiple Entry-Exit"), (10, "उपसंहार (Conclusion)"), (11, "परीक्षा में ऐसे लिखो: मॉडल उत्तर"),
        (18, "1 मिनट में पूरा निबंध (Recap)")]),
    "hindi-6-anuvad-translation": ("essays/work/anuvad", [
        (0, "अनुवाद: पेपर के सबसे आसान 10 अंक"), (1, "नियम 1-4: भाव, क्रम, वाक्य"), (5, "नियम 5: काल, लिंग, में-को-से"),
        (8, "काम के शब्द और प्रैक्टिस"), (10, "2025 पेपर VI अ: English से हिन्दी"), (16, "2025 पेपर VI आ: हिन्दी से English"),
        (21, "4 आम गलतियाँ"), (22, "4-स्टेप तरीका और परीक्षा टिप्स")]),
    "english-1-the-overcoat": ("eng-oc/work/eng-overcoat", [
        (0, "Introduction"), (1, "About the author: Nikolai Gogol"), (2, "Characters"),
        (3, "St. Petersburg and Akaki's office"), (7, "At Petrovich the tailor"), (9, "The new overcoat and the party"),
        (12, "The theft, and no one helps"), (15, "The Important Person; Akaki's death"), (17, "The ghost"),
        (18, "Old coat vs new coat: the symbol"), (19, "Themes"), (20, "Character sketch: Akaki Akakievich"),
        (22, "Long answer: Akaki's poverty (2025)"), (23, "Long answer: Class struggle (2025)"),
        (24, "Long answer: Justify the title"), (25, "Short notes (5 marks)"), (26, "More long answers (10 marks)"),
        (28, "The whole story in one minute")]),
    "english-2-kirubunkal": ("eng/work/eng-kirubunkal", [
        (0, "Introduction"), (1, "Characters: the family and the village"), (3, "Scenes 1-3: quarrel, reels, soap war"),
        (6, "Mudli, and the village tales"), (8, "The tales hold a meeting"), (9, "Seena, Vimli and the attack on Mudli"),
        (13, "Eeri's life after Mudli's death"), (15, "Hirikateyajji, Kirabunkal, the ending"), (18, "Themes"),
        (19, "Long answer: Two traditions (2025)"), (21, "Short note: Eeri's life after Mudli's death"),
        (22, "Short note: The Indian tradition of telling tales"), (23, "Short note: Attack on Mudli"),
        (24, "Short note: Seena's obsession in life"), (25, "Short note: Sahukar Chandranna"),
        (26, "Characters in one line, quick test"), (28, "One-minute recap")]),
    "english-3-on-the-way-to-goregaon": ("eng/work/eng-goregaon", [
        (0, "Introduction"), (1, "About the author: Dr B. R. Ambedkar"), (2, "The family; life at Satara"),
        (4, "The journey begins: the first train ride"), (6, "Masur station: “We are Mahars”"),
        (10, "The bullock-cart journey and the toll hut"), (14, "Goregaon: the hidden letter"), (15, "Theme: untouchability"),
        (17, "Words to know, quick test"), (19, "Exam questions from this lesson"),
        (20, "Short note: The station master at Masur"), (21, "Short note: Ambedkar's father"),
        (22, "Short note: Water issues and Ambedkar"), (23, "Long answer: Caste discrimination at Masur"),
        (24, "Long answer: The bullock-cart journey"), (25, "Short note: The cart driver"), (26, "Short note: Ambedkar's aunt"),
        (27, "Long answer: Circumstances leading to the journey"), (28, "Quick test and one-minute recap")]),
    "english-4-letters-layout-enquiry-quotation": ("eng/work/eng-letters-1", [
        (0, "What business letters do"), (1, "5 principles of a good business letter"),
        (2, "Layout of a business letter, with small rules"), (5, "Letter of enquiry: how to write it"),
        (7, "2025 paper: enquiry letter solved"), (10, "Quotation: what it must state"),
        (13, "2025 paper: quotation letter solved"), (16, "Recap: enquiry vs quotation")]),
    "english-5-letters-order-complaint-circular": ("eng/work/eng-letters-2", [
        (0, "Introduction and layout recap"), (2, "When each letter is sent"), (3, "Order letter: contents and body"),
        (5, "2025 paper Q3.3: order letter solved"), (8, "Complaint letter: how to write it"),
        (11, "2025 paper Q3.4: complaint letter solved"), (14, "Reply to a complaint (adjustment letter)"),
        (17, "Circular letter: when and how"), (20, "2025 paper Q3.5: circular solved"), (23, "Exam tips"),
        (24, "One-minute recap")]),
    "english-6-commercial-terms": ("eng/work/eng-terms", [
        (0, "Commercial terms: the easy 5 marks"), (1, "Selling and buying: catalogue, quotation, invoice…"),
        (3, "Office: agenda, dunning letters, warranty…"), (5, "Shipping: bill of lading, FOB, FOR, demurrage, tariff"),
        (7, "Money: bill of exchange, hundi, bullion, repo rate…"), (9, "Credit and digital: CIBIL, crypto, blockchain, demat"),
        (11, "Stock market animals: bull, bear, stag"), (13, "Market words: Sensex, blue chips, dividend…"),
        (15, "Market deals: arbitrage, futures, hedging…"), (17, "How to write the answer"), (18, "Rapid recap: all 39 terms")]),
}


def stamp(s):
    s = int(s)
    return f"{s // 3600}:{s // 60 % 60:02d}:{s % 60:02d}" if s >= 3600 else f"{s // 60}:{s % 60:02d}"


def build(work):
    out = {}
    for base, (sub, groups) in CHAPTERS.items():
        shots = json.load(open(os.path.join(work, sub, "shots.json"), encoding="utf-8"))
        end = shots[-1]["offset"] + shots[-1]["total"]
        idx = [i for i, _ in groups]
        assert idx[0] == 0 and idx == sorted(set(idx)) and idx[-1] < len(shots), (base, idx, len(shots))
        times = [round(shots[i]["offset"]) for i in idx]          # whole seconds, as YouTube reads "m:ss"
        assert len(groups) >= 3 and times[0] == 0, base
        for a, b, (_, name) in zip(times, times[1:] + [int(end)], groups):
            assert b - a >= 10, f"{base}: chapter '{name}' is only {b - a} s (YouTube needs 10 s)"
            assert "<" not in name and ">" not in name, name
        out[base] = [[t, name] for t, (_, name) in zip(times, groups)]
        print(f"{base}: {len(groups)} chapters, last at {stamp(times[-1])} of {stamp(end)}")
    p = os.path.join(HERE, "chapters.json")
    json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"wrote {p}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True, help="folder holding plays/ essays/ eng/ eng-oc/ (each with work/<lesson>/shots.json)")
    build(ap.parse_args().work)
