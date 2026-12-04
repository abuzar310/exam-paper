# English Lesson 2, the full story: Kirubunkal (Ravikumar Neha, translated by Shashikumar), nearly every event retold
# in simple exam English (his request, 3 Dec 2026). Text: notes/english/kirubunkal-textbook.md (book pp. 35-48).
# The book's swearing and sexual lines are kept in the book's own words (his rule, 4 Dec 2026: the viewers are degree
# students and the video must show the text as it is, not a cleaned-up version). Pictures: tools/english-art/kirubunkal/
# and icons/.
from plays.eng_goregaon_full import B, ART, card, quote, banner, label, ic, BROWN, RED, GREEN, BLUE, PURPLE, GOLD, NAVY

MAP = ["Author", "Seena", "Mudli", "The tales", "The meeting", "The attack", "The plan", "Rumours", "Kirubunkal", "Recap"]
TEAL = "#0f7c8a"


def S(title, section, backdrop, els, beats, **kw):
    return dict(kind="scene", theme="book", title=title, section=section,
                backdrop=[f"kirubunkal/bg-{b}.png" for b in backdrop], els=els, beats=beats, **kw)


def ch(id, name, x, y=352, h=330, **kw):
    return dict(id=id, kind="img", layer="bd", src=f"kirubunkal/char-{name}.png", x=x, y=y, h=h, **kw)


def tale(id, name, x, y, color=PURPLE, size=22):
    """A tale as a little character: a scroll badge with its name."""
    html = (f'<div style="background:rgba(255,250,236,.96);border:3px solid {color};border-radius:22px 22px 22px 4px;padding:5px 16px;'
            f'font:700 {size}px Noto Sans;color:{color};box-shadow:0 8px 18px rgba(0,0,0,.3);white-space:nowrap">📜 {name}</div>')
    return dict(id=id, kind="raw", html=html, x=x, y=y)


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
 S("Kirubunkal", "Author", ["kirubunkal-rock"], [
    banner("t", "Kirubunkal", "Ravikumar Neha · translated from Kannada by Shashikumar", y=150, color=GREEN),
    ic("i1", "banyan-tree", 330, 400, 150), ic("i2", "open-mouth-storyteller", 640, 400, 150), ic("i3", "mobile-phone", 950, 400, 140),
   ], [
    B("Hello friends! Today we will go through our second English lesson, Kirubunkal, by Ravikumar Neha. We will go through the whole story, part by part, so that you can write any answer from it.",
      "Lesson 2: Kirubunkal, by Ravikumar Neha.", ("in", "t", "drop")),
    B("It is a strange and powerful story. An ancient place outside a village, called Kirubunkal. A grandmother of tales. And a young man who cannot put down his mobile phone.",
      "An ancient place, a grandmother of tales, and a young man with a phone.", ("in", "i1", "left"), ("in", "i2", "up"), ("in", "i3", "right")),
    B("In this story, the tales themselves are alive. They walk, they talk, and they hold a meeting. Let us first meet the writer.",
      "In this story, the tales themselves are alive.", ("pulse", "i2"), ("kb", 640, 330, 1.12, 4)),
   ], drift=[1.0, 1.05, -10, 0]),
 S("The author: Ravikumar Neha", "Author", ["village"], [
    card("a1", "Dr Ravikumar Neha", "An upcoming Kannada short story writer", 640, 100, 560, GREEN),
    card("a2", "His roots", "A small village in Tumkur district; higher education in Bangalore; teaches at Tumkur University", 300, 300, 440, BROWN),
    card("a3", "His writing", "Stories, poems, epic fragments, criticism, and a historical novel", 980, 300, 420, BLUE),
    card("a4", "His works", "Sulu · Kanda Kari · Dharma Karana · Nera Nillanda Bhumi · Arasu Kurangaraya (a historical novel about a Dalit king)", 640, 470, 760, PURPLE),
   ], [
    B("Doctor Ravikumar Neha is an upcoming short story writer in Kannada.", "Dr Ravikumar Neha: an upcoming Kannada short story writer.", ("in", "a1", "drop")),
    B("He comes from a small village in Tumkur district. He got his higher education in Bangalore, and he teaches at Tumkur University.",
      "From a village in Tumkur district; teaches at Tumkur University.", ("in", "a2", "left")),
    B("He began his writing career with stories, poems, epic fragments and criticism. He has also written a historical novel.",
      "Stories, poems, epic fragments, criticism, and a historical novel.", ("in", "a3", "right")),
    B("His works include Sulu, Kanda Kari, Dharma Karana, Nera Nillanda Bhumi, and Arasu Kurangaraya, a historical novel about a Dalit king. He has received awards from both government and non-government organisations.",
      "His works include Arasu Kurangaraya, a novel about a Dalit king.", ("in", "a4", "up")),
   ]),
 S("About this lesson", "Author", ["village"], [
    card("b1", "Translated", "into English by Shashikumar (with his wife, Richa Sharma); also into Telugu and Malayalam", 330, 120, 460, BLUE),
    card("b2", "Prescribed", "for B.Com students of Davangere University; his story Avu Hange for B.A. at Kuvempu University", 950, 120, 460, GREEN),
    card("b3", "A modern folktale", "Old village tales and today's world of phones and TV, told side by side", 640, 360, 640, RED),
    ic("b4", "fort-of-tales", 640, 490, 110),
   ], [
    B("Kirubunkal was translated into English by Shashikumar, together with his wife Richa Sharma. The story has also been translated into Telugu and Malayalam.",
      "Translated into English by Shashikumar; also into Telugu and Malayalam.", ("in", "b1", "left")),
    B("It is prescribed for B Com students of Davangere University. Another of his stories, Avu Hange, is prescribed for B A students of Kuvempu University.",
      "Prescribed for B.Com at Davangere University.", ("in", "b2", "right")),
    B("Remember this: Kirubunkal is a modern folktale. It mixes the old world of village tales with the new world of mobile phones and television. Keep this in mind as we go through the story.",
      "A modern folktale: old village tales and the new world of phones.", ("in", "b3", "up"), ("in", "b4", "pop"), ("kb", 640, 400, 1.1, 3)),
   ]),
 S("Who's who in Kirubunkal", "Author", ["jagtikatte-night"], [
    card("w1", "Eeri", "Seena's mother; once the beauty of the village", 150, 200, 230, PURPLE),
    card("w2", "Mudli", "Seena's father; handsome; killed on a new-moon night", 395, 200, 230, GREEN),
    card("w3", "Seena (Sreenivasa)", "their only son; lost in his mobile", 640, 200, 230, BLUE),
    card("w4", "Shalini", "Seena's dark-skinned wife", 885, 200, 230, BLUE),
    card("w5", "Vimli", "Chandranna's daughter; Seena's first love", 1130, 200, 230, PURPLE),
    card("w6", "Sahukar Chandranna", "rich landlord and village chief", 150, 430, 230, RED),
    card("w7", "Hirikateyajji", "the elder grandmother of tales", 395, 430, 230, GREEN),
    card("w8", "Three Night Tale", "a short tale; the messenger", 640, 430, 230, NAVY),
    card("w9", "Puranapunya tales", "proud Brahmanical tales who fear being touched", 885, 430, 230, GOLD),
    card("w10", "Kirubunkal", "the ancient rock outside the village; the mother of tales", 1130, 430, 230, BROWN),
   ], [
    B("Before the story begins, let us meet everyone. Eeri is Seena's mother, once the most beautiful woman in the village. Mudli is Seena's father, a handsome man who is killed on a new-moon night.",
      "Eeri: Seena's mother · Mudli: Seena's father", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "w1", "pop"), ("in", "w2", "pop")),
    B("Seena, whose full name is Sreenivasa, is their only son, always lost in his mobile phone. Shalini is his dark-skinned wife. Vimli is Chandranna's daughter, and Seena's first love.",
      "Seena, his wife Shalini, and Vimli, his first love", ("in", "w3", "pop"), ("in", "w4", "pop"), ("in", "w5", "pop")),
    B("Sahukar Chandranna is the rich landlord and the chief of the village. Sahukar means a rich man, a moneylender.",
      "Sahukar Chandranna: the rich landlord", ("in", "w6", "pop")),
    B("And then the tales, who are alive in this story. Hirikateyajji, the elder grandmother of tales. The Three Night Tale, a short tale who carries messages. The proud Puranapunya tales. And Kirubunkal, the ancient rock outside the village, the mother of all tales.",
      "The tales: Hirikateyajji, Three Night Tale, Puranapunya, Kirubunkal", ("in", "w7", "pop"), ("in", "w8", "pop"), ("in", "w9", "pop"), ("in", "w10", "pop")),
   ]),
 # ------------------------------------------------------------------------------------------ 1 Seena
 S("Now · Part 1 · Eeri scolds Seena", "Seena", ["eeri-hut"], [
    banner("p", "Part 1 · Seena and his phone", "A mother's anger", y=120, color=RED),
    ch("seena", "seena-lost", 380, 352, 330, show=True),
    ch("eeri", "eeri-mother", 1450, 352, 330, show=True, flip=True),
    quote("e1", "Why do you behave as though someone has stuck a rod up your ass? Screw your stupid face!", 860, 215, 640, by="Eeri", color=RED),
    quote("e2", "Your father ditched you here with me and disappeared. I'm working my ass off just to take care of you.", 860, 215, 640, by="Eeri", color=RED),
    quote("e3", "I don't want to live this dirt poor life anymore!", 860, 200, 600, by="Eeri", color=RED),
   ], [
    B("Part one. The story opens with an angry mother. Eeri is scolding her son Seena, very harshly, for wasting his life on his phone.",
      "Part 1: Eeri scolds her son Seena harshly.", ("in", "p", "drop")),
    B("These are her words in the book: If I snatch it from you, why do you behave as though someone has stuck a rod up your ass? Why do you seem so lost in such bullshit thoughts? Screw your stupid face! In simple words: why do you act as if you are in great pain when I take your phone? Bullshit thoughts means rubbish, useless thoughts. Screw your stupid face is an angry curse, like: to hell with you.",
      "Rod up your ass = acting as if in great pain · bullshit = rubbish · screw your face = to hell with you", ("out", "p"), ("walk", "eeri", 900, 352, 2), ("in", "e1", "pop")),
    B("You fuck around aimlessly without any thoughts of your home or wife. There isn't anyone to tell you what to do. Those who tell you what to do are themselves lousy bastards. Fuck around here means wandering about and wasting time. Lousy bastards is a strong insult, meaning worthless, bad people.",
      "Fuck around = wander about, wasting time · lousy bastards = worthless people", ("pulse", "e1")),
    B("Your father ditched you here with me and disappeared. I'm working my ass off just to take care of you. Ditched means left behind. Working my ass off means working very, very hard.",
      "Ditched = left behind · working my ass off = working very hard", ("out", "e1"), ("in", "e2", "pop")),
    B("And she ends: I don't want to live this dirt poor life anymore. I'm not hanging around to watch your antics much longer.",
      "\"I don't want to live this dirt poor life anymore.\"", ("out", "e2"), ("in", "e3", "zoom"), ("kb", 900, 320, 1.12, 2)),
   ]),
 S("Now · Seena's world of reels", "Seena", ["eeri-hut"], [
    ch("seena", "shalini-seena", 400, 352, 330, show=True),
    ic("ph", "mobile-phone", 860, 300, 150),
    card("r1", "Lost in reels", "Beautiful girls and couples on his mobile: \"Look at these people, they're so attractive!\"", 900, 100, 480, BLUE),
    card("r2", "His wife, Shalini", "He thinks she is ugly and dark, and blames his mother for the marriage", 900, 100, 480, RED),
    quote("r3", "If I had the chance now, I'd marry again, someone from here.", 640, 470, 720, by="Seena", color=PURPLE),
   ], [
    B("But Seena is not listening. He is enjoying reels of beautiful girls and couples on his mobile, and thinking: look at these people, they are so attractive.",
      "Seena is lost in reels of beautiful girls and couples.", ("in", "ph", "pop"), ("in", "r1", "drop"), ("kb", 600, 320, 1.1, 3)),
    B("He stares at his phone in wonder. He watches pretty faces to forget his wife, Shalini, whom he thinks ugly and dark-skinned.",
      "He watches pretty faces to forget his wife Shalini.", ("out", "r1"), ("in", "r2", "pop")),
    B("He asks himself: Why did I marry this snub-nosed female? It must be my mother's revenge, which trapped me in this goddamn pigsty. Had I married one of these chicks, how nice that would've been. They're swinging their hips and winking. Snub-nosed means a short, flat nose. Goddamn pigsty is a curse word for a dirty, ugly place, like a pig's shed. Chicks is slang for young girls. Swinging their hips means moving their hips to attract boys.",
      "Snub-nosed = flat nose · pigsty = dirty place, like a pig's shed · chicks = young girls", ("shake", "ph")),
    B("He thinks: I got married when I was still unaware of all this. If I'd the chance now, I'd remarry someone from here.",
      "\"If I had the chance now, I'd marry again.\"", ("in", "r3", "up"), ("kb", 640, 282, 1.0, 2)),
    B("So how could Seena, lost in his world of eye-catching reels and sexy girls, heed the words of his mother, Eeri? Sexy girls means girls who look sexually attractive. Heed means listen to.",
      "How could Seena listen to his mother?", ("pulse", "ph")),
   ]),
 S("The soap laboratory", "Seena", ["village"], [
    ch("seena", "seena", 380, 352, 330, show=True),
    label("s0", "Seena: dark-skinned, and ashamed of it", 900, 110, 24, bgc="rgba(31,59,99,.92)"),
   ] + [card(f"s{i + 1}", n, "", 700 + 160 * i, 260, 150, c) for i, (n, c) in enumerate([("Lux", BLUE), ("Santoor", GREEN), ("Pears", GOLD), ("Dove", PURPLE)])] + [
    quote("s5", "he had turned his face into a science lab", 860, 440, 620, color=TEAL),
   ], [
    B("Shalini was not the only one who was not good-looking. When Seena grew up, he too came to know how dark he was.",
      "Seena too came to know how dark he was.", ("in", "s0", "drop")),
    B("He tried to fix his looks by washing his face three or four times a day with Lux soap.", "He washed his face three or four times a day.", ("in", "s1", "pop")),
    B("Following the advertisements on TV, he switched from Lux to Santoor, to Pears, to Dove. He had turned his face into a science laboratory!",
      "Lux, Santoor, Pears, Dove: his face became a science lab.", ("in", "s2", "pop"), ("in", "s3", "pop"), ("in", "s4", "pop"), ("in", "s5", "up")),
    B("Whenever he saw fair people, he cursed his dark complexion: all these people have become fair by washing their faces nonstop, why was I born like this?",
      "\"Why was I born like this?\"", ("kb", 380, 320, 1.15, 2.5)),
    B("When his moustache began to grow, his face looked even darker. In spite of all his efforts he did not become any fairer, but he never stopped trying.",
      "He never became fairer, but he never stopped trying.", ("kb", 640, 282, 1.0, 2), ("shake", "s4")),
   ]),
 recap("Part 1 in pictures", "Seena", ["eeri-hut"], [
    ("megaphone-shout", "Eeri scolds", "Eeri scolds Seena for wasting his life and forgetting his home and wife.", "Eeri scolds Seena."),
    ("mobile-phone", "Reels", "Seena is lost in reels of pretty faces, and wishes he could marry again.", "Lost in reels; unhappy with Shalini."),
    ("sunglasses", "Soaps", "Ashamed of his dark skin, he tries soap after soap: Lux, Santoor, Pears and Dove.", "Lux, Santoor, Pears, Dove."),
   ], "Part one, in three pictures.", "Eeri scolds, reels, soaps.", "Scolding → Reels → Soaps."),
 # ------------------------------------------------------------------------------------------ 2 Mudli
 S("The past · Part 2 · The family", "Mudli", ["front-yard-sunrise"], [
    banner("p", "Part 2 · Eeri, Mudli and the new-moon night", "", y=120, color=BROWN),
    ch("mudli", "mudli", 330, 352, 330, show=True),
    ch("eeri", "eeri-young", 640, 352, 330, show=True),
    ch("seena", "seena-teen", 950, 352, 330, show=True),
    card("f1", "Seena, alias Sreenivasa", "The one and only son of Eeri and Mudli", 950, 95, 420, BLUE),
    card("f2", "Eeri", "Very fair, round-faced, a busty chest: \"a feast for the eyes of the entire village\"", 640, 95, 460, PURPLE),
    quote("f3", "You don't need all these to birth children, just a strong push!", 400, 200, 560, by="Mudli", color=GREEN),
   ], [
    B("Part two. Now the story goes back in time, to Seena's parents. Seena, whose full name is Sreenivasa, was the one and only son of Eeri and Mudli.",
      "Part 2: Seena (Sreenivasa) was the only son of Eeri and Mudli.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "f1", "pop")),
    B("He was not a son born after years of prayers and offerings. Watching people who made sacrifices to the gods in the hope of children, Mudli would exclaim: You don't need all these to birth children, just a strong push! What the fuck do these guys think they're doing? In this village filled with people, would none show up for a good dick? In simple words, Mudli is saying: to get a child, you only need sex, not prayers. A good dick is a vulgar word for a man's penis; he means a strong man who can make a woman pregnant. What the fuck means: what on earth are these people thinking?",
      "Strong push, good dick = Mudli means sex, not prayer, gives children", ("out", "f1"), ("in", "f3", "pop"), ("kb", 330, 330, 1.12, 2)),
    B("Eeri was very fair-skinned. She acted as a talisman to ward off evil spirits for the entire household. She was round-faced and had a busty chest; a feast for the eyes of the entire village. When she hiked her saree up around her waist to clean the front yard at sunrise, people's hearts thumped with excitement. Busty chest means she had big breasts. A feast for the eyes means everyone loved to look at her. A talisman is a lucky charm. Hiking the saree means lifting it up and tucking it at the waist.",
      "Busty chest = big breasts · feast for the eyes = everyone loved to look at her", ("out", "f3"), ("kb", 640, 330, 1.12, 2), ("in", "f2", "pop")),
    B("Mudli was like a virile tool that impregnated women at a single glance. He was not the sort to sit still with just one child. If he had remained alive, he would have caused Eeri's lap to overflow with at least five children. But what happened that day was like a bolt out of the blue. Virile means sexually strong. Impregnated means made pregnant. So the book says, as a joke, that Mudli could make a woman pregnant just by looking at her. Eeri's lap overflowing means having many children.",
      "Virile = sexually strong · impregnated = made pregnant", ("out", "f2"), ("kb", 640, 282, 1.0, 2), ("shake", "mudli")),
   ]),
 S("The past · The new-moon night", "Mudli", ["chandranna-farm-pit", "kirubunkal-rock"], [
    ch("mudli", "mudli", 300, 352, 330, show=True),
    card("n1", "The night of the new moon", "So dark that no one could see the face of a neighbour", 640, 95, 560, NAVY),
    card("n2", "A strange sound", "Like a person in pain, but nobody could be seen", 900, 95, 440, RED),
    ic("n3", "ghost", 1050, 300, 140),
    card("n4", "Morning", "Mudli lay dead in a pit outside Chandranna's farm", 640, 95, 520, RED),
    ic("n5", "gravestone", 640, 330, 140),
   ], [
    B("That night, the night of the new moon, it was as dark as a bear's ass. One could not see the face of their neighbour. The whole land slept, covered in darkness. A bear's ass is a bear's backside. The phrase simply means pitch dark, completely black.",
      "\"As dark as a bear's ass\": pitch dark. No one could see a neighbour's face.", ("bg", 1, 2.5), ("in", "n1", "drop")),
    B("On this night, Mudli was walking towards Kirubunkal, searching for Seena.", "Mudli walked towards Kirubunkal, searching for Seena.", ("walk", "mudli", 640, 352, 3)),
    B("Then there was a sound in the air, like a person in pain. The person could be heard, but nothing could be seen. Mudli moved towards the sound.",
      "A sound like a person in pain; Mudli went towards it.", ("out", "n1"), ("in", "n2", "pop"), ("in", "n3", "fade"), ("walk", "mudli", 860, 352, 2.5)),
    B("As he walked, Mudli was lost in the darkness. No one ever found out what happened to him as he walked towards that strange sound.",
      "He was lost in the darkness. No one knew what happened.", ("out", "n2"), ("out", "n3"), ("out", "mudli")),
    B("When morning came, Mudli lay collapsed in a pit outside Chandranna's farm. He had died quite a while before.",
      "In the morning, Mudli lay dead in a pit outside Chandranna's farm.", ("bg", 0, 2), ("in", "n4", "drop"), ("in", "n5", "pop")),
   ]),
 recap("Part 2 in pictures", "Mudli", ["chandranna-farm-pit"], [
    ("broken-heart", "The family", "Eeri, the village beauty; Mudli, strong and handsome; Seena, their only son.", "Eeri, Mudli and their only son, Seena."),
    ("ghost", "Strange sound", "On a new-moon night, Mudli searched for Seena and followed a strange sound.", "A new-moon night and a strange sound."),
    ("gravestone", "Dead in a pit", "In the morning he lay dead in a pit outside Chandranna's farm.", "Dead outside Chandranna's farm."),
   ], "Part two, in three pictures.", "Family, strange sound, a pit outside Chandranna's farm.", "Family → Sound → Pit."),
 # ------------------------------------------------------------------------------------------ 3 the tales
 S("Part 3 · The fort of tales", "The tales", ["tales-map"], [
    banner("p", "Part 3 · The world of tales", "When tales were alive", y=120, color=PURPLE),
    card("t1", "The old tale-tellers", "Mappurajja, Sanrangi, Hirnagira: when they were alive, there was no shortage of tales", 330, 110, 460, BROWN),
    card("t2", "Tales of every kind", "Tales of this village and the next · Rama and Lachmana · Konti's children", 950, 110, 460, BLUE),
    ic("t3", "fort-of-tales", 640, 330, 170),
    label("t4", "A fort of tales, built around the village", 640, 440, 24, bgc="rgba(123,75,179,.92)"),
    ic("t5", "footprints-path", 300, 400, 110),
   ], [
    B("Part three. Now the story turns to the world of tales. A long time passed after that night. The tale-tellers, and the people who loved to listen to them, had long since disappeared.",
      "Part 3: the tale-tellers and listeners had disappeared.", ("in", "p", "drop")),
    B("Earlier, when Mappurajja, Sanrangi and Hirnagira were alive, there was no shortage of tales.", "When Mappurajja, Sanrangi and Hirnagira lived, there were plenty of tales.", ("out", "p"), ("in", "t1", "left")),
    B("There were tales of this village and of the villages nearby, the tale of Rama and Lachmana, the tale of Konti's birthing children who did not belong to her husband. A whole fort of tales had been built around the village. That means Konti, that is Kunti of the Mahabharata, had children whose father was not her husband. Rama and Lachmana are Rama and Lakshmana of the Ramayana.",
      "A whole fort of tales had been built around the village.", ("in", "t2", "right"), ("in", "t3", "zoom"), ("in", "t4", "up")),
    B("These tales took years to travel around the village, changing their shape as they went. Nobody could tell which tale belonged to this village and which to the next.",
      "Tales travelled for years, changing as they went.", ("in", "t5", "pop"), ("move", "t5", 1000, 420, 4), ("kb", 640, 300, 1.1, 4)),
    B("New people were added to the tales, and dropped once people lost interest. Tales joined together to make new tales, and roamed freely all over the village.",
      "Tales joined to make new tales and roamed freely.", ("pulse", "t3")),
   ], drift=[1.0, 1.08, -20, -8]),
 S("Tales as a family", "The tales", ["tales-map"], [
    tale("q1", "a tale", 300, 140), tale("q2", "its children", 520, 220, BLUE), tale("q3", "grandchildren", 760, 300, GREEN), tale("q4", "great-grandchildren", 1010, 380, RED),
    card("q5", "A dynasty of tales", "More than a hundred tales in each house, living their own lives", 640, 470, 620, PURPLE),
   ], [
    B("One such tale, after travelling round the whole village many times, had now lived in the same house for nine years. Like this, there were more than a hundred tales in each household.",
      "Over a hundred tales lived in every house.", ("in", "q1", "pop")),
    B("Each tale had children, grandchildren and great-grandchildren, and formed a dynasty of its own. The tales had become a family.",
      "Each tale had children and grandchildren: a dynasty.", ("in", "q2", "pop"), ("in", "q3", "pop"), ("in", "q4", "pop"), ("kb", 760, 300, 1.08, 3)),
    B("The forefathers left these tales alone, and let them live a life of their own.", "The elders let the tales live their own lives.", ("in", "q5", "up")),
   ], drift=[1.0, 1.06, 10, -6]),
 S("Nobody listens any more", "The tales", ["village"], [
    ic("w1", "mobile-phone", 380, 280, 150),
    label("w2", "Phones and TV", 380, 390, 24, bgc="rgba(31,59,99,.92)"),
    tale("w3", "bored tales", 900, 260, RED, 26),
    card("w4", "Tales once healed people", "In bad times people sat the tales beside them and told them their troubles, and the pain vanished", 900, 110, 480, GREEN),
    card("w5", "Now they could hardly breathe", "They searched homes of other religions and castes: no tale anywhere had anyone to listen", 640, 470, 680, RED),
   ], [
    B("But in recent times, no one even asked the tales how they were. Nobody had the time or the ear for tales. People were busy with their phones, or watching TV.",
      "Now people were busy with phones and TV.", ("in", "w1", "pop"), ("in", "w2", "up")),
    B("The tales began to feel that their life was coming to an end. The tales, which used to entertain people, began to feel bored themselves.",
      "The tales felt their life was ending; they were bored.", ("in", "w3", "pop"), ("shake", "w3")),
    B("In the past, when people suffered, they sat the tales beside them and told them their troubles, and their pain vanished into thin air. Now the tales could hardly breathe.",
      "Tales once eased people's pain; now they could hardly breathe.", ("in", "w4", "drop")),
    B("So the tales left their homes and stepped outside. They searched every corner of the village, even the homes of other religions and castes. But there was not a single tale left living a happy life. No tale had anyone left to listen to it.",
      "No tale in any home had anyone to listen.", ("out", "w4"), ("in", "w5", "up"), ("kb", 640, 330, 1.08, 3)),
   ]),
 recap("Part 3 in pictures", "The tales", ["tales-map"], [
    ("fort-of-tales", "Fort of tales", "Long ago, a fort of tales stood around the village.", "A fort of tales around the village."),
    ("footprints-path", "Tales travel", "Tales travelled from house to house, changed, joined, and had children.", "Tales travel and grow."),
    ("mobile-phone", "No listeners", "Now phones and TV had taken the listeners away, and the tales were dying.", "Phones and TV: no listeners."),
   ], "Part three, in three pictures.", "Fort of tales, tales travel, no listeners.", "Fort → Travel → No listeners."),
 # ------------------------------------------------------------------------------------------ 4 the meeting is called
 S("Part 4 · Hirikateyajji calls a meeting", "The meeting", ["jagtikatte-night"], [
    banner("p", "Part 4 · Hirikateyajji calls a meeting", "Grandmother to the tales", y=120, color=GREEN),
    ch("ajji", "hirikateyajji", 330, 352, 330, show=True),
    card("h1", "Hirikateyajji", "Grandmother to the tales, at the last step of her life", 900, 100, 460, GREEN),
   ] + [tale(f"h{i + 2}", n, 760 + (i % 2) * 260, 230 + 60 * (i // 2), c, 20) for i, (n, c) in enumerate([
        ("tale of the hut", BROWN), ("tale of the coloured mat", BLUE), ("tale of the full night", NAVY), ("Kuntasenniga's tale", PURPLE),
        ("tales of animals", GREEN), ("tales of birds", TEAL)])], [
    B("Part four. Hirikateyajji, the grandmother of all the tales, was at the last step of her life. She was very troubled by these times. Her name tells us who she is. Hiri means elder, kathe means tale, and ajji means grandmother. So Hirikateyajji is the elder grandmother of tales.",
      "Hiri = elder · kathe = tale · ajji = grandmother: the elder grandmother of tales", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "h1", "pop")),
    B("So she sent a message to all the tales, calling them to a meeting.", "She called all the tales to a meeting.", ("kb", 330, 320, 1.12, 2.5), ("pulse", "ajji")),
    B("The tale that had never seen daylight and sat in a hut, the tale that sat on a coloured mat, the tale of the full night, Kuntasenniga's tale,",
      "The tale of the hut, of the mat, of the full night, Kuntasenniga's tale…", ("out", "h1"), ("kb", 640, 282, 1.0, 2), ("in", "h2", "pop"), ("in", "h3", "pop"), ("in", "h4", "pop"), ("in", "h5", "pop")),
    B("the tales of animals, of birds, of humans and of every living thing: all of them left their homes and came out.",
      "…tales of animals, birds, humans: all came out.", ("in", "h6", "pop"), ("in", "h7", "pop")),
   ]),
 S("The Puranapunya tales", "The meeting", ["brahmin-house"], [
    tale("u1", "Puranapunya tales", 640, 140, GOLD, 30),
    ch("pp", "puranapunya", 640, 300, 190),
    card("u2", "Afraid of pollution", "They feared being touched by the tales of lower castes", 330, 300, 420, RED),
    card("u3", "\"We'll be written anyway\"", "\"There are so many to write us. Why must we join the others?\"", 950, 300, 420, BLUE),
    card("u4", "Then they decided to go", "In white dhotis, with a nama on the forehead, keeping their distance and touching no one", 640, 470, 680, GOLD),
   ], [
    B("The Brahmanical Puranapunya tales wondered whether they should join the others. Brahmanical means belonging to the Brahmins, the highest caste in the old caste system. Puranapunya tales are the holy tales of the old religious books.", "Brahmanical = of the Brahmins, the highest caste · Puranapunya = holy tales of the old books", ("in", "u1", "drop"), ("in", "pp", "pop")),
    B("They were afraid of entering the homes of lower-caste tales and being touched by them. They feared they would be polluted. Where would they go to clean themselves if others touched them? Polluted means made unclean. This is untouchability: the false belief that touching a lower-caste person makes you impure. The writer is showing how caste lives on, even among tales.",
      "Polluted = made unclean · this is untouchability, the evil of the caste system", ("in", "u2", "left")),
    B("They kept telling themselves: we will be written anyway, there are so many people to write us down. Why must we join the other tales?",
      "\"We'll be written anyway. Why join the others?\"", ("in", "u3", "right")),
    B("But when they saw that tales from every caste were going, they decided to go too. They planned to wear white dhotis and draw a nama on their foreheads. We will keep our distance and touch no one, they said. Let's go and see what happens. A dhoti, which the book calls dhotra, is the white cloth men wear round the waist, and a nama is the holy mark on the forehead. They dressed to show they were holy and apart from the others.",
      "Dhotra = dhoti · nama = holy mark on the forehead: dressed to stay apart", ("in", "u4", "up"), ("kb", 640, 380, 1.08, 3)),
   ]),
 S("\"The fort of tales must grow\"", "The meeting", ["jagtikatte-night"], [
    ch("ajji", "hirikateyajji", 330, 352, 330, show=True),
    card("g1", "The Jagtikatte", "the platform round the peepal tree at the heart of the village", 900, 100, 460, BROWN),
    card("g2", "Her tale is ending", "Great tales once lasted a decade or a generation; hers would last hardly a year", 900, 100, 460, RED),
    quote("g3", "The fort of tales must grow.", 900, 320, 520, by="Hirikateyajji", color=GREEN),
    tale("g4", "Three Night Tale", 900, 470, BLUE, 26),
   ], [
    B("It was a strange night, silent and calm. All the tales began to gather around the Jagtikatte, the platform round the peepal tree at the heart of the village. Hirikateyajji had worked hard for this.",
      "The tales gathered at the Jagtikatte, under the peepal tree.", ("in", "g1", "drop")),
    B("She was a tale that would not end even in a year, and her tale was very important to the village. In the old days, the great tales would not end even in a decade or a generation. But now, Hirikateyajji's tale would last hardly a year.",
      "Hirikateyajji's tale would last hardly a year.", ("out", "g1"), ("in", "g2", "pop")),
    B("Her great worry was this: my tale is ending. If my clan does not grow, will this world survive? I have caused the end of this world, so I must find a solution. The fort of tales must grow.",
      "\"The fort of tales must grow.\"", ("kb", 330, 330, 1.12, 2), ("in", "g3", "zoom")),
    B("She gave the job of spreading the word to a short tale, one that would end in less than a week: the Three Night Tale.", "She gave the job to the Three Night Tale.",
      ("kb", 640, 282, 1.0, 2), ("in", "g4", "pop")),
   ]),
 S("The Three Night Tale", "The meeting", ["tales-map", "jagtikatte-night"], [
    ch("x1", "three-night-tale", 300, 330, 200),
    quote("x2", "Let people say what they want.", 900, 110, 520, by="the Three Night Tale", color=BLUE),
    label("x3", "\"This is how it is.\"", 900, 260, 30, bgc="rgba(31,59,99,.92)"),
    card("x4", "The weak tales woke up", "Tales that had forgotten how to speak, see or walk all felt new energy", 900, 400, 480, GREEN),
    tale("x5", "Puranapunya tales", 900, 140, GOLD, 26),
    quote("x6", "Why don't you just leave? We keep giving birth to new tales!", 760, 330, 680, by="the Puranapunya tales", color=GOLD),
    card("x7", "The Jagtikatte", "became as busy as a village", 640, 470, 460, BROWN),
   ], [
    B("The Three Night Tale also knew that the age of tales would end in their lifetime. It decided: let people say what they want.",
      "\"Let people say what they want.\"", ("in", "x1", "pop"), ("in", "x2", "right")),
    B("Without listening to anyone, it went to every house and told them how things stood: This is how it is.",
      "It told every house: \"This is how it is.\"", ("in", "x3", "pop"), ("move", "x1", 1000, 330, 4)),
    B("The tales that had forgotten how to speak, the tales that could not see, and the tales that could not walk, all felt full of new energy.",
      "Tales that could not speak, see or walk felt new energy.", ("out", "x2"), ("out", "x3"), ("in", "x4", "up")),
    B("It took the Three Night Tale a couple of days to decide whether to invite the Puranapunya tales. At last, when everyone was asleep, it stood at their door and told them: This is how it is.",
      "Then it went to the Puranapunya tales too.", ("out", "x4"), ("move", "x1", 640, 330, 2), ("in", "x5", "drop")),
    B("Disturbed by the surprise visit, they said: Aiyo! Why don't you just leave? Have you got nothing else to do? We're continually birthing new tales. Even if they might be illegitimate children, we're constantly adding new members to our family. Illegitimate children are children born outside marriage. Here it is a joke: new tales made up from old ones are like children born outside marriage. Aiyo is a Kannada cry, like: oh no!",
      "Illegitimate children = children born outside marriage (new made-up tales)", ("in", "x6", "zoom")),
    B("They sent it away in a hurry, but in their hearts they were not happy with themselves. The Three Night Tale came back relieved that every street had been told. Tales came from every lane, hoping to survive, and the Jagtikatte became as busy as a village.",
      "Tales came from every lane; the Jagtikatte became busy as a village.", ("out", "x6"), ("out", "x5"), ("bg", 1, 2), ("in", "x7", "up")),
   ]),
 recap("Part 4 in pictures", "The meeting", ["tree-night"], [
    ("open-mouth-storyteller", "Hirikateyajji", "Hirikateyajji, grandmother of tales, called all the tales to a meeting.", "Hirikateyajji calls a meeting."),
    ("closed-door", "Puranapunya", "The Puranapunya tales feared pollution, but came, keeping their distance.", "The Puranapunya tales keep their distance."),
    ("fort-of-tales", "Must grow", "The fort of tales must grow, said Hirikateyajji.", "\"The fort of tales must grow.\""),
    ("footprints-path", "Three Night Tale", "The Three Night Tale carried the message to every house: this is how it is.", "The Three Night Tale spreads the word."),
   ], "Part four, in four pictures.", "Hirikateyajji, Puranapunya, must grow, Three Night Tale.", "Ajji → Puranapunya → Must grow → Three Night Tale."),
 # ------------------------------------------------------------------------------------------ 5 the attack
 S("The past · Part 5 · Seena and Vimli", "The attack", ["village", "kirubunkal-rock"], [
    banner("p", "Part 5 · What happened that night", "Seena, Vimli and Chandranna", y=120, color=RED),
    ch("seena", "seena-vimli", 400, 352, 330, show=True),
    ch("chand", "chandranna", 1450, 352, 330, show=True, flip=True),
    ch("drag", "chandranna-angry", 880, 352, 330),
    ch("sb", "seena-beaten", 400, 470, 120),
    card("v1", "Vimli", "Chandranna's young daughter; she and Seena fell in love", 900, 100, 440, PURPLE),
    card("v2", "Meeting at Kirubunkal", "They met secretly outside the village, away from prying eyes", 900, 100, 460, PURPLE),
    card("v3", "Chandranna caught them", "He shouted at them; Vimli, shivering, begged him to forgive them", 640, 95, 560, RED),
    quote("v4", "I won't let you get away with this.", 760, 470, 600, by="Chandranna", color=RED),
   ], [
    B("Part five. Now the story goes back to what really happened. Mudli was the most handsome man in the village, and his son was Seena. As Seena grew into a young man, he wanted to prove himself a man.",
      "Part 5: Seena was growing into a young man.", ("in", "p", "drop")),
    B("Then he found Vimli, Chandranna's daughter. She had just attained puberty and had begun experiencing strange desires in her dreams. They felt attracted to each other. Vimli felt Seena was her sweetheart, and Seena felt the same. Attained puberty means her body had just become a woman's body; she had started her periods. Strange desires in her dreams means sexual feelings.",
      "Attained puberty = became a young woman · strange desires = sexual feelings", ("out", "p"), ("in", "v1", "pop")),
    B("They started meeting at Kirubunkal, outside the village, chit-chatting and exploring each other's bodies, away from the prying eyes of the villagers. Staying apart for even a minute felt like hell. Exploring each other's bodies means touching each other's bodies in a sexual way.",
      "They met secretly at Kirubunkal.", ("out", "v1"), ("in", "v2", "pop"), ("bg", 1, 2.5)),
    B("But how long could this go on unnoticed? Vimli's father, Chandranna, noticed something strange in her behaviour. He followed her, and saw Vimli and Seena flirting.",
      "Chandranna followed Vimli and saw them together.", ("out", "v2"), ("walk", "chand", 900, 352, 2.5)),
    B("He screamed at them. Vimli was shivering with fear, and begged him to forgive them.", "He screamed; Vimli begged for forgiveness.", ("in", "v3", "drop"), ("shake", "chand")),
    B("Chandranna beat Seena almost to death. I won't let you get away with this, he said, and he dragged Vimli away.",
      "He beat Seena almost to death and dragged Vimli away.", ("out", "v3"), ("out", "seena"), ("out", "chand"), ("in", "drag", "fade"), ("in", "sb", "fade"), ("in", "v4", "up"), ("shake", "sb")),
   ]),
 S("The past · Mudli finds his son", "The attack", ["kirubunkal-rock", "eeri-hut-night"], [
    ch("seena", "seena-beaten", 400, 470, 120, show=True),
    ch("mudli", "mudli", -300, 352, 330, show=True),
    ch("carry", "mudli-carries-seena", 560, 352, 330),
    card("m1", "Like a dead tree", "Bleeding and numb with pain, Seena lay on the ground", 900, 100, 440, RED),
    card("m2", "Mudli wakes", "Seena's place on the mat was empty", 900, 100, 400, GREEN),
    card("m3", "At Kirubunkal", "Seena, unconscious, bleeding from the mouth. Mudli carried him home", 900, 100, 480, GREEN),
    ch("eeri", "eeri-shocked", 1450, 352, 330, show=True, flip=True),
    card("m4", "Eeri cares for him", "Water, a herbal medicine, his wounds dressed", 900, 100, 440, PURPLE),
    quote("m5", "Ki… ra… bun… kal.", 640, 470, 460, by="Seena, after an hour", color=RED),
   ], [
    B("In that dark night, nobody saw what became of Seena. He was bleeding and numb with pain. He felt his life was draining out of him, and he lay on the ground like a dead tree.",
      "Seena lay bleeding on the ground, like a dead tree.", ("in", "m1", "pop"), ("kb", 380, 360, 1.15, 3)),
    B("At home, like every night, Mudli went out to urinate and came back to lie down on his mat. But Seena, who had slept beside him, was not there.",
      "Mudli woke and found Seena missing.", ("out", "m1"), ("kb", 640, 282, 1.0, 1.5), ("in", "m2", "pop")),
    B("Where could he have gone? Did he go outside to defecate? Mudli waited a long time, then went out to search for him. He walked past the Jagtikatte and out of the village to Kirubunkal.",
      "He searched and went out to Kirubunkal.", ("walk", "mudli", 640, 352, 3)),
    B("There he found his son, unconscious. Blood and spittle poured from his mouth; spittle means spit. Mudli gently picked him up and carried him back to the hut.",
      "He found Seena unconscious and carried him home.", ("out", "m2"), ("in", "m3", "pop"), ("out", "seena"), ("out", "mudli"), ("in", "carry", "fade"), ("bg", 1, 2)),
    B("At home, Eeri was chewing betel nut, wondering where her husband and son had gone. She was shocked to see her son like this: What happened to him? Oh my god!",
      "Eeri was shocked: \"What happened to him?\"", ("out", "m3"), ("walk", "eeri", 900, 352, 2)),
    B("She gave him water, prepared a herbal medicine, and dressed his wounds. When he could breathe again, Mudli asked: What happened to you, son? Why were you lying there?",
      "She gave him water and medicine and dressed his wounds.", ("in", "m4", "pop")),
    B("It took Seena an hour to say just one word: Ki, ra, bun, kal.", "After an hour Seena said: \"Ki… ra… bun… kal.\"", ("out", "m4"), ("in", "m5", "zoom")),
   ]),
 S("The past · The attack on Mudli", "The attack", ["kirubunkal-rock"], [
    ch("mudli", "mudli", 500, 352, 330, show=True),
    ch("hm", "henchmen", 330, 352, 300),
    ch("mb", "mudli-beaten", 500, 450, 200),
    card("k1", "Mudli goes to Kirubunkal", "Only holes in the ground, where a channel had worn away the soil", 900, 100, 460, BROWN),
    quote("k2", "Look at him, he's there, he's there!", 900, 110, 520, by="voices in the dark", color=RED),
    card("k3", "Five or six men", "beat him almost to death. He heard Chandranna's voice", 900, 100, 440, RED),
    label("k4", "He wanted to ask \"Why?\", but the word stayed in his mouth", 640, 470, 24, bgc="rgba(192,57,43,.92)"),
   ], [
    B("Mudli angrily snapped the towel on his shoulder and decided to go at once and find out what had happened.",
      "Mudli went at once to find out what had happened.", ("walk", "mudli", 640, 352, 2)),
    B("He came to Kirubunkal, but could find nothing. There were only some holes in the ground, where a water channel had worn away the soil. He could not understand why his son had been lying there.",
      "At Kirubunkal he found only holes in the ground.", ("in", "k1", "pop"), ("kb", 640, 330, 1.12, 3)),
    B("Soon some people far away were heard shouting: Look at him, he's there, he's there! Who's that? shouted Mudli.",
      "\"He's there!\" \"Who's that?\"", ("out", "k1"), ("in", "k2", "pop"), ("face", "mudli", -1)),
    B("Then five or six men came towards Mudli and beat him almost to death. He heard Chandranna's voice. He wanted to ask him why, but the words stayed in his mouth.",
      "Five or six men beat him; he heard Chandranna's voice.", ("out", "k2"), ("in", "hm", "fade"), ("in", "k3", "drop"), ("shake", "mudli"), ("in", "k4", "up")),
    B("They had beaten him so badly that he could hardly speak or move, and he lay down right there. The men said: Beat him so much that he won't smell anything foul. Their voices crossed Kirubunkal and reached the Jagtikatte. Remember the new-moon night in part two, when Mudli walked towards a strange sound and was found dead outside Chandranna's farm? This is that same night, now told in full. But later the book also says Mudli died during the sickness. The story leaves it unclear on purpose: in this village, tales and truth are mixed.",
      "This is the same new-moon night as Part 2, now told in full.", ("out", "k3"), ("out", "k4"), ("out", "hm"), ("out", "mudli"), ("in", "mb", "fade"), ("tint", "rgba(80,0,0,.35)", 2), ("kb", 640, 282, 1.0, 2)),
   ]),
 recap("Part 5 in pictures", "The attack", ["kirubunkal-rock"], [
    ("broken-heart", "Vimli", "Seena and Vimli fell in love and met at Kirubunkal.", "Seena and Vimli."),
    ("money-bag", "Chandranna", "Chandranna, her rich father, beat Seena almost to death.", "Chandranna beats Seena."),
    ("lantern", "Mudli searches", "Mudli found his son and carried him home. Seena whispered: Kirubunkal.", "Mudli carries Seena home."),
    ("thief-hand", "The attack", "Mudli went back, and Chandranna's men beat him there.", "Chandranna's men attack Mudli."),
   ], "Part five, in four pictures.", "Vimli, Chandranna, Mudli searches, the attack.", "Vimli → Chandranna → Search → Attack."),
 # ------------------------------------------------------------------------------------------ 6 the tales' plan
 S("Part 6 · Hirikateyajji speaks", "The plan", ["jagtikatte-night"], [
    banner("p", "Part 6 · The tales make a plan", "", y=120, color=GREEN),
    ch("ajji", "hirikateyajji", 330, 352, 330, show=True),
    card("j1", "Happy to meet", "The tales hugged and greeted each other after so long", 900, 100, 460, GREEN),
    card("j2", "Dawn is coming", "\"Let's talk and find a way before people wake up.\"", 900, 100, 460, BROWN),
    quote("j3", "If we create tales, this land, this air, these trees will all be happy and healthy.", 860, 300, 620, by="Hirikateyajji", color=GREEN),
    card("j4", "No one to listen", "\"We are here to tell tales, but there are no people to listen. How long can we live like this?\"", 860, 470, 600, RED),
   ], [
    B("Part six. Back at the Jagtikatte, the tales had not met each other for a long time. They were very happy. They touched and hugged each other and exchanged greetings.",
      "Part 6: the tales were happy to meet again.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "j1", "pop")),
    B("Hirikateyajji said: soon it will be dawn, and people will start their morning work. Then we cannot do what we came for. So let's talk and find a way.",
      "\"Dawn is coming. Let's talk and find a way.\"", ("out", "j1"), ("in", "j2", "pop"), ("kb", 330, 330, 1.12, 2)),
    B("Listen, tales, she said. We have not met for so long that we hardly remember our own faces. We still have life in us, and our clan must grow.",
      "\"We still have life in us; our clan must grow.\"", ("kb", 640, 282, 1.0, 2)),
    B("Where does this land get its life from? If we create tales, this land, this air, these trees and plants will all be happy and healthy. But they are all coming to an end.",
      "\"Tales give life to the land, the air and the trees.\"", ("out", "j2"), ("in", "j3", "right")),
    B("There are no people to tell tales any more. We are here to tell them, but there is no one to listen. What will become of the gift our ancestors gave us? How long can we live like this? Then she gasped for breath and fell silent.",
      "\"There is no one to listen. How long can we live like this?\"", ("in", "j4", "up")),
   ]),
 S("Puranapunya's complaint", "The plan", ["jagtikatte-night"], [
    tale("c1", "Puranapunya", 300, 150, GOLD, 28),
    card("c2", "Lies have replaced truth", "\"We no longer know which tales are true and which are made up\"", 820, 140, 520, RED),
    card("c3", "TV is full of lying tales", "\"Tales should carry no deception. Millions of lives depend on them\"", 820, 310, 520, BLUE),
    quote("c4", "Today, one man can't tolerate the tale of another.", 640, 470, 680, color=GOLD),
   ], [
    B("Hirikateyajji's words made the tales see their whole life pass before their eyes. Then Puranapunya, who had been quiet so far, began to speak.",
      "Then Puranapunya spoke.", ("in", "c1", "pop")),
    B("You are finished, it said. No one is left to listen to your tales, tell them or create them. That we believe. But we have a different worry. Lies have spread, and the truth is lost. We no longer know which tales are true and which are made up.",
      "\"Lies have spread and the truth is lost.\"", ("in", "c2", "right")),
    B("Each tale has been turned into a hundred new ones, and TV is full of tales made of lies. We were told that tales must have no deception, because millions of lives depend on them.",
      "\"TV is full of lying tales.\"", ("in", "c3", "right")),
    B("But today, one man cannot tolerate the tale of another. We are tired of hearing false tales. Where will this end?",
      "\"One man can't tolerate another's tale. Where will this end?\"", ("in", "c4", "up"), ("kb", 640, 400, 1.08, 3)),
   ]),
 S("\"We'll run the lives of men\"", "The plan", ["jagtikatte-night"], [
    ch("ajji", "hirikateyajji", 330, 352, 330, show=True),
    card("d1", "A man walks past", "The tales panicked, but he did not look at the Jagtikatte", 900, 100, 460, NAVY),
    tale("d2", "Three Night Tale", 900, 240, BLUE, 26),
    quote("d3", "From now on, we'll run the lives of men. We'll make tales about these men.", 860, 380, 640, by="the Three Night Tale", color=BLUE),
    quote("d4", "Look, this will create a further problem.", 640, 110, 600, by="Hirikateyajji", color=GREEN),
   ], [
    B("There was a commotion as the tales discussed these words. It was almost the time when the stone and the water melted: a village way of saying the very end of the night, just before dawn. The tales told Hirikateyajji: you are the oldest among us, our ancestor. Tell us what to do.",
      "The tales asked Hirikateyajji to show them the way.", ("pulse", "ajji")),
    B("Just then, they saw a man walking towards them, and they panicked. But the man did not even look at the Jagtikatte. He walked straight past.",
      "A man walked past; the tales panicked.", ("in", "d1", "drop")),
    B("The Three Night Tale said: Look, brothers. Until now, men gave life to tales. From now on, we will run the lives of men. We will make tales about these men, and show them what we can do. Only then will men come back to the straight path.",
      "\"From now on, we'll run the lives of men.\"", ("out", "d1"), ("in", "d2", "pop"), ("in", "d3", "up")),
    B("The whole group agreed. Hirikateyajji warned: Look, this will create a further problem. But what was to happen, would happen.",
      "Hirikateyajji warned: \"This will create a further problem.\"", ("out", "d2"), ("out", "d3"), ("in", "d4", "zoom"), ("kb", 330, 330, 1.12, 2.5)),
   ]),
 recap("Part 6 in pictures", "The plan", ["tree-night"], [
    ("open-mouth-storyteller", "No listeners", "Hirikateyajji: tales give life to the land, but no one is left to listen.", "No one left to listen."),
    ("pile-of-papers", "Lies", "Puranapunya: lies have replaced truth, and TV is full of lying tales.", "Lies have replaced truth."),
    ("megaphone-shout", "Run men's lives", "The Three Night Tale: from now on, we will run the lives of men.", "\"We'll run the lives of men.\""),
   ], "Part six, in three pictures.", "No listeners, lies, run men's lives.", "No listeners → Lies → Run men's lives."),
 # ------------------------------------------------------------------------------------------ 7 sickness, death, Seena's marriage
 S("Part 7 · A sickness spreads", "Rumours", ["village-sickness"], [
    banner("p", "Part 7 · Mudli's death", "A sickness, and a cover-up", y=120, color=RED),
    card("z1", "People dropped like dry leaves", "TV showed speeding ambulances and sudden deaths; a cough or a touch spread the disease", 640, 100, 680, RED),
    card("z2", "No cure", "Anyone who ran was shut in a closed room; the whole village shook with fear", 640, 100, 600, RED),
    ic("z3", "gravestone", 640, 330, 140),
    label("z4", "Mudli died within fifteen days: of the sickness, or something else? No one knew.", 640, 450, 24, bgc="rgba(192,57,43,.92)"),
   ], [
    B("Part seven. Around this time, nobody knew why, people began to drop to the ground like dry leaves. TV constantly showed speeding ambulances and sudden deaths.",
      "Part 7: people began dropping like dry leaves.", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "z1", "pop")),
    B("Anyone who coughed, or even touched someone, could spread the disease. There was no cure. Anyone who tried to run away was caught and shut in a closed room. The whole village shook with fear. If anyone coughed or even looked unwell, they were sequestered, which means kept apart and locked away. This sounds like the Covid-19 lockdown of 2020. The note in our textbook calls it a modern event, a widespread deadly disease.",
      "Sequestered = kept apart, locked away · this sounds like the Covid-19 lockdown", ("out", "z1"), ("in", "z2", "pop")),
    B("In this time, within fifteen days, Mudli died. Whether he died of the sickness or of something else, nobody knew. But he was no more.",
      "Within fifteen days, Mudli died. No one knew the real cause.", ("out", "z2"), ("in", "z3", "pop"), ("in", "z4", "up"), ("kb", 640, 380, 1.1, 3)),
   ]),
 S("Eeri waits", "Rumours", ["eeri-hut"], [
    ch("eeri", "eeri-waiting", 380, 352, 330, show=True),
    card("y1", "\"Apply for compensation\"", "The villagers said the government would pay her for her husband's death", 900, 100, 460, BLUE),
    quote("y2", "Mudli gave me Seena. Please show me a way to help him settle down in life.", 860, 280, 600, by="Eeri", color=PURPLE),
    card("y3", "It never came", "The compensation that would come today or tomorrow never came; years passed in waiting", 860, 460, 560, RED),
   ], [
    B("The villagers told Eeri that now her husband was dead, the government would compensate her. They told her to apply.",
      "The villagers told Eeri to apply for compensation.", ("in", "y1", "drop")),
    B("Eeri said: Mudli gave me Seena. Please show me a way to help him settle down in life. That will free me from my responsibility.",
      "\"Help Seena settle down in life.\"", ("in", "y2", "right"), ("kb", 380, 330, 1.12, 2.5)),
    B("But the compensation that was coming today or tomorrow never came. The years passed in waiting. She was worn out by bringing up Seena. Seena was the only memory she had of Mudli.",
      "The money never came. Seena was her only memory of Mudli.", ("in", "y3", "up"), ("kb", 640, 282, 1.0, 2)),
   ]),
 S("The secret burial", "Rumours", ["burial-excavator"], [
    card("bb1", "Sahukar Chandranna", "the village chief, said Mudli died of the sickness", 900, 100, 460, RED),
    card("bb2", "Wounds hidden", "Mudli was wrapped in five or six sarees", 900, 260, 400, BROWN),
    card("bb3", "A deep pit", "dug by an excavator, as deep as two men are tall; he was dropped in and covered with mud", 900, 420, 460, BROWN),
    ic("bb4", "gravestone", 640, 300, 110),
   ], [
    B("Mudli had died mysteriously. Sahukar Chandranna, the village chief, made it sound as if Mudli had the disease. He pretended that the sickness that had hit the whole nation was the reason for Mudli's death. Sahukar means a rich man, a moneylender.",
      "Chandranna said Mudli died of the sickness.", ("in", "bb1", "drop"), ("kb", 300, 400, 1.12, 2.5)),
    B("Mudli's body was wrapped in five or six sarees, and his wounds were covered up.", "His body was wrapped and his wounds hidden.", ("kb", 640, 282, 1.0, 2), ("in", "bb2", "pop")),
    B("An excavator dug a pit as deep as the height of two men. Mudli was dropped into it and covered with mud. Seena, lost in his own thoughts, was made to perform the last rites.",
      "Buried deep by an excavator; Seena did the last rites.", ("in", "bb3", "pop"), ("in", "bb4", "pop")),
   ]),
 S("Now · Seena after Mudli", "Rumours", ["eeri-hut-night", "eeri-hut"], [
    ch("seena", "seena-lost", 380, 352, 330, show=True),
    ch("sh", "shalini-seena", 400, 352, 330),
    ic("ph", "mobile-phone", 700, 280, 130),
    card("aa1", "A mobile from Eeri", "A fatherless boy: she gave him whatever he wanted", 950, 100, 440, PURPLE),
    card("aa2", "Married to Shalini", "a girl from the nearby village; he loved his phone more than her", 950, 100, 460, BLUE),
    card("aa3", "An adult like a child", "He told the entire village about Shalini's body and their nightly activities; the village was titillated", 950, 300, 460, RED),
   ], [
    B("Thinking he was a fatherless child, Eeri brought Seena up with great love. Mudli's death had changed Seena's behaviour. His happiness was all that mattered to her, so she gave him whatever he wanted.",
      "Eeri gave fatherless Seena whatever he wanted.", ("in", "aa1", "drop")),
    B("Seena wanted a mobile, so Eeri bought him one. He watched girls on it all day long. He lay awake at night under the cover of his blanket, watching pornographic material and touching himself, waking up clammy after his wet dreams. Sometimes he seemed completely lost in his thoughts. Pornographic material means sex videos. Touching himself means masturbation, pleasing his own body. Wet dreams means sexual dreams in sleep that wet his clothes. Clammy means sticky and wet.",
      "Pornographic = sex videos · touching himself = masturbation · wet dreams = sexual dreams", ("in", "ph", "pop"), ("kb", 500, 300, 1.12, 2.5)),
    B("He was always laughing, lost in his mobile. Eeri felt he could not stay like this, so she found Shalini in a nearby village and got him married. But Seena loved his phone even more than Shalini.",
      "Eeri married him to Shalini; he loved his phone more.", ("out", "aa1"), ("out", "seena"), ("out", "ph"), ("bg", 1, 1.5), ("in", "sh", "fade"), ("in", "aa2", "pop"), ("kb", 640, 282, 1.0, 2)),
    B("If someone gave him a meal, he ate it. If not, he stayed lost in his phone all day. He remembered nothing of his wounds or of what had happened to him. An adult had become like a child, like a child who still played with toys being expected to perform marital duties. Whatever he did with Shalini, he told the entire village, telling them about Shalini's body and their nightly activities. The entire village was titillated by this. Marital duties here means sex between husband and wife. Nightly activities means what they did in bed at night. Titillated means sexually excited and curious.",
      "Marital duties, nightly activities = sex life · titillated = sexually excited", ("in", "aa3", "up"), ("pulse", "sh")),
   ]),
 # ------------------------------------------------------------------------------------------ 8 the rumours
 S("Part 8 · Tales turn into rumours", "Rumours", ["tales-map"], [
    banner("p", "Part 8 · The tales turn into rumours", "", y=120, color=PURPLE),
    card("rr1", "Sensational, not instructive", "Male-female affairs, clashes between religions and communities", 640, 110, 600, RED),
    label("rr2", "The tales no longer cared what happened to people", 640, 260, 24, bgc="rgba(31,59,99,.92)"),
    quote("rr3", "A barren land, without stories, was soaked with rain by the death of Mudli.", 640, 420, 760, color=PURPLE),
   ], [
    B("Part eight. The tales, who had lost all their happiness, began to understand the human world. Now we know what the world is like, they said. We will make tales that mirror it.",
      "Part 8: the tales decided to mirror the human world.", ("in", "p", "drop")),
    B("People did not want tales that teach. So they were given sensational tales instead: tales about male-female affairs, and the clash between religions and communities.",
      "Sensational tales: male-female affairs, clashes between communities.", ("out", "p"), ("in", "rr1", "pop")),
    B("When such tales spread, what would happen to the feelings of the soul? The tales did not care what happened to people. They made tales as they liked, and spread them.",
      "The tales did not care what happened to people.", ("in", "rr2", "up")),
    B("Mudli's death laid the ground for such tales. A barren land, without stories, was suddenly soaked with rain, and many tales were born on it.",
      "Mudli's death made the barren land fertile for tales.", ("in", "rr3", "up"), ("kb", 640, 330, 1.1, 3)),
   ], drift=[1.0, 1.08, -20, 0]),
 S("Three rumours about Mudli", "Rumours", ["village-gossip"], [
    tale("o1", "Rumour 1", 220, 120, RED, 26),
    card("o2", "Chandranna did it", "A love affair between Chandranna's wife and Mudli; Chandranna and his men waited on the new-moon night and beat him to death", 700, 120, 700, RED),
    tale("o3", "Rumour 2", 220, 290, PURPLE, 26),
    card("o4", "No: it was about Vimli", "\"Mudli showed her the ways of the amorous world\"; her menstrual cycle was disrupted, so her father waited to kill him", 700, 290, 700, PURPLE),
    tale("o5", "Rumour 3", 220, 460, BLUE, 26),
    card("o6", "No: Chandranna and Eeri", "Mudli caught Chandranna with Eeri and fought him. \"Look at Seena, he looks as dark as Chandranna!\"", 700, 460, 700, BLUE),
   ], [
    B("One tale said: Mudli's body was lying at Chandranna's farm, so Chandranna must have killed him. It said Chandranna's wife had been having an affair with Mudli for quite a while, so Chandranna gathered his men, waited for Mudli on the new-moon night, and beat him to death.",
      "Rumour 1: Chandranna killed him over an affair with his wife.", ("in", "o1", "pop"), ("in", "o2", "right")),
    B("Yes, possibly, said another. Mudli was always at Chandranna's house, behaving as if he owned it. It's good that this happened to him.",
      "\"Mudli behaved as if he owned Chandranna's house.\"", ("pulse", "o2")),
    B("Another said: No, no, it wasn't like that. Chandranna's daughter Vimli had recently reached puberty. Mudli showed her the ways of the amorous world. Due to this, Vimli's menstrual cycle was disrupted. Chandranna, dismayed, asked Vimli who could have done this, and then waited in the night to kill Mudli. In simple words: the rumour says Mudli had sex with young Vimli. Her menstrual cycle was disrupted means her periods stopped, so people suspected she was pregnant. The book does not say this is true. It is only a rumour.",
      "Amorous world = love and sex · periods stopped = people suspected pregnancy (a rumour)", ("in", "o3", "pop"), ("in", "o4", "right")),
    B("A third said: Aiyo, you don't know the true tale! Chandranna had an affair with Mudli's wife, Eeri. Mudli followed him on a new-moon night, fought him, and died. Look at Mudli's son Seena: he looks as dark as Chandranna!",
      "Rumour 3: Chandranna and Eeri; \"Seena looks like Chandranna!\"", ("in", "o5", "pop"), ("in", "o6", "right")),
    B("And so Seena, who had looked like his father Mudli until then, now started to look like Chandranna to everyone. All the tales clapped their hands in surprise: why did this never occur to us?",
      "Suddenly Seena seemed to look like Chandranna.", ("shake", "o6"), ("kb", 700, 460, 1.08, 2.5)),
   ]),
 S("The village and the rumours", "Rumours", ["village-gossip"], [
    ch("eeri", "eeri-mother", 330, 352, 330, show=True),
    ch("vim", "vimli", 1130, 352, 300),
    card("g1", "Eeri is silenced", "The colourful tales reached Eeri, then Seena, and shut Eeri's mouth", 900, 100, 480, PURPLE),
    card("g2", "The men", "imagined themselves in Mudli's place and forgot the faces of their own wives", 900, 100, 480, RED),
    quote("g3", "If she sleeps with Sahukar Chandranna, would her private parts tear apart? It's her own wish.", 860, 210, 600, by="the women", color=GREEN),
    card("g4", "And Vimli?", "Where did she go? Is she even alive?", 640, 470, 460, PURPLE),
   ], [
    B("All these colourful tales travelled across the village. They reached Eeri, and then Seena. They shut Eeri's mouth. All humans wanted to satiate their internal desires; satiate means fully satisfy, and here the desires are sexual. The men of the village imagined Eeri as they pleased.",
      "Satiate their desires = fully satisfy their (sexual) wishes · men imagined Eeri as they pleased", ("in", "g1", "drop"), ("kb", 330, 330, 1.12, 2)),
    B("According to these tales, Chandranna's wife came over and slept with Mudli. Her daughter Vimli too was forced to sleep with Mudli. And Mudli's wife Eeri too had to sleep with Chandranna. Remember, these are rumours, not facts. Slept with means had sex with. Forced to sleep with means made to have sex against her will.",
      "Slept with = had sex with · forced = against her will (rumours, not facts)", ("out", "g1"), ("kb", 640, 282, 1.0, 2)),
    B("The men who heard these tales imagined themselves in Mudli's place, fantasizing and getting excited. They forgot the faces of their own wives. In their minds, only Chandranna's wife, Eeri and Vimli were to be seen. Fantasizing means imagining sexual scenes in their minds.",
      "The men imagined themselves in Mudli's place.", ("in", "g2", "pop")),
    B("The women saw it differently. This shouldn't have happened to Eeri, they said. They felt disturbed: If Eeri sleeps with Sahukar Chandranna, so be it. Why should these men care about it? Would her private parts tear apart? It's her own wish to do as she pleases. Private parts means the sexual parts of the body. In simple words, the women ask: if Eeri has sex with Chandranna, what harm does it do to these men? It is her own life.",
      "Private parts = sexual parts of the body · the women: it is Eeri's own life", ("out", "g2"), ("in", "g3", "pop")),
    B("And they worried about Vimli. Where did she go? Is she even alive and breathing? Have they stopped her breath?",
      "They worried: where is Vimli? Is she alive?", ("in", "g4", "up"), ("in", "vim", "fade")),
   ]),
 recap("Part 7 and 8 in pictures", "Rumours", ["village"], [
    ("gravestone", "Sickness", "A deadly sickness spread, and Mudli died within fifteen days.", "A sickness; Mudli dies."),
    ("money-bag", "Cover-up", "Chandranna blamed the sickness, hid the wounds and buried Mudli deep.", "Chandranna's cover-up."),
    ("mobile-phone", "Seena & Shalini", "Seena, lost in his phone, was married to Shalini, and forgot everything.", "Seena lost in his phone, married to Shalini."),
    ("megaphone-shout", "Three rumours", "Three rumours about Mudli's death silenced Eeri, and Vimli was never seen again.", "Three rumours; Eeri silenced."),
   ], "Parts seven and eight, in four pictures.", "Sickness, cover-up, Seena and Shalini, three rumours.", "Sickness → Cover-up → Seena → Rumours."),
 # ------------------------------------------------------------------------------------------ 9 Kirubunkal speaks
 S("Part 9 · Hirikateyajji goes to Kirubunkal", "Kirubunkal", ["kirubunkal-rock"], [
    banner("p", "Part 9 · Kirubunkal speaks", "", y=120, color=NAVY),
    ch("ajji", "hirikateyajji", -300, 352, 330, show=True),
    quote("k1", "Who the hell did I give this responsibility to? If it continues like this, we'll be fucked!", 860, 210, 620, by="Hirikateyajji", color=RED),
    card("k2", "Mother of tales", "\"You gave birth to magnificent tales. I too was born of you.\"", 900, 290, 460, GREEN),
    card("k3", "Good tales are weak now", "\"The village is overrun by bad tales. You alone can save this world.\"", 900, 450, 480, RED),
   ], [
    B("Part nine. Hirikateyajji was fed up with the tales that had been made up. She said: Who the hell did I give this responsibility to? On top of everything else, humans are careless people who behave like drunken monkeys. If it continues like this, we'll be fucked! Here, fucked means ruined. Kirubunkal must show us the way. Who the hell means: who on earth.",
      "Part 9: Hirikateyajji was angry: \"Kirubunkal must show us the way.\"", ("in", "p", "drop"), ("wait", 2.4), ("out", "p"), ("in", "k1", "pop")),
    B("She tied her pouch at her waist, took her walking stick, and walked up to Kirubunkal.", "With her pouch and stick, she walked to Kirubunkal.",
      ("out", "k1"), ("walk", "ajji", 400, 352, 3.5), ("kb", 640, 300, 1.08, 3)),
    B("She said: Kirubunkal, for generations you have been the mother of tales. What has happened to you, chief of the tales? You gave birth to magnificent tales. I too was born of you. Where has that love gone?",
      "\"You are the mother of tales. I too was born of you.\"", ("in", "k2", "right")),
    B("It is true we no longer have the imagination to make good tales. But that does not mean we should make evil ones. Now the village is overrun by bad tales, and the good, true tales have become weak. Those good tales mean life to us and to the whole world.",
      "\"The village is overrun by bad tales.\"", ("in", "k3", "right")),
    B("All these years we never came to you with bowed heads. Now we must beg you. I no longer have my old strength, and it is time for me to go. Now you, and you alone, can find a way to save this world.",
      "\"You alone can save this world.\"", ("pulse", "k3"), ("kb", 400, 330, 1.12, 2.5)),
   ]),
 S("Kirubunkal's sorrow", "Kirubunkal", ["kirubunkal-rock"], [
    quote("l1", "How are you, daughter? Once you left here, I never saw you again.", 640, 100, 700, by="Kirubunkal", color=NAVY),
    card("l2", "Alone", "Here since the village was born. The trees, animals and birds around me: where have they gone?", 330, 280, 460, BROWN),
    card("l3", "A heap of bodies", "Not just Mudli: many lives lost, buried in these streets. Green has turned blood red", 950, 280, 460, RED),
    ch("l4", "kirubunkal-face", 640, 300, 230),
    label("l5", "\"These humans are chopping us into bits.\"", 640, 470, 26, bgc="rgba(192,57,43,.92)"),
   ], [
    B("Hirikateyajji's words touched Kirubunkal's heart, and at last Kirubunkal spoke: How are you, daughter? Once you left here, I never saw you again. Only now have you come.",
      "Kirubunkal spoke: \"How are you, daughter?\"", ("in", "l4", "fade"), ("in", "l1", "pop")),
    B("I have been here since this village was born. The trees, plants, animals and birds that lived around me: where have they gone? There is no one to ask how I am. I'm so done with the people and the games they play. My ribs and bones will crumble to dust and be blown away.",
      "\"Where have the trees, animals and birds gone?\"", ("in", "l2", "left")),
    B("Not just Mudli, but a lot of people have lost their lives and become skin and bones. They are buried in these streets, and all that is left of them are their skeletons. Every morning I see one accident or another. I gave fresh air and rain. I'm now a heap of cadavers. Cadavers means dead bodies. What was green and fresh is now blood red.",
      "\"Many lives were lost here. Green has turned blood red.\"", ("in", "l3", "right"), ("tint", "rgba(80,0,0,.3)", 2.5)),
    B("Now, at last, you have come to ask me. Look at this village, it has become a godforsaken hellhole. These flesh-and-blood humans are chopping us into bits and throwing us away. Then Kirubunkal fell silent. Godforsaken hellhole means a terrible place, like hell, left even by God.",
      "\"These humans are chopping us into bits.\"", ("in", "l5", "up"), ("pulse", "l4")),
   ]),
 S("Unite, or fall apart", "Kirubunkal", ["kirubunkal-rock"], [
    quote("m1", "If people want the world to go on, they must unite and come together as one.", 640, 110, 760, by="Kirubunkal", color=GREEN),
    card("m2", "Like grains of salt", "If everyone thinks only of themselves, the world will fall apart", 330, 300, 440, RED),
    card("m3", "A dying world", "Lifeless air, dried-up water; everyone living in a world of their own", 950, 300, 440, NAVY),
    card("m4", "Hirikateyajji", "was deeply distressed by these words", 640, 470, 480, PURPLE),
   ], [
    B("After a while, Kirubunkal went on: If people want the world to go on, they must unite and come together as one.",
      "\"People must unite and come together as one.\"", ("in", "m1", "drop")),
    B("If each one becomes selfish and thinks only of themselves, the world will fall apart like grains of salt.", "\"Selfishness makes the world fall apart like grains of salt.\"", ("in", "m2", "left")),
    B("The air has become lifeless, the water bodies have dried up, and our breath no longer gives us strength. People have no ears for us. Everyone lives in a world of their own.",
      "\"Lifeless air, dried-up water; everyone in their own world.\"", ("in", "m3", "right")),
    B("Let us see what we can do, she said. We have to go forward with things as they are. No one knows when these bastards' lives will come to an end. If this were to pass, what will become of ours? And what will become of the humans? Hirikateyajji was deeply distressed by these words. These bastards is a curse word for these bad humans.",
      "Hirikateyajji was deeply distressed.", ("in", "m4", "up"), ("kb", 640, 330, 1.08, 3)),
   ]),
 S("The fall of Kirubunkal", "Kirubunkal", ["kirubunkal-rock", "kirubunkal-factories"], [
    ch("n1", "kirubunkal-face", 640, 290, 250),
    card("n2", "Once: the village's wall", "Clouds would not move, and even the sun would not enter the village, without Kirubunkal's permission", 640, 100, 720, GREEN),
    card("n3", "Now", "Buildings on buildings, factories, explosions: Kirubunkal melting, its chest full of holes, still fighting", 640, 460, 720, RED),
   ], [
    B("Kirubunkal had always been a wall standing against every danger for the village. It was the life and soul of the village. Every life found its way into its shade.",
      "Kirubunkal was the life and soul of the village.", ("in", "n1", "zoom"), ("in", "n2", "drop")),
    B("The rain, the wind and the sunlight all ran smoothly. The clouds would not move without Kirubunkal's consent. Even the sun needed Kirubunkal's permission to enter the village.",
      "Even the sun needed its permission to enter the village.", ("pulse", "n1"), ("kb", 640, 290, 1.1, 3)),
    B("But now buildings were built one on top of another, and factories covered them. Kirubunkal was melting and losing its power. Day by day, explosions made it collapse. Its chest was caving in and full of holes. Yet even today its only worry was the safety of the village, and it went on fighting.",
      "Buildings, factories, explosions: Kirubunkal is collapsing, but still fighting.", ("bg", 1, 2.5), ("in", "n3", "up"), ("shake", "n1"), ("tint", "rgba(40,30,20,.35)", 3)),
   ]),
 S("A village full of false stories", "Kirubunkal", ["tales-map"], [
    card("o1", "The tales live happily", "They had swallowed Mudli, Eeri, Chandranna and Vimli, and brought discord among the classes", 640, 100, 700, RED),
    card("o2", "Seena: unchanged · Eeri: still waiting", "for her son to become normal again", 330, 260, 460, PURPLE),
    card("o3", "Tales that kill", "In the name of love and honour, lower-caste people lost their lives; video clips of girls peeing were recorded and circulated", 950, 260, 460, RED),
   ] + [label(f"o{4 + i}", n, 260 + 190 * i, 440, 34, bgc="rgba(123,75,179,.95)") for i, n in enumerate(["1", "3", "30", "300", "3000…"])], [
    B("Meanwhile, the tales had swallowed Mudli, Eeri, Sahukar Chandranna and Vimli, and were living happily. They brought discord among the classes. Discord among the classes means fights between rich and poor, and between castes.",
      "Discord among the classes = fights between rich and poor, and between castes", ("in", "o1", "drop")),
    B("Seena was just as he had been, and the village went on with its daily life. Eeri was still waiting for Seena to become normal again.",
      "Seena unchanged; Eeri still waiting.", ("in", "o2", "left")),
    B("Tales, in the name of love and honour, had cost the lives of lower-caste people. This means honour killing: a family kills a young man, or a couple, because it thinks a love across caste or class brings shame on the family. Think of Chandranna, who could not bear his daughter loving Seena, the son of a common labourer. Video clips of girls peeing were being recorded and circulated, and the whole world had been dragged into watching such videos. People forgot food and water, and waited eagerly for such tales. Peeing means urinating. Secret videos of girls urinating were recorded and shared.",
      "Peeing = urinating: secret videos of girls were shared", ("in", "o3", "right")),
    B("The village, where once one tale was born in a day, now gave birth to three, then thirty, then three hundred, then three thousand, and kept growing,",
      "One tale a day became 3, 30, 300, 3000…", ("in", "o4", "pop"), ("in", "o5", "pop"), ("in", "o6", "pop"), ("in", "o7", "pop"), ("in", "o8", "pop"), ("kb", 640, 400, 1.1, 3)),
    B("becoming a village full of false stories. That is how the story ends.", "…a village full of false stories.", *[("pulse", f"o{4 + i}") for i in range(5)]),
   ], drift=[1.0, 1.08, -20, 0]),
 recap("Part 9 in pictures", "Kirubunkal", ["kirubunkal-rock"], [
    ("open-mouth-storyteller", "Ajji begs", "Hirikateyajji begged Kirubunkal, the mother of tales, to save the world.", "Hirikateyajji begs Kirubunkal."),
    ("banyan-tree", "Sorrow", "Kirubunkal spoke of the dead buried in its streets: green turned blood red.", "Kirubunkal's sorrow."),
    ("double-coins", "Unite", "People must unite, or the world falls apart like grains of salt.", "Unite, or fall apart like salt."),
    ("fort-of-tales", "False stories", "One tale became three thousand: a village full of false stories.", "A village full of false stories."),
   ], "Part nine, in four pictures.", "Ajji begs, sorrow, unite, false stories.", "Ajji begs → Sorrow → Unite → False stories."),
 # ------------------------------------------------------------------------------------------ the folktale and the exam
 S("Hard words from the book (1)", "Recap", ["tales-map"], [
    card("hw0", "perambulated", "walked around", 150, 200, 230, PURPLE),
    card("hw1", "multitude", "a great number", 395, 200, 230, BLUE),
    card("hw2", "dynasty", "a family line, generation after generation", 640, 200, 230, PURPLE),
    card("hw3", "skeptical", "doubtful", 885, 200, 230, BLUE),
    card("hw4", "desecration", "making something holy unclean", 1130, 200, 230, PURPLE),
    card("hw5", "apprised", "informed, told", 150, 430, 230, BLUE),
    card("hw6", "perturbed", "worried, disturbed", 395, 430, 230, PURPLE),
    card("hw7", "furore", "an uproar, a loud panic", 640, 430, 230, BLUE),
    card("hw8", "wherewithal", "the means, the strength", 885, 430, 230, PURPLE),
    card("hw9", "beseech", "beg", 1130, 430, 230, BLUE),
   ], [
    B("Now, the hard words from the book, with their simple meanings. perambulated: walked around. multitude: a great number. dynasty: a family line, generation after generation.",
      "perambulated · multitude · dynasty", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "hw0", "pop"), ("in", "hw1", "pop"), ("in", "hw2", "pop")),
    B("skeptical: doubtful. desecration: making something holy unclean. apprised: informed, told.",
      "skeptical · desecration · apprised", ("in", "hw3", "pop"), ("in", "hw4", "pop"), ("in", "hw5", "pop")),
    B("perturbed: worried, disturbed. furore: an uproar, a loud panic. wherewithal: the means, the strength. beseech: beg.",
      "perturbed · furore · wherewithal · beseech", ("in", "hw6", "pop"), ("in", "hw7", "pop"), ("in", "hw8", "pop"), ("in", "hw9", "pop")),
   ]),
 S("Hard words from the book (2)", "Recap", ["tales-map"], [
    card("hx0", "fecundity", "fertility, the power to produce", 150, 200, 230, PURPLE),
    card("hx1", "barren", "producing nothing", 395, 200, 230, BLUE),
    card("hx2", "sequestered", "kept apart, locked away", 640, 200, 230, PURPLE),
    card("hx3", "cadavers", "dead bodies", 885, 200, 230, BLUE),
    card("hx4", "satiate", "fully satisfy", 1130, 200, 230, PURPLE),
    card("hx5", "progenitor", "the one who gives birth; the ancestor", 150, 430, 230, BLUE),
    card("hx6", "chieftain", "leader, chief", 395, 430, 230, PURPLE),
    card("hx7", "pockmarked", "covered with small holes", 640, 430, 230, BLUE),
    card("hx8", "talisman", "a lucky charm", 885, 430, 230, PURPLE),
    card("hx9", "titillated", "sexually excited", 1130, 430, 230, BLUE),
   ], [
    B("More hard words. fecundity: fertility, the power to produce. barren: producing nothing. sequestered: kept apart, locked away.",
      "fecundity · barren · sequestered", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "hx0", "pop"), ("in", "hx1", "pop"), ("in", "hx2", "pop")),
    B("cadavers: dead bodies. satiate: fully satisfy. progenitor: the one who gives birth; the ancestor.",
      "cadavers · satiate · progenitor", ("in", "hx3", "pop"), ("in", "hx4", "pop"), ("in", "hx5", "pop")),
    B("chieftain: leader, chief. pockmarked: covered with small holes. talisman: a lucky charm. titillated: sexually excited.",
      "chieftain · pockmarked · talisman · titillated", ("in", "hx6", "pop"), ("in", "hx7", "pop"), ("in", "hx8", "pop"), ("in", "hx9", "pop")),
   ]),
 S("The themes of Kirubunkal", "Recap", ["village"], [
    card("th1", "Colour and looks", "Seena's soaps; Shalini called ugly for being dark", 330, 130, 400, BROWN),
    card("th2", "Phone addiction", "Seena lives in reels and forgets his life", 950, 130, 400, BLUE),
    card("th3", "Gossip and rumours", "lies spread faster than truth; tales turn into rumours", 330, 255, 400, PURPLE),
    card("th4", "Caste and honour killing", "untouchability; lower-caste lives lost in the name of honour", 950, 255, 400, RED),
    card("th5", "How men see women", "the men imagine Eeri, Vimli and Chandranna's wife", 330, 380, 400, RED),
    card("th6", "Nature destroyed", "factories and blasts break Kirubunkal", 950, 380, 400, GREEN),
    card("th7", "Old tradition and modern life", "village tales against phones, TV and a pandemic", 640, 495, 520, GOLD),
   ], [
    B("Now the themes of the story. These help you write the ten-mark answers. First, colour and looks: Seena hates his dark skin and tries soap after soap, and he calls his wife Shalini ugly because she is dark.",
      "Theme 1: colour and looks", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "th1", "pop")),
    B("Second, phone addiction: Seena lives inside his reels and forgets his home, his wife and his own wounds. Third, gossip and rumours: lies spread faster than the truth, and the tales themselves turn into rumours.",
      "Theme 2: phone addiction · Theme 3: gossip and rumours", ("in", "th2", "pop"), ("in", "th3", "pop")),
    B("Fourth, caste and honour killing: the Puranapunya tales fear being touched, and lower-caste people lose their lives in the name of honour. Fifth, how men see women: the men of the village imagine Eeri, Vimli and Chandranna's wife for their own pleasure, and the women speak up for Eeri.",
      "Theme 4: caste and honour killing · Theme 5: how men see women", ("in", "th4", "pop"), ("in", "th5", "pop")),
    B("Sixth, nature destroyed: factories and blasts break Kirubunkal, the life and soul of the village. And seventh, old tradition against modern life: village tales against phones, TV and a pandemic.",
      "Theme 6: nature destroyed · Theme 7: tradition and modern life", ("in", "th6", "pop"), ("in", "th7", "pop")),
   ]),
 S("Is it a folktale?", "Recap", ["tree-night"], [
    card("f1", "A folktale", "A story of the common people, by unknown tellers, passed by word of mouth: mother to daughter to granddaughter", 640, 100, 720, GREEN),
    card("f2", "Its features", "Magic, talking animals and birds, moral lessons, village heroes, cruel villains, tricksters", 330, 290, 460, BLUE),
    card("f3", "Two traditions", "Old tales and new ones side by side: a deadly sickness, phones, TV, and falling values", 950, 290, 460, RED),
    quote("f4", "Kathege kalilla: a tale has no legs.", 640, 470, 600, by="a Kannada proverb: trust the tale", color=GOLD),
   ], [
    B("Before we finish, let's see why Kirubunkal is called a folktale. A folktale is a story of the common people, told by unknown tellers who take no credit. It travels by word of mouth, from mother to daughter to granddaughter.",
      "A folktale: told by unknown people, passed by word of mouth.", ("tint", "rgba(20,14,6,.35)", 0.1), ("in", "f1", "drop")),
    B("Folktales have magic, talking animals and birds, moral lessons, village heroes, cruel villains and tricksters. A K Ramanujan collected many such tales in his book, Folktales from India.",
      "Magic, talking animals, morals, heroes, villains, tricksters.", ("in", "f2", "left")),
    B("Kirubunkal mixes two traditions. Old tales and new ones go side by side: the talking tales and the ancient Kirubunkal, along with a deadly sickness, phones, TV, and falling values.",
      "Kirubunkal mixes old and new traditions.", ("in", "f3", "right")),
    B("To enter its world, we must trust the tale, and remember the Kannada proverb: Kathege kalilla, a tale has no legs.", "Kathege kalilla: a tale has no legs.", ("in", "f4", "up")),
   ]),
 S("From the story to the exam", "Recap", ["village"], [
    card("x1", "Short notes (5 marks)", "Eeri's life after Mudli's death · Indian tradition of telling tales · Attack on Mudli · Sahukar Chandranna · Hirikateyajji · The tales of the village · Village life",
         330, 220, 540, BLUE),
    card("x2", "Long answers (10 marks)", "Two traditions · How tales travel; the tale of Hirikateyajji · What is a folktale? · Seena's obsession · \"The fort of tales must grow\" · Good tale and bad tale · Kirubunkal as the controlling entity",
         950, 220, 560, RED),
   ], [
    B("Now, the predicted exam questions from this lesson. Short notes, five marks each: Eeri's life after Mudli's death, the Indian tradition of telling tales, the attack on Mudli, Sahukar Chandranna, Hirikateyajji, the tales of the village, and village life.",
      "Short notes: Eeri, telling tales, the attack, Chandranna, Hirikateyajji, tales, village life.", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "x1", "left")),
    B("Long answers, ten marks each: how Neha combines two traditions, how tales travel and the tale of Hirikateyajji, what a folktale is, Seena's obsession, why the fort of tales must grow, a good tale and a bad tale, and Kirubunkal as the controlling power of the village.",
      "Long answers: two traditions, tales travel, folktale, Seena, fort of tales, good and bad tales, Kirubunkal.", ("in", "x2", "right")),
   ]),
 S("Which part answers which question", "Recap", ["village"], [
    card("y1", "Part 1", "Seena's obsession: reels, soaps, wanting to look modern", 230, 130, 360, BLUE),
    card("y2", "Parts 2, 5, 7", "Attack on Mudli · Chandranna · Eeri's life after Mudli", 640, 130, 360, RED),
    card("y3", "Parts 3–4", "Telling tales · How tales travel · Hirikateyajji · Fort of tales", 1050, 130, 360, PURPLE),
    card("y4", "Parts 6, 8", "Good tales and bad tales · Rumours", 230, 360, 360, GOLD),
    card("y5", "Part 9", "Kirubunkal as the controlling power of the village", 640, 360, 360, NAVY),
    card("y6", "The folktale slide", "What is a folktale? · Two traditions", 1050, 360, 360, GREEN),
   ], [
    B("Here is the map. For Seena's obsession, use part one. For the attack on Mudli, Chandranna and Eeri's life, parts two, five and seven.",
      "Seena: Part 1. Mudli, Chandranna, Eeri: Parts 2, 5, 7.", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "y1", "pop"), ("in", "y2", "pop")),
    B("For telling tales, how tales travel, Hirikateyajji and the fort of tales, parts three and four. For good and bad tales, parts six and eight.",
      "Tales and Hirikateyajji: Parts 3–4. Good and bad tales: Parts 6, 8.", ("in", "y3", "pop"), ("in", "y4", "pop")),
    B("For Kirubunkal as the controlling power, part nine. And for the folktale and the two traditions, the folktale slide you just saw.",
      "Kirubunkal: Part 9. Folktale: the last slide.", ("in", "y5", "pop"), ("in", "y6", "pop")),
    B("Watch the story once more before the exam, and the answers will write themselves. All the best!", "Watch it once more before the exam. All the best!",
      *[("pulse", f"y{i}") for i in range(1, 7)]),
   ]),
]


def _split_long(slides, limit=480):
    """The voice service takes at most 500 characters a line: a longer line is split at a sentence end into two beats
    (the second keeps the subtitle and has no actions)."""
    import re
    for sl in slides:
        out = []
        for b in sl["beats"]:
            t = b.get("say", "")
            if len(t) <= limit:
                out.append(b)
                continue
            cuts = [m.end() for m in re.finditer(r"[.?!] ", t)]
            cut = min(cuts, key=lambda c: abs(c - len(t) / 2))
            out += [dict(b, say=t[:cut].strip()), dict(say=t[cut:].strip(), en=b["en"], do=[])]
        sl["beats"] = out


_split_long(SLIDES)

LESSONS = [dict(n=2, id="eng-kirubunkal-full", file="english-2-kirubunkal-full-story",
                title="Kirubunkal — Ravikumar Neha (full story)", lang="en-IN", pace=1.05,
                speaker="shreya", temperature=0.8, map=MAP, slides=SLIDES)]

# the opening he checks first: title, about the lesson, Part 1 and its recap
SAMPLE = dict(LESSONS[0], id="eng-kirubunkal-sample", file="kirubunkal-opening-sample", slides=[SLIDES[i] for i in (0, 2, 3, 4, 5, 6)])
