# English Lesson 3, the full story: On the Way to Goregaon (Dr B. R. Ambedkar), nearly every line retold in simple
# exam English (his request, 3 Dec 2026: "almost every line, the full story in detail; 30-35 minutes is fine").
# Text: notes/english/on-the-way-to-goregaon-textbook.md (book pp. 50-56). Pictures: tools/english-art/goregaon/ and
# icons/. Picture-book stage slides (backdrop + camera + characters) from animate.py / scene.js.
# The book's body spells the place "Koregaon"; the title, the paper and the answers say Goregaon, so the voice does too.
# Dr Ambedkar appears only as the child Bhim, among the children.

MAP = ["Author", "Family", "Satara", "Journey", "Masur", "The cart", "Night", "Toll hut", "Goregaon", "Meaning", "Recap"]
BROWN, RED, GREEN, BLUE, PURPLE, GOLD, NAVY = "#8a5a2b", "#c0392b", "#1f7a5a", "#2c5d9e", "#7b4bb3", "#b9772e", "#1f3b63"
NIGHT = "rgba(8,18,60,.55)"
import os
ART = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "english-art"))


def B(say, en, *do, **kw):
    return dict(say=say, en=en, do=list(do), **kw)


def S(title, section, backdrop, els, beats, **kw):
    """A picture-book slide: backdrop pictures (first one shown), characters on it, cards and icons above it."""
    return dict(kind="scene", theme="book", title=title, section=section,
                backdrop=[f"goregaon/bg-{b}.png" for b in backdrop], els=els, beats=beats, **kw)


def ch(id, name, x, y=352, h=330, **kw):  # a character on the picture (moves with the camera)
    return dict(id=id, kind="img", layer="bd", src=f"goregaon/char-{name}.png", x=x, y=y, h=h, **kw)


def ic(id, name, x, y, h=120, **kw):  # a memory icon
    return dict(id=id, kind="img", src=f"icons/{name}.png", x=x, y=y, h=h, **kw)


def card(id, title, body, x, y, w=420, color=NAVY, **kw):
    return dict(id=id, kind="card", title=title, body=body, x=x, y=y, w=w, color=color, **kw)


def quote(id, t, x, y, w=640, by=None, color=GOLD):
    q = dict(id=id, kind="quote", t=t, x=x, y=y, color=color)
    if by:
        q["by"] = by
    q["w"] = w
    return q


def banner(id, big, small, x=640, y=250, color=NAVY):
    """A section title card."""
    html = (f'<div style="background:rgba(255,250,236,.95);border-top:9px solid {color};border-radius:18px;padding:18px 46px 20px;'
            f'text-align:center;box-shadow:0 14px 36px rgba(0,0,0,.3)"><div style="font:800 54px Noto Sans;color:{color};line-height:1.15">{big}</div>'
            f'<div style="font:600 24px Noto Sans;color:#4a3a28;margin-top:6px">{small}</div></div>')
    return dict(id=id, kind="raw", html=html, x=x, y=y)


def label(id, t, x, y, size=22, color="#fff", bgc="rgba(31,59,99,.88)"):
    html = (f'<div style="background:{bgc};color:{color};font:700 {size}px Noto Sans;padding:3px 14px;border-radius:12px;'
            f'white-space:nowrap">{t}</div>')
    return dict(id=id, kind="raw", html=html, x=x, y=y)


def recap(title, section, backdrop, items, say_intro, say_end, en_end, **kw):
    """Section recap: the memory icons pop in a row with a word under each, then a one-line chain."""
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
 S("On the Way to Goregaon", "Author", ["cart-road-day"], [
    banner("t", "On the Way to Goregaon", "Dr B. R. Ambedkar · a true story from his own childhood", y=160, color=BROWN),
    ic("i1", "train", 330, 400, 150), ic("i2", "bullock-cart", 640, 410, 150), ic("i3", "water-pot", 950, 400, 140),
   ], [
    B("Hello friends! Today we will go through our third English lesson, On the Way to Goregaon, written by Doctor B. R. Ambedkar. We will tell the whole story, almost line by line, so that you can write any answer from it.",
      "Lesson 3: On the Way to Goregaon, by Dr B. R. Ambedkar.", ("in", "t", "drop")),
    B("It is a journey made by a nine-year-old boy and his brothers: first by train, then by a bullock cart, and all the way, a struggle for a little water.",
      "A journey by train and bullock cart, and a struggle for water.", ("in", "i1", "left"), ("in", "i2", "up"), ("in", "i3", "right")),
    B("This is not an imagined story. It really happened to the writer when he was a child. So let us first meet the writer.",
      "A true incident from the writer's childhood.", ("pulse", "i2"), ("kb", 640, 330, 1.12, 4)),
   ], drift=[1.0, 1.05, -10, 0]),
 S("The author: Dr B. R. Ambedkar", "Author", ["satara-home"], [
    card("a1", "Babasaheb Ambedkar", "Dr Bhimrao Ramji Ambedkar, 1891–1956", 640, 110, 560, BLUE),
    card("a2", "A social reformer", "One of the most prominent social reformers of modern India", 300, 300, 400, GREEN),
    card("a3", "Born a Mahar", "A family treated as untouchable in Maharashtra", 980, 300, 400, RED),
    ic("a4", "broken-heart", 640, 330, 130),
   ], [
    B("Doctor Bhimrao Ramji Ambedkar is popularly known and honoured as Babasaheb Ambedkar. He lived from eighteen ninety-one to nineteen fifty-six.",
      "Dr Bhimrao Ramji Ambedkar, honoured as Babasaheb (1891–1956).", ("in", "a1", "drop")),
    B("He is one of the most prominent social reformers of modern India.", "One of the most prominent social reformers of modern India.", ("in", "a2", "left")),
    B("He came from a family of Mahars in Maharashtra. Mahars were treated as untouchables. So he suffered a lot because of social injustice and caste discrimination.",
      "Born a Mahar, he suffered caste discrimination.", ("in", "a3", "right")),
    B("In his early days he faced every kind of social segregation, insult and humiliation. So he decided to fight against the evils of Hindu society: social injustice, untouchability and caste oppression.",
      "He decided to fight injustice, untouchability and caste oppression.", ("in", "a4", "pop"), ("pulse", "a3")),
   ]),
 S("A great life", "Author", ["satara-home"], [
    card("b1", "Studies abroad", "MA and PhD, Columbia University (America)<br>London School of Economics<br>Law at Gray's Inn, 1923", 250, 150, 420, BLUE),
    card("b2", "Fighter and leader", "Round Table Conference, 1930–32<br>Independent Labour Party, 1936<br>Republican Party of India, 1956", 640, 150, 360, GREEN),
    card("b3", "The Constitution", "Chairman of the Drafting Committee, 1947<br>First Law Minister (Nehru's Cabinet)", 1030, 150, 400, RED),
    ic("b4", "ink-pot-quill", 250, 380, 120), ic("b5", "megaphone-shout", 640, 380, 120), ic("b6", "account-book", 1030, 380, 120),
    banner("b7", "Father of the Indian Constitution", "", y=470, color=RED),
   ], [
    B("He went to America for higher studies. He took his M A and his P h D from Columbia University, enrolled at the London School of Economics, and studied law at Gray's Inn in nineteen twenty-three. Then he came back to India and practised law.",
      "Columbia University, London School of Economics, law at Gray's Inn (1923).", ("in", "b1", "left"), ("in", "b4", "pop")),
    B("But the revolutionary spirit in him made him fight for all the untouchables of the land. He became a social reformer, joined the Indian National Congress, and fought for Independence. He had differences with Mahatma Gandhi.",
      "He fought for the untouchables and for Independence.", ("in", "b2", "up"), ("in", "b5", "pop")),
    B("He attended the Round Table Conference of nineteen thirty to thirty-two. In nineteen thirty-six he founded the Independent Labour Party, and in nineteen fifty-six he formed the Republican Party of India.",
      "Round Table Conference; Independent Labour Party (1936); Republican Party (1956).", ("hl", "b2")),
    B("In nineteen forty-seven he became the Chairman of the Drafting Committee of the Indian Constitution, and the first Law Minister in Jawaharlal Nehru's Cabinet.",
      "1947: Chairman of the Drafting Committee; first Law Minister.", ("unhl", "b2"), ("in", "b3", "right"), ("in", "b6", "pop")),
    B("Today he is remembered as the Father of the Indian Constitution.", "Remembered as the Father of the Indian Constitution.", ("out", "b4"), ("out", "b5"), ("out", "b6"), ("in", "b7", "zoom")),
   ]),
 S("About this lesson", "Author", ["masur-station"], [
    card("c1", "Autobiographical", "A true piece from Ambedkar's own life, very popular", 640, 95, 560, BROWN),
    ch("kids", "children", 330, 360, 300),
    ic("c2", "train", 760, 300, 110), ic("c3", "bullock-cart", 930, 300, 110), ic("c4", "closed-door", 1100, 300, 110),
    quote("c5", "an indelible impression on the growing boy", 900, 460, 560, color=RED),
   ], [
    B("On the Way to Goregaon is a very popular autobiographical piece. Autobiographical means the writer tells a true story from his own life.",
      "Autobiographical: a true story from the writer's own life.", ("in", "c1", "drop")),
    B("Here Ambedkar remembers how, as a young school boy, he faced social injustice and discrimination at the hands of upper-class Hindus.",
      "As a school boy he faced injustice from upper-class Hindus.", ("in", "kids", "left")),
    B("He and his brothers were denied social justice at the railway station, on the way, and by the cartman who took them from Masur to Goregaon.",
      "At the station, on the way, and by the cartman.", ("in", "c2", "pop"), ("in", "c3", "pop"), ("in", "c4", "pop")),
    B("This bitter experience left an indelible impression on the growing boy. Indelible means it can never be wiped out. It laid the foundation for his later fights against all social oppression and discrimination.",
      "An indelible impression: the foundation of his later fight.", ("in", "c5", "up"), ("kb", 330, 360, 1.15, 3)),
   ]),
 # ------------------------------------------------------------------------------------------ 1 the family
 S("Part 1 · The family", "Family", ["satara-home"], [
    banner("p", "Part 1 · The family", "Where they came from", y=120, color=BROWN),
    ch("dad", "father", 1400, 352, 330, show=True, flip=True),
    card("f1", "Dapoli Taluka", "Ratnagiri District<br>Bombay Presidency", 260, 170, 330, BROWN),
    card("f2", "The army", "His forefathers served in the Army of the East India Company", 260, 380, 360, GREEN),
    ic("f3", "rank-ladder", 600, 250, 150),
    label("f4", "Subhedar (an officer)", 600, 350, 20, bgc="rgba(185,119,46,.95)"),
   ], [
    B("Now the story begins. Ambedkar first tells us about his family.", "Part 1: the family.", ("in", "p", "drop")),
    B("His family came originally from Dapoli Taluka, in the Ratnagiri District of the Bombay Presidency.",
      "The family came from Dapoli Taluka, Ratnagiri District.", ("out", "p"), ("in", "f1", "left"), ("walk", "dad", 880, 352, 2.4)),
    B("From the very start of the rule of the East India Company, his forefathers left their hereditary occupation, the work their caste had done from father to son, and joined the Army of the Company.",
      "His forefathers left their hereditary work to join the Company's Army.", ("in", "f2", "left")),
    B("His father followed the family tradition and also joined the Army. He rose to the rank of an officer, and when he retired he was a Subhedar.",
      "His father also joined the Army and retired as a Subhedar.", ("in", "f3", "pop"), ("in", "f4", "up"), ("kb", 880, 330, 1.18, 3)),
    B("After retiring, the father took the family to Dapoli, meaning to settle down there. But for some reason he changed his mind.",
      "He took the family to Dapoli, then changed his mind.", ("kb", 640, 282, 1.0, 2.5), ("face", "dad", 1)),
    B("So the family left Dapoli for Satara, and they lived in Satara till nineteen hundred and four.",
      "The family moved to Satara and lived there till 1904.", ("face", "dad", -1), ("swap", "f1", '<div class="ct">Satara</div><div class="cb">Their home till 1904</div>'), ("pulse", "f1")),
   ]),
 recap("Part 1 in pictures", "Family", ["satara-home"], [
    ("door-plate", "Dapoli", "Dapoli, in Ratnagiri District: where the family came from.", "Dapoli, Ratnagiri."),
    ("rank-ladder", "Army", "The forefathers joined the East India Company's Army, and the father retired as a Subhedar.", "Army; father a Subhedar."),
    ("footprints-path", "Satara", "Then the family moved to Satara, and lived there till nineteen hundred and four.", "Satara till 1904."),
   ], "Let's lock Part 1 in your memory with three pictures.",
    "Dapoli, Army, Satara. That is the family in three words.", "Dapoli → Army → Satara."),
]

SLIDES += [
 # ------------------------------------------------------------------------------------------ 2 Satara, 1901
 S("Part 2 · Satara, 1901", "Satara", ["satara-home"], [
    banner("p", "Part 2 · Satara, 1901", "Four children and a helpless aunt", y=120, color=BROWN),
    card("s1", "About 1901, at Satara", "The first incident he records, as well as he can remember", 300, 130, 440, BROWN),
    ic("s2", "broken-heart", 300, 320, 130), label("s2l", "Mother: dead", 300, 410, 22, bgc="rgba(192,57,43,.92)"),
    card("s3", "Father: a cashier", "At Goregaon, Khatav Taluka, Satara District", 960, 130, 440, BLUE),
    card("s4", "Famine relief work", "The Government of Bombay was digging a tank (an artificial lake) to give work to famine-stricken people, who were dying by thousands", 960, 360, 460, GREEN),
    ic("s5", "double-coins", 650, 360, 110),
   ], [
    B("Part two. The first incident Ambedkar records happened in about nineteen hundred and one, when the family was living at Satara. He writes it as well as he can remember.",
      "Part 2: the incident happened in about 1901, at Satara.", ("in", "p", "drop")),
    B("By then his mother was dead.", "His mother was already dead.", ("out", "p"), ("in", "s1", "left"), ("in", "s2", "pop"), ("in", "s2l", "up")),
    B("His father was away on service, working as a cashier at a place called Goregaon, in Khatav Taluka of the Satara District.",
      "His father worked far away, as a cashier at Goregaon.", ("in", "s3", "right")),
    B("At Goregaon, the Government of Bombay had started digging a tank, that is, an artificial lake. This work was started to give employment to famine-stricken people, who were dying by the thousands.",
      "A government tank was being dug to give work to famine victims.", ("in", "s4", "right"), ("in", "s5", "pop"), ("kb", 900, 300, 1.12, 3)),
   ]),
 S("Left with the aunt", "Satara", ["satara-home"], [
    ch("kids", "children", 360, 362, 300, show=True),
    ch("aunt", "aunt", 1400, 352, 330, show=True, flip=True),
    card("a1", "Left at Satara", "Bhim · his elder brother · two sons of his eldest sister (who had died)", 360, 100, 520, BROWN),
    card("a2", "The kindest soul", "But somewhat of a dwarf, with trouble in her legs; often she had to be lifted", 930, 100, 440, PURPLE),
    card("a3", "Sisters", "Married, living away with their own families", 930, 100, 440, GOLD),
   ], [
    B("When the father went to Goregaon, he left the children in the care of their aunt and some kind neighbours. There was the narrator, his elder brother, and the two sons of his eldest sister, who had also died.",
      "The children were left with their aunt and kind neighbours.", ("in", "a1", "drop"), ("walk", "aunt", 950, 352, 2.2)),
    B("His aunt was the kindest soul he ever knew. But she could not help them much.",
      "The aunt was the kindest soul, but of little help.", ("in", "a2", "right")),
    B("She was somewhat of a dwarf, and had trouble with her legs. So it was very hard for her to move about without someone's help. Often she had to be lifted.",
      "She was a dwarf with weak legs; she often had to be lifted.", ("hl", "a2"), ("kb", 950, 330, 1.15, 3)),
    B("He had sisters too, but they were married and were living away with their own families.",
      "His sisters were married and lived away.", ("unhl", "a2"), ("out", "a2"), ("in", "a3", "pop"), ("kb", 640, 282, 1.0, 2.5)),
   ]),
 S("Children who cooked", "Satara", ["satara-home"], [
    ch("kids", "children", 420, 362, 300, show=True),
    ch("aunt", "aunt", 950, 352, 330, show=True, flip=True),
    card("k1", "A big problem: cooking", "The aunt was too helpless to cook for them", 420, 100, 480, RED),
    card("k2", "School and kitchen", "The four children went to school, and cooked their own food too", 420, 100, 480, GREEN),
    quote("k3", "So we lived on Pulav", 900, 100, 520, by="the easiest dish: rice and mutton mixed together"),
    ic("k4", "water-pot", 700, 420, 110),
   ], [
    B("So cooking their food became a real problem, especially because their aunt, being so helpless, could not manage the job.",
      "Cooking was a problem: the aunt could not do it.", ("in", "k1", "drop")),
    B("The four children went to school, and they also cooked their own food.",
      "The four children went to school and cooked their own food.", ("out", "k1"), ("in", "k2", "pop"), ("in", "k4", "pop")),
    B("They could not make bread. So they lived on pulav, which they found the easiest dish to make. It needed nothing more than mixing rice and mutton.",
      "They could not make bread, so they lived on pulav.", ("in", "k3", "right"), ("pulse", "k4"), ("kb", 420, 330, 1.12, 3)),
   ]),
 recap("Part 2 in pictures", "Satara", ["satara-home"], [
    ("broken-heart", "No mother", "Nineteen hundred and one, at Satara. Their mother was dead.", "1901: no mother."),
    ("double-coins", "Father away", "Their father was away, a cashier at Goregaon on the famine relief work.", "Father: cashier at Goregaon."),
    ("water-pot", "Pulav", "The aunt was helpless, so the children went to school and cooked pulav themselves.", "Helpless aunt; the children cooked pulav."),
   ], "Part two, in three pictures.", "No mother, father away, children cooking pulav.", "No mother → Father away → Pulav."),
 # ------------------------------------------------------------------------------------------ 3 the journey
 S("Part 3 · The invitation", "Journey", ["satara-home"], [
    banner("p", "Part 3 · The journey begins", "A summer holiday with father", y=120, color=BROWN),
    ch("kids", "children", 380, 362, 300, show=True),
    card("j1", "Father's letter", "\"Come to Goregaon and spend your summer vacation with me.\"", 900, 110, 480, BLUE),
    ic("j2", "train", 900, 330, 160),
    label("j3", "None of them had ever seen a train!", 900, 430, 24, bgc="rgba(185,119,46,.95)"),
   ], [
    B("Part three. Being a cashier, the father could not leave his station to come to Satara and see them.",
      "Part 3: as a cashier, the father could not leave his post.", ("in", "p", "drop")),
    B("So he wrote to the children, asking them to come to Goregaon and spend their summer vacation with him.",
      "He wrote: come to Goregaon for the summer vacation.", ("out", "p"), ("in", "j1", "right")),
    B("The children were thoroughly excited! None of them had ever seen a railway train.",
      "The children were excited: none had ever seen a train.", ("in", "j2", "spin"), ("in", "j3", "up"), ("kb", 380, 340, 1.12, 3)),
   ]),
 S("Great preparations", "Journey", ["satara-home"], [
    card("g0", "Great preparations", "", 640, 80, 520, BROWN),
    card("g1", "New shirts", "of English style", 200, 220, 250, BLUE),
    card("g2", "Bright caps", "bejewelled: decorated with jewels", 480, 220, 270, GOLD),
    card("g3", "New shoes", "for the journey", 780, 220, 250, GREEN),
    card("g4", "New dhotis", "with silk borders", 1070, 220, 250, PURPLE),
    card("g5", "Father's plan", "Write and tell him the day you start. He will send his peon to meet you at the railway station.", 640, 420, 640, NAVY),
   ], [
    B("Great preparations were made for the journey.", "Great preparations were made.", ("in", "g0", "drop")),
    B("New shirts of English style, bright caps decorated with jewels, new shoes, and new dhotis with silk borders were ordered for the journey.",
      "New shirts, jewelled caps, new shoes, silk-bordered dhotis.",
      ("in", "g1", "pop"), ("in", "g2", "pop"), ("in", "g3", "pop"), ("in", "g4", "pop"), ("kb", 640, 220, 1.1, 4)),
    B("The father had given them all the details of the journey. He told them to let him know the day they were starting, so that he could send his peon, his errand-runner, to the railway station to meet them and take them to Goregaon.",
      "Father: tell me the day; my peon will meet you at the station.", ("in", "g5", "up"), ("kb", 640, 282, 1.0, 2)),
    B("Remember this peon. He becomes very important later in the story.", "Remember the peon!", ("hl", "g5"), ("pulse", "g5")),
   ]),
 S("Leaving home", "Journey", ["satara-home", "cart-road-day"], [
    ch("kids", "children", 420, 362, 300, show=True),
    ch("aunt", "aunt", 950, 352, 330, show=True, flip=True),
    ic("tears", "tears", 1040, 150, 90),
    card("l1", "The neighbours", "promised to look after the aunt", 950, 90, 380, GREEN),
    card("l2", "Ten miles to the station", "by tonga: a one-horse carriage", 640, 90, 480, BROWN),
    quote("l3", "full of joy, but amidst the cries of my aunt", 640, 470, 680, color=PURPLE),
   ], [
    B("As arranged, the children set out from Satara. Their aunt stayed behind in the care of the neighbours, who promised to look after her.",
      "The children set out; the neighbours would look after the aunt.", ("in", "l1", "pop")),
    B("The railway station was ten miles away, so a tonga, a one-horse carriage, was hired to take them there.",
      "The station was ten miles away; they hired a tonga.", ("out", "l1"), ("in", "l2", "drop")),
    B("They were dressed in their new clothes, made specially for the occasion. They left home full of joy.",
      "In their new clothes, they left home full of joy.", ("pulse", "kids")),
    B("But their aunt was crying. She was almost prostrate with grief, that is, almost falling down with sorrow, at their parting.",
      "But the aunt wept; she was almost prostrate with grief.", ("in", "tears", "drop"), ("in", "l3", "up"), ("kb", 950, 320, 1.15, 3)),
    B("And so the children drove away towards the railway station.", "Off to the station!",
      ("out", "tears"), ("out", "l3"), ("out", "l2"), ("kb", 640, 282, 1.0, 1.5), ("walk", "kids", 1500, 362, 3.0), ("out", "aunt"), ("bg", 1, 2.0)),
   ]),
 S("On the train", "Journey", ["train"], [
    card("t1", "Tickets", "The elder brother bought the tickets", 260, 100, 380, BLUE),
    ic("t2", "coins-saved", 260, 300, 130), label("t2l", "2 annas each (1 anna = 1/16 rupee)", 260, 400, 20, bgc="rgba(185,119,46,.95)"),
    quote("t3", "We at once began our career of riotous living", 900, 110, 560, color=GREEN),
    card("t4", "Lemonade!", "Each ordered a bottle of lemonade at the start", 900, 300, 380, GREEN),
    ic("t5", "train", 640, 320, 150),
    ic("t6", "railway-signal", 1100, 440, 110),
    label("t7", "Get down at Masur, the nearest station for Goregaon", 640, 480, 24, bgc="rgba(192,57,43,.92)"),
   ], [
    B("When they reached the station, the elder brother bought the tickets.", "At the station, the elder brother bought the tickets.", ("in", "t1", "left")),
    B("He gave the narrator and his sister's son two annas each as pocket money, to spend as they liked. An anna was a coin of British times, one sixteenth of a rupee.",
      "Two annas each as pocket money.", ("in", "t2", "pop"), ("in", "t2l", "up")),
    B("Ambedkar jokes that they at once began their career of riotous living! Each of them ordered a bottle of lemonade at the start.",
      "Each ordered a bottle of lemonade: 'riotous living'!", ("in", "t3", "right"), ("in", "t4", "pop"), ("kb", 900, 250, 1.1, 3)),
    B("After a short while the train whistled in, and they climbed in as quickly as they could, for fear of being left behind.",
      "The train came; they jumped in, afraid of being left behind.", ("out", "t1"), ("out", "t2"), ("out", "t2l"), ("out", "t3"), ("out", "t4"),
      ("in", "t5", "left"), ("move", "t5", 760, 320, 2.5), ("kb", 640, 282, 1.0, 2)),
    B("They had been told to get down at Masur, the nearest railway station for Goregaon.",
      "They were told to get down at Masur.", ("in", "t6", "pop"), ("in", "t7", "up")),
   ], drift=[1.0, 1.08, -30, 0]),
 recap("Part 3 in pictures", "Journey", ["train"], [
    ("train", "Invitation", "Father invited them for the summer vacation. None of them had seen a train.", "The invitation; a first train ride."),
    ("new-coat-fur-collar", "New clothes", "New shirts, jewelled caps, shoes and silk-bordered dhotis. Father would send his peon.", "New clothes; the peon will meet them."),
    ("tears", "Aunt cries", "A tonga to the station, ten miles away. The aunt wept at their parting.", "Tonga; the aunt weeps."),
    ("coins-saved", "Lemonade", "Two annas each, lemonade, and the train to Masur.", "Two annas, lemonade, train to Masur."),
   ], "Part three, in four pictures.", "Invitation, new clothes, the aunt's tears, lemonade.", "Invitation → Clothes → Tears → Lemonade."),
 # ------------------------------------------------------------------------------------------ 4 Masur station
 S("Part 4 · Masur station", "Masur", ["masur-station"], [
    banner("p", "Part 4 · Masur station", "Five o'clock in the evening", y=120, color=RED),
    ch("kids", "children", -300, 362, 300, show=True),
    ch("sm", "station-master", 1450, 352, 330, show=True),
    card("m1", "5 p.m.", "All the other passengers soon went away", 960, 100, 360, BROWN),
    card("m2", "Waiting…", "for father, or the servant he promised to send", 960, 100, 400, BROWN),
    card("m3", "One hour later", "The station master came: \"Your tickets? Why are you waiting here?\"", 640, 95, 560, RED),
   ], [
    B("Part four. The train reached Masur at about five in the evening, and the children got down with their luggage.",
      "Part 4: the train reached Masur at about 5 p.m.", ("in", "p", "drop"), ("walk", "kids", 380, 362, 2.4)),
    B("In a few minutes, all the other passengers who got down had gone away to their homes.",
      "Soon all the other passengers had gone.", ("out", "p"), ("in", "m1", "pop")),
    B("The four children were left alone on the platform, looking out for their father, or the servant he had promised to send.",
      "Four children alone on the platform, waiting.", ("out", "m1"), ("in", "m2", "pop"), ("kb", 380, 340, 1.12, 3)),
    B("They waited for a long time, but no one came.", "They waited long; no one came.", ("kb", 640, 282, 1.0, 2)),
    B("An hour passed. Then the station master came to enquire. He asked for their tickets, and they showed them to him. He asked why they were still waiting there.",
      "An hour later the station master came and asked why they waited.", ("out", "m2"), ("in", "m3", "drop"), ("walk", "sm", 900, 352, 2.2)),
   ]),
 S("\"We are Mahars\"", "Masur", ["masur-station"], [
    ch("kids", "children", 380, 362, 300, show=True),
    ch("sm", "station-master", 900, 352, 330, show=True),
    card("w1", "Well-dressed children", "No one could tell from their dress or talk that they were untouchables", 640, 95, 600, BLUE),
    card("w2", "\"Brahmin children!\"", "The station master was sure of it, and felt sorry for them", 900, 95, 460, GREEN),
    quote("w3", "Without a moment's thought I blurted out that we were Mahars.", 640, 100, 760, color=RED),
    card("w4", "Mahar", "One of the communities treated as untouchable in the Bombay Presidency", 640, 470, 620, RED),
   ], [
    B("They told him they were going to Goregaon. They were waiting for their father or his servant, but neither had come, and they did not know how to get to Goregaon.",
      "They told him they were going to Goregaon and did not know the way.", ("kb", 640, 300, 1.05, 2)),
    B("They were well-dressed children. From their dress or their talk, nobody could make out that they were children of the untouchables.",
      "From their dress or talk, no one could tell they were untouchables.", ("in", "w1", "drop")),
    B("In fact, the station master was quite sure they were Brahmin children, and he was very touched to see the trouble they were in.",
      "The station master thought they were Brahmin children, and pitied them.", ("out", "w1"), ("in", "w2", "pop")),
    B("As is usual among Hindus, the station master asked them who they were.", "As usual among Hindus, he asked who they were.", ("out", "w2"), ("kb", 900, 300, 1.15, 2)),
    B("Without a moment's thought, little Bhim blurted out the truth: We are Mahars.", "Without thinking, he blurted out: \"We are Mahars.\"",
      ("kb", 380, 330, 1.15, 1.5), ("in", "w3", "zoom")),
    B("Mahar is one of the communities that were treated as untouchables in the Bombay Presidency.", "Mahars were treated as untouchables in the Bombay Presidency.",
      ("kb", 640, 282, 1.0, 2), ("in", "w4", "up")),
   ]),
 S("The station master turns away", "Masur", ["masur-station"], [
    ch("kids", "children", 380, 362, 300, show=True),
    ch("sm", "station-master", 900, 352, 330, show=True),
    card("r1", "Stunned", "His face changed at once", 900, 95, 360, RED),
    card("r2", "Repulsion", "a strange feeling of dislike overpowered him", 900, 95, 420, RED),
    ic("r3", "closed-door", 1110, 330, 140),
    ic("r4", "tears", 380, 120, 100),
    quote("r5", "the joy and happiness gave way to a feeling of extreme sadness", 640, 470, 720, color=PURPLE),
   ], [
    B("The station master was stunned. His face changed suddenly.", "He was stunned; his face changed.", ("in", "r1", "pop"), ("shake", "sm"), ("kb", 900, 300, 1.15, 1.5)),
    B("The children could see that he was overpowered by a strange feeling of repulsion, that is, of disgust.",
      "A strange feeling of repulsion overpowered him.", ("out", "r1"), ("in", "r2", "pop")),
    B("As soon as he heard the reply, he went away to his room, and the children stood where they were.",
      "He went away to his room; they stood where they were.", ("kb", 640, 282, 1.0, 1.5), ("out", "r2"), ("face", "sm", -1), ("walk", "sm", 1110, 330, 1.6), ("out", "sm"), ("in", "r3", "pop")),
    B("Fifteen to twenty minutes passed. The sun was almost setting.", "Fifteen to twenty minutes passed; the sun was setting.", ("tint", "rgba(120,50,20,.35)", 3)),
    B("Their father had not come, nor had he sent his servant. And now even the station master had left them.", "No father, no servant, and now no station master.", ("pulse", "r3")),
    B("They were quite bewildered, that is, confused. The joy and happiness they had felt at the start of the journey gave way to a feeling of extreme sadness.",
      "Bewildered: their joy turned into extreme sadness.", ("in", "r4", "drop"), ("in", "r5", "up"), ("kb", 380, 330, 1.12, 3)),
   ]),
 recap("Part 4 in pictures", "Masur", ["masur-station"], [
    ("railway-signal", "Alone", "Masur at five p.m. The children waited alone for an hour.", "Masur, 5 p.m.: alone for an hour."),
    ("megaphone-shout", "\"Mahars\"", "Thinking they were Brahmins, the station master asked who they were. Bhim blurted out: we are Mahars.", "\"We are Mahars.\""),
    ("closed-door", "Turned away", "Repulsion: the station master went to his room. The sun set, and joy became sadness.", "He turned away; joy became sadness."),
   ], "Part four, in three pictures.", "Alone, Mahars, turned away.", "Alone → \"Mahars\" → Turned away."),
 # ------------------------------------------------------------------------------------------ 5 the cart
 S("Part 5 · No cart for Mahars", "The cart", ["masur-station"], [
    banner("p", "Part 5 · The bullock cart", "Money did not work", y=120, color=BROWN),
    ch("kids", "children", 380, 362, 300, show=True),
    ch("sm", "station-master", 900, 352, 330, show=True),
    card("c1", "Their plan", "Hire a bullock cart, and start at once if Goregaon was not very far", 640, 95, 560, BLUE),
    card("c2", "Many carts for hire…", "but the word \"Mahars\" had gone round among the cartmen", 640, 95, 580, RED),
    ic("c3", "bullock-cart", 1110, 250, 130), ic("c4", "double-coins", 640, 300, 120),
    label("c5", "Double fare: still no!", 640, 390, 24, bgc="rgba(192,57,43,.92)"),
   ], [
    B("Part five. After half an hour, the station master came back and asked them what they planned to do.",
      "Part 5: half an hour later, the station master came back.", ("in", "p", "drop"), ("tint", "rgba(120,50,20,.35)", 0.1)),
    B("They said that if they could hire a bullock cart, they would go to Goregaon. And if it was not very far, they would like to start straight away.",
      "They wanted to hire a bullock cart and start at once.", ("out", "p"), ("in", "c1", "pop")),
    B("There were many bullock carts plying for hire. But the boy's reply, that they were Mahars, had gone round among the cartmen.",
      "Many carts were for hire, but the news had spread among the cartmen.", ("out", "c1"), ("in", "c2", "pop"), ("in", "c3", "right")),
    B("Not one of them was ready to be polluted, as they believed, and to lower himself by carrying passengers of the untouchable classes.",
      "No cartman would carry untouchables, fearing pollution.", ("shake", "c3")),
    B("The children were ready to pay double the fare. But they found that money did not work.", "They offered double the fare; money did not work.",
      ("in", "c4", "pop"), ("in", "c5", "up"), ("kb", 640, 300, 1.1, 2)),
   ]),
 S("\"Can you drive the cart?\"", "The cart", ["masur-station"], [
    ch("kids", "children", 380, 362, 300, show=True),
    ch("sm", "station-master", 900, 352, 330, show=True),
    ch("cm", "cartman", 1450, 352, 330, show=True, flip=True),
    quote("d1", "Can you drive the cart?", 900, 100, 480, by="the station master", color=BLUE),
    quote("d2", "Yes, we can.", 380, 100, 360, by="the children", color=GREEN),
    card("d3", "The deal", "The children pay double the fare and drive the cart; the cartman walks beside it", 640, 95, 640, BROWN),
    card("d4", "One cartman agreed", "He earned his fare, and was \"saved\" from pollution", 1050, 95, 400, RED),
   ], [
    B("The station master, who was bargaining for them, stood silent. He did not know what to do.", "The station master stood silent, not knowing what to do.", ("kb", 900, 300, 1.12, 2)),
    B("Suddenly an idea seemed to come into his head, and he asked them: Can you drive the cart?", "Suddenly he asked: \"Can you drive the cart?\"", ("in", "d1", "zoom")),
    B("Feeling that he had found a way out of their trouble, the children shouted: Yes, we can!", "They shouted: \"Yes, we can!\"", ("kb", 380, 320, 1.12, 1.5), ("in", "d2", "pop")),
    B("So the station master went and made an offer on their behalf. The children would pay the cartman double the fare and drive the cart themselves, and the cartman would walk on foot beside the cart for the whole journey.",
      "The deal: double fare; the children drive; the cartman walks beside.",
      ("out", "d1"), ("out", "d2"), ("kb", 640, 282, 1.0, 1.5), ("in", "d3", "drop")),
    B("One cartman agreed, because this way he could earn his fare, and also be saved, as he thought, from being polluted.",
      "One cartman agreed: he got his fare and avoided 'pollution'.", ("out", "d3"), ("walk", "cm", 1110, 352, 2), ("in", "d4", "pop")),
   ]),
 S("Setting off at 6.30", "The cart", ["masur-station", "cart-road-day"], [
    ch("kids", "children", 380, 362, 300, show=True),
    ch("cm", "cartman", 1110, 352, 330, show=True, flip=True),
    card("e1", "About 6.30 p.m.", "Ready to start, but they wanted to be sure of reaching before dark", 640, 95, 560, BROWN),
    quote("e2", "Not more than three hours.", 1000, 100, 460, by="the cartman", color=RED),
    card("e3", "Off they go", "Luggage in, thanks to the station master. One child held the reins; the cartman walked beside them", 640, 95, 640, GREEN),
    ic("e4", "bullock-cart", 640, 320, 170),
   ], [
    B("It was about six thirty in the evening when they were ready to start. But they did not want to leave the station unless they were sure they would reach Goregaon before dark.",
      "About 6.30 p.m.: they wanted to reach before dark.", ("in", "e1", "drop"), ("tint", "rgba(120,50,20,.3)", 0.1)),
    B("So they asked the cartman about the distance, and how long he would take to reach Goregaon. He assured them it would be not more than three hours.",
      "The cartman promised: not more than three hours.", ("out", "e1"), ("in", "e2", "pop"), ("kb", 1110, 320, 1.12, 2)),
    B("Believing his word, they put their luggage in the cart, thanked the station master, and got into the cart.",
      "They believed him, loaded the luggage and thanked the station master.", ("out", "e2"), ("kb", 640, 282, 1.0, 1.5), ("in", "e3", "pop")),
    B("One of them took the reins, and the cart started, with the man walking by their side.", "One child drove; the cartman walked beside.",
      ("out", "kids"), ("out", "cm"), ("bg", 1, 1.6), ("in", "e4", "left"), ("move", "e4", 760, 330, 3)),
   ]),
 recap("Part 5 in pictures", "The cart", ["cart-road-day"], [
    ("bullock-cart", "No cart", "Many carts, but no cartman would carry Mahars, for fear of pollution.", "No cart for Mahars."),
    ("double-coins", "Double fare", "Double the fare did not work.", "Double fare: money did not work."),
    ("footprints-path", "Walks beside", "The deal: the children drive, the cartman walks beside. Three hours, he promised.", "Children drive; cartman walks."),
   ], "Part five, in three pictures.", "No cart, double fare, the cartman walks beside.", "No cart → Double fare → Walks beside."),
 # ------------------------------------------------------------------------------------------ 6 the night road
 S("Part 6 · The dry river", "Night", ["cart-road-day"], [
    banner("p", "Part 6 · The road at night", "Food, but no water", y=120, color=BROWN),
    ch("cm", "cartman", 980, 352, 330, show=True, flip=True),
    ch("kids", "children", 380, 362, 300, show=True),
    card("v1", "A dry river", "Quite dry, except for small pools of water", 640, 95, 460, BROWN),
    quote("v2", "Let us stop and eat here. We may not get water on the way.", 900, 100, 560, by="the cartman", color=RED),
    card("v3", "The cartman goes to eat", "He took part of his fare and went to the village, promising to come back soon", 640, 95, 620, BROWN),
    card("v4", "The tiffin basket", "The aunt had asked the neighbours' women to make nice food for the way", 640, 95, 600, GREEN),
   ], [
    B("Part six. Not very far from the station, there was a river. It was quite dry, except at a few places where there were small pools of water.",
      "Part 6: a dry river near the station, with small pools.", ("in", "p", "drop")),
    B("The owner of the cart suggested they stop there and have their meal, because they might not get water on the way. They agreed.",
      "The cartman said: eat here; there may be no water ahead.", ("out", "p"), ("in", "v1", "pop"), ("out", "v1"), ("in", "v2", "pop")),
    B("He asked for a part of his fare, so that he could go to the village and have his own meal. The elder brother gave him some money, and he left, promising to come back soon.",
      "He took some money to eat in the village and left.", ("out", "v2"), ("in", "v3", "pop"), ("walk", "cm", 1450, 352, 2.2)),
    B("The children were very hungry, and glad to have a chance for a bite. Their aunt had asked the women of the neighbourhood to make some nice food for them to eat on the way.",
      "Hungry, they opened the tiffin their aunt had arranged.", ("out", "v3"), ("in", "v4", "pop"), ("kb", 380, 330, 1.12, 3)),
    B("They opened the tiffin basket and began to eat.", "They began to eat.", ("pulse", "kids")),
   ]),
 S("Water that was no water", "Night", ["cart-road-day"], [
    ch("kids", "children", 380, 362, 300, show=True),
    ic("w1", "water-pot", 800, 330, 140),
    ic("w2", "dirty-stream", 1050, 400, 160),
    quote("w3", "But the water really was no water.", 640, 100, 600, color=RED),
    card("w4", "Not for people", "Thick with mud, and the urine and dung of cows, buffaloes and other cattle that drank there", 900, 110, 500, BROWN),
    card("w5", "Meal left half-eaten", "The stink was so strong they could not drink it", 640, 95, 520, RED),
   ], [
    B("They needed water to wash the food down. One of them went to the pool in the river bed nearby.", "They needed water; one went to the pool.",
      ("in", "w1", "pop"), ("move", "w1", 1000, 330, 1.6)),
    B("But the water really was no water.", "\"But the water really was no water.\"", ("in", "w2", "pop"), ("in", "w3", "zoom")),
    B("It was thick with mud, and with the urine and dung of the cows, buffaloes and other cattle that came to drink at the pool. That water was not meant for people at all.",
      "It was thick with mud and cattle dirt: not fit for people.", ("out", "w3"), ("in", "w4", "right"), ("kb", 1050, 380, 1.18, 2.5), ("shake", "w2")),
    B("The stink was so strong that they could not drink it. So they had to stop their meal before they were satisfied.",
      "The stink was too strong; they stopped eating, still hungry.", ("out", "w4"), ("kb", 640, 282, 1.0, 2), ("in", "w5", "pop")),
    B("Then they waited for the cartman. He did not come back for a long time, and all they could do was look for him in every direction.",
      "The cartman took a long time; they looked for him everywhere.", ("out", "w5"), ("walk", "kids", 520, 362, 2)),
   ]),
 S("The cartman takes the reins", "Night", ["cart-road-day"], [
    ic("cart", "bullock-cart", 640, 330, 200),
    card("x1", "4 or 5 miles", "The children drove; the cartman walked", 640, 95, 440, BROWN),
    card("x2", "Then he jumped in!", "He took the reins from their hands", 640, 95, 440, RED),
    card("x3", "Strange conduct", "He refused to hire out his cart for fear of pollution, but now he sat with them in the same cart", 900, 470, 620, PURPLE),
    label("x4", "They dared not ask him", 330, 470, 24, bgc="rgba(31,59,99,.92)"),
   ], [
    B("At last he came, and they started on their journey again. For some four or five miles, the children drove the cart and he walked on foot.",
      "He came back. For 4 or 5 miles the children drove and he walked.", ("in", "cart", "left"), ("in", "x1", "pop"), ("move", "cart", 760, 330, 3)),
    B("Then suddenly he jumped into the cart and took the reins from their hands.", "Suddenly he jumped into the cart and took the reins.",
      ("out", "x1"), ("in", "x2", "zoom"), ("shake", "cart")),
    B("The children thought this was rather strange. This man had refused to hire out his cart for fear of pollution. Now he had set aside all his religious scruples, his religious rules, and was sitting with them in the same cart.",
      "Strange: the man who feared pollution now sat with them.", ("in", "x3", "up"), ("kb", 760, 330, 1.12, 3)),
    B("But they dared not ask him any questions about it. They were anxious to reach Goregaon as quickly as possible, and for some time they were interested only in the moving cart.",
      "They dared not ask; they only wanted to reach Goregaon.", ("in", "x4", "up"), ("move", "cart", 900, 330, 3)),
   ], drift=[1.0, 1.08, -40, 0]),
 S("Darkness all around", "Night", ["cart-road-day", "cart-road-night"], [
    ic("cart", "bullock-cart", 900, 340, 200),
    card("n1", "No light, no people", "No street lights · no men, women or even cattle passing by", 640, 95, 600, NAVY),
    card("n2", "More than three hours", "…and still no sign of Goregaon", 640, 95, 480, RED),
    quote("n3", "We mustered all the courage we possessed.", 640, 470, 620, color=BLUE),
    ic("n4", "lantern", 300, 330, 130),
   ], [
    B("But soon there was darkness all around them.", "Soon there was darkness all around.", ("bg", 1, 3), ("in", "n4", "pop")),
    B("There were no street lights to break the darkness. No men, no women, not even cattle passing by, to make them feel that people were near.",
      "No street lights; no people or cattle passing by.", ("in", "n1", "drop")),
    B("They grew afraid of the loneliness around them, and their anxiety kept growing. They gathered all the courage they had.",
      "Afraid of the loneliness, they gathered all their courage.", ("in", "n3", "up"), ("kb", 900, 330, 1.12, 3)),
    B("They had travelled far from Masur. It was more than three hours, but there was no sign of Goregaon.", "More than three hours, and no sign of Goregaon.",
      ("out", "n1"), ("in", "n2", "pop"), ("move", "cart", 1000, 340, 3)),
   ], drift=[1.0, 1.08, -40, 0]),
 S("Fear of treachery", "Night", ["cart-road-night"], [
    ic("cart", "bullock-cart", 900, 340, 200),
    card("f1", "A strange thought", "Was the cartman planning treachery: taking them to a lonely spot to kill them?", 640, 95, 640, RED),
    card("f2", "Gold ornaments", "They wore a lot of gold, so the fear grew stronger", 330, 330, 380, GOLD),
    quote("f3", "It is not very far, we shall soon reach it.", 640, 100, 600, by="the cartman", color=BROWN),
    ic("f4", "tears", 640, 330, 110), label("f5", "10 p.m.: crying", 640, 420, 24, bgc="rgba(192,57,43,.92)"),
   ], [
    B("Then a strange thought arose in them. They suspected that the cartman was planning treachery, and that he was taking them to some lonely spot to kill them.",
      "They feared the cartman meant to take them somewhere lonely and kill them.", ("in", "f1", "drop"), ("shake", "cart")),
    B("They were wearing a lot of gold ornaments, and that made their suspicion stronger.", "Their gold ornaments made the fear stronger.", ("in", "f2", "left")),
    B("They kept asking him how far Goregaon was, and why they were so late. He kept saying: It is not very far, we shall soon reach it.",
      "He kept saying: \"It is not very far, we shall soon reach it.\"", ("out", "f1"), ("out", "f2"), ("in", "f3", "pop")),
    B("At about ten at night, finding no trace of Goregaon, the children started crying and shouting at the cartman. Their crying and wailing went on for a long time. The cartman made no reply.",
      "At 10 p.m. the children cried and shouted at him; he made no reply.", ("out", "f3"), ("in", "f4", "drop"), ("in", "f5", "up"), ("kb", 640, 330, 1.12, 3)),
   ], drift=[1.0, 1.08, -30, 0]),
 recap("Part 6 in pictures", "Night", ["cart-road-night"], [
    ("dirty-stream", "Dirty pool", "At the dry river, the only water was a dirty pool. Their meal stayed half-eaten.", "A dirty pool; the meal left half-eaten."),
    ("bullock-cart", "Takes the reins", "After four or five miles, the cartman jumped in and took the reins.", "The cartman jumped in."),
    ("lantern", "Darkness", "Darkness and loneliness. More than three hours, and no Goregaon.", "Darkness; no Goregaon."),
    ("tears", "10 p.m. tears", "Fear of treachery because of their gold. At ten at night they cried.", "Fear of treachery; crying at 10 p.m."),
   ], "Part six, in four pictures.", "Dirty pool, reins, darkness, tears.", "Dirty pool → Reins → Darkness → Tears."),
 # ------------------------------------------------------------------------------------------ 7 the toll hut
 S("Part 7 · A light far away", "Toll hut", ["cart-road-night"], [
    banner("p", "Part 7 · The toll-collector's hut", "Midnight", y=120, color=NAVY),
    ic("cart", "bullock-cart", 500, 360, 200),
    dict(id="light", kind="raw", x=1150, y=215, html='<div style="width:70px;height:70px;border-radius:50%;background:radial-gradient(#fff6c0 0,#ffd060 30%,rgba(255,190,60,.35) 55%,rgba(255,190,60,0) 72%)"></div>'),
    quote("l1", "Do you see that light? That is the light of the toll-collector. We will rest there for the night.", 640, 110, 760, by="the cartman", color=GOLD),
    card("l2", "Two more hours", "The light never seemed to come nearer", 640, 95, 460, NAVY),
   ], [
    B("Part seven: the toll-collector's hut.", "Part 7: the toll-collector's hut.", ("in", "p", "drop")),
    B("Suddenly they saw a light burning at some distance.", "Suddenly they saw a light far away.", ("out", "p"), ("in", "light", "zoom"), ("pulse", "light")),
    B("The cartman said: Do you see that light? That is the light of the toll-collector. We will rest there for the night.",
      "\"That is the light of the toll-collector. We will rest there.\"", ("in", "l1", "pop")),
    B("They felt some relief, and stopped crying.", "They felt relief and stopped crying.", ("pulse", "light")),
    B("But the light was far away, and they never seemed to reach it. It took them two hours to reach the toll-collector's hut.",
      "The light was far: it took two more hours.", ("out", "l1"), ("in", "l2", "pop"), ("move", "cart", 800, 340, 4)),
    B("The wait made them more anxious. They kept asking the cartman all sorts of questions: why it was taking so long, whether they were on the right road, and so on.",
      "Anxious, they kept asking: why so late? Is this the right road?", ("kb", 900, 300, 1.15, 3), ("pulse", "light")),
   ], drift=[1.0, 1.06, -20, 0]),
 S("Midnight at the toll hut", "Toll hut", ["toll-hut"], [
    ch("kids", "children", 330, 362, 300, show=True),
    ch("cm", "cartman", 820, 352, 330, show=True, flip=True),
    card("h1", "Midnight", "At the foot of a hill, on the other side of it. Many bullock carts resting there", 640, 95, 620, NAVY),
    card("h2", "Hungry, but no water", "They asked the driver if they could get water", 640, 95, 520, RED),
    quote("h3", "Say you are Mohammedans and try your luck.", 760, 100, 620, by="the cartman", color=BROWN),
   ], [
    B("At last, by midnight, the cart reached the toll-collector's hut. It stood at the foot of a hill, on the far side of it. Many bullock carts were resting there for the night.",
      "By midnight they reached the hut at the foot of a hill.", ("in", "h1", "drop")),
    B("The children were extremely hungry and badly wanted to eat. But again there was the question of water. So they asked their driver whether they could get some water.",
      "Very hungry, but again the question of water.", ("out", "h1"), ("in", "h2", "pop")),
    B("He warned them that the toll-collector was a Hindu. If they told the truth and said they were Mahars, there was no chance of getting water.",
      "The toll-collector is a Hindu: no water for Mahars.", ("kb", 820, 320, 1.12, 2)),
    B("He said: Say you are Mohammedans, and try your luck.", "\"Say you are Mohammedans and try your luck.\"", ("out", "h2"), ("in", "h3", "zoom")),
   ]),
 S("\"Who has kept water for you?\"", "Toll hut", ["toll-hut"], [
    ch("kids", "children", 330, 362, 300, show=True),
    label("u1", "\"Who are you?\"  ·  \"We are Musalmans.\"", 640, 95, 26, bgc="rgba(31,59,99,.92)"),
    card("u2", "He spoke Urdu", "which he knew very well, to leave no doubt", 1000, 220, 400, GREEN),
    quote("u3", "Who has kept water for you? There is water on the hill, if you want to go and get it; I have none.", 760, 120, 760, by="the toll-collector (curt: rudely short)", color=RED),
    ic("u4", "closed-door", 1100, 380, 130),
    card("u5", "The brother's answer", "He only told them to lie down", 640, 95, 440, NAVY),
   ], [
    B("On his advice, Bhim went to the toll-collector's hut and asked him for some water. Who are you? asked the toll-collector. He replied that they were Musalmans.",
      "\"Who are you?\" \"We are Musalmans.\"", ("in", "u1", "drop"), ("kb", 1000, 300, 1.12, 2)),
    B("He spoke to him in Urdu, which he knew very well, so that there was no doubt that he was a real Musalman.", "He spoke Urdu to leave no doubt.", ("in", "u2", "pop")),
    B("But the trick did not work. The reply was curt, that is, rudely short. Who has kept water for you? There is water on the hill, if you want to go and get it. I have none.",
      "\"Who has kept water for you? … I have none.\"", ("out", "u1"), ("out", "u2"), ("kb", 640, 282, 1.0, 1.5), ("in", "u3", "zoom"), ("in", "u4", "pop")),
    B("With this, he sent the boy away. He went back to the cart and told his brother the reply.", "Sent away, he told his brother.", ("out", "u3")),
    B("Ambedkar does not know what his brother felt. All his brother did was tell them to lie down.", "His brother only told them to lie down.", ("in", "u5", "pop"), ("kb", 330, 330, 1.12, 2.5)),
   ]),
 S("A night without food", "Toll hut", ["toll-hut"], [
    ic("cart", "bullock-cart", 400, 380, 190),
    card("y1", "Beds in the cart", "Bullocks unyoked; the cart sloping on the ground; beds spread on its planks", 640, 95, 640, BROWN),
    quote("y2", "we could get no water because we were untouchables", 760, 110, 700, color=RED),
    card("y3", "Two sleep, two watch", "The elder brother's misgivings: anything might happen", 960, 300, 420, NAVY),
    ic("y4", "lantern", 960, 450, 90),
   ], [
    B("The bullocks were unyoked, and the cart was set down, sloping on the ground. They spread their beds on the planks inside the cart and lay down to rest.",
      "They lay down on the planks inside the cart.", ("in", "y1", "pop")),
    B("Now that they had reached a safe place, they did not mind what happened. But their minds kept turning to what had just happened.", "Safe now, but their minds went back to it.", ("kb", 400, 360, 1.12, 3)),
    B("There was plenty of food with them. Hunger was burning inside them. And yet they had to sleep without food. Because they could get no water. And they could get no water because they were untouchables.",
      "Plenty of food, burning hunger: no water, because they were untouchables.", ("out", "y1"), ("in", "y2", "zoom")),
    B("That was the last thought in their minds.", "That was their last thought.", ("pulse", "y2"), ("kb", 640, 282, 1.0, 2)),
    B("But the elder brother had his misgivings, his doubts. He said it was not wise for all four of them to sleep, because anything might happen. So at any time two would sleep and two would keep watch.",
      "The elder brother said: two sleep, two keep watch.", ("out", "y2"), ("in", "y3", "right"), ("in", "y4", "pop")),
    B("And so they spent the night at the foot of that hill.", "So they spent the night at the foot of the hill.", ("tint", "rgba(8,18,60,.35)", 3)),
   ]),
 recap("Part 7 in pictures", "Toll hut", ["toll-hut"], [
    ("lantern", "Light", "A light far away: the toll hut. Two more hours, and they reached it at midnight.", "The light; midnight at the hut."),
    ("megaphone-shout", "\"Musalmans\"", "Say you are Mohammedans, said the cartman. Bhim spoke Urdu.", "\"We are Musalmans,\" in Urdu."),
    ("closed-door", "\"I have none\"", "Who has kept water for you? A curt refusal.", "\"I have none.\""),
    ("water-pot", "No water", "Food, but no water, because they were untouchables. Two slept, two kept watch.", "No water, no food; two watched."),
   ], "Part seven, in four pictures.", "Light, Musalmans, I have none, no water.", "Light → \"Musalmans\" → \"I have none\" → No water."),
 # ------------------------------------------------------------------------------------------ 8 Goregaon
 S("Part 8 · Goregaon at last", "Goregaon", ["toll-hut", "cart-road-day"], [
    banner("p", "Part 8 · Goregaon at last", "And the mystery of the missing letter", y=120, color=GREEN),
    ch("kids", "children", -300, 362, 300, show=True),
    ch("dad", "father", 1450, 352, 330, show=True, flip=True),
    card("o1", "5 a.m.", "The cartman wanted to start. \"No: not before eight o'clock!\"", 640, 95, 560, BROWN),
    card("o2", "8 a.m. → 11 a.m.", "They left at eight and reached Goregaon at eleven", 640, 95, 520, GREEN),
    card("o3", "\"No intimation!\"", "Father was surprised: he had received no information of their coming", 900, 95, 460, RED),
    card("o4", "The servant's fault", "He had received their letter, but had failed to give it to the father", 640, 470, 600, RED),
    ic("o5", "sun-and-moon", 1120, 330, 120),
   ], [
    B("Part eight. Early at five in the morning, the cartman came and suggested they start for Goregaon.", "Part 8: at 5 a.m. the cartman wanted to start.", ("in", "p", "drop"), ("tint", "rgba(8,18,60,.35)", 0.1), ("tint", "rgba(8,18,60,0)", 4)),
    B("They flatly refused. They told him they would not move until eight o'clock. They did not want to take any chances. He said nothing.",
      "They flatly refused to move before eight: no chances.", ("out", "p"), ("in", "o1", "pop")),
    B("So they left at eight, and reached Goregaon at eleven.", "They left at 8 and reached Goregaon at 11.",
      ("out", "o1"), ("in", "o2", "pop"), ("bg", 1, 1.6), ("in", "o5", "spin"), ("walk", "kids", 380, 362, 2.6)),
    B("Their father was surprised to see them. He said he had received no intimation, no information, that they were coming.", "Father was surprised: \"I got no information!\"",
      ("out", "o2"), ("out", "o5"), ("walk", "dad", 900, 352, 2), ("in", "o3", "pop")),
    B("The children protested that they had sent word. The father denied it.", "They said they had written; he denied it.", ("shake", "o3")),
    B("Later it was found that the fault was the father's servant's. He had received their letter, but had failed to give it to the father. Remember the peon? This was him.",
      "Later: the servant had the letter but never gave it.", ("in", "o4", "up"), ("kb", 640, 330, 1.08, 3)),
   ]),
 recap("Part 8 in pictures", "Goregaon", ["cart-road-day"], [
    ("wall-clock-gears", "Not before 8", "At five the cartman wanted to start; they refused to move before eight.", "Not before eight!"),
    ("sun-and-moon", "11 a.m.", "They reached Goregaon at eleven in the morning.", "Goregaon at 11 a.m."),
    ("thief-hand", "Servant's fault", "Father had no information: the servant had kept the letter.", "The servant's fault."),
   ], "Part eight, in three pictures.", "Eight, eleven, the servant's fault.", "Not before 8 → 11 a.m. → Servant's fault."),
 # ------------------------------------------------------------------------------------------ 9 what it meant
 S("Part 9 · An indelible impression", "Meaning", ["satara-home"], [
    banner("p", "Part 9 · What it meant to him", "A boy of nine", y=120, color=RED),
    quote("i1", "This incident has a very important place in my life.", 640, 110, 680, color=RED),
    card("i2", "Age nine", "An indelible impression: it could never be wiped from his mind", 330, 330, 420, PURPLE),
    card("i3", "He already knew", "that he was an untouchable, and that untouchables faced indignities and discrimination", 950, 330, 460, NAVY),
   ], [
    B("Part nine. Now Ambedkar tells us what this journey meant to him.", "Part 9: what the journey meant to him.", ("in", "p", "drop"), ("tint", "rgba(20,14,6,.4)", 1)),
    B("He says: this incident has a very important place in my life.", "\"This incident has a very important place in my life.\"", ("out", "p"), ("in", "i1", "pop")),
    B("He was a boy of nine when it happened. But it left an indelible impression on his mind, a mark that could never be wiped out.",
      "He was nine; it left an indelible impression.", ("in", "i2", "left")),
    B("Even before this incident, he knew he was an untouchable, and that untouchables had to bear certain indignities and discriminations.",
      "Before it, he already knew untouchables faced discrimination.", ("in", "i3", "right")),
   ]),
 S("At school: the gunny cloth", "Meaning", ["satara-home"], [
    card("q1", "In the corner", "He could not sit among his classmates by his rank in class; he sat in a corner, by himself", 330, 120, 460, NAVY),
    card("q2", "His own gunny cloth", "A separate piece of sack cloth to squat on in the classroom", 950, 120, 460, BROWN),
    card("q3", "Nobody would touch it", "The school's cleaner would not touch it, so Bhim carried it home every evening and brought it back the next day", 640, 400, 720, RED),
   ], [
    B("For instance, at school he could not sit among his classmates according to his rank in the class. He had to sit in a corner by himself.",
      "At school he had to sit in a corner, by himself.", ("in", "q1", "left"), ("tint", "rgba(20,14,6,.4)", 0.1)),
    B("He had to have a separate piece of gunny cloth, that is, sack cloth, to squat on in the classroom.", "He sat on his own piece of gunny cloth.", ("in", "q2", "right")),
    B("The servant employed to clean the school would not touch the gunny cloth he used. So he had to carry it home every evening and bring it back the next day.",
      "The cleaner would not touch it: he carried it home and back every day.", ("in", "q3", "up"), ("kb", 640, 400, 1.08, 3)),
   ]),
 S("No peon, no water", "Meaning", ["satara-home"], [
    card("z1", "Other children", "Thirsty? Ask the teacher, go to the tap, open it and drink", 330, 120, 460, GREEN),
    card("z2", "Bhim", "Could not touch the tap. A touchable person had to open it for him; the teacher's permission was not enough", 950, 120, 480, RED),
    card("z3", "The school peon", "the only person the teacher could send. If the peon was not there, Bhim went without water", 640, 330, 620, NAVY),
    quote("z4", "No peon, no water.", 640, 470, 460, color=RED),
    ic("z5", "water-pot", 1120, 330, 120),
   ], [
    B("At school, when children of the touchable classes were thirsty, they could go out to the water tap, open it, and drink. All they needed was the teacher's permission.",
      "Other children: teacher's permission, then the tap.", ("in", "z1", "left"), ("tint", "rgba(20,14,6,.4)", 0.1)),
    B("His position was different. He could not touch the tap. Unless a touchable person opened it for him, he could not quench his thirst. For him, the teacher's permission was not enough.",
      "He could not touch the tap; permission was not enough.", ("in", "z2", "right")),
    B("The school peon had to be there, because he was the only person the class teacher could use for this. If the peon was not available, he had to go without water.",
      "Only the peon could open it; no peon meant no water.", ("in", "z3", "up"), ("in", "z5", "pop")),
    B("He sums it up in one line: no peon, no water.", "\"No peon, no water.\"", ("in", "z4", "zoom"), ("kb", 640, 450, 1.1, 2)),
   ]),
 S("At home: sisters did it all", "Meaning", ["satara-home"], [
    card("hh1", "Washing clothes", "done by his sisters: no washerman would wash an untouchable's clothes", 330, 130, 460, BLUE),
    card("hh2", "Cutting hair", "done by his elder sister, who became an expert barber: no barber would shave an untouchable", 950, 130, 480, PURPLE),
    label("hh3", "There were washermen and barbers in Satara, and the family could pay them", 640, 340, 24, bgc="rgba(31,59,99,.92)"),
    banner("hh4", "\"…because we were untouchables\"", "", y=450, color=RED),
   ], [
    B("At home, the washing of clothes was done by his sisters. It was not that there were no washermen in Satara, and not that they could not pay them. It was because they were untouchables, and no washerman would wash the clothes of an untouchable.",
      "Sisters washed the clothes: no washerman would wash for untouchables.", ("in", "hh1", "left"), ("tint", "rgba(20,14,6,.4)", 0.1)),
    B("The cutting of hair and the shaving of the boys, including him, was done by their elder sister. She had become quite an expert barber by practising on them.",
      "His elder sister cut the boys' hair, and became an expert barber.", ("in", "hh2", "right")),
    B("Again, there were barbers in Satara, and they could pay them. But no barber would agree to shave an untouchable.", "No barber would shave an untouchable.",
      ("in", "hh3", "up"), ("in", "hh4", "zoom")),
   ]),
 S("The shock", "Meaning", ["cart-road-night"], [
    quote("sh1", "But this incident gave me a shock such as I had never received before.", 640, 140, 760, color=RED),
    card("sh2", "It made him think", "about untouchability, which before was just 'a matter of course': accepted without thinking, by touchables and untouchables alike", 640, 380, 760, NAVY),
   ], [
    B("All this he knew. But this incident gave him a shock such as he had never received before.", "\"A shock such as I had never received before.\"", ("in", "sh1", "zoom")),
    B("It made him think about untouchability. Before this incident, untouchability was for him a matter of course, something accepted without thinking, as it is with many touchables as well as untouchables.",
      "It made him think about untouchability, no longer 'a matter of course'.", ("in", "sh2", "up"), ("kb", 640, 330, 1.1, 4)),
    B("That is the end of the story. This shock was the seed of his lifelong fight against untouchability.", "The seed of his lifelong fight.", ("pulse", "sh1")),
   ], drift=[1.0, 1.06, 0, -10]),
 recap("Part 9 in pictures", "Meaning", ["satara-home"], [
    ("pile-of-papers", "Corner", "At school: a corner seat and his own gunny cloth, carried home every day.", "Corner seat, gunny cloth."),
    ("water-pot", "No peon, no water", "He could not touch the tap: no peon, no water.", "No peon, no water."),
    ("thimble-tape", "Sisters", "Sisters washed clothes and cut hair: no washerman or barber would serve them.", "Sisters as washermen and barbers."),
    ("broken-heart", "The shock", "The journey gave him a shock that made him think about untouchability.", "The shock that made him think."),
   ], "Part nine, in four pictures.", "Corner, no peon no water, sisters, the shock.", "Corner → No peon, no water → Sisters → Shock."),
 # ------------------------------------------------------------------------------------------ 10 the whole story and the exam
 S("The whole story in one line", "Recap", ["cart-road-day"], [
    banner("w0", "The whole journey", "Nine pictures, nine parts", y=95, color=BROWN),
   ] + [dict(id=f"w{i + 1}", kind="raw", x=110 + 132 * i, y=300, html=(
        f'<div style="width:118px;height:118px;border-radius:50%;background:rgba(255,250,236,.96);border:5px solid {GOLD};display:flex;'
        f'align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(0,0,0,.3)"><img src="file://{ART}/icons/{n}.png" style="height:84px"></div>'))
        for i, n in enumerate(["rank-ladder", "water-pot", "train", "closed-door", "double-coins", "dirty-stream", "lantern", "sun-and-moon", "broken-heart"])]
    + [label("wl", "Family → Satara → Train → Masur → Cart → Dirty pool → Toll hut → Goregaon → Shock", 640, 420, 22)], [
    B("Let's run through the whole story once, picture by picture.", "The whole story, picture by picture.", ("in", "w0", "drop")),
    B("The family: Dapoli, the Army, and Satara. Then Satara in nineteen hundred and one: no mother, the father away, and the children cooking pulav.",
      "Family; Satara 1901.", ("in", "w1", "pop"), ("in", "w2", "pop")),
    B("The train journey to Masur. At Masur, we are Mahars, and the station master turns away. Then no cart, until the children agree to drive it themselves at double the fare.",
      "Train; Masur; the cart.", ("in", "w3", "pop"), ("in", "w4", "pop"), ("in", "w5", "pop")),
    B("The dirty pool, the dark road and the fear, the toll hut where there was no water for them, Goregaon at eleven, and the shock that stayed with him all his life.",
      "Dirty pool; toll hut; Goregaon; the shock.", ("in", "w6", "pop"), ("in", "w7", "pop"), ("in", "w8", "pop"), ("in", "w9", "pop"), ("in", "wl", "up")),
   ], tint0="rgba(20,14,6,.4)"),
 S("From the story to the exam", "Recap", ["masur-station"], [
    card("x1", "Short notes (5 marks)", "Station master at Masur · Ambedkar's father · The cart driver · Water issue · Ambedkar and his brothers · Social injustice · The train journey",
         330, 220, 540, BLUE),
    card("x2", "Long answers (10 marks)", "Caste discrimination at Masur · The bullock-cart journey · Circumstances of the train journey · Why the aunt looked after them · How he introduces his father's family · Ritual purity and caste · Lessons he learnt",
         950, 220, 560, RED),
    label("x3", "Dec 2025 paper: 2 short notes + 2 long answers from this lesson", 640, 470, 24, bgc="rgba(185,119,46,.95)"),
   ], [
    B("Now, how does this story turn into exam marks? These are the questions predicted from this lesson.", "From the story to the exam.", ("tint", "rgba(20,14,6,.45)", 0.1)),
    B("Short notes, five marks each: the station master at Masur, Ambedkar's father, the cart driver, the water issue, Ambedkar and his brothers, social injustice, and the train journey.",
      "Short notes: station master, father, cart driver, water, brothers, injustice, train.", ("in", "x1", "left")),
    B("Long answers, ten marks each: caste discrimination at Masur station, the bullock-cart journey, the circumstances leading to the train journey, why the aunt looked after the children, how he introduces his father's family, ritual purity and caste, and the lessons he learnt.",
      "Long answers: Masur, the cart, the train journey, the aunt, the family, ritual purity, lessons.", ("in", "x2", "right")),
    B("In the December twenty twenty-five paper, two short notes and two long answers came from this one lesson. So every part you saw today is worth marks.",
      "Dec 2025: two short notes and two long answers from this lesson.", ("in", "x3", "up")),
   ]),
 S("Which part answers which question", "Recap", ["masur-station"], [
    card("y1", "Parts 1–2", "Father's family · Why the aunt looked after them", 230, 130, 360, BROWN),
    card("y2", "Part 3", "The train journey and its circumstances", 640, 130, 360, BLUE),
    card("y3", "Parts 4–5", "Station master · Caste discrimination at Masur · Cart driver", 1050, 130, 360, RED),
    card("y4", "Parts 6–7", "The cart journey · Water issue · Ritual purity", 230, 360, 360, PURPLE),
    card("y5", "Part 8", "The brothers' courage · The servant's fault", 640, 360, 360, GREEN),
    card("y6", "Part 9", "Social injustice · Lessons he learnt", 1050, 360, 360, NAVY),
   ], [
    B("Here is the map. For his father's family and why the aunt looked after them, use parts one and two. For the train journey, part three.",
      "Family and aunt: Parts 1–2. Train journey: Part 3.", ("tint", "rgba(20,14,6,.45)", 0.1), ("in", "y1", "pop"), ("in", "y2", "pop")),
    B("For the station master, caste discrimination at Masur, and the cart driver, use parts four and five. For the cart journey, the water issue and ritual purity, parts six and seven.",
      "Masur and the cart driver: Parts 4–5. Cart journey and water: Parts 6–7.", ("in", "y3", "pop"), ("in", "y4", "pop")),
    B("For the brothers, part eight, and for social injustice and the lessons he learnt, part nine.",
      "Brothers: Part 8. Injustice and lessons: Part 9.", ("in", "y5", "pop"), ("in", "y6", "pop")),
    B("Watch the story once more before the exam, and the answers will write themselves. All the best!", "Watch it once more before the exam. All the best!",
      *[("pulse", f"y{i}") for i in range(1, 7)]),
   ]),
]

LESSONS = [dict(n=3, id="eng-goregaon-full", file="english-3-on-the-way-to-goregaon-full-story",
                title="On the Way to Goregaon — Dr B. R. Ambedkar (full story)", lang="en-IN", pace=1.05,
                speaker="shreya", temperature=0.8, map=MAP, slides=SLIDES)]

# the opening he checks first (3 Dec 2026): title, about the lesson, Part 1 and its recap
SAMPLE = dict(LESSONS[0], id="eng-goregaon-sample", file="goregaon-opening-sample", slides=[SLIDES[i] for i in (0, 3, 4, 5)])
