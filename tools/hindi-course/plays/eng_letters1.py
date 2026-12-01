# English Lesson 4: business letters 1 — principles, layout, letter of enquiry, quotation. Pure English.
# Sources: notes/english/harvest-ii-workbook.md pp.1-12, notes/english/model-business-letters.md,
# papers/english-sem3-dec-2025/answers.md Q3(1), Q3(2) (Dec 2025 paper 54302, Part II).
MAP = ["Basics", "Layout", "Enquiry", "Quotation", "Recap"]
BLUE, GREEN, RED, GOLD, PURPLE = "#2c5d9e", "#1f7a5a", "#c0392b", "#b9772e", "#7b4bb3"

# the layout page: (id, label, text, x, y, w, size, label_x)
PARTS = [
    ("lh", "Letter Head", "CHETAN BOOKS · P.B. Road, DAVANAGERE – 577 002", 560, 64, 640, 21, 1060),
    ("ref", "Reference", "Ref. No: CBD/218/2025", 240, 116, 300, 20, 560),
    ("date", "Date", "12 July 2025", 240, 158, 300, 20, 560),
    ("to", "To Address", "SUBHASH PUBLICATIONS, No. 234, Avenue Road, BENGALURU – 560 002", 270, 210, 360, 19, 590),
    ("sal", "Salutation", "Dear Sir,", 240, 262, 300, 20, 560),
    ("sub", "Subject", "Sub: Enquiry about your publications.", 560, 304, 520, 20, 1000),
    ("body", "Body", "We are interested in buying books published by you. We want to know the following details of your books: …", 560, 356, 760, 18, 1085),
    ("close", "Complimentary Close", "Thank you.   Yours faithfully,", 240, 410, 300, 20, 600),
    ("sign", "Signature", "(GURUCHETAN A.M.)  Proprietor", 240, 452, 320, 20, 560),
    ("encl", "Enclosure", "Encl: Brochure", 240, 494, 300, 18, 560),
]
SAY = {
    "lh": ("At the very top is the letter head. It has the name of the firm, its address, email, website and phone number. "
           "Most companies use a printed letter head with their name, logo and address.",
           "Top: the letter head. Firm's name, address, email, website, phone."),
    "ref": ("Below it, on the left, is the reference number. It shows the letter number, the department and the year. "
            "It helps the firm find the letter later. For example, C B D slash 218 slash 2025.",
            "Reference number, left side: letter number, department, year."),
    "date": ("Next comes the date. Write the day, the full name of the month, and the full year. Do not use short forms. "
             "For example, 12 July 2025.",
             "Date: day, full month name, full year. No short forms."),
    "to": ("Then the to address. This is the name and full address of the person or firm who will receive the letter. "
           "It is written on the left, below the date.",
           "To address: name and full address of the receiver, on the left."),
    "sal": ("Next is the salutation, which means the greeting. A business letter is formal, so write Dear Sir, or Dear Mister "
            "followed by the surname. For a firm, we use Messrs. If you do not know the reader, write Dear Customer.",
            "Salutation: Dear Sir, or Dear Mr plus surname. Formal."),
    "sub": ("Then the subject line. In one line, it tells the reader what the letter is about. It comes after the salutation "
            "and before the body. Remember this. It can come as a question.",
            "Subject: one line, after the salutation and before the body."),
    "body": ("Then the body. This is the main message. Introduce the main point, explain it in detail, and then conclude. "
             "Keep the paragraphs short and clear.",
             "Body: introduce the message, explain it, conclude it."),
    "close": ("Then the complimentary close. It is a polite way of saying goodbye. The standard close for a business letter is "
              "Yours faithfully. Yours sincerely is used when the writer knows the reader a little.",
              "Close: 'Yours faithfully' is standard for business letters."),
    "sign": ("Then the signature, with the name and the designation, such as Proprietor or Sales Manager. The signature shows "
             "that the writer takes responsibility for everything in the letter.",
             "Signature, name and designation, e.g. Proprietor."),
    "encl": ("And at the end, if something is sent with the letter, like a brochure or a pamphlet, we write its name after "
             "the word Enclosure.",
             "Enclosure: list anything sent with the letter, like a brochure."),
}

layout_els, layout_beats = [], []
for pid, lab, text, x, y, w, size, lx in PARTS:
    layout_els.append(dict(id=pid, kind="text", t=text, x=x, y=y, w=w, size=size, color="#1d2433"))
    layout_els.append(dict(id="L" + pid, kind="chip", t=lab, x=lx, y=y, size=17, color=BLUE))
    say, en = SAY[pid]
    lo, hi = x - w / 2 - 20, lx + 100  # frame the part and its label together
    zoom = round(min(1.4, 1200 / (hi - lo)), 2)
    layout_beats.append(dict(do=[("clear",), ("in", pid, "left"), ("in", "L" + pid, "pop"), ("arrow", "L" + pid, pid, None, GOLD),
                                 ("cam", (lo + hi) / 2, y, zoom)], say=say, en=en))
layout_beats.append(dict(do=[("cam", 640, 282, 1), ("clear",), ("key", "10 parts")],
                         say="Now look at the whole page. Letter head, reference, date, to address, salutation, subject, body, "
                             "close, signature and enclosure. Every business letter uses this same frame, whether it is an "
                             "enquiry or a quotation.",
                         en="The full page: the same frame for every business letter."))

LESSONS = [dict(n=4, id="eng-letters-1", file="english-4-letters-layout-enquiry-quotation",
                title="Business Letters 1 — Layout, Enquiry, Quotation", map=MAP, lang="en-IN", pace=0.82, slides=[
 # ------------------------------------------------------------------ basics
 dict(kind="scene", title="Business letters: how buying and selling talks", section="Basics", theme="sky", els=[
   dict(id="hd", kind="head", t="Part II · Writing Skills", x=640, y=80, size=44),
   dict(id="six", kind="text", t="6 questions × 5 marks = 30 marks · no choice", x=640, y=140, w=900, size=26, color=RED),
   dict(id="buyer", t="🏪", x=200, y=290, size=100, idle=True),
   dict(id="buyerl", kind="text", t="Buyer (shop)", x=200, y=375, w=260, size=24),
   dict(id="seller", t="🏭", x=1080, y=290, size=100, idle=True),
   dict(id="sellerl", kind="text", t="Seller (company)", x=1080, y=375, w=280, size=24),
   dict(id="c1", kind="chip", t="1 Enquiry", color=BLUE, x=640, y=215, size=22),
   dict(id="c2", kind="chip", t="2 Quotation", color=GREEN, x=640, y=265, size=22),
   dict(id="c3", kind="chip", t="3 Order", color=GOLD, x=640, y=315, size=22),
   dict(id="c4", kind="chip", t="4 Complaint", color=RED, x=640, y=365, size=22),
   dict(id="c5", kind="chip", t="5 Circular", color=PURPLE, x=640, y=415, size=22),
   dict(id="c6", kind="chip", t="6 Commercial terms", color="#555", x=640, y=465, size=22),
  ], beats=[
   dict(do=[("in", "hd", "zoom"), ("in", "six", "up")],
        say="Hello friends. Part Two of your English paper is Writing Skills. It has six questions. Each question carries "
            "five marks, so thirty marks in all. And there is no choice. You must write all six.",
        en="Part II: six questions, five marks each, thirty marks, no choice."),
   dict(do=[("in", "buyer", "left"), ("in", "buyerl", "up"), ("in", "seller", "right"), ("in", "sellerl", "up")],
        say="When a buyer and a seller cannot meet face to face, they talk through letters and emails. "
            "This is called business communication.",
        en="When buyer and seller can't meet, they talk through letters and emails."),
   dict(do=[("in", "c1", "pop"), ("flow", "buyer", "seller", "✉️", 2), ("in", "c2", "pop"), ("flow", "seller", "buyer", "✉️", 2), ("in", "c3", "pop")],
        say="Your workbook puts it simply. An enquiry is made, a quotation is received, an order is placed, the goods are "
            "received, and payment is made. So every business deal begins with a letter.",
        en="An enquiry is made, a quotation comes, an order is placed."),
   dict(do=[("in", "c4", "pop"), ("in", "c5", "pop"), ("in", "c6", "pop"), ("key", "Enquiry"), ("key", "Quotation")],
        say="The six questions in your paper follow this order. Enquiry, quotation, order, complaint, circular, and "
            "commercial terms. In this video, we will learn the layout of a letter first, and then the first two letters, "
            "the enquiry and the quotation.",
        en="Today: the letter layout, then enquiry and quotation letters."),
  ]),
 dict(kind="points", title="5 principles of a good business letter", section="Basics", lines=[
  "• **Structure:** neat layout, good paper, proper margins",
  "• **Content:** clear, brief, to the point — no double meaning",
  "• **Clarity & brevity:** concrete words → “I received your letter **yesterday**”, not “recently”",
  "• **Formal courtesy:** always polite — please, thank you, sorry",
  "• **You attitude:** “**You** can avail round-the-clock service”, not “We will be open 24 hours”",
  "🔑 Business letters are more formal than personal letters"],
  beats=[
   dict(show=0, say="First, the five principles of a good business letter. One, structure. The layout should be neat, the paper "
                    "should be good, and the margins should be proper.",
        en="1. Structure: neat layout, good paper, proper margins."),
   dict(show=1, say="Two, content. This is the most important principle. The message should be clear, brief and to the point, "
                    "so that it cannot have a second meaning.",
        en="2. Content: clear, brief, to the point."),
   dict(show=2, say="Three, clarity and brevity. Use exact words. Your workbook gives an example. Do not write, I received your "
                    "letter recently. Write, I received your letter yesterday.",
        en="3. Clarity: say 'yesterday', not 'recently'."),
   dict(show=3, say="Four, formal courtesy, which means politeness. Use please, thank you, and sorry. Even if a customer writes "
                    "rudely, your reply must be polite.",
        en="4. Courtesy: please, thank you, sorry. Always polite."),
   dict(show=4, say="Five, the you attitude. Write about the reader's benefit. Instead of, we will be open twenty four hours, "
                    "write, you can avail round the clock service.",
        en="5. You attitude: write from the reader's side."),
   dict(show=5, say="And remember, a business letter is much more formal than a personal letter.",
        en="Business letters are more formal than personal ones."),
  ]),
 # ------------------------------------------------------------------ layout
 dict(kind="scene", title="The layout: a business letter builds itself", section="Layout", theme="paper", els=layout_els, beats=[
   dict(do=[], say="Now the most important thing, the layout of the letter. We will build a real model letter from Chetan Books, "
                   "Davangere, one part at a time, each in its correct place.",
        en="Now the layout. We build a real model letter, part by part."),
   *layout_beats]),
 dict(kind="points", title="Small rules that win marks", section="Layout", lines=[
  "• **Open punctuation:** no commas or full stops at the end of address lines",
  "• Firm → **Messrs**  ·  person → **Dear Mr / Ms** + surname  ·  unknown → **Dear Customer**",
  "• Reply letters: **Our Ref. No.** and **Your Ref. No.** in one line with the date",
  "• **Attention line** (optional): Attention: D K Sharma, Sales Manager",
  "• Close on the left: **Yours faithfully,** → signature → (NAME) → designation"],
  beats=[
   dict(show=0, say="Here are some small rules that win marks. One, open punctuation. Today we do not put commas or full stops "
                    "at the end of the address lines.",
        en="Open punctuation: no commas at the end of address lines."),
   dict(show=1, say="Two, when you write to a firm, use Messrs. When you write to a person, use Dear Mister or Dear Miss with "
                    "the surname. If you do not know the reader, write Dear Customer.",
        en="Messrs for a firm; Dear Mr or Ms plus surname for a person."),
   dict(show=2, say="Three, in a reply letter, like a quotation, write Our Ref. Number, Your Ref. Number, and the date in one line.",
        en="Replies show Our Ref. No. and Your Ref. No. with the date."),
   dict(show=3, say="Four, the attention line. For example, Attention, D K Sharma, Sales Manager. It is optional, but it helps "
                    "the letter reach the right person quickly.",
        en="Optional attention line, e.g. Attention: Sales Manager."),
   dict(show=4, say="And five, the close is now written on the left side. Yours faithfully, then the signature, then the name in "
                    "brackets, and the designation below it.",
        en="Close on the left: Yours faithfully, signature, name, designation."),
  ]),
 dict(kind="scene", title="Quick check: the layout", section="Layout", theme="night", els=[
   dict(id="q1", kind="quiz", t="Where does the subject line go?", ans="After the salutation, before the body", x=640, y=250),
  ], beats=[
   dict(do=[("quiz", "q1", 5)], say="Let us test ourselves. Where does the subject line go? Think for five seconds.",
        en="Quiz: where does the subject line go? Five seconds."),
   dict(do=[("reveal", "q1"), ("key", "Sub: after Dear Sir")],
        say="The answer is: after the salutation and before the body. That means just below Dear Sir.",
        en="Answer: after the salutation, before the body."),
  ]),
 # ------------------------------------------------------------------ enquiry
 dict(kind="scene", title="Letter of Enquiry: where business begins", section="Enquiry", theme="sky", els=[
   dict(id="hd", kind="head", t="All business begins with an enquiry", x=640, y=72, size=38),
   dict(id="buyer", t="🏪", x=190, y=250, size=110, idle=True),
   dict(id="buyerl", kind="text", t="Buyer asks", x=190, y=340, w=240, size=24),
   dict(id="seller", t="🏭", x=1090, y=250, size=110, idle=True),
   dict(id="sellerl", kind="text", t="Seller answers later", x=1090, y=340, w=280, size=24),
   dict(id="k1", kind="chip", t="price", color=BLUE, x=470, y=170, size=21),
   dict(id="k2", kind="chip", t="quality / type", color=BLUE, x=650, y=170, size=21),
   dict(id="k3", kind="chip", t="discount", color=BLUE, x=830, y=170, size=21),
   dict(id="k4", kind="chip", t="mode of payment", color=GREEN, x=470, y=400, size=21),
   dict(id="k5", kind="chip", t="warranty", color=GREEN, x=660, y=400, size=21),
   dict(id="k6", kind="chip", t="transport · tax", color=GREEN, x=840, y=400, size=21),
   dict(id="k7", kind="chip", t="time for supply", color=RED, x=650, y=460, size=21),
  ], beats=[
   dict(do=[("in", "hd", "zoom")], say="Now the first letter, the letter of enquiry. Your workbook says that all business activities "
                                        "begin with enquiries.",
        en="Letter 1: the enquiry. All business begins with an enquiry."),
   dict(do=[("in", "buyer", "left"), ("in", "buyerl", "up"), ("in", "seller", "right"), ("in", "sellerl", "up"),
            ("flow", "buyer", "seller", "✉️", 3), ("arrow", "buyer", "seller", "Enquiry", BLUE), ("key", "Buyer → Seller")],
        say="Who writes an enquiry? The buyer writes it to the seller. In fact, any trader, businessman, buyer or seller "
            "may write a letter of enquiry to another.",
        en="The buyer writes it to the seller, asking for details."),
   dict(do=[("in", "k1", "pop"), ("in", "k2", "pop"), ("in", "k3", "pop")],
        say="What does an enquiry ask about? The price of the goods, their quality and type, and the discount.",
        en="It asks about price, quality or type, and discount."),
   dict(do=[("in", "k4", "pop"), ("in", "k5", "pop"), ("in", "k6", "pop"), ("in", "k7", "pop")],
        say="It also asks about the mode of payment, the warranty or guarantee, transport and tax, and the time needed "
            "for supply. We write these as a numbered list.",
        en="Also payment, warranty, transport, tax, and time for supply."),
  ]),
 dict(kind="scene", title="The enquiry body: 3 paragraphs", section="Enquiry", theme="paper", els=[
   dict(id="p1", kind="card", title="Paragraph 1", body="Who you are and why you are writing", color=BLUE, x=220, y=230, w=300),
   dict(id="p2", kind="card", title="Paragraph 2", body="Numbered list of the details you want", color=GREEN, x=640, y=230, w=300),
   dict(id="p3", kind="card", title="Paragraph 3", body="Ask for the catalogue, a quick reply · Thank you", color=RED, x=1060, y=230, w=300),
   dict(id="ex1", kind="text", t="“I am the owner of a cosmetics shop in Davangere.”", x=220, y=400, w=320, size=19, color=BLUE),
   dict(id="ex2", kind="text", t="“1. price … 2. discount … 3. warranty …”", x=640, y=400, w=320, size=19, color=GREEN),
   dict(id="ex3", kind="text", t="“Please reply within a week.”", x=1060, y=400, w=320, size=19, color=RED),
  ], beats=[
   dict(do=[("in", "p1", "up"), ("in", "ex1", "fade")],
        say="Write the body of an enquiry in three paragraphs. Paragraph one says who you are and why you are writing. "
            "For example, I am the owner of a cosmetics shop in Davangere.",
        en="Paragraph 1: who you are and why you write."),
   dict(do=[("in", "p2", "up"), ("arrow", "p1", "p2"), ("in", "ex2", "fade")],
        say="Paragraph two is a numbered list of the details you want to know. Price, discount, warranty, payment, "
            "and the time for supply.",
        en="Paragraph 2: a numbered list of what you want to know."),
   dict(do=[("in", "p3", "up"), ("arrow", "p2", "p3"), ("in", "ex3", "fade"), ("key", "3 paragraphs")],
        say="Paragraph three asks for the catalogue and a quick reply, and says thank you. The workbook model says, only "
            "after the receipt of your reply will we decide whether to place an order.",
        en="Paragraph 3: ask for the catalogue and a quick reply. Thank you."),
  ]),
 dict(kind="points", title="2025 paper Q3(1): Enquiry for cosmetics — the answer", section="Enquiry", lines=[
  "**LAKSHMI COSMETICS** · Bazaar Street, Davangere - 577002",
  "12 August 2025",
  "The Sales Manager · Karnataka Cosmetics · Industrial Area, Hubli",
  "Dear Sir,",
  "**Sub: Enquiry for cosmetic items.**",
  "I am the owner of a cosmetics shop in Davangere. I wish to purchase a stock of different cosmetic items for my shop. Please send your latest catalogue and quote for the following."],
  beats=[
   dict(show=0, say="Now last year's question. Think that you are the owner of a cosmetics shop. Write a letter of enquiry. "
                    "Let us write the answer. At the top, the heading. Lakshmi Cosmetics, Bazaar Street, Davangere.",
        en="2025 question: cosmetics shop owner, write an enquiry. Heading first."),
   dict(show=1, say="Then the date. 12 August 2025.", en="Date: 12 August 2025."),
   dict(show=2, say="Then the to address. The Sales Manager, Karnataka Cosmetics, Industrial Area, Hubli.",
        en="To: The Sales Manager, Karnataka Cosmetics, Hubli."),
   dict(show=3, say="Dear Sir.", en="Dear Sir,"),
   dict(show=4, say="Subject. Enquiry for cosmetic items.", en="Subject: Enquiry for cosmetic items."),
   dict(show=5, say="Paragraph one. I am the owner of a cosmetics shop in Davangere. I wish to purchase a stock of different "
                    "cosmetic items for my shop. Please send your latest catalogue and quote for the following.",
        en="Paragraph 1: who I am, what I want, send your catalogue."),
  ]),
 dict(kind="points", title="2025 Q3(1): Enquiry — the rest of the letter", section="Enquiry", lines=[
  "1. Face cream, shampoo, toilet soap, talcum powder and lipstick, with the varieties and pack sizes you supply.",
  "2. The price of each item, and any trade discount.",
  "3. The quality and the warranty or guarantee, if any.",
  "4. The mode of payment, the time needed for supply, and the transport charges.",
  "I will place an order only after I receive your catalogue and quotation. Please reply within a week.",
  "Thank you.   **Yours faithfully,**   Proprietor"],
  beats=[
   dict(show=0, say="Paragraph two is the numbered list. One. Face cream, shampoo, toilet soap, talcum powder and lipstick, "
                    "with the varieties and pack sizes.",
        en="Point 1: the items, varieties and pack sizes."),
   dict(show=1, say="Two. The price of each item, and any trade discount.", en="Point 2: price of each item, trade discount."),
   dict(show=2, say="Three. The quality, and the warranty or guarantee.", en="Point 3: quality and warranty."),
   dict(show=3, say="Four. The mode of payment, the time needed for supply, and the transport charges.",
        en="Point 4: payment, supply time, transport charges."),
   dict(show=4, say="Paragraph three. I will place an order only after I receive your catalogue and quotation. "
                    "Please reply within a week.",
        en="Paragraph 3: order only after the quotation. Reply within a week."),
   dict(show=5, say="And at the end, thank you, yours faithfully, and proprietor. That is five marks secured.",
        en="Thank you, Yours faithfully, Proprietor. Five marks."),
  ]),
 dict(kind="scene", title="Quick check: enquiry", section="Enquiry", theme="night", els=[
   dict(id="q2", kind="quiz", t="An enquiry is written by the ___ to the ___ ?", ans="By the buyer to the seller", x=640, y=250),
  ], beats=[
   dict(do=[("quiz", "q2", 5)], say="Quick test. Who writes an enquiry, and to whom? Five seconds.", en="Quiz: who writes an enquiry, to whom?"),
   dict(do=[("reveal", "q2")], say="Correct answer. The buyer writes it to the seller, to ask for details.", en="Answer: the buyer, to the seller."),
  ]),
 # ------------------------------------------------------------------ quotation
 dict(kind="scene", title="Quotation: the seller's reply with prices", section="Quotation", theme="green", els=[
   dict(id="hd", kind="head", t="Quotation = a statement quoting the price", x=640, y=72, size=36),
   dict(id="buyer", t="🏪", x=190, y=250, size=110, idle=True),
   dict(id="buyerl", kind="text", t="Buyer", x=190, y=340, w=200, size=24),
   dict(id="seller", t="🏭", x=1090, y=250, size=110, idle=True),
   dict(id="sellerl", kind="text", t="Seller replies", x=1090, y=340, w=240, size=24),
   dict(id="tag", kind="chip", t="₹ price list + terms", color=GREEN, x=640, y=160, size=24),
   dict(id="rule", kind="text", t="A buyer should be charged only the price quoted.", x=640, y=440, w=900, size=26, color=RED),
  ], beats=[
   dict(do=[("in", "hd", "zoom")], say="Now the second letter, the quotation. Here is the workbook definition. A quotation is a "
                                        "statement quoting the price of goods and services.",
        en="A quotation is a statement quoting the price of goods."),
   dict(do=[("in", "buyer", "left"), ("in", "buyerl", "up"), ("in", "seller", "right"), ("in", "sellerl", "up"),
            ("flow", "seller", "buyer", "✉️", 3), ("arrow", "seller", "buyer", "Quotation", GREEN), ("in", "tag", "pop"), ("key", "Seller → Buyer")],
        say="This time it goes the other way. The seller replies to the buyer's enquiry, and sends a list of prices "
            "along with the terms.",
        en="Now the seller replies to the buyer, with prices and terms."),
   dict(do=[("in", "rule", "up"), ("hl", "tag")],
        say="One important rule. A buyer should be charged only the price quoted. If the price changes, the buyer will "
            "not place a repeat order.",
        en="Rule: charge only the quoted price, or lose the repeat order."),
  ]),
 dict(kind="points", title="7 things every quotation must state", section="Quotation", lines=[
  "1. A clear **description** of the products",
  "2. **Samples**, wherever possible",
  "3. **Prices and terms**",
  "4. **Discount**, if any",
  "5. **Terms of delivery** — carriage paid / carriage forward",
  "6. **Lead time** (time to supply)",
  "7. **Validity** — e.g. subject to acceptance within 10 days"],
  beats=[
   dict(show=[0, 1], say="The workbook lists seven points for every quotation. One, a clear description of the products. "
                         "Two, samples, wherever possible.",
        en="1. Clear description. 2. Samples if possible."),
   dict(show=[2, 3], say="Three, the prices and terms. Four, the discount, if any.", en="3. Prices and terms. 4. Discount."),
   dict(show=[4, 5], say="Five, the terms of delivery, such as carriage paid or carriage forward. Six, the lead time, which "
                         "means how long the supply will take.",
        en="5. Delivery terms. 6. Lead time."),
   dict(show=6, say="And seven, the validity, which means how long the price will stand. For example, subject to acceptance "
                    "within ten days.",
        en="7. Validity, e.g. accept within ten days."),
  ]),
 dict(kind="scene", title="The quotation body: thank → table → terms → close", section="Quotation", theme="paper", els=[
   dict(id="s1", kind="card", title="Ref + Thank you", body="“Thank you for your letter …”", color=BLUE, x=170, y=200, w=260),
   dict(id="s2", kind="card", title="QUOTATION table", body="item · price · quantity", color=GREEN, x=490, y=200, w=260),
   dict(id="s3", kind="card", title="Terms", body="discount · delivery · payment · validity", color=GOLD, x=810, y=200, w=260),
   dict(id="s4", kind="card", title="Close", body="hope for your order · Encl: catalogue", color=RED, x=1110, y=200, w=240),
   dict(id="pg", kind="paper", t="Please send your order if the terms suit you. **A catalogue is enclosed.**", x=640, y=420, w=860),
  ], beats=[
   dict(do=[("in", "s1", "up")], say="The body of a quotation has four steps. Step one is the reference line with the date of "
                                      "their letter, and a thank you for the letter.",
        en="Step 1: refer to their letter and thank them."),
   dict(do=[("in", "s2", "up"), ("arrow", "s1", "s2")], say="Step two is the quotation table, with the items, prices and quantities.",
        en="Step 2: the quotation table."),
   dict(do=[("in", "s3", "up"), ("arrow", "s2", "s3")], say="Step three is the terms, written as a numbered list. Discount, "
                                                             "delivery, payment and validity.",
        en="Step 3: numbered terms."),
   dict(do=[("in", "s4", "up"), ("arrow", "s3", "s4"), ("in", "pg", "up"), ("mark", "pg", 1.6), ("key", "4 steps")],
        say="And step four is the close. Hope for their order, and mention the catalogue you are sending. For example, please "
            "send your order if the terms suit you. A catalogue is enclosed.",
        en="Step 4: hope for the order; catalogue enclosed."),
  ]),
 dict(kind="points", title="2025 paper Q3(2): Quotation for books — the answer", section="Quotation", lines=[
  "**CHETAN BOOKS** · P.B. Road, Near Bus Stand, Davangere - 577002 · 20 August 2025",
  "The Proprietor · Vinayaka Book House · Nehru Road, Shimoga · Dear Sir,",
  "**Sub: Quotation for books.**   Ref: Your letter asking for a quotation, dated 12 August 2025.",
  "Thank you for your letter. We are pleased to quote for the books in our stock.",
  "| Book | Binding | Price per copy (Rs.) |",
  "| An Anthology of English Prose | Paperback | 180 |",
  "| An Anthology of Modern Poetry | Paperback | 160 |",
  "| An Anthology of One-Act Plays | Paperback | 170 |",
  "| Communicative English Textbook | Paperback | 200 |"],
  beats=[
   dict(show=0, say="Now last year's second question. Assume that you have received a letter for quotation for the books "
                    "available with you. Draft the quotation. The heading is Chetan Books, Davangere, and the date is "
                    "20 August.",
        en="2025 question: draft a quotation for books. Heading and date."),
   dict(show=1, say="The to address. The Proprietor, Vinayaka Book House, Nehru Road, Shimoga. Dear Sir.",
        en="To: Vinayaka Book House, Shimoga. Dear Sir,"),
   dict(show=2, say="Subject. Quotation for books. And the reference. Your letter asking for a quotation, dated 12 August. "
                    "This reference line shows that our letter is a reply.",
        en="Subject, and Ref: their letter of 12 August."),
   dict(show=3, say="The first line. Thank you for your letter. We are pleased to quote for the books in our stock.",
        en="Thank them, then quote."),
   dict(show=[4, 5, 6, 7, 8], say="Then the table. The name of the book, the binding, and the price of one copy. For example, "
                                  "An Anthology of English Prose, paperback, 180 rupees.",
        en="Then the table: book, binding, price per copy."),
  ]),
 dict(kind="points", title="2025 Q3(2): Quotation — terms and close", section="Quotation", lines=[
  "1. **Discount:** 15 percent on an order of more than 50 copies of any title.",
  "2. **Delivery:** within 7 working days of a confirmed order. Transport is free if the order is above Rs. 10,000.",
  "3. **Payment:** by online transfer within 15 days of the invoice.",
  "4. **Validity:** this quotation is valid for 30 days.",
  "Please send your order if the terms suit you. A catalogue is enclosed.",
  "Thank you.   **Yours faithfully,**   Proprietor"],
  beats=[
   dict(show=0, say="Then the terms. One, discount. Fifteen percent on an order of more than fifty copies of any title.",
        en="1. Discount: 15% above 50 copies."),
   dict(show=1, say="Two, delivery. Within seven working days of a confirmed order. And transport is free if the order is "
                    "above ten thousand rupees.",
        en="2. Delivery in 7 working days; free transport above Rs. 10,000."),
   dict(show=2, say="Three, payment. By online transfer within fifteen days of the invoice.", en="3. Payment: online, within 15 days."),
   dict(show=3, say="Four, validity. This quotation is valid for thirty days.", en="4. Valid for 30 days."),
   dict(show=4, say="Then the close. Please send your order if the terms suit you. A catalogue is enclosed.",
        en="Ask for the order; catalogue enclosed."),
   dict(show=5, say="Thank you, yours faithfully, proprietor. That is the complete quotation.", en="Thank you, Yours faithfully, Proprietor."),
  ]),
 dict(kind="scene", title="Quick check: quotation", section="Quotation", theme="night", els=[
   dict(id="q3", kind="quiz", t="In a quotation, which line tells it is a reply to their letter?", ans="Ref: Your letter … dated …", x=640, y=250),
  ], beats=[
   dict(do=[("quiz", "q3", 5)], say="Last test. In a quotation, which line tells the reader that it is a reply to their letter? "
                                     "Five seconds.",
        en="Quiz: which line shows the quotation is a reply?"),
   dict(do=[("reveal", "q3"), ("key", "Ref line")], say="Correct answer. The reference line. Ref, your letter, dated, and the date.",
        en="Answer: the Ref line with their letter's date."),
  ]),
 # ------------------------------------------------------------------ recap
 dict(kind="points", title="Recap: Enquiry vs Quotation", section="Recap", lines=[
  "| Basis | Enquiry | Quotation |",
  "| Who writes | Buyer → seller | Seller → buyer |",
  "| Purpose | Asks for details | Gives prices and terms |",
  "| Body | Who you are · numbered list · ask for catalogue | Ref + thanks · price table · numbered terms |",
  "| Ends with | Please reply soon · Thank you | Hope for your order · Encl: catalogue |",
  "🔑 Same frame every time: head · ref · date · to · Dear Sir · Sub · body · Yours faithfully · sign"],
  beats=[
   dict(show=[0, 1], say="Now a full revision in one table. The buyer writes the enquiry to the seller. The seller writes the "
                         "quotation to the buyer.",
        en="Enquiry: buyer to seller. Quotation: seller to buyer."),
   dict(show=2, say="The enquiry asks for details. The quotation gives the prices and the terms.",
        en="Enquiry asks; quotation gives prices and terms."),
   dict(show=3, say="The body of an enquiry has who you are, a numbered list, and a request for the catalogue. The body of a "
                    "quotation has the reference and thanks, a price table, and the terms.",
        en="Their bodies: list of questions versus price table and terms."),
   dict(show=4, say="An enquiry ends by asking for a quick reply. A quotation ends with the hope of an order and the catalogue.",
        en="Endings: reply soon versus hope for your order."),
   dict(show=5, say="And the frame is always the same. Heading, reference, date, to address, Dear Sir, subject, body, yours "
                    "faithfully, and signature. In the next video, we will learn the order, complaint and circular letters. "
                    "Thank you.",
        en="Same frame every time. Next: order, complaint and circular."),
  ]),
])]
