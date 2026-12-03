# English Lesson 1b, the full story: The Overcoat (Nikolai V. Gogol), about 25 minutes, nearly every event retold in
# simple exam English (his request through the coordinating session, 3 Dec 2026). The 15-minute english-1-the-overcoat
# stays on the site for quick revision. Text: notes/english/the-overcoat-textbook.md (book pp. 9-30); names as the book
# spells them (Akakii Akakievich, Petrovich, Kalinkin Bridge, Kolomna, Obukhoff Bridge). Fixes the short video's slips:
# the robbery is in a huge empty square; the watchman saw two men and thought they were friends; the party is the
# assistant chief's name-day party; the ghost is last seen by the Kolomna watchman, walking towards the Obukhoff Bridge.
from plays.eng_goregaon_full import B, ART, card, quote, banner, label, ic, BROWN, RED, GREEN, BLUE, PURPLE, GOLD, NAVY

MAP = ["Author", "Akakii", "Petrovich", "Saving", "New coat", "Robbery", "No help", "Death", "Ghost", "Exam"]
GREY, TEAL = "#5d6b7d", "#0f7c8a"
SNOW = ("rain", "❄️", 22)


def S(title, section, backdrop, els, beats, **kw):
    return dict(kind="scene", theme="book", title=title, section=section,
                backdrop=[f"overcoat/bg-{b}.png" for b in backdrop], els=els, beats=beats, **kw)


def ch(id, name, x, y=352, h=330, **kw):
    return dict(id=id, kind="img", layer="bd", src=f"overcoat/char-{name}.png", x=x, y=y, h=h, **kw)


def quiz(id, q, ans):
    return dict(id=id, kind="quiz", t=q, ans=ans, x=640, y=260)


def recap(title, section, backdrop, items, say_intro, say_end, en_end, **kw):
    n = len(items)
    gap = 1180 / n
    els, beats = [banner("rb", title, "Remember it with pictures", y=95, color=GREEN)], []
    for i, (icon, word, say, en) in enumerate(items):
        x = 50 + gap * (i + 0.5)
        d = min(190, int(gap) - 24)
        plate = (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:rgba(255,250,236,.96);border:6px solid {GOLD};'
                 f'display:flex;align-items:center;justify-content:center;box-shadow:0 10px 26px rgba(0,0,0,.35)">'
                 f'<img src="file://{ART}/icons/{icon}.png" style="height:{int(d * .72)}px"></div>')
        els += [dict(id=f"ri{i}", kind="raw", html=plate, x=x, y=300), label(f"rl{i}", word, x, 300 + d / 2 + 26, size=24)]
    beats.append(B(say_intro, title, ("in", "rb", "drop")))
    for i, (icon, word, say, en) in enumerate(items):
        beats.append(B(say, en, ("in", f"ri{i}", "pop"), ("in", f"rl{i}", "up")))
    beats.append(B(say_end, en_end, *[("pulse", f"ri{i}") for i in range(n)]))
    return S(title, section, backdrop, els, beats, tint0="rgba(20,14,6,.45)", **kw)


SLIDES = [
 # ------------------------------------------------------------------------------------------ opening and author
 S("The Overcoat", "Author", ["street-night"], [
    banner("t", "The Overcoat: the full story", "Nikolai V. Gogol (1809–1852) · published in 1842", y=150, color=NAVY),
    ic("i1", "patched-coat", 330, 400, 150), ic("i2", "new-coat-fur-collar", 640, 400, 150), ic("i3", "ghost", 950, 400, 150),
   ], [
    B("Hello friends! Today we will go through the whole of our first English lesson, The Overcoat, by Nikolai Gogol, scene by scene, almost line by line.",
      "Lesson 1: The Overcoat by Nikolai Gogol, the full story.", ("in", "t", "drop"), SNOW),
    B("It is the story of a poor clerk, an old patched coat, a beautiful new coat, and a ghost that walks the streets of St. Petersburg at night.",
      "A poor clerk, an old coat, a new coat, and a ghost.", ("in", "i1", "left"), ("in", "i2", "up"), ("in", "i3", "right")),
    B("If you have seen our short Overcoat video, this one goes much deeper, with every important detail from the book. Let us start with the writer.",
      "This video tells every important detail from the book.", ("pulse", "i2"), ("kb", 640, 330, 1.1, 4)),
   ], drift=[1.0, 1.05, -10, 0]),
 S("The author: Nikolai Gogol", "Author", ["office"], [
    card("a1", "Nikolai Vasilievich Gogol", "1809–1852 · a prominent writer of early 19th-century Russia, known for farce and satire", 640, 100, 640, NAVY),
    card("a2", "A failed professor", "He tried to become Professor of History at the University of St. Petersburg; when he failed, he turned to literature", 330, 300, 460, BROWN),
    card("a3", "First book", "Evenings on a Farm Near Dikanka: comic folk tales, praised even by Pushkin", 950, 300, 460, GREEN),
    card("a4", "1831–1836", "The play The Inspector General, and two collections of short stories: name and fame", 640, 470, 640, BLUE),
   ], [
    B("Nikolai Vasilievich Gogol, who lived from eighteen-oh-nine to eighteen fifty-two, was a prominent writer of early nineteenth-century Russia. He is known for his farcical and satirical writing.",
      "Gogol (1809–1852): a Russian master of farce and satire.", ("in", "a1", "drop")),
    B("He wanted to become Professor of History at the University of St. Petersburg. When he failed in that attempt, he turned to literature.",
      "He failed to become a history professor, so he turned to literature.", ("in", "a2", "left")),
    B("His first work was a collection of comic folk tales, Evenings on a Farm Near Dikanka. It was praised even by Pushkin, another great Russian writer.",
      "His first book, Evenings on a Farm Near Dikanka, was praised by Pushkin.", ("in", "a3", "right")),
    B("Between eighteen thirty-one and eighteen thirty-six, he published a play, The Inspector General, and two collections of short stories. They brought him name and fame.",
      "1831–1836: The Inspector General and two story collections.", ("in", "a4", "up")),
   ]),
 S("Gogol's Russia", "Author", ["office"], [
    card("b1", "A critical insider", "Moving between Russia and the West, he saw his land with new eyes: moral decay, corrupt bureaucracy, careless clergy", 640, 100, 700, RED),
    card("b2", "Dead Souls", "After touring Russia he published Dead Souls; he later burnt the manuscript of its second volume", 330, 300, 460, BROWN),
    card("b3", "The Overcoat, 1842", "A critique of a society that neglected its common people, with a touch of the supernatural", 950, 300, 460, NAVY),
    quote("b4", "We all came out from under Gogol's Overcoat.", 640, 470, 640, by="Dostoevsky", color=GOLD),
   ], [
    B("Gogol kept moving between Russia and the West. Coming back from the developed West, he looked at his own country with a critical eye. He was disturbed by its moral decay, its corrupt bureaucracy and its careless clergy, and he pitied his people.",
      "He saw Russia's moral decay and corrupt bureaucracy, and pitied his people.", ("in", "b1", "drop")),
    B("After touring his country he published Dead Souls, and later wrote its second part. Sadly for the literary world, he decided to burn the manuscript of that second volume.",
      "Dead Souls; he burnt the manuscript of its second volume.", ("in", "b2", "left")),
    B("The Overcoat was published in eighteen forty-two. It criticises a society that neglected its common people and even robbed them. In St. Petersburg, a common man, Akaki, suffers at the hands of a worthless bureaucracy, and after losing his coat he returns as a ghost.",
      "The Overcoat (1842): a common man crushed by bureaucracy, then a ghost.", ("in", "b3", "right")),
    B("The great Russian writer Dostoevsky praised Gogol's realism in a famous line: We all came out from under Gogol's Overcoat.",
      "Dostoevsky: \"We all came out from under Gogol's Overcoat.\"", ("in", "b4", "zoom")),
   ]),
 # ------------------------------------------------------------------------------------------ 1 Akakii
 S("Part 1 · A certain department", "Akakii", ["office"], [
    banner("p", "Part 1 · A certain official", "In a certain department…", y=120, color=NAVY),
    ch("ak", "akaki-old-coat", 380, 352, 330, show=True),
    card("c1", "A certain department", "The narrator won't name it: every department takes offence so easily", 900, 100, 460, GREY),
    card("c2", "A certain official", "Short, pockmarked, reddish hair, weak eyes, a small bald spot, wrinkled cheeks", 900, 100, 460, BLUE),
    card("c3", "A perpetual titular councillor", "A low rank he never rises above: writers love to joke about such men, \"who cannot bite back\"", 900, 290, 480, RED),
    card("c4", "Bashmachkin", "His family name, from bashmak, a shoe", 900, 460, 400, BROWN),
   ], [
    B("Part one. The story begins with a joke. The narrator says: in the department of… but it is better not to name the department. Every department, regiment and court is so easily offended. So he calls it simply, a certain department.",
      "Part 1: \"a certain department\": the narrator won't name it.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "c1", "pop")),
    B("In this department serves a certain official. Not a very important one. He is short, somewhat pockmarked, with reddish hair and weak eyes, a small bald spot on his forehead, and wrinkles on his cheeks.",
      "A short, pockmarked, red-haired official with a bald spot.", ("out", "c1"), ("in", "c2", "pop"), ("kb", 380, 300, 1.15, 3)),
    B("His rank is perpetual titular councillor, a low rank he never rises above. Writers love to joke about such men, the narrator says, because they cannot bite back.",
      "Rank: a perpetual titular councillor.", ("kb", 640, 282, 1.0, 2), ("in", "c3", "right")),
    B("His family name is Bashmachkin, which comes from bashmak, a shoe. His father, his grandfather, and all the Bashmachkins wore boots, and had new heels put on only two or three times a year.",
      "His family name, Bashmachkin, comes from bashmak, a shoe.", ("in", "c4", "up")),
   ]),
 S("How he got his name", "Akakii", ["akaki-room"], [
    card("n1", "Born on 23rd March", "towards night; godfather Ivan Ivanovich Eroshkin, godmother Anna Semenovna Byelobrushkova", 640, 100, 680, BLUE),
    card("n2", "Mokiya · Sossiya · Khozdazat", "\"All those names are poor.\"", 260, 280, 400, GREY),
    card("n3", "Triphilii · Dula · Varakhasii", "\"What names! I never heard the like.\"", 640, 280, 380, GREY),
    card("n4", "Pavsikakhii · Vakhtisii", "\"It is plainly fate.\"", 1020, 280, 380, GREY),
    banner("n5", "Akakii Akakievich", "named after his father, Akakii", y=460, color=RED),
   ], [
    B("He was born towards night on the twenty-third of March. His mother arranged his baptism. The godfather was Ivan Ivanovich Eroshkin, and the godmother was Anna Semenovna Byelobrushkova.",
      "Born on 23rd March; his godparents chose names from the calendar.", ("in", "n1", "drop")),
    B("They offered the mother three names from the calendar: Mokiya, Sossiya, or the martyr Khozdazat. No, she said, all those names are poor.",
      "Mokiya, Sossiya, Khozdazat: \"all poor\".", ("in", "n2", "pop")),
    B("They turned the page: Triphilii, Dula and Varakhasii. What names, she said, I never heard the like. Another page: Pavsikakhii and Vakhtisii.",
      "Triphilii, Dula, Varakhasii… Pavsikakhii, Vakhtisii.", ("in", "n3", "pop"), ("in", "n4", "pop")),
    B("Now I see it is plainly fate, she said. Let him be named after his father. His father was Akakii, so the son also became Akakii: Akakii Akakievich.",
      "\"It is fate\": he was named after his father, Akakii.", ("in", "n5", "zoom")),
    B("At his christening the baby cried and made a face, as if he already knew he would become a titular councillor!", "The baby cried, as if he knew his future.", ("pulse", "n5")),
   ]),
 S("Born in his uniform", "Akakii", ["office"], [
    ch("ak", "akaki-writing", 360, 360, 320, show=True),
    ch("cl", "colleagues", 1450, 360, 300, show=True, flip=True),
    card("o1", "Always the same", "Same place, same attitude, same work: \"born in undress uniform with a bald spot\"", 900, 100, 480, BLUE),
    card("o2", "No respect", "The janitor never even looked at him; chiefs pushed papers under his nose without a word", 900, 100, 480, RED),
    card("o3", "The young officials' jokes", "Stories about his 70-year-old landlady; \"When's the wedding?\"; bits of paper thrown on his head as \"snow\"", 880, 100, 520, RED),
    quote("o4", "Leave me alone! Why do you insult me?", 760, 470, 600, by="Akakii", color=PURPLE),
   ], [
    B("When and how he joined the department, nobody remembered. Directors and chiefs changed, but he was always in the same place, in the same position, doing the same work, so people said he must have been born in his uniform, with a bald spot on his head.",
      "Always in the same place: \"born in uniform with a bald spot\".", ("in", "o1", "drop")),
    B("No respect was shown to him. The janitor did not rise, or even look at him, as if a fly had flown past. His chiefs pushed papers under his nose without even saying, copy this. He simply took them and copied.",
      "No one respected him; papers were pushed at him without a word.", ("out", "o1"), ("in", "o2", "pop")),
    B("The young officials made fun of him. They told stories about his landlady, an old woman of seventy, said she beat him, asked when the wedding was, and threw bits of paper on his head, calling it snow.",
      "The young clerks mocked him and threw paper \"snow\" on his head.", ("out", "o2"), ("walk", "cl", 900, 360, 2.5), ("in", "o3", "pop"), ("rain", "📄", 14)),
    B("Akakii said not a word, and never made a single mistake in his copying. Only when the joking became unbearable, and they jogged his hand, did he say: Leave me alone! Why do you insult me?",
      "\"Leave me alone! Why do you insult me?\"", ("out", "o3"), ("in", "o4", "zoom"), ("kb", 360, 340, 1.12, 2)),
   ]),
 S("\"I am thy brother\"", "Akakii", ["office"], [
    ch("ak", "akaki-writing", 360, 360, 320, show=True),
    card("y1", "A new young clerk", "He had joined in the jokes, but stopped short: something in Akakii's voice moved him to pity", 900, 110, 500, BLUE),
    quote("y2", "I am thy brother.", 900, 300, 420, by="what he heard behind the words", color=PURPLE),
    card("y3", "All his life", "He shuddered at how much inhumanity hides in man, even in people the world calls honourable", 900, 460, 500, RED),
   ], [
    B("There was something in those words, and in his voice, that moved people to pity. One young man, newly joined, who had copied the others in teasing him, suddenly stopped short. Everything looked different to him.",
      "A new young clerk heard Akakii's words and stopped mocking.", ("in", "y1", "drop")),
    B("Long afterwards, even in his happiest moments, he remembered the little bald clerk and his heart-rending words. And in those words he heard other words: I am thy brother.",
      "Behind the words he heard: \"I am thy brother.\"", ("in", "y2", "zoom"), ("kb", 360, 340, 1.12, 3)),
    B("All his life, he shuddered to see how much inhumanity there is in man, and how much savage coarseness hides behind polished manners, even in people the world calls honourable and noble.",
      "He saw how much inhumanity hides in polished people.", ("kb", 640, 282, 1.0, 2), ("in", "y3", "up")),
   ]),
 S("He served with love", "Akakii", ["office", "akaki-room"], [
    ch("ak", "akaki-writing", 360, 360, 320, show=True),
    card("l1", "Copying was his world", "Some letters were his favourites: he smiled, winked and moved his lips as he wrote them", 900, 100, 500, GREEN),
    quote("l2", "No, give me rather something to copy.", 900, 280, 520, by="Akakii, after one try at a report", color=BLUE),
    card("l3", "Nothing else existed", "A rusty-coloured uniform, hay or rubbish stuck to it; in the street he saw only his lines", 900, 440, 500, BROWN),
    ic("l4", "ink-pot-quill", 640, 330, 120),
   ], [
    B("It would be hard to find a man who lived so completely for his work. He did not just serve with zeal; he served with love. In copying he saw a whole pleasant world. Some letters were his favourites, and when he reached them he smiled, winked and moved his lips.",
      "He served with love; some letters were his favourites.", ("in", "l1", "drop"), ("in", "l4", "pop")),
    B("One kind director wanted to reward him with more important work: changing the heading of a report, and a few words from first person to third. It made him sweat so much that he said: No, give me rather something to copy. After that, they let him copy forever.",
      "Given a report to write, he begged: \"Give me something to copy.\"", ("in", "l2", "right")),
    B("Outside copying, nothing existed for him. His uniform was a rusty colour, always with hay or some rubbish stuck to it, and he always seemed to pass under a window just as rubbish was thrown out. In the street, he saw only the clean, even lines of his writing.",
      "Nothing else mattered: not his clothes, not the street.", ("in", "l3", "up")),
    B("At home he gulped his cabbage soup and beef without tasting it, flies and all, then took out his ink and copied papers he had brought home, or copied for his own pleasure. He never went to parties. He went to bed smiling at the thought of what God might send him to copy tomorrow.",
      "At home he copied for pleasure and slept smiling.", ("bg", 1, 2), ("out", "l1"), ("out", "l2"), ("out", "l3"), ("kb", 360, 330, 1.1, 3)),
    B("So flowed the peaceful life of a man who, on a salary of four hundred roubles a year, was content with his fate.", "Content with his fate, on 400 roubles a year.", ("pulse", "l4")),
   ]),
 recap("Part 1 in pictures", "Akakii", ["office"], [
    ("door-plate", "Bashmachkin", "A certain official in a certain department: Akakii Akakievich Bashmachkin, a perpetual titular councillor.", "A titular councillor named after his father."),
    ("pile-of-papers", "Paper snow", "The young clerks mocked him with paper snow. Leave me alone! Why do you insult me?", "Mocked: \"Why do you insult me?\""),
    ("ink-pot-quill", "Copying", "He served with love, and copying was his whole world, on four hundred roubles a year.", "Copying was his whole world."),
   ], "Part one, in three pictures.", "Bashmachkin, paper snow, copying.", "Bashmachkin → Paper snow → Copying."),
 # ------------------------------------------------------------------------------------------ 2 Petrovich
 S("Part 2 · The Northern cold", "Petrovich", ["street-night"], [
    banner("p", "Part 2 · The cold and the tailor", "", y=120, color=BLUE),
    ch("ak", "akaki-old-coat", 380, 352, 330, show=True),
    card("f1", "A powerful foe", "Petersburg's Northern cold: the enemy of everyone on 400 roubles a year", 900, 100, 460, BLUE),
    card("f2", "Thin as mosquito-netting", "His coat had worn through on the back and shoulders; the lining had fallen to pieces", 900, 100, 480, RED),
    card("f3", "The \"kapota\"", "The clerks mocked his coat as a dressing-gown; its collar shrank every year to patch the rest", 900, 300, 480, GREY),
    ic("f4", "patched-coat", 640, 330, 130),
   ], [
    B("Part two. But there is a powerful enemy of everyone who earns four hundred roubles a year in Petersburg: the Northern cold. At nine in the morning, when the streets fill with clerks going to their departments, it nips every nose without mercy.",
      "Part 2: the Northern cold, enemy of the poor clerk.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "f1", "pop"), SNOW),
    B("For some time Akakii had felt the cold biting his back and shoulders. He examined his coat at home, and found that on the back and shoulders it had become as thin as mosquito-netting. He could see through the cloth, and the lining had fallen to pieces.",
      "His coat was thin as mosquito-netting on the back and shoulders.", ("out", "f1"), ("in", "f2", "pop"), ("in", "f4", "pop"), ("kb", 380, 300, 1.15, 3)),
    B("This coat was a joke in the office. The clerks refused to call it an overcoat, and called it a kapota, a dressing-gown. Its collar got smaller every year, because it was used to patch the other parts.",
      "The clerks called it a \"kapota\", a dressing-gown.", ("kb", 640, 282, 1.0, 2), ("in", "f3", "up")),
   ]),
 S("Petrovich the tailor", "Petrovich", ["tailor-room"], [
    ch("pe", "petrovitch", 900, 380, 300, show=True, flip=True),
    card("t1", "Petrovich", "One eye, pockmarks; once Grigorii, a gentleman's serf; drinks on every church holiday", 330, 100, 460, BROWN),
    card("t2", "His room", "Up a dark stairway soaked in dishwater; the kitchen full of smoke from his wife's fish", 330, 300, 460, GREY),
    card("t3", "Akakii's plan", "Pay no more than two roubles; best to find Petrovich a little drunk, when he comes down in price", 330, 300, 460, BLUE),
    quote("t4", "It won't go through, the barbarian! You pricked me, you rascal!", 640, 470, 680, by="Petrovich, to his thread", color=RED),
   ], [
    B("So Akakii decided to take the coat to Petrovich, the tailor. He lived on the fourth floor, up a dark staircase. He had only one eye and pockmarks all over his face, but he repaired officials' coats quite well, when he was sober.",
      "He took the coat to Petrovich, the one-eyed tailor.", ("in", "t1", "drop")),
    B("He was once called Grigorii, and was a gentleman's serf. He began to call himself Petrovich after he got his freedom papers, and he drank heavily on every church holiday.",
      "Once a serf called Grigorii; he drank on every holiday.", ("pulse", "t1")),
    B("The stairs were soaked in dishwater and smelled of spirits. Climbing up, Akakii decided he would pay no more than two roubles. The kitchen was so full of smoke from his wife's fish that not even the beetles could be seen.",
      "Climbing the smelly stairs, he decided to pay no more than two roubles.", ("in", "t2", "left"), ("kb", 640, 330, 1.08, 3)),
    B("He found Petrovich sitting cross-legged on a big table like a Turkish pasha, barefoot, with a thumbnail as thick as a turtle's shell. He had been trying to thread his needle for three minutes, and was growling: It won't go through, the barbarian! You pricked me, you rascal!",
      "Petrovich sat like a pasha, cursing his needle and thread.", ("out", "t2"), ("in", "t4", "up"), ("kb", 900, 340, 1.15, 2)),
    B("Akakii was sorry to come when Petrovich was sober. A little drunk, Petrovich would come down in price, and his wife would complain later, but a ten-kopek piece settled it. Sober, he was rough, and would ask Satan knows what price.",
      "Sober, Petrovich was rough and would ask a big price.", ("kb", 640, 282, 1.0, 2), ("out", "t4"), ("in", "t3", "left")),
   ]),
 S("\"A miserable garment\"", "Petrovich", ["tailor-room"], [
    ch("ak", "akaki-old-coat", 330, 352, 330, show=True),
    ch("pe", "petrovitch", 900, 380, 300, show=True, flip=True),
    card("m1", "Akakii's speech", "\"But I, here, this, Petrovich… an overcoat… it is a little worn…\" He spoke mostly in scraps of phrases", 640, 100, 680, BLUE),
    card("m2", "The snuff-box", "with a general on the lid, whose face had been rubbed out and covered with paper", 950, 120, 400, GREY),
    quote("m3", "No, it is impossible to mend it: it's a miserable garment!", 640, 110, 680, by="Petrovich", color=RED),
    card("m4", "\"Nothing to sew patches to\"", "\"The thing is completely rotten. If the wind blew, it would fly away. Make foot-bandages of it.\"", 640, 470, 640, BROWN),
   ], [
    B("Good morning, sir, said Petrovich, and squinted at Akakii's hands to see what he had brought. Akakii spoke mostly in prepositions, adverbs and scraps of phrases that meant nothing. But I, here, this, Petrovich, an overcoat, cloth, it is a little worn, on the back, and here on one shoulder…",
      "Akakii mumbled in scraps of phrases about his worn coat.", ("in", "m1", "drop")),
    B("Petrovich spread the coat on the table and looked at it a long time, shaking his head. He took a pinch of snuff from his snuff-box, which had a general on the lid whose face had been rubbed out and covered with a bit of paper. He held the coat against the light, and shook his head again.",
      "Petrovich studied the coat, took snuff, and shook his head.", ("out", "m1"), ("in", "m2", "pop"), ("kb", 900, 340, 1.12, 3)),
    B("Then he said finally: No, it is impossible to mend it. It's a miserable garment! Akakii's heart sank.",
      "\"It is impossible to mend it: it's a miserable garment!\"", ("out", "m2"), ("kb", 640, 282, 1.0, 1.5), ("in", "m3", "zoom")),
    B("Why impossible? Akakii pleaded like a child. You must have some pieces. Patches could be found, said Petrovich, but there's nothing to sew them to. The thing is completely rotten. If the wind blew, it would fly away. Better make foot-bandages out of it for the winter.",
      "\"There's nothing to sew the patches to. Make foot-bandages of it.\"", ("in", "m4", "up"), ("shake", "ak")),
   ]),
 S("\"A hundred and fifty roubles!\"", "Petrovich", ["tailor-room", "street-night"], [
    ch("ak", "akaki-old-coat", 330, 352, 330, show=True),
    ch("pe", "petrovitch", 900, 380, 300, show=True, flip=True),
    quote("h1", "You must have a new overcoat.", 900, 110, 480, by="Petrovich", color=RED),
    banner("h2", "150 roubles!", "\"…or 200 with marten fur on the collar\"", y=110, color=RED),
    card("h3", "Lost in the street", "He walked the wrong way; a chimney-sweep blackened his shoulder, rubbish fell on his hat", 900, 110, 480, GREY),
    quote("h4", "Why are you thrusting yourself into a man's very face? Haven't you the sidewalk?", 640, 460, 700, by="a sentry", color=BROWN),
   ], [
    B("It is plain that you must have a new overcoat, said Petrovich. At the word new, everything went dark before Akakii's eyes, and the room began to spin. How a new one? he said, as if in a dream. I have no money for that.",
      "\"You must have a new overcoat.\" Everything went dark.", ("in", "h1", "pop"), ("shake", "ak")),
    B("How much would it cost? A hundred and fifty or more, said Petrovich, and pressed his lips together. He loved to stun people, and then glance sideways at their faces.",
      "\"A hundred and fifty or more.\"", ("out", "h1"), ("in", "h2", "zoom")),
    B("A hundred and fifty roubles for an overcoat! shrieked Akakii, perhaps for the first time in his life. With marten fur on the collar, said Petrovich, it will come to two hundred. Akakii begged for repairs, but Petrovich said it would be a waste, and Akakii went away utterly discouraged.",
      "Akakii shrieked; Petrovich refused to repair it.", ("pulse", "h2"), ("kb", 330, 330, 1.12, 2)),
    B("He walked into the street as if in a dream, muttering, well, so it is! He went the wrong way without knowing it. A chimney-sweep blackened his shoulder, and a hatful of rubbish fell on him from a building. He noticed nothing.",
      "In a daze, he walked the wrong way and noticed nothing.", ("out", "h2"), ("bg", 1, 1.8), ("out", "pe"), ("kb", 640, 282, 1.0, 1.5), ("in", "h3", "pop")),
    B("Only when he walked straight into a sentry did he wake up, because the sentry said: Why are you thrusting yourself into a man's very face? Haven't you the sidewalk? Then he turned towards home.",
      "A sentry woke him up; he turned towards home.", ("in", "h4", "up")),
   ]),
 S("The Sunday visit", "Petrovich", ["tailor-room"], [
    ch("ak", "akaki-old-coat", 330, 352, 330, show=True),
    ch("pe", "petrovitch", 900, 380, 300, show=True, flip=True),
    card("s1", "Akakii's plan", "Go on Sunday morning, after Petrovich's Saturday drinking, with a ten-kopek piece in hand", 900, 100, 480, BLUE),
    ic("s2", "coins-saved", 640, 300, 110),
    quote("s3", "I will make you a new coat famously.", 900, 110, 480, by="Petrovich", color=GREEN),
    card("s4", "The price", "Petrovich would make it for about 80 roubles. But where would the 80 come from?", 640, 470, 620, RED),
   ], [
    B("At home, Akakii thought it over calmly, as with a sensible friend. It's no use talking to Petrovich now, he decided. His wife has probably been beating him. I'll go on Sunday morning. After Saturday night he'll be sleepy and need a drink, and a ten-kopek piece will make him more reasonable.",
      "He planned a Sunday visit, with a ten-kopek piece.", ("in", "s1", "drop")),
    B("On the first Sunday, seeing Petrovich's wife go out, he went straight up. Petrovich was sleepy and squinting after Saturday, but as soon as he heard the question, he said: Impossible. Please order a new one. Akakii handed him the ten-kopek piece.",
      "He gave Petrovich the ten-kopek piece. Still: \"Order a new one.\"", ("out", "s1"), ("in", "s2", "pop"), ("move", "s2", 860, 330, 1.2)),
    B("Thank you, sir, I will drink your good health, said Petrovich. But as for the old coat, it is good for nothing. I will make you a new coat famously. Perhaps, as is the fashion, the collar can even fasten with silver hooks under a flap.",
      "\"I will make you a new coat famously.\"", ("out", "s2"), ("in", "s3", "pop")),
    B("Now Akakii saw he could not do without a new overcoat. But where was the money to come from? His Christmas bonus was already spent in advance on trousers, a debt to the shoemaker, and shirts. Petrovich would make the coat for about eighty roubles. But where would he find eighty roubles?",
      "About 80 roubles: where would the money come from?", ("out", "s3"), ("in", "s4", "up"), ("kb", 330, 330, 1.12, 3)),
   ]),
 recap("Part 2 in pictures", "Petrovich", ["tailor-room"], [
    ("snowflake", "Cold", "The Northern cold bit through the coat, thin as mosquito-netting.", "The cold; a coat like mosquito-netting."),
    ("patched-coat", "Miserable garment", "Petrovich: it is impossible to mend it, it's a miserable garment.", "\"A miserable garment.\""),
    ("money-bag", "150 roubles", "A new coat: a hundred and fifty roubles, or two hundred with marten fur.", "150 roubles!"),
    ("coins-saved", "Ten kopeks", "The Sunday visit with ten kopeks; Petrovich agrees to about eighty roubles.", "Ten kopeks; about 80 roubles."),
   ], "Part two, in four pictures.", "Cold, miserable garment, 150 roubles, ten kopeks.", "Cold → Miserable garment → 150 → Ten kopeks."),
 # ------------------------------------------------------------------------------------------ 3 saving
 S("Part 3 · The money box", "Saving", ["akaki-room"], [
    banner("p", "Part 3 · Saving for the coat", "", y=120, color=GOLD),
    ch("ak", "akaki-old-coat", 380, 352, 330, show=True),
    card("v1", "The first half", "For every rouble he spent, he put a coin into a locked box; over the years: more than 40 roubles", 900, 100, 480, GREEN),
    ic("v2", "coins-saved", 900, 300, 130),
    card("v3", "The other half?", "Another 40 roubles: he would cut his spending for one whole year", 900, 460, 460, RED),
   ], [
    B("Part three. He might manage half of the money. Here is where the first half came from. For every rouble he spent, Akakii used to drop a small coin into a little box with a lock and a slot on top.",
      "Part 3: for every rouble spent, a coin went into a locked box.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "v1", "pop")),
    B("Every half-year he counted the coppers and changed them into small silver coins. Over some years, the sum came to more than forty roubles.",
      "Over the years: more than forty roubles.", ("in", "v2", "pop"), ("pulse", "v2"), ("kb", 900, 300, 1.12, 2)),
    B("So he had one half. But where would he get another forty roubles? He thought and thought, and decided to cut his ordinary spending for at least one whole year.",
      "For the other forty, he would cut his spending for a year.", ("kb", 640, 282, 1.0, 2), ("in", "v3", "up")),
   ]),
 S("A year of sacrifice", "Saving", ["akaki-room"], [
    ch("ak", "akaki-old-coat", 330, 352, 330, show=True),
   ] + [card(f"z{i + 1}", t, b, 760 + (i % 2) * 300, 110 + 150 * (i // 2), 280, c) for i, (t, b, c) in enumerate([
        ("No evening tea", "", RED), ("No candles", "work by the landlady's light", GOLD), ("Walk on tiptoe", "to save his heels", BROWN),
        ("Little washing", "for the laundress", BLUE), ("Old dressing-gown", "at home, to save his clothes", PURPLE), ("Hungry evenings", "", RED)])
   ] + [ic("z7", "tea-cup-skipped", 520, 160, 90), ic("z8", "candle", 520, 300, 90)], [
    B("He would give up tea in the evening. He would burn no candles, and if he had work to do, he would go and sit by his landlady's light.",
      "No evening tea; no candles.", ("in", "z1", "pop"), ("in", "z7", "pop"), ("in", "z2", "pop"), ("in", "z8", "pop")),
    B("In the street he would walk as lightly as possible, almost on tiptoe, so as not to wear out his heels too soon. He would give the laundress as little washing as possible.",
      "He walked on tiptoe to save his heels; little washing.", ("in", "z3", "pop"), ("in", "z4", "pop")),
    B("And to save his clothes, he would take them off as soon as he got home, and wear only his old cotton dressing-gown.", "At home, only his old dressing-gown.", ("in", "z5", "pop")),
    B("It was hard at first, but he got used to it. He even got used to being hungry in the evening.", "He even got used to being hungry.", ("in", "z6", "pop"), ("kb", 330, 330, 1.12, 3)),
   ]),
 S("The coat as a friend", "Saving", ["akaki-room"], [
    ch("ak", "akaki-old-coat", 380, 352, 330, show=True),
    quote("w1", "…as if some charming friend had consented to go along life's path with him, and the friend was no other than that overcoat.", 860, 120, 640, color=PURPLE),
    card("w2", "A new man", "Livelier, firmer, sure of his goal; fire in his eyes. Why not marten fur on the collar?", 860, 330, 520, GREEN),
    card("w3", "Once a month", "He met Petrovich to talk about cloth, colour and price", 860, 470, 480, BLUE),
   ], [
    B("But he fed himself in spirit, with the thought of his future coat. From then on, his life seemed fuller, as if he were married, as if some charming friend had agreed to walk life's path with him. And that friend was the overcoat, with thick wadding and a strong lining.",
      "The coat became like a charming friend, a companion for life.", ("in", "w1", "drop"), ("kb", 380, 330, 1.1, 3)),
    B("He became livelier, and his character grew firmer, like a man who has set himself a goal. Fire gleamed in his eyes, and the boldest ideas came to him: why not marten fur on the collar? Once, thinking of it, he nearly made a mistake in his copying, and cried out, ugh!",
      "He grew firmer; he even dreamed of marten fur.", ("kb", 640, 282, 1.0, 2), ("in", "w2", "pop")),
    B("Once a month he met Petrovich to talk about the coat: where to buy the cloth, what colour, what price. And he always came home satisfied, though worried.",
      "Every month he talked over the coat with Petrovich.", ("in", "w3", "up")),
   ]),
 S("Sixty roubles!", "Saving", ["office", "tailor-room"], [
    banner("q1", "60 roubles!", "The director's holiday bonus: not 40 or 45, but 60", y=130, color=GREEN),
    card("q2", "80 roubles at last", "Two or three more months of hunger, and his heart began to beat", 640, 300, 520, GOLD),
    card("q3", "Buying the cloth", "Very good cloth · a thick cotton lining \"better than silk\" · cat-fur for the collar, since marten was too dear", 640, 460, 720, BROWN),
    ic("q4", "cat-fur", 1100, 300, 120),
   ], [
    B("Then things moved faster than he hoped. The director gave him a bonus of not forty, not forty-five, but sixty roubles. Did he guess Akakii needed a coat? Or did it just happen? Either way, there were twenty extra roubles.",
      "The director gave him 60 roubles instead of 40 or 45.", ("in", "q1", "drop")),
    B("Two or three more months of hunger, and he had about eighty roubles. His heart, usually so quiet, began to beat.", "After a few more months: about 80 roubles.", ("in", "q2", "pop")),
    B("On the first possible day he went shopping with Petrovich. They bought very good cloth, and a cotton lining so firm and thick that Petrovich said it was better than silk. They did not buy marten fur, because it was too dear. Instead they chose the best cat-fur in the shop, which could pass for marten from a distance.",
      "Good cloth, a thick lining, and cat-fur instead of costly marten.", ("bg", 1, 1.8), ("in", "q3", "up"), ("in", "q4", "pop")),
    B("Petrovich worked on it for two whole weeks, because of all the quilting, and charged twelve roubles for his work. It was all sewn with silk in small double seams.", "Two weeks of work; 12 roubles for the tailoring.", ("pulse", "q4"), ("kb", 640, 330, 1.08, 3)),
   ]),
 recap("Part 3 in pictures", "Saving", ["akaki-room"], [
    ("coins-saved", "Money box", "A coin for every rouble spent: forty roubles saved over the years.", "The money box: forty roubles."),
    ("tea-cup-skipped", "Sacrifice", "No tea, no candles, tiptoe walking, hungry evenings, for a whole year.", "A year of sacrifice."),
    ("double-coins", "Sixty roubles", "The director's bonus of sixty roubles brought him to eighty.", "A sixty-rouble bonus."),
    ("cat-fur", "Cat-fur collar", "Good cloth, a thick lining, and cat-fur instead of marten.", "Cat-fur for the collar."),
   ], "Part three, in four pictures.", "Money box, sacrifice, sixty roubles, cat-fur.", "Money box → Sacrifice → 60 → Cat-fur."),
 # ------------------------------------------------------------------------------------------ 4 the new coat and the party
 S("Part 4 · The most glorious day", "New coat", ["akaki-room", "street-night"], [
    banner("p", "Part 4 · The new overcoat", "", y=120, color=GREEN),
    ch("ak", "akaki-old-coat", 380, 352, 330, show=True),
    ch("ak2", "akaki-new-coat", 380, 352, 330),
    ch("pe", "petrovitch", 1450, 380, 300, show=True, flip=True),
    card("g1", "Just in time", "Petrovich brought the coat one morning, as the severe cold set in", 900, 100, 460, GREEN),
    card("g2", "A proud tailor", "He flung it over Akakii's shoulders; the sleeves fitted too. \"On the Nevsky Prospect I'd charge 75 for the making alone!\"", 900, 100, 500, BROWN),
    card("g3", "Petrovich watches", "He ran through a crooked alley to see the coat once more, from the front", 900, 100, 460, GOLD),
   ], [
    B("Part four. It was probably the most glorious day of Akakii's life when Petrovich at last brought the coat. He brought it in the morning, just as the severe cold had set in. Never did a coat arrive so exactly in the nick of time.",
      "Part 4: the most glorious day: the coat arrived just in time.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("walk", "pe", 900, 380, 2), ("in", "g1", "pop")),
    B("Petrovich felt he had done no small thing: he was now a tailor who made new coats, not just repairs. He flung the coat over Akakii's shoulders, pulled it and smoothed it down. The sleeves fitted too. The coat was perfect.",
      "Petrovich proudly put the coat on him: a perfect fit.", ("out", "g1"), ("out", "ak"), ("in", "ak2", "fade"), ("in", "g2", "pop"), ("kb", 380, 330, 1.12, 2.5)),
    B("Petrovich mentioned that only because he had no signboard, and had known Akakii so long, had he made it so cheaply. On the Nevsky Prospect, he said, the making alone would cost seventy-five roubles. Akakii paid him, thanked him, and set off for the office.",
      "\"On the Nevsky Prospect it would cost 75 just to make!\"", ("pulse", "g2")),
    B("Petrovich followed him into the street, gazed long at the coat, then ran round through a crooked alley to see it once more, from the front.",
      "Petrovich ran round an alley to admire it again.", ("out", "g2"), ("bg", 1, 1.6), ("kb", 640, 282, 1.0, 1.5), ("in", "g3", "pop"), ("face", "ak2", 1), ("walk", "ak2", 700, 352, 2.5)),
   ]),
 S("The new coat at the office", "New coat", ["office"], [
    ch("ak", "akaki-new-coat", 380, 352, 330, show=True),
    ch("cl", "colleagues", 1450, 360, 300, show=True, flip=True),
    card("d1", "Two joys", "warmth and beauty; he laughed to himself on the way", 900, 100, 440, GREEN),
    card("d2", "Everyone rushed out", "to see the new coat: the \"mantle\" was no more. They congratulated him; he smiled, then grew ashamed", 900, 100, 500, BLUE),
    card("d3", "\"It must be christened!\"", "A party: Akakii lost his head and almost said it was only the old coat", 900, 100, 460, RED),
    quote("d4", "I will give the party instead of Akakii Akakievich… it happens quite apropos, as it is my name-day.", 760, 460, 720, by="the assistant chief", color=GOLD),
   ], [
    B("He walked to the office in a holiday mood, feeling every second the new coat on his shoulders. It had two advantages: it was warm, and it was beautiful. He laughed to himself several times.",
      "Warmth and beauty: he walked in a holiday mood.", ("in", "d1", "pop")),
    B("Somehow everyone in the department knew at once that Akakii had a new coat, and that the old mantle was gone. They all rushed into the ante-room to inspect it, congratulated him, and said pleasant things. He smiled at first, and then grew ashamed.",
      "Everyone rushed to see it; he smiled, then grew shy.", ("out", "d1"), ("walk", "cl", 900, 360, 2), ("in", "d2", "pop")),
    B("Then they said the new coat must be christened, and that he must give them all a party. Akakii lost his head completely, blushed, and almost told them simply that it was only the old coat.",
      "\"It must be christened!\" Akakii didn't know what to say.", ("out", "d2"), ("in", "d3", "pop"), ("kb", 380, 330, 1.12, 2)),
    B("At last one official, an assistant chief, wanting to show he was not proud, said: So be it, I will give the party instead of Akakii Akakievich. I invite you all to tea tonight. It happens quite apropos, as it is my name-day.",
      "The assistant chief: \"I'll give the party: it's my name-day.\"", ("kb", 640, 282, 1.0, 1.5), ("out", "d3"), ("in", "d4", "up")),
    B("Akakii wanted to decline, but they all said it would be a sin and a shame. And he liked the idea of wearing his new coat in the evening too.", "He accepted: another chance to wear the coat.", ("pulse", "ak")),
   ]),
 S("To the party", "New coat", ["akaki-room", "street-night"], [
    ch("ak", "akaki-new-coat", 380, 352, 330, show=True),
    card("e1", "A festival day", "At home he hung up the coat, admired it, and laughed at the old mantle beside it", 900, 100, 460, GREEN),
    card("e2", "A long way", "The assistant chief lived in the best part of the city; dark, empty streets gave way to bright, busy ones", 900, 100, 500, BLUE),
    card("e3", "A new world", "Otter collars, red-capped coachmen, carriages crunching the snow; he hadn't been out at night for years", 900, 300, 500, GOLD),
   ], [
    B("That whole day was a triumphant festival for Akakii. At home he hung the coat on the wall and admired it. Then he brought out the old mantle to compare, looked at it, and laughed, the difference was so great. After dinner he wrote nothing at all, and rested on his bed till dark.",
      "At home he admired the coat and laughed at the old mantle.", ("in", "e1", "pop"), ("kb", 380, 330, 1.1, 3)),
    B("Then he dressed slowly, put on his coat, and stepped into the street. The assistant chief lived in the best part of the city, far from Akakii. First he passed through dim, deserted streets; then the streets grew livelier and brighter.",
      "He walked far, from dark streets to bright ones.", ("out", "e1"), ("bg", 1, 1.8), ("kb", 640, 282, 1.0, 1.5), ("in", "e2", "pop"), ("walk", "ak", 700, 352, 3)),
    B("He saw handsome ladies, men with otter collars, coachmen in red velvet caps, and carriages crunching the snow. He had not been out in the streets at night for years. He even stopped at a shop window to look at a picture of a pretty lady, laughed, and went on.",
      "Elegant people, carriages, shop windows: a new world to him.", ("in", "e3", "up"), SNOW),
   ]),
 S("The name-day party", "New coat", ["party"], [
    ch("ak", "akaki-new-coat", 380, 352, 330, show=True),
    ch("cl", "colleagues", 950, 360, 300, show=True, flip=True),
    card("x1", "A fine house", "A lantern on the stairs, rows of overshoes, a humming samovar, coats with beaver collars", 900, 100, 500, GOLD),
    card("x2", "Praise, then whist", "They shouted, looked at his coat once more, then went back to their cards; he grew bored and sleepy", 900, 100, 500, BLUE),
    card("x3", "Supper and champagne", "Salad, cold veal, pastry, pies; two glasses of champagne for his new coat", 900, 100, 480, PURPLE),
    card("x4", "Midnight", "He slipped out quietly, and found his coat lying on the floor", 640, 470, 520, RED),
   ], [
    B("The assistant chief lived in fine style. On the stairs burned a lantern. In the hall stood a row of overshoes, a humming samovar, and coats and cloaks on the walls, some with beaver collars.",
      "A fine house: a samovar, overshoes, beaver collars.", ("in", "x1", "drop")),
    B("When Akakii came in, they all greeted him with a shout and went out once more to look at his coat. He was a little confused, but he could not help rejoicing at their praise. Then they left him and went back to their tables for whist.",
      "They praised the coat again, then went back to cards.", ("out", "x1"), ("in", "x2", "pop"), ("kb", 380, 330, 1.1, 2.5)),
    B("He did not know where to put his hands and feet. He sat by the players, watched the cards, and began to yawn, because it was long past his bedtime. When he tried to leave, they said he must drink champagne in honour of his new coat.",
      "He grew sleepy, but they made him stay for champagne.", ("kb", 640, 282, 1.0, 2)),
    B("Supper was served: vegetable salad, cold veal, pastry, pies and champagne. They made him drink two glasses, and the room grew livelier. But he could not forget it was twelve o'clock.",
      "Supper and two glasses of champagne; it was midnight.", ("out", "x2"), ("in", "x3", "pop")),
    B("So he slipped out quietly. In the ante-room he found his coat, to his sorrow, lying on the floor. He brushed it, picked off every speck, put it on, and went down to the street.",
      "He slipped out, found his coat on the floor, and left.", ("in", "x4", "up"), ("face", "ak", -1), ("walk", "ak", -200, 352, 3)),
   ]),
 S("Quick test!", "New coat", ["party"], [quiz("q", "Whose party was it, and why was it held that night?", "The assistant chief's name-day party")], [
    B("Quick test! Whose party did Akakii go to, and why was it held that night? Think for five seconds.", "Whose party was it? Think for 5 seconds.", ("tint", "rgba(20,14,6,.5)", 0.1), ("quiz", "q", 5)),
    B("The answer: the assistant chief's. He gave the party instead of Akakii, because it was his name-day.", "The assistant chief's name-day party.", ("reveal", "q")),
   ]),
 # ------------------------------------------------------------------------------------------ 5 the robbery
 S("Part 5 · The endless square", "Robbery", ["street-night"], [
    banner("p", "Part 5 · The robbery", "", y=120, color=RED),
    ch("ak", "akaki-new-coat", -200, 352, 330, show=True),
    card("r1", "Happy at first", "He even ran a few steps after a lady, then stopped, wondering where he got that gait", 900, 100, 460, GREEN),
    card("r2", "An endless square", "Dark empty streets, then a huge square like a fearful desert; far off, a tiny light from a sentry-box", 900, 100, 500, NAVY),
    quote("r3", "No, it is better not to look.", 900, 300, 420, by="Akakii", color=BLUE),
   ], [
    B("Part five. The street was still bright. Akakii walked on happily, and even ran a few steps after a lady who flashed past. Then he stopped, wondering where he had got such a gait.",
      "Part 5: he walked home happy, even running a few steps.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("walk", "ak", 380, 352, 3), ("in", "r1", "pop")),
    B("Soon came the deserted streets, gloomy even by day. The lanterns grew fewer, then wooden houses and fences, and not a soul anywhere. Only the snow sparkled. He reached a place where the street crossed an endless square, with houses barely visible on the far side. It looked like a fearful desert.",
      "Empty streets, then an endless square like a desert.", ("out", "r1"), ("in", "r2", "pop"), ("tint", "rgba(8,18,60,.35)", 3), SNOW),
    B("Far away, God knows where, a tiny light glimmered from a sentry-box, which seemed to stand at the edge of the world. His cheerfulness faded. He entered the square with a feeling of fear, as if his heart warned him of evil. It was like a sea around him. No, it is better not to look, he thought, and walked on with his eyes closed.",
      "\"It is better not to look.\" He walked on with eyes closed.", ("in", "r3", "pop"), ("kb", 380, 330, 1.12, 3)),
   ]),
 S("\"Now scream!\"", "Robbery", ["street-night"], [
    ch("ak", "akaki-new-coat", 380, 352, 330, show=True),
    ch("ak2", "akaki-cold", 380, 360, 320),
    ch("th", "thieves", 1500, 360, 320, show=True, flip=True),
    quote("u1", "But of course the coat is mine!", 900, 110, 480, by="one of the men", color=RED),
    quote("u2", "Now scream!", 900, 110, 320, by="the second man, his fist in Akakii's mouth", color=RED),
    card("u3", "In the snow", "They took his coat, pushed him with a knee; he fell headlong and felt nothing", 900, 110, 460, NAVY),
    ic("u4", "thief-hand", 1080, 300, 120),
   ], [
    B("When he opened his eyes to see if he was near the end of the square, he saw, right in front of his nose, some men with beards. Everything went dark before his eyes, and his heart pounded.",
      "Suddenly, bearded men stood right before him.", ("walk", "th", 880, 360, 1.2), ("shake", "ak")),
    B("But of course the coat is mine! said one of them loudly, seizing him by the collar. Akakii was about to shout for the watch, when the second man pushed a fist the size of an official's head into his mouth, saying: Now scream!",
      "\"Of course the coat is mine!\" \"Now scream!\"", ("in", "u1", "pop"), ("out", "u1"), ("wait", 3.5), ("in", "u2", "zoom")),
    B("Akakii felt them take off his coat and give him a push with a knee. He fell headlong into the snow and felt nothing more.",
      "They took his coat and pushed him into the snow.", ("out", "u2"), ("in", "u4", "pop"), ("out", "ak"), ("in", "ak2", "fade"), ("in", "u3", "pop"), ("face", "th", 1), ("walk", "th", 1500, 360, 2)),
    B("A few minutes later he came to and got up, but there was no one there. It was cold in the square, and his coat was gone.", "He woke up alone; his coat was gone.", ("out", "u3"), ("out", "u4"), ("kb", 380, 340, 1.15, 3), SNOW),
   ]),
 S("The watchman", "Robbery", ["street-night", "akaki-room"], [
    ch("ak", "akaki-cold", 380, 360, 320, show=True),
    card("wa1", "The watchman", "Leaning on his halberd by the sentry-box", 900, 100, 420, NAVY),
    quote("wa2", "I saw two men stop you in the middle of the square, and supposed they were friends of yours.", 860, 290, 640, by="the watchman", color=BROWN),
    card("wa3", "\"Go to the captain tomorrow\"", "so that he can find out who stole the coat", 860, 460, 480, BLUE),
    card("wa4", "The landlady", "Go to the superintendent, not the captain: Finnish Anna, her old cook, now nursed at his house, and he went to church every Sunday", 900, 120, 520, PURPLE),
   ], [
    B("He shouted, but his voice did not seem to reach the edges of the square. In despair, still shouting, he ran across the square straight to the sentry-box, where the watchman stood leaning on his halberd.",
      "He ran shouting across the square to the watchman.", ("in", "wa1", "pop"), ("walk", "ak", 700, 360, 2.5)),
    B("Akakii shouted at him, sobbing, that he had been asleep and had not seen a man being robbed. The watchman replied that he had seen nothing wrong. He had seen two men stop him in the middle of the square, and thought they were his friends.",
      "The watchman saw two men, and thought they were his friends.", ("in", "wa2", "up")),
    B("Instead of scolding for nothing, the watchman said, he should go to the captain tomorrow, and the captain would find out who had stolen the coat.", "\"Go to the captain tomorrow.\"", ("in", "wa3", "up")),
    B("Akakii ran home in complete disorder, covered in snow. His old landlady opened the door with one shoe on, and fell back at the sight of him. When she heard the story, she said: don't go to the captain, he will promise and do nothing. Go straight to the superintendent.",
      "His landlady said: go to the superintendent, not the captain.", ("out", "wa1"), ("out", "wa2"), ("out", "wa3"), ("bg", 1, 1.6), ("in", "wa4", "pop")),
    B("She knew him, she said, because Finnish Anna, her old cook, was now a nurse at his house, and she saw him at church every Sunday, smiling at everyone. He must be a good man. Akakii went sadly to his room, and anyone can imagine how he spent that night.",
      "He spent a sad, sleepless night.", ("kb", 380, 340, 1.12, 3)),
   ]),
 S("Quick test!", "Robbery", ["street-night"], [quiz("q", "Where was Akakii robbed, and what did the watchman think?", "In a huge empty square; he thought the two men were Akakii's friends")], [
    B("Quick test! Where exactly was Akakii robbed, and what did the watchman think he had seen? Think for five seconds.", "Where was he robbed? What did the watchman think?", ("tint", "rgba(8,18,60,.5)", 0.1), ("quiz", "q", 5)),
    B("He was robbed in a huge, empty square. The watchman saw two men stop him, and thought they were his friends.", "In an empty square; the watchman thought they were friends.", ("reveal", "q")),
   ]),
 recap("Part 4 and 5 in pictures", "Robbery", ["street-night"], [
    ("new-coat-fur-collar", "New coat", "The new coat: the most glorious day, and everyone at the office admired it.", "The new coat."),
    ("tea-cup-skipped", "Name-day party", "The assistant chief's name-day party: tea, whist, supper and champagne.", "The name-day party."),
    ("snowflake", "Empty square", "In a huge empty square, two bearded men took his coat: Now scream!", "Robbed in an empty square."),
    ("lantern", "Watchman", "The watchman thought the two men were his friends.", "The watchman thought they were friends."),
   ], "Parts four and five, in four pictures.", "New coat, name-day party, empty square, watchman.", "New coat → Party → Square → Watchman."),
 # ------------------------------------------------------------------------------------------ 6 no help
 S("Part 6 · The superintendent", "No help", ["office"], [
    banner("p", "Part 6 · No one helps", "", y=120, color=RED),
    ch("ak", "akaki-old-coat", 380, 352, 330, show=True),
    card("su1", "Asleep · asleep · not at home", "He went at dawn, at ten, at eleven; at dinner-time the clerks wouldn't let him in", 900, 100, 500, GREY),
    card("su2", "For once, some spirit", "\"I come from the department of justice: when I complain of you, you will see!\"", 900, 100, 500, RED),
    card("su3", "The wrong questions", "\"Why did you come home so late? Had you been to some disorderly house?\"", 900, 280, 500, BROWN),
    card("su4", "A small collection", "The clerks had spent their money on the director's portrait and a book: a mere trifle", 900, 450, 500, GOLD),
   ], [
    B("Part six. Early next morning Akakii went to the superintendent. He is asleep, they said. He went again at ten: asleep. At eleven: the superintendent is not at home. At dinner-time the clerks in the ante-room would not let him in, and demanded to know his business.",
      "Part 6: \"asleep\", \"asleep\", \"not at home\".", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "su1", "pop")),
    B("So for once in his life Akakii showed some spirit. He said he must see the superintendent himself, that he came from the department of justice, and that when he complained of them, they would see!",
      "For once, Akakii showed some spirit.", ("out", "su1"), ("in", "su2", "pop")),
    B("The superintendent listened to the strange story, but instead of looking at the main points, he questioned Akakii. Why had he come home so late? Had he been to some disorderly house? Akakii left confused, not knowing whether anything would be done.",
      "The superintendent asked the wrong questions.", ("out", "su2"), ("in", "su3", "pop")),
    B("That day, for the first time in his life, he did not go to the office. The next day he came, very pale, in his old mantle, now even shabbier. The clerks decided to collect money for him, but it came to a trifle, because they had already spent a lot on the director's portrait and on a book by a friend of their head.",
      "In the old mantle again; the clerks' collection came to a trifle.", ("in", "su4", "up"), ("kb", 380, 330, 1.1, 3)),
   ]),
 S("The prominent personage", "No help", ["official-room"], [
    ch("vip", "important-person", 900, 352, 330, show=True, flip=True),
    card("pp1", "Advice", "\"Go to a certain prominent personage: he can speed things up.\"", 330, 100, 460, BLUE),
    card("pp2", "Newly important", "He had only recently become a prominent personage; before that he was an insignificant person", 330, 280, 460, GREY),
    quote("pp3", "Strictness, strictness, and always strictness!", 330, 440, 520, by="the prominent personage", color=RED),
    card("pp4", "His three phrases", "\"How dare you?\" · \"Do you know to whom you are talking?\" · \"Do you realise who stands before you?\"", 640, 100, 700, RED),
    card("pp5", "Kind at heart", "Good to his equals, but the rank of general threw him off balance: \"the most tiresome of men\"", 330, 300, 460, GREEN),
   ], [
    B("One clerk, out of pity, gave him some advice. Don't go to the police captain, he said. Even if the captain finds the coat, the police will keep it unless you prove it is yours. Go instead to a certain prominent personage, who can speed things up.",
      "Advice: go to a certain prominent personage.", ("in", "pp1", "drop")),
    B("What this prominent personage's post was, nobody knows to this day. He had only recently become important, and before that he had been an insignificant person. To feel important, he made his junior officials meet him on the stairs, and no one could come to him directly; every matter had to pass up the ladder of ranks.",
      "Newly important, he made everything pass up the ladder of ranks.", ("in", "pp2", "left"), ("kb", 900, 330, 1.12, 3)),
    B("The heart of his system was strictness. Strictness, strictness, and always strictness! he used to say. His clerks stood in line whenever he passed.", "\"Strictness, strictness, and always strictness!\"", ("kb", 640, 282, 1.0, 1.5), ("in", "pp3", "up")),
    B("With his juniors he used mainly three phrases: How dare you? Do you know to whom you are talking? Do you realise who stands before you?",
      "\"How dare you? Do you know to whom you are talking?\"", ("out", "pp1"), ("out", "pp2"), ("out", "pp3"), ("in", "pp4", "drop")),
    B("Yet at heart he was a kind man, good to his friends and ready to help. But the rank of general had thrown him off balance. With people one rank lower, he became silent and stiff, afraid of losing his importance, and so he earned the name of the most tiresome of men.",
      "Kind at heart, but his rank turned his head.", ("in", "pp5", "pop")),
   ]),
 S("\"Do you know to whom you speak?\"", "No help", ["official-room"], [
    ch("ak", "akaki-old-coat", 330, 352, 330, show=True),
    ch("vip", "important-person", 900, 352, 330, show=True, flip=True),
    card("k1", "Made to wait", "He was chatting with an old childhood friend, only to show how long officials waited in his ante-room", 640, 100, 640, GREY),
    quote("k2", "What do you want?", 900, 110, 380, by="in a voice practised before the mirror for a week", color=RED),
    card("k3", "Akakii explains", "His new coat stolen \"in the most inhuman manner\"; would he write to the chief of police? Secretaries \"are an untrustworthy race\"…", 640, 100, 680, BLUE),
    quote("k4", "Do you know to whom you speak? Do you realize who stands before you?", 760, 300, 640, by="the prominent personage, stamping his foot", color=RED),
    card("k5", "Carried out senseless", "Porters caught him; the general was pleased his words could take away a man's senses", 640, 470, 640, RED),
   ], [
    B("Akakii came at the worst possible time. The prominent personage was chatting happily with an old childhood friend. When told an official named Bashmachkin was waiting, he said: he can wait. In fact they had nothing left to say, but he made Akakii wait, just to show his friend how long officials had to wait in his ante-room.",
      "He made Akakii wait, just to impress his friend.", ("in", "k1", "drop")),
    B("At last, after a cigar in his comfortable armchair, he let him in. Seeing his humble look and worn uniform, he said: What do you want? in a hard voice he had practised alone before the mirror for a whole week before getting his rank.",
      "\"What do you want?\": a voice practised before the mirror.", ("out", "k1"), ("in", "k2", "zoom")),
    B("Akakii, already frightened, explained as well as he could that his new coat had been stolen in the most inhuman manner, and asked him to write to the chief of police. When the general said he should have gone through the secretary, Akakii said secretaries were an untrustworthy race.",
      "Akakii said secretaries were \"an untrustworthy race\".", ("out", "k2"), ("in", "k3", "pop")),
    B("What, what, what! said the general. Where did you get such courage? What impudence among the young! Akakii was nearly fifty. Do you know to whom you speak? Do you realize who stands before you? Do you realize it? I ask you! And he stamped his foot.",
      "\"Do you realize who stands before you?\" He stamped his foot.", ("out", "k3"), ("in", "k4", "zoom"), ("shake", "vip"), ("kb", 900, 330, 1.12, 1.5)),
    B("Akakii's senses failed him. He trembled and staggered, and the porters had to carry him out. The general was delighted that his words could take away a man's senses, and glanced at his friend, who looked a little frightened.",
      "Akakii fainted and was carried out; the general was pleased.", ("kb", 640, 282, 1.0, 1.5), ("out", "k4"), ("in", "k5", "up"), ("shake", "ak"), ("out", "ak")),
   ]),
 recap("Part 6 in pictures", "No help", ["official-room"], [
    ("closed-door", "Superintendent", "The superintendent was asleep, then out; then he asked why Akakii came home so late.", "The superintendent's wrong questions."),
    ("rank-ladder", "Personage", "The newly prominent personage: strictness, strictness, and always strictness.", "Strictness, strictness, strictness."),
    ("megaphone-shout", "The scolding", "Do you realize who stands before you? Akakii fainted and was carried out.", "\"Do you realize who stands before you?\""),
   ], "Part six, in three pictures.", "Superintendent, personage, the scolding.", "Superintendent → Personage → Scolding."),
 # ------------------------------------------------------------------------------------------ 7 death
 S("Part 7 · Through the storm", "Death", ["street-night", "akaki-room"], [
    banner("p", "Part 7 · Fever and death", "", y=120, color=NAVY),
    ch("ak", "akaki-cold", 380, 360, 320, show=True),
    card("dd1", "Home through the storm", "Mouth open, slipping off the pavement; the wind gave him a quinsy (a swollen throat)", 900, 100, 480, BLUE),
    quote("dd2", "So powerful is sometimes a good scolding!", 900, 290, 520, by="the narrator", color=RED),
    card("dd3", "The doctor", "\"Nothing to be done.\" 36 hours. To the landlady: \"Order his pine coffin now; an oak one will be too expensive for him.\"", 900, 120, 500, GREY),
   ], [
    B("Part seven. Akakii did not remember how he went down the stairs. He walked home through a howling snowstorm, with his mouth wide open, slipping off the pavement. The wind attacked him from every street, and in a moment gave him a quinsy, a swollen throat.",
      "Part 7: through the storm, mouth open; a quinsy in his throat.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "dd1", "pop"), SNOW),
    B("He reached home unable to say a word, and went to bed. So powerful, says the narrator, is sometimes a good scolding!", "\"So powerful is sometimes a good scolding!\"", ("in", "dd2", "up")),
    B("The next day a violent fever began. When the doctor came, he felt his pulse and found nothing could be done. He predicted the end in thirty-six hours, and told the landlady: don't waste your time on him. Order his pine coffin now, for an oak one will be too expensive for him.",
      "The doctor: 36 hours; \"order his pine coffin now\".", ("out", "dd1"), ("out", "dd2"), ("bg", 1, 1.6), ("in", "dd3", "pop"), ("kb", 380, 340, 1.12, 3)),
   ]),
 S("Visions and the end", "Death", ["akaki-room"], [
    ch("ak", "akaki-cold", 380, 360, 320, show=True),
    card("vv1", "Visions", "Petrovich making a coat with traps for robbers · robbers under the bed · the old mantle · \"Forgive, your excellency!\"", 900, 110, 500, PURPLE),
    card("vv2", "His whole estate", "goose-quills · a quire of white paper · three pairs of socks · two or three buttons · the old \"mantle\"", 900, 300, 500, BROWN),
    card("vv3", "As if he had never lived", "Protected by none, dear to none; but at the end of his life a bright visitor came, in the form of a coat", 900, 460, 520, NAVY),
    ic("vv4", "gravestone", 640, 330, 110),
   ], [
    B("In his fever he saw strange visions. He saw Petrovich, and ordered a coat with traps for robbers, who seemed to be always under his bed. He asked why his old mantle hung before him when he had a new coat. He stood before the general, saying: Forgive, your excellency!",
      "Visions: robbers under the bed; \"Forgive, your excellency!\"", ("in", "vv1", "drop")),
    B("At last he even began to curse, using such terrible words that his old landlady crossed herself, never having heard anything like it from him. All his broken words circled around one thing: his coat.",
      "In his fever he even cursed; every word was about his coat.", ("shake", "ak")),
    B("At last, poor Akakii breathed his last. His room was not sealed, because there were no heirs and almost nothing to inherit: a bunch of goose-quills, some white official paper, three pairs of socks, two or three buttons, and the old mantle.",
      "He died. He left quills, paper, socks, buttons, and the mantle.", ("out", "ak"), ("in", "vv4", "pop"), ("in", "vv2", "pop")),
    B("Petersburg was left without Akakii, as if he had never lived there. A being who was protected by none, dear to none, interesting to none, vanished. Yet at the close of his life, a bright visitor had come to him in the form of a coat, cheering his poor life for a moment, before misfortune fell on him, as it falls on the mighty of this world.",
      "A life dear to none; but for a moment a coat brightened it.", ("in", "vv3", "up"), ("kb", 640, 330, 1.08, 3)),
   ]),
 S("Buried four days ago", "Death", ["office"], [
    quote("bb1", "Well, because: he is already dead! He was buried four days ago.", 640, 130, 720, by="the porter", color=RED),
    card("bb2", "A new clerk", "Much larger, forming his letters slanting, not upright", 330, 340, 460, GREY),
    card("bb3", "But not the end…", "\"Our poor story unexpectedly gains a fantastic ending.\"", 950, 340, 460, PURPLE),
   ], [
    B("Several days after his death, a porter was sent from the department with an order: come at once, the chief commands it! The porter came back alone. Why? Well, because: he is already dead! He was buried four days ago.",
      "\"He is already dead! He was buried four days ago.\"", ("in", "bb1", "drop")),
    B("That is how the department heard of his death. The next day a new, much larger clerk sat in his place, forming his letters not upright, but slanting.", "The next day a new clerk sat in his place.", ("in", "bb2", "left")),
    B("But who could imagine that this was not the end of Akakii? He was to cause a stir after his death, as if to make up for his unnoticed life. And so, our poor story gains a fantastic ending.",
      "But it was not the end: a fantastic ending follows.", ("in", "bb3", "right"), ("tint", "rgba(8,18,60,.4)", 3)),
   ]),
 # ------------------------------------------------------------------------------------------ 8 the ghost
 S("Part 8 · The ghost at Kalinkin Bridge", "Ghost", ["bridge-ghost"], [
    banner("p", "Part 8 · The ghost", "", y=120, color=PURPLE),
    ch("gh", "ghost", 1450, 352, 330, show=True, flip=True),
    card("gg1", "A rumour", "A dead official at Kalinkin Bridge at night, pulling everyone's coat off: cat-skin, beaver, fox, bear, raccoon", 640, 100, 700, PURPLE),
    card("gg2", "Recognised", "A clerk saw him and knew Akakii; he ran, and saw only a finger shaking at him", 330, 300, 440, BLUE),
    card("gg3", "Kirushkin Alley", "A policeman caught him by the collar, took snuff: the corpse sneezed in all their eyes and vanished", 330, 440, 460, BROWN),
    quote("gg4", "Hey, there! go your way!", 950, 460, 420, by="the frightened watchmen", color=RED),
   ], [
    B("Part eight. A rumour spread through Petersburg that a dead man had begun to appear at night on the Kalinkin Bridge, and far beyond, in the form of an official looking for a stolen coat. Saying it was the stolen coat, he pulled the coat off everyone's shoulders, whatever their rank: cat-skin, beaver, fox, bear and raccoon.",
      "Part 8: a dead official at Kalinkin Bridge pulled off people's coats.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("walk", "gh", 900, 352, 3), ("in", "gg1", "pop"), SNOW),
    B("One of the department clerks saw the dead man with his own eyes and recognised Akakii. He was so terrified that he ran with all his might, and saw only the ghost shaking a finger at him from afar.",
      "A clerk recognised Akakii and ran away in terror.", ("out", "gg1"), ("in", "gg2", "left")),
    B("The police were ordered to catch the corpse, alive or dead. In Kirushkin Alley, a policeman caught him by the collar, as he tried to pull the coat off a retired flute player. He called two comrades to hold him, and took a pinch of snuff.",
      "In Kirushkin Alley a policeman caught him and took snuff.", ("in", "gg3", "left"), ("kb", 900, 330, 1.12, 2.5)),
    B("But the snuff was so strong that even a corpse could not stand it. The dead man sneezed so violently that he filled all three men's eyes, and while they wiped them, he vanished. After that the watchmen were so afraid of dead men that they only shouted from a distance: Hey, there! go your way!",
      "The ghost sneezed and vanished; the watchmen only shouted from afar.", ("shake", "gh"), ("out", "gh"), ("kb", 640, 282, 1.0, 1.5), ("in", "gg4", "up")),
   ]),
 S("The prominent personage's remorse", "Ghost", ["official-room", "party"], [
    ch("vip", "important-person", 380, 352, 330, show=True),
    card("rm1", "Remorse", "Akakii came to his mind almost every day; he sent an official to see if he could help, and heard he had died of fever", 900, 100, 500, PURPLE),
    card("rm2", "A cheerful evening", "A party of his equals; he was charming; two glasses of champagne", 900, 280, 480, GREEN),
    card("rm3", "Karolina Ivanovna", "A lady friend in another part of the city, though he was a good husband and the father of two sons and a daughter", 900, 440, 500, GOLD),
   ], [
    B("But we have forgotten the prominent personage, the real cause of this fantastic turn. After poor Akakii left, he felt something like remorse. Akakii came into his mind almost every day. A week later he even sent an official to see if he could help, and when he heard Akakii had died of fever, he was startled, and out of sorts all day.",
      "He felt remorse; he learnt Akakii had died, and was shaken.", ("in", "rm1", "drop")),
    B("To forget it, he went that evening to a friend's party, where nearly everyone was of his own rank, so he could relax. He was charming and talkative, and after supper drank two glasses of champagne.",
      "At a party of his equals, he cheered up with champagne.", ("bg", 1, 1.8), ("in", "rm2", "pop")),
    B("The champagne made him adventurous. Instead of going home, he decided to visit a lady friend, Karolina Ivanovna, of German origin. He was a good husband and the father of two sons and a pretty sixteen-year-old daughter, but he thought it stylish to have a friend in another part of the city.",
      "He set off to visit his lady friend, Karolina Ivanovna.", ("in", "rm3", "up"), ("kb", 380, 330, 1.1, 3)),
   ]),
 S("\"Now give up your own!\"", "Ghost", ["street-night"], [
    ch("vip", "important-person", 380, 352, 330, show=True),
    ch("gh", "ghost", 1450, 352, 330, show=True, flip=True),
    card("cc1", "In his sleigh", "Wrapped in his warm coat, laughing at the jokes of the evening; gusts of wind flung snow in his face", 900, 100, 500, BLUE),
    quote("cc2", "I need your coat. You took no trouble about mine, but reprimanded me; now give up your own.", 860, 110, 640, by="the ghost of Akakii", color=PURPLE),
    quote("cc3", "Home, at full speed!", 900, 300, 380, by="the prominent personage", color=RED),
    ic("cc4", "new-coat-fur-collar", 760, 330, 120),
   ], [
    B("He stepped into his sleigh, wrapped himself in his warm coat, and drove off, laughing at the jokes of the evening. Now and then sudden gusts of wind flung snow in his face and blew his collar over his head.",
      "Warm in his sleigh, he laughed at the evening's jokes.", ("in", "cc1", "pop"), SNOW),
    B("Suddenly he felt someone grip him firmly by the collar. Turning round, he saw a short man in an old, worn uniform, and recognised, with terror, Akakii Akakievich. His face was white as snow, like a corpse's.",
      "Someone gripped his collar: Akakii, white as snow.", ("out", "cc1"), ("walk", "gh", 640, 352, 1.2), ("shake", "vip")),
    B("The dead man's mouth opened, and with a terrible smell of the grave he said: Ah, here you are at last! I have you by the collar! I need your coat. You took no trouble about mine, but reprimanded me. Now give up your own!",
      "\"You took no trouble about mine… now give up your own!\"", ("in", "cc2", "zoom")),
    B("The prominent personage nearly died of fright. Brave as he was in his office, he flung off his coat and shouted to his coachman in a strange voice: Home, at full speed! The coachman flew like an arrow.",
      "He flung off his coat: \"Home, at full speed!\"", ("out", "cc2"), ("in", "cc4", "pop"), ("move", "cc4", 640, 300, 0.8), ("in", "cc3", "zoom"), ("face", "vip", -1), ("walk", "vip", -300, 352, 1.5)),
   ]),
 S("A changed man · the last ghost", "Ghost", ["official-room", "bridge-ghost"], [
    ch("vip", "important-person", 380, 352, 330, show=True),
    card("ch1", "Pale and coatless", "He went home, not to Karolina Ivanovna's. \"You are very pale today, papa.\" He told no one", 900, 100, 500, GREY),
    card("ch2", "A changed man", "He said \"Do you realize who stands before you?\" less often, and only after hearing the facts", 900, 290, 500, GREEN),
    card("ch3", "The ghost stops", "The general's coat fitted him: no more coats were dragged off", 900, 450, 480, PURPLE),
    ch("gh2", "ghost", 1450, 340, 380, show=True, flip=True),
    card("ch4", "But in Kolomna…", "A weak watchman followed a ghost: much taller, with huge moustaches. \"What do you want?\" It showed a fist; it went towards the Obukhoff Bridge, into the dark", 640, 110, 720, NAVY),
   ], [
    B("In a little over six minutes he was home, pale, terrified and coatless. He went to his room and passed the night in distress. Next morning his daughter said: You are very pale today, papa. But he said nothing to anyone.",
      "Home, pale and coatless; he told no one.", ("in", "ch1", "pop")),
    B("The event made a deep impression on him. He began to say How dare you? and Do you realize who stands before you? much less often, and only after first hearing the facts.",
      "He changed: he scolded less, and listened first.", ("in", "ch2", "pop"), ("kb", 380, 330, 1.12, 2.5)),
    B("And from that day, the ghost of the dead official stopped appearing. Clearly the general's overcoat fitted his shoulders. No more coats were dragged off anyone's shoulders.",
      "The ghost stopped: the general's coat fitted him.", ("kb", 640, 282, 1.0, 1.5), ("in", "ch3", "up")),
    B("But some nervous people insisted the dead official still appeared in distant parts of the city. And a watchman in Kolomna saw a ghost come from behind a house. He was so weak that a pig had once knocked him off his feet, so he dared not arrest it, and only followed it in the dark.",
      "But a weak watchman in Kolomna followed a ghost in the dark.", ("out", "ch1"), ("out", "ch2"), ("out", "ch3"), ("out", "vip"), ("bg", 1, 1.8), ("walk", "gh2", 950, 340, 3), ("in", "ch4", "drop")),
    B("At last the ghost turned and asked: What do you want? and showed a fist bigger than any living man's. It's of no consequence, said the watchman, and turned back. But this ghost was much taller, with huge moustaches. It walked towards the Obukhoff Bridge, and disappeared into the darkness of the night. And that is how the story ends.",
      "A taller ghost with huge moustaches vanished towards the Obukhoff Bridge.", ("face", "gh2", 1), ("walk", "gh2", 1500, 340, 4), ("tint", "rgba(8,18,60,.45)", 3)),
   ]),
 S("Quick test!", "Ghost", ["bridge-ghost"], [quiz("q", "How does the story really end?", "A taller ghost with huge moustaches walks towards the Obukhoff Bridge")], [
    B("Quick test! After the general loses his coat, the ghost stops. But how does the story really end? Think for five seconds.", "How does the story really end?", ("tint", "rgba(8,18,60,.5)", 0.1), ("quiz", "q", 5)),
    B("A watchman in Kolomna follows a ghost, much taller, with huge moustaches, which walks towards the Obukhoff Bridge and disappears into the night.", "A taller ghost vanishes towards the Obukhoff Bridge.", ("reveal", "q")),
   ]),
 recap("Parts 7 and 8 in pictures", "Ghost", ["bridge-ghost"], [
    ("snowflake", "Storm & fever", "Through the storm, a quinsy, a fever, and death in thirty-six hours.", "Storm, quinsy, fever, death."),
    ("gravestone", "Four days", "The office heard he was buried four days ago.", "\"Buried four days ago.\""),
    ("ghost", "Kalinkin Bridge", "A ghost at Kalinkin Bridge pulled off people's coats, and took the general's own.", "The ghost takes the general's coat."),
    ("footprints-path", "Obukhoff Bridge", "The general changed; but a taller ghost walked off towards the Obukhoff Bridge.", "A taller ghost: Obukhoff Bridge."),
   ], "Parts seven and eight, in four pictures.", "Storm, four days, Kalinkin Bridge, Obukhoff Bridge.", "Storm → Four days → Kalinkin → Obukhoff."),
 # ------------------------------------------------------------------------------------------ exam
 S("Character sketch: Akakii", "Exam", ["office"], [
    card("k1", "Humble and meek", "never answers back, even when mocked", 230, 140, 330, BLUE),
    card("k2", "Devoted to his work", "copying was his whole world; served with love", 640, 140, 330, GREEN),
    card("k3", "Lonely", "no friends, no family, no social life", 1050, 140, 330, PURPLE),
    card("k4", "Poor but determined", "a year of sacrifice for one coat", 420, 380, 340, GOLD),
    card("k5", "A symbol", "of every poor, ignored little man", 860, 380, 340, RED),
   ], [
    B("Now the exam part. First, a character sketch of Akakii. He is humble and meek: he never answers back, even when mocked.", "Akakii: 1. humble and meek.", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "k1", "pop")),
    B("He is devoted to his work. Copying is his whole world, and he serves with love.", "2. devoted: copying is his world.", ("in", "k2", "pop")),
    B("He is lonely, with no friends, no family and no social life.", "3. lonely.", ("in", "k3", "pop")),
    B("He is poor but determined: he gives up tea, candles and food for a whole year to buy one coat.", "4. poor but determined.", ("in", "k4", "pop")),
    B("And he is a symbol of every poor, ignored little man, crushed by a society that cares only for rank. And remember the young clerk's words: I am thy brother.", "5. a symbol of the little man: \"I am thy brother.\"", ("in", "k5", "pop")),
   ]),
 S("Themes and symbols", "Exam", ["street-night"], [
    card("t1", "Poverty", "a year of hunger for one coat", 230, 130, 330, RED),
    card("t2", "Bureaucracy", "rank above humanity: \"Do you realize who stands before you?\"", 640, 130, 330, BLUE),
    card("t3", "Indifference", "the janitor, the clerks, the police, the general", 1050, 130, 330, GREY),
    card("t4", "The overcoat", "old coat = poverty and mockery; new coat = hope, dignity, a \"friend\"", 420, 330, 380, GREEN),
    card("t5", "The cold", "Petersburg's cold = a cold-hearted society; it kills him", 860, 330, 380, NAVY),
    card("t6", "The ghost", "justice denied in life comes after death", 640, 480, 460, PURPLE),
   ], [
    B("The themes. Poverty: a year of hunger for one coat. Bureaucracy: rank matters more than humanity. And indifference: the janitor, the clerks, the police and the general all fail him.",
      "Themes: poverty, bureaucracy, indifference.", ("tint", "rgba(8,18,60,.45)", 0.1), ("in", "t1", "pop"), ("in", "t2", "pop"), ("in", "t3", "pop")),
    B("The symbols. The old coat stands for poverty and mockery; the new coat for hope and dignity, even a friend. Petersburg's cold stands for a cold-hearted society, and it is the cold that kills him.",
      "Symbols: the old and new coat; the cold.", ("in", "t4", "pop"), ("in", "t5", "pop")),
    B("And the ghost: the justice Akakii never got in life comes after his death, when he takes the general's coat.", "The ghost: justice after death.", ("in", "t6", "up")),
   ]),
 S("From the story to the exam", "Exam", ["office"], [
    card("x1", "Short notes (5 marks)", "Akaki's office · Petrovitch the tailor · Narrative technique · St. Petersburg's cold · The Person of Consequence · Akaki at the party · Reception of the new coat · Loss of the new coat",
         330, 220, 560, BLUE),
    card("x2", "Long answers (10 marks)", "Akaki's poverty · Class struggle · Grotesque qualities · Justify the title · Theme · Ordering a new coat · Convincing the tailor · First day in the new coat · Who stole the coat · Meeting the important person · Troubling people after death",
         950, 220, 560, RED),
   ], [
    B("Now the predicted questions. Short notes: Akaki's office, Petrovich the tailor, narrative technique, St. Petersburg's cold, the person of consequence, Akaki at the party, the reception of the new coat, and its loss.",
      "Short notes from this lesson.", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "x1", "left")),
    B("Long answers: Akaki's poverty, class struggle, his grotesque qualities, justifying the title, the theme, ordering the new coat, convincing the tailor, the first day in the new coat, who stole the coat, meeting the important person, and how he troubled people after death.",
      "Long answers from this lesson.", ("in", "x2", "right")),
   ]),
 S("Get these right", "Exam", ["street-night"], [
    card("f1", "The robbery", "in a huge, empty square: not just a street", 330, 130, 440, RED),
    card("f2", "The watchman", "saw two men stop him, and thought they were his friends", 950, 130, 440, NAVY),
    card("f3", "The party", "the assistant chief's name-day party", 330, 330, 440, GOLD),
    card("f4", "The end", "the general's coat stops the ghost; then a taller ghost goes towards the Obukhoff Bridge", 950, 330, 440, PURPLE),
    label("f5", "Answer shape: 2 lines on Gogol → the story → your points → a conclusion", 640, 480, 24),
   ], [
    B("Get these details right in the exam. The robbery happens in a huge, empty square. And it is the watchman who saw two men stop him, and thought they were his friends.",
      "The robbery: in a square; the watchman thought they were friends.", ("tint", "rgba(8,18,60,.45)", 0.1), ("in", "f1", "pop"), ("in", "f2", "pop")),
    B("The party is the assistant chief's name-day party. And at the end, the general's coat stops the ghost, but a taller ghost with huge moustaches walks towards the Obukhoff Bridge.",
      "The name-day party; the ending at the Obukhoff Bridge.", ("in", "f3", "pop"), ("in", "f4", "pop")),
    B("And every long answer has the same shape: two lines on Gogol, the story in brief, your points, and a conclusion. Watch this story once more before the exam, and the answers will write themselves. All the best!",
      "Author → story → points → conclusion. All the best!", ("in", "f5", "up")),
   ]),
]

LESSONS = [dict(n=1, id="eng-overcoat-full", file="english-1b-the-overcoat-full-story",
                title="The Overcoat — Nikolai Gogol (full story)", lang="en-IN", pace=1.05,
                speaker="shreya", temperature=0.8, map=MAP, slides=SLIDES)]
