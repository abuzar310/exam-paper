# अनुवाद (Translation): the five rules with word chips, then both 2025 passages sentence by sentence.
# Rules: papers/hindi-theory-bank/answers.md §VI Q1 + lessons.py lesson 11. Model translations: §VI Q2, Q3
# (same as papers/hindi-sem3-dec-2025/answers.md VI).
S, O, V, G, P = "#2c5d9e", "#1f7a5a", "#c0392b", "#b9772e", "#7b4bb3"   # कर्ता, कर्म, क्रिया, अन्य, अन्य-2
MAP = ["परिचय", "नियम", "English → हिन्दी", "हिन्दी → English", "टिप्स"]


def trans(title, section, top, bottom, first, final, says, ens, hl=(), key=None, size=28, theme="night", lab=None):
    """top: [(id, text, colour)], bottom: [(id, text, colour, source id)];
    first/final: [([ids], y), ...] rows of the bottom chips before and after the reorder."""
    els = [dict(id=i, kind="chip", t=t, color=c, size=size) for i, t, c in top]
    els += [dict(id=i, kind="chip", t=t, color=c, size=size) for i, t, c, _ in bottom]
    if lab:
        els.append(dict(id="lab", kind="text", t=lab, x=640, y=470, size=28, w=1000))
    src = {i: s for i, _, _, s in bottom}
    trows = [[i for i, _, _ in top]]
    b1 = [("row", trows[0], 130, 14)] + [("in", i, "up") for i in trows[0]]
    b2 = [("row", ids, y, 14) for ids, y in first] + [("emit", src[i], i) for ids, _ in first for i in ids]
    b3 = [("row", ids, y, 14) for ids, y in final] + [("hl", i) for i in hl]
    if lab:
        b3.append(("in", "lab", "up"))
    if key:
        b3.append(("key", key))
    beats = [dict(do=b1, say=says[0], en=ens[0]), dict(do=b2, say=says[1], en=ens[1]), dict(do=b3, say=says[2], en=ens[2])]
    return dict(kind="scene", title=title, section=section, theme=theme, els=els, beats=beats)


LESSONS = [dict(n=6, id="anuvad", file="hindi-6-anuvad-translation", title="अनुवाद (Translation) — नियम और 2025 के दोनों अनुच्छेद", map=MAP, slides=[
 dict(kind="scene", title="अनुवाद: पेपर के सबसे आसान 10 अंक", section="परिचय", theme="night", els=[
   dict(id="h", kind="head", t="अनुवाद = 10 अंक", x=640, y=90, size=56),
   dict(id="c1", kind="card", title="VI (अ) · 5 अंक", body="English (या कन्नड़) अनुच्छेद → हिन्दी", color=S, x=360, y=290, w=420),
   dict(id="c2", kind="card", title="VI (आ) · 5 अंक", body="हिन्दी अनुच्छेद → English (या कन्नड़)", color=O, x=920, y=290, w=420),
  ], beats=[
   dict(do=[("in", "h", "zoom")], say="नमस्ते दोस्तों। आज का टॉपिक है अनुवाद, यानी ट्रांसलेशन। यह पेपर के सबसे आसान दस अंक हैं, बस पाँच नियम आने चाहिए।",
        en="Translation: the easiest 10 marks in the paper, with just five rules."),
   dict(do=[("in", "c1", "left"), ("in", "c2", "right"), ("arrow", "c1", "c2", None, "#ffd76a"), ("key", "5 + 5 अंक")],
        say="भाग छह में दो अनुच्छेद आते हैं। पहला, इंग्लिश या कन्नड़ का एक पैराग्राफ, जिसे हिन्दी में लिखना है, पाँच अंक। दूसरा, हिन्दी का एक पैराग्राफ, जिसे इंग्लिश या कन्नड़ में लिखना है, पाँच अंक।",
        en="Two passages: English to Hindi (5) and Hindi to English (5)."),
  ]),
 dict(kind="scene", title="नियम 1: पहले पूरा पढ़ो, भाव समझो", section="नियम", theme="paper", els=[
   dict(id="pg", kind="paper", t="The present is the age of science. In recent times science has made great progress. By virtue of science, a revolution has come in the life of mankind. The contributions and wonders of science cannot be described in short. It has contributed many things to modern world.",
        x=640, y=200, w=1060),
   dict(id="t", kind="text", t="विषय: विज्ञान का युग 🔬 — पहले भाव, फिर शब्द", x=640, y=430, size=30, w=1000),
  ], beats=[
   dict(do=[("in", "pg", "up")], say="पहला नियम। अनुवाद शुरू करने से पहले पूरा अनुच्छेद एक बार पढ़ो। यह रहा पिछले साल का इंग्लिश अनुच्छेद।",
        en="Rule 1: read the whole passage first. Here is the 2025 passage."),
   dict(do=[("mark", "pg", 4.0)], say="पढ़ते हुए सोचो, यह किस बारे में है? यहाँ पूरा पैराग्राफ विज्ञान के बारे में है, कि आज विज्ञान का युग है, और विज्ञान ने हमारी ज़िंदगी बदल दी है।",
        en="Ask: what is it about? Here, the age of science."),
   dict(do=[("in", "t", "wipe"), ("key", "पहले पूरा पढ़ो")], say="जब भाव, यानी मतलब, समझ आ जाए, तभी वाक्य-दर-वाक्य अनुवाद शुरू करो।",
        en="Understand the meaning first; then translate sentence by sentence."),
  ]),
 dict(kind="scene", title="नियम 2: शब्द-दर-शब्द नहीं, भाव का अनुवाद", section="नियम", theme="sky", els=[
   dict(id="e", kind="chip", t="By virtue of science", color=G, x=640, y=110),
   dict(id="bad", kind="chip", t="गुण के द्वारा विज्ञान", color="#7a8494", x=360, y=300),
   dict(id="badl", kind="text", t="शब्द-दर-शब्द ❌", x=360, y=370, size=26, w=320),
   dict(id="good", kind="chip", t="विज्ञान के कारण", color=O, x=920, y=300),
   dict(id="goodl", kind="text", t="भाव का अनुवाद ✅", x=920, y=370, size=26, w=320),
  ], beats=[
   dict(do=[("in", "e", "zoom")], say="दूसरा नियम। शब्द-दर-शब्द अनुवाद मत करो। जैसे, बाय वर्चू ऑफ़ साइंस।",
        en="Rule 2: don't translate word by word. Example: 'By virtue of science'."),
   dict(do=[("in", "bad", "pop"), ("arrow", "e", "bad", None, "#7a8494"), ("in", "badl", "up"), ("strike", "bad")],
        say="अगर हर शब्द का अलग मतलब लिखोगे, तो बनेगा कुछ अजीब, गुण के द्वारा विज्ञान। इसका कोई मतलब नहीं निकलता।",
        en="Word by word it becomes nonsense."),
   dict(do=[("in", "good", "pop"), ("arrow", "e", "good", None, O), ("in", "goodl", "up"), ("hl", "good"), ("key", "भाव का अनुवाद")],
        say="इसका असली मतलब है, विज्ञान की वजह से। तो सही अनुवाद है, विज्ञान के कारण। मतलब का अनुवाद करो, शब्दों का नहीं।",
        en="The meaning is 'because of science': विज्ञान के कारण."),
  ]),
 trans("नियम 3: कर्ता → कर्म → क्रिया (क्रिया आख़िर में)", "नियम",
       [("e1", "Ram", S), ("e2", "eats", V), ("e3", "a mango", O)],
       [("h1", "राम", S, "e1"), ("h2", "खाता है", V, "e2"), ("h3", "आम", O, "e3")],
       [(["h1", "h2", "h3"], 320)], [(["h1", "h3", "h2"], 320)],
       ["तीसरा नियम सबसे ज़रूरी है। रंग देखो। नीला, कर्ता, यानी काम करने वाला। लाल, क्रिया, यानी काम। हरा, कर्म, यानी जिस पर काम हुआ। इंग्लिश में, राम ईट्स अ मैंगो, क्रम है कर्ता, क्रिया, कर्म।",
        "हर टुकड़े का हिन्दी बनाओ। राम, खाता है, आम। पर इसी क्रम में लिखोगे, राम खाता है आम, तो हिन्दी अटपटी लगती है।",
        "हिन्दी में क्रिया हमेशा आख़िर में जाती है। देखो, खाता है उछलकर आख़िर में। राम आम खाता है। नियम याद रखो, कर्ता, कर्म, फिर क्रिया।"],
       ["Blue = subject, red = verb, green = object. English: S-V-O.",
        "Translate each piece. Left in English order, it sounds wrong.",
        "Hindi puts the verb last: राम आम खाता है. S-O-V."],
       hl=["h2"], key="कर्ता-कर्म-क्रिया", lab="हिन्दी: कर्ता → कर्म → **क्रिया**"),
 dict(kind="scene", title="नियम 4: जितने वाक्य, उतने ही वाक्य", section="नियम", theme="gold", els=[
   *[dict(id=f"e{i}", kind="chip", t=f"Sentence {i}", color=S, size=24) for i in range(1, 6)],
   *[dict(id=f"h{i}", kind="chip", t=f"वाक्य {i}", color=O, size=24) for i in range(1, 6)],
   dict(id="eq", kind="head", t="5 = 5 ✅", x=640, y=440, size=48),
  ], beats=[
   dict(do=[("row", [f"e{i}" for i in range(1, 6)], 140, 18)] + [("in", f"e{i}", "up") for i in range(1, 6)],
        say="चौथा नियम। मूल अनुच्छेद में जितने वाक्य हैं, अनुवाद में भी उतने ही वाक्य रखो। पिछले साल के इंग्लिश अनुच्छेद में पाँच वाक्य थे।",
        en="Rule 4: keep the same number of sentences. The 2025 passage had five."),
   dict(do=[("row", [f"h{i}" for i in range(1, 6)], 310, 18)] + [("emit", f"e{i}", f"h{i}") for i in range(1, 6)],
        say="तो हिन्दी में भी पाँच वाक्य। हर इंग्लिश वाक्य का एक हिन्दी वाक्य।", en="So five Hindi sentences, one for each."),
   dict(do=[("in", "eq", "zoom"), ("key", "न जोड़ो, न छोड़ो")],
        say="अपनी तरफ़ से कोई बात न जोड़ो, और कोई बात न छोड़ो। पाँच के बराबर पाँच।", en="Add nothing, leave nothing out."),
  ]),
 trans("नियम 5(क): काल (Tense) सही रखो", "नियम",
       [("e1", "is", V), ("e2", "was", V), ("e3", "will be", V), ("e4", "has made", V)],
       [("h1", "है", V, "e1"), ("h2", "था", V, "e2"), ("h3", "होगा", V, "e3"), ("h4", "की है", V, "e4")],
       [(["h1", "h2", "h3", "h4"], 320)], [(["h1", "h2", "h3", "h4"], 320)],
       ["पाँचवें नियम के तीन हिस्से हैं। पहला, काल, यानी टेंस। इंग्लिश में क्रिया जिस समय की है, हिन्दी में भी उसी समय की लिखो।",
        "इज़ मतलब है, वर्तमान। वॉज़ मतलब था, भूतकाल। विल बी मतलब होगा, भविष्य। और हैज़ मेड, यानी किया है, जैसे प्रगति की है।",
        "तो वर्तमान को वर्तमान, भूत को भूत रखो। टेंस बदल गया, तो अर्थ बदल जाएगा।"],
       ["Rule 5a: keep the tense the same.", "is = है, was = था, will be = होगा, has made = की है.",
        "Present stays present, past stays past."],
       hl=["h4"], key="काल सही", size=32),
 dict(kind="scene", title="नियम 5(ख): लिंग — लड़का खाता, लड़की खाती", section="नियम", theme="night", els=[
   dict(id="e1", kind="chip", t="The boy", color=S), dict(id="e2", kind="chip", t="eats.", color=V),
   dict(id="h1", kind="chip", t="लड़का", color=S), dict(id="h2", kind="chip", t="खाता है।", color=V),
   dict(id="lab", kind="text", t="क्रिया कर्ता के **लिंग** के अनुसार बदलती है", x=640, y=470, size=28, w=1000),
  ], beats=[
   dict(do=[("row", ["e1", "e2"], 130, 18), ("in", "e1", "up"), ("in", "e2", "up"), ("row", ["h1", "h2"], 320, 18), ("emit", "e1", "h1"), ("emit", "e2", "h2")],
        say="दूसरा हिस्सा, लिंग, यानी जेंडर। द बॉय ईट्स, लड़का खाता है।", en="Rule 5b, gender: The boy eats = लड़का खाता है."),
   dict(do=[("swap", "e1", "The girl"), ("swap", "h1", "लड़की"), ("swap", "h2", "खाती है।"), ("hl", "h2")],
        say="अब बॉय की जगह गर्ल। द गर्ल ईट्स। देखो, सिर्फ़ लड़का, लड़की नहीं बदला, क्रिया भी बदल गई। खाता है से खाती है।",
        en="The girl eats = लड़की खाती है. The verb changes too."),
   dict(do=[("in", "lab", "up"), ("key", "लिंग देखो")], say="तो हमेशा देखो कि कर्ता लड़का है या लड़की, पुल्लिंग या स्त्रीलिंग, और क्रिया उसी हिसाब से लिखो।",
        en="Match the verb to the subject's gender."),
  ]),
 trans("नियम 5(ग): ‘में’, ‘को’, ‘से’ — शब्द के बाद, और पूर्णविराम ।", "नियम",
       [("e1", "in", G), ("e2", "the life", O)],
       [("h1", "में", G, "e1"), ("h2", "जीवन", O, "e2")],
       [(["h1", "h2"], 320)], [(["h2", "h1"], 320)],
       ["तीसरा हिस्सा। इंग्लिश में इन, टू, फ़्रॉम जैसे शब्द संज्ञा से पहले आते हैं। जैसे, इन द लाइफ़।",
        "हिन्दी बनाओ, में और जीवन। पर में जीवन, यह ग़लत क्रम है।",
        "हिन्दी में में, को, से, संज्ञा के बाद आते हैं। जीवन में। और वाक्य के अंत में फ़ुल स्टॉप नहीं, खड़ी पाई वाला पूर्णविराम लगाओ।"],
       ["Rule 5c: English 'in' comes before the noun.", "In that order, 'में जीवन' is wrong.",
        "Hindi puts में/को/से after the noun: जीवन में. End with ।"],
       hl=["h1"], key="जीवन में · ।", lab="वाक्य के अंत में पूर्णविराम **।** लगाओ (full stop नहीं)"),
 dict(kind="scene", title="प्रैक्टिस!", section="नियम", theme="night", els=[
   dict(id="qz", kind="quiz", t="हिन्दी में अनुवाद करो: “Ram reads a book.”", ans="राम किताब पढ़ता है।", x=640, y=250),
  ], beats=[
   dict(do=[("quiz", "qz", 6)], say="अब प्रैक्टिस। राम रीड्स अ बुक। इसका हिन्दी अनुवाद करो। नियम याद रखो, क्रिया आख़िर में।",
        en="Practice: translate 'Ram reads a book.' Verb last!"),
   dict(do=[("reveal", "qz")], say="सही जवाब, राम किताब पढ़ता है। कर्ता राम, कर्म किताब, और क्रिया पढ़ता है आख़िर में।",
        en="Answer: राम किताब पढ़ता है।"),
  ]),
 trans("2025 · वाक्य 1", "English → हिन्दी",
       [("e1", "The present", S), ("e2", "is", V), ("e3", "the age of science", O)],
       [("h1", "वर्तमान युग", S, "e1"), ("h2", "है", V, "e2"), ("h3", "विज्ञान का युग", O, "e3")],
       [(["h1", "h2", "h3"], 320)], [(["h1", "h3", "h2"], 320)],
       ["अब पिछले साल का पूरा अनुच्छेद, एक-एक वाक्य करके। पहला वाक्य, द प्रेज़ेंट इज़ द एज ऑफ़ साइंस।",
        "टुकड़े बनाओ। द प्रेज़ेंट, वर्तमान युग। इज़, है। द एज ऑफ़ साइंस, विज्ञान का युग।",
        "अब क्रिया आख़िर में। वर्तमान युग विज्ञान का युग है।"],
       ["Now the 2025 passage. Sentence 1.", "वर्तमान युग · है · विज्ञान का युग", "Verb last: वर्तमान युग विज्ञान का युग है।"],
       hl=["h2"]),
 trans("2025 · वाक्य 2", "English → हिन्दी",
       [("e1", "In recent times", G), ("e2", "science", S), ("e3", "has made", V), ("e4", "great progress", O)],
       [("h1", "हाल के समय में", G, "e1"), ("h2", "विज्ञान ने", S, "e2"), ("h3", "की है", V, "e3"), ("h4", "बहुत प्रगति", O, "e4")],
       [(["h1", "h2", "h3", "h4"], 320)], [(["h1", "h2", "h4", "h3"], 320)],
       ["दूसरा वाक्य। इन रीसेंट टाइम्स साइंस हैज़ मेड ग्रेट प्रोग्रेस।",
        "इन रीसेंट टाइम्स, हाल के समय में। साइंस, विज्ञान ने। हैज़ मेड, की है। ग्रेट प्रोग्रेस, बहुत प्रगति।",
        "क्रिया की है को आख़िर में भेजो। हाल के समय में विज्ञान ने बहुत प्रगति की है।"],
       ["Sentence 2.", "हाल के समय में · विज्ञान ने · की है · बहुत प्रगति", "हाल के समय में विज्ञान ने बहुत प्रगति की है।"],
       hl=["h3"], size=26),
 trans("2025 · वाक्य 3", "English → हिन्दी",
       [("e1", "By virtue of science,", G), ("e2", "a revolution", S), ("e3", "has come", V), ("e4", "in the life of mankind", O)],
       [("h1", "विज्ञान के कारण", G, "e1"), ("h2", "एक क्रांति", S, "e2"), ("h3", "आ गई है", V, "e3"), ("h4", "मानव-जीवन में", O, "e4")],
       [(["h1", "h2", "h3", "h4"], 320)], [(["h1", "h4", "h2", "h3"], 320)],
       ["तीसरा वाक्य। बाय वर्चू ऑफ़ साइंस, अ रेवोल्यूशन हैज़ कम इन द लाइफ़ ऑफ़ मैनकाइंड।",
        "बाय वर्चू ऑफ़ साइंस, विज्ञान के कारण, जो हमने नियम दो में सीखा। अ रेवोल्यूशन, एक क्रांति। हैज़ कम, आ गई है। इन द लाइफ़ ऑफ़ मैनकाइंड, मानव जीवन में।",
        "क्रम ठीक करो। मानव जीवन में आगे, क्रिया आख़िर में। विज्ञान के कारण मानव जीवन में एक क्रांति आ गई है।"],
       ["Sentence 3.", "विज्ञान के कारण · एक क्रांति · आ गई है · मानव-जीवन में",
        "विज्ञान के कारण मानव-जीवन में एक क्रांति आ गई है।"],
       hl=["h3"], size=24),
 trans("2025 · वाक्य 4", "English → हिन्दी",
       [("e1", "The contributions and wonders of science", O), ("e2", "cannot be described", V), ("e3", "in short", G)],
       [("h1", "विज्ञान के योगदानों और चमत्कारों का", O, "e1"), ("h2", "वर्णन नहीं किया जा सकता", V, "e2"), ("h3", "संक्षेप में", G, "e3")],
       [(["h1", "h2", "h3"], 320)], [(["h1", "h3", "h2"], 320)],
       ["चौथा वाक्य। द कॉन्ट्रिब्यूशन्स एंड वंडर्स ऑफ़ साइंस कैननॉट बी डिस्क्राइब्ड इन शॉर्ट।",
        "द कॉन्ट्रिब्यूशन्स एंड वंडर्स ऑफ़ साइंस, विज्ञान के योगदानों और चमत्कारों का। कैननॉट बी डिस्क्राइब्ड, वर्णन नहीं किया जा सकता। इन शॉर्ट, संक्षेप में।",
        "संक्षेप में को बीच में लाओ, क्रिया आख़िर में। विज्ञान के योगदानों और चमत्कारों का संक्षेप में वर्णन नहीं किया जा सकता।"],
       ["Sentence 4.", "योगदानों और चमत्कारों का · वर्णन नहीं किया जा सकता · संक्षेप में",
        "…का संक्षेप में वर्णन नहीं किया जा सकता।"],
       hl=["h2"], size=22),
 trans("2025 · वाक्य 5", "English → हिन्दी",
       [("e1", "It", S), ("e2", "has contributed", V), ("e3", "many things", O), ("e4", "to modern world", G)],
       [("h1", "विज्ञान ने", S, "e1"), ("h2", "दी हैं", V, "e2"), ("h3", "बहुत-सी चीज़ें", O, "e3"), ("h4", "आधुनिक संसार को", G, "e4")],
       [(["h1", "h2", "h3", "h4"], 320)], [(["h1", "h4", "h3", "h2"], 320)],
       ["आख़िरी वाक्य। इट हैज़ कॉन्ट्रिब्यूटेड मेनी थिंग्स टू मॉडर्न वर्ल्ड। यहाँ इट का मतलब है साइंस, इसलिए हिन्दी में साफ़ लिखो, विज्ञान ने।",
        "इट, विज्ञान ने। हैज़ कॉन्ट्रिब्यूटेड, दी हैं। मेनी थिंग्स, बहुत-सी चीज़ें। टू मॉडर्न वर्ल्ड, आधुनिक संसार को।",
        "क्रम, कर्ता, फिर किसको, फिर क्या, फिर क्रिया। विज्ञान ने आधुनिक संसार को बहुत-सी चीज़ें दी हैं।"],
       ["Sentence 5: 'It' means science, so write विज्ञान ने.", "विज्ञान ने · दी हैं · बहुत-सी चीज़ें · आधुनिक संसार को",
        "विज्ञान ने आधुनिक संसार को बहुत-सी चीज़ें दी हैं।"],
       hl=["h2"], size=26),
 dict(kind="scene", title="पूरा उत्तर (VI अ) — ऐसे लिखो", section="English → हिन्दी", theme="paper", els=[
   dict(id="pg", kind="paper", t="वर्तमान युग विज्ञान का युग है। हाल के समय में विज्ञान ने बहुत प्रगति की है। विज्ञान के कारण मानव-जीवन में एक क्रांति आ गई है। विज्ञान के योगदानों और चमत्कारों का संक्षेप में वर्णन नहीं किया जा सकता। विज्ञान ने आधुनिक संसार को बहुत-सी चीज़ें दी हैं।",
        x=640, y=220, w=1060),
  ], beats=[
   dict(do=[("in", "pg", "up"), ("mark", "pg", 4.5), ("key", "5 वाक्य = 5 अंक")],
        say="यह रहा पूरा उत्तर। पाँच वाक्य, हर एक पूर्णविराम के साथ। वर्तमान युग विज्ञान का युग है। हाल के समय में विज्ञान ने बहुत प्रगति की है। विज्ञान के कारण मानव जीवन में एक क्रांति आ गई है। विज्ञान के योगदानों और चमत्कारों का संक्षेप में वर्णन नहीं किया जा सकता। विज्ञान ने आधुनिक संसार को बहुत-सी चीज़ें दी हैं।",
        en="The full answer: five sentences, each ending with ।"),
  ]),
 trans("हिन्दी → English: अब क्रिया आगे आएगी", "हिन्दी → English",
       [("a", "हमें", S), ("b", "अपने उच्च धरातल के प्रति जागरूक बनकर", G), ("c", "स्वयं को", O),
        ("d", "एक विकसित राष्ट्र के नागरिक के रूप में", P), ("e", "देखना चाहिए।", V)],
       [("ea", "We should", S, "a"), ("eb", "become aware of our high standing and", G, "b"), ("ec", "ourselves", O, "c"),
        ("ed", "as citizens of a developed nation.", P, "d"), ("ee", "see", V, "e")],
       [(["ea", "eb", "ec"], 300), (["ed", "ee"], 370)], [(["ea", "eb", "ee"], 300), (["ec", "ed"], 370)],
       ["अब दूसरा अनुवाद, हिन्दी से इंग्लिश। यहाँ उल्टा होता है। हिन्दी में क्रिया आख़िर में होती है, इंग्लिश में कर्ता के बाद। पिछले साल का पहला वाक्य देखो।",
        "टुकड़े बनाओ। हमें, वी शुड। जागरूक बनकर, बिकम अवेयर ऑफ़ आवर हाई स्टैंडिंग। स्वयं को, अवरसेल्व्स। नागरिक के रूप में, ऐज़ सिटिज़न्स ऑफ़ अ डेवलप्ड नेशन। देखना, सी।",
        "अब क्रिया सी को आगे लाओ। वी शुड बिकम अवेयर ऑफ़ आवर हाई स्टैंडिंग एंड सी अवरसेल्व्स ऐज़ सिटिज़न्स ऑफ़ अ डेवलप्ड नेशन।"],
       ["Hindi to English: now the verb moves forward.", "Translate each piece.",
        "We should become aware… and see ourselves as citizens of a developed nation."],
       hl=["ee"], key="English: कर्ता → क्रिया → कर्म", size=21),
 dict(kind="scene", title="हिन्दी → English · वाक्य 2", section="हिन्दी → English", theme="paper", els=[
   dict(id="hp", kind="paper", t="हमारी महान सभ्यता रही है और यहाँ जनमें हम में से प्रत्येक को इस सभ्यता के ज्ञान पर भरोसा करना चाहिए।", x=640, y=120, w=1060),
   dict(id="ep", kind="paper", t="Ours has been a great **civilisation**, and **each one of us** born here should have **faith** in the knowledge of this civilisation.", x=640, y=330, w=1060),
  ], beats=[
   dict(do=[("in", "hp", "up")], say="दूसरा वाक्य। हमारी महान सभ्यता रही है, और यहाँ जनमे हम में से प्रत्येक को इस सभ्यता के ज्ञान पर भरोसा करना चाहिए।",
        en="Sentence 2: our great civilisation, and faith in its knowledge."),
   dict(do=[("in", "ep", "up"), ("key", "सभ्यता = civilisation"), ("key", "भरोसा = faith")],
        say="इंग्लिश में, आवर्स हैज़ बीन अ ग्रेट सिविलाइज़ेशन, एंड ईच वन ऑफ़ अस बॉर्न हियर शुड हैव फ़ेथ इन द नॉलेज ऑफ़ दिस सिविलाइज़ेशन। सभ्यता मतलब सिविलाइज़ेशन, भरोसा मतलब फ़ेथ।",
        en="सभ्यता = civilisation; प्रत्येक = each one; भरोसा = faith."),
   dict(do=[("mark", "ep", 3.0)], say="इस वाक्य में भी देखो, शुड हैव, यानी क्रिया, कर्ता ईच वन ऑफ़ अस के तुरंत बाद आई।",
        en="Again the verb comes right after the subject."),
  ]),
 dict(kind="scene", title="हिन्दी → English · वाक्य 3 और 4", section="हिन्दी → English", theme="paper", els=[
   dict(id="h3", kind="paper", t="हमारे धर्म ग्रंथ बताते हैं कि हमारे और शेष संसार के बीच कोई अवरोध नहीं है।", x=640, y=80, w=1060),
   dict(id="e3", kind="paper", t="Our **scriptures** tell us that there is no **barrier** between us and the **rest of the world**.", x=640, y=190, w=1060),
   dict(id="h4", kind="paper", t="हम भी उसी तरह से ही संसार का रूप हैं जैसे यह संसार हमारे भीतर है।", x=640, y=310, w=1060),
   dict(id="e4", kind="paper", t="We are a **form** of the world in the same way as the world is **within** us.", x=640, y=420, w=1060),
  ], beats=[
   dict(do=[("in", "h3", "up"), ("in", "e3", "up"), ("key", "धर्म ग्रंथ = scriptures"), ("key", "अवरोध = barrier")],
        say="तीसरा वाक्य। हमारे धर्म ग्रंथ बताते हैं कि हमारे और शेष संसार के बीच कोई अवरोध नहीं है। इंग्लिश में, आवर स्क्रिप्चर्स टेल अस दैट देयर इज़ नो बैरियर बिटवीन अस एंड द रेस्ट ऑफ़ द वर्ल्ड। धर्म ग्रंथ मतलब स्क्रिप्चर्स, अवरोध मतलब बैरियर।",
        en="धर्म ग्रंथ = scriptures; अवरोध = barrier; शेष संसार = rest of the world."),
   dict(do=[("in", "h4", "up"), ("in", "e4", "up"), ("key", "भीतर = within")],
        say="चौथा वाक्य। हम भी उसी तरह से ही संसार का रूप हैं, जैसे यह संसार हमारे भीतर है। इंग्लिश में, वी आर अ फ़ॉर्म ऑफ़ द वर्ल्ड इन द सेम वे ऐज़ द वर्ल्ड इज़ विदिन अस। रूप मतलब फ़ॉर्म, भीतर मतलब विदिन।",
        en="रूप = form; भीतर = within."),
  ]),
 dict(kind="scene", title="पूरा उत्तर (VI आ) — ऐसे लिखो", section="हिन्दी → English", theme="paper", els=[
   dict(id="pg", kind="paper", t="We should become aware of our high standing and see ourselves as citizens of a developed nation. Ours has been a great civilisation, and each one of us born here should have faith in the knowledge of this civilisation. Our scriptures tell us that there is no barrier between us and the rest of the world. We are a form of the world in the same way as the world is within us.",
        x=640, y=220, w=1080),
  ], beats=[
   dict(do=[("in", "pg", "up"), ("mark", "pg", 5.0), ("key", "4 वाक्य = 4 वाक्य")],
        say="यह रहा पूरा इंग्लिश उत्तर। हिन्दी में चार वाक्य थे, इंग्लिश में भी चार। हर वाक्य फ़ुल स्टॉप के साथ, और कैपिटल लेटर से शुरू।",
        en="Full answer: four sentences, capital letters, full stops."),
   dict(do=[], say="और अगर कोई कठिन शब्द समझ न आए, जैसे उच्च धरातल, तो घबराओ मत। पूरे वाक्य का मतलब अपने आसान शब्दों में लिख दो। कुछ न लिखने से तो आसान इंग्लिश बेहतर है।",
        en="Stuck on a hard word? Write the meaning in your own simple words."),
  ]),
 dict(kind="scene", title="प्रैक्टिस 2!", section="हिन्दी → English", theme="night", els=[
   dict(id="qz", kind="quiz", t="English में अनुवाद करो: “सीता गाना गाती है।”", ans="Sita sings a song.", x=640, y=250),
  ], beats=[
   dict(do=[("quiz", "qz", 6)], say="आख़िरी प्रैक्टिस, उल्टी दिशा में। सीता गाना गाती है। इंग्लिश में क्या होगा? याद रखो, इंग्लिश में क्रिया कर्ता के बाद।",
        en="Practice 2: translate 'सीता गाना गाती है।' to English."),
   dict(do=[("reveal", "qz")], say="सही जवाब, सीता सिंग्स अ सॉन्ग। कर्ता सीता, फिर क्रिया सिंग्स, फिर अ सॉन्ग।",
        en="Answer: Sita sings a song."),
  ]),
 dict(kind="points", title="परीक्षा के 6 टिप्स — अनुवाद", section="टिप्स", big=True, lines=[
  "1. पहले **पूरा अनुच्छेद** पढ़ो, भाव समझो",
  "2. **शब्द-दर-शब्द नहीं**, अर्थ का अनुवाद",
  "3. हिन्दी: कर्ता → कर्म → **क्रिया** · English: कर्ता → **क्रिया** → कर्म",
  "4. जितने वाक्य मूल में, **उतने ही** अनुवाद में",
  "5. **काल और लिंग** सही; हिन्दी में **।**, English में **.**",
  "6. कठिन शब्द? वाक्य का मतलब **आसान शब्दों** में लिखो"],
  beats=[
   dict(show=0, say="अब परीक्षा के छह टिप्स। एक, पहले पूरा अनुच्छेद पढ़ो और भाव समझो।", en="1. Read the whole passage first."),
   dict(show=1, say="दो, शब्द-दर-शब्द नहीं, अर्थ का अनुवाद करो।", en="2. Translate meaning, not words."),
   dict(show=2, say="तीन, हिन्दी में क्रिया आख़िर में, इंग्लिश में कर्ता के तुरंत बाद।", en="3. Hindi: verb last. English: verb after subject."),
   dict(show=3, say="चार, जितने वाक्य मूल में, उतने ही अनुवाद में।", en="4. Same number of sentences."),
   dict(show=4, say="पाँच, काल और लिंग सही रखो। हिन्दी में पूर्णविराम, इंग्लिश में फ़ुल स्टॉप।", en="5. Correct tense and gender; right punctuation."),
   dict(show=5, say="और छह, कोई शब्द न आए तो वाक्य का मतलब आसान शब्दों में लिख दो, ख़ाली मत छोड़ो। बस, अनुवाद के दस अंक पक्के। धन्यवाद।",
        en="6. Never leave it blank. Ten easy marks!"),
  ]),
])]
