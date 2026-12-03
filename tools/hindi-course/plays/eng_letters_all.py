# English, Part II (writing skills): all 6 business-letter types in one video (his request, 3 Dec 2026).
# Theory from notes/english/harvest-ii-workbook.md (Unit II: enquiry, quotation, order, complaints and replies,
# circulars) and the teacher's notes/english/model-business-letters.md. Every worked letter is read from the answer
# sheets (papers/english-sem3-dec-2025 Q3 (1)-(5), papers/english-model-6-nov-2026 Q3 (4)), so the video and the
# PDFs always match. Voice: Sarvam "shreya", pace 1.05 (his pick).
import os, re, textwrap

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
BLUE, GREEN, RED, GOLD, PURPLE, TEAL = "#2c5d9e", "#1f7a5a", "#c0392b", "#b9772e", "#7b4bb3", "#0f7c8a"
WRAP = 58  # characters per handwritten line on the sheet


def letter(folder, q):
    """Sheet lines for one letter in an answer sheet, plus where each part sits:
    parts = {lh, ref, to, sal, body: [(first, last) per paragraph], close}."""
    s = open(os.path.join(ROOT, "papers", folder, "answers.md"), encoding="utf-8").read()
    i = s.index(f"## {q}\n") + len(f"## {q}\n")
    ends = [x for x in (s.find("\n## ", i), s.find("\n# ", i)) if x != -1]
    paras = [p.strip() for p in s[i:min(ends) if ends else len(s)].strip().split("\n\n") if p.strip()]
    split = []
    for p in paras:  # numbered points on single lines are separate points
        rows = p.split("\n")
        if len(rows) > 1 and all(re.match(r"\d+\. ", r) for r in rows):
            split.extend(rows)
        else:
            split.append(p if p.startswith("|") else " ".join(rows))
    paras = split
    lines, parts, stage = [], {"body": []}, "lh"

    def add(items, key):
        a = len(lines)
        lines.extend(items)
        rng = (a, len(lines) - 1)
        if key == "body":
            parts["body"].append(rng)
        else:
            lo = parts.get(key, rng)
            parts[key] = (min(lo[0], rng[0]), max(lo[1], rng[1]))

    for p in paras:
        flat = p.replace("\xa0", " ")
        if stage == "lh" and flat.startswith(("Web:", "E-mail:", "Telephone:", "Mobile:")):
            add([flat], "lh"); continue  # the textbook's four contact lines, one under the other, on the left
        if stage == "lh" and not re.match(r"(Our |Your )?Ref\. No|CIRCULAR|\d{1,2} [A-Z][a-z]+ \d{4}|Date:", flat):
            add([dict(t=flat, a="c", b=flat.isupper())], "lh"); continue
        if stage in ("lh", "ref") and re.match(r"(Our |Your )?Ref\. No|CIRCULAR|Circular No|\d{1,2} [A-Z][a-z]+ \d{4}|Date:", flat):
            stage = "ref"; add([dict(t=flat, b=flat == "CIRCULAR")], "ref"); continue
        if stage in ("ref", "to") and flat == "To" or stage == "to" and not flat.startswith("Dear"):
            stage = "to"; add([flat], "to"); continue
        if flat.startswith("Dear") or flat.startswith("Sub:"):
            stage = "sal"; add([dict(t=flat, b=flat.startswith("Sub:"))], "sal"); continue
        if flat in ("Thank you.", "Yours faithfully,") or stage == "close":
            stage = "close"; add([flat], "close"); continue
        stage = "body"
        if flat.startswith("|"):  # a table: one sheet row per table row
            rows = [r for r in flat.split("\n") if not re.match(r"\|\s*-", r)]
            out = []
            for k, r in enumerate(rows):
                cells = [c.strip() for c in r.strip("|").split("|")]
                out.append(dict(t=" ¦ ".join(cells), b=k == 0))
            add(out, "body"); continue
        m = re.match(r"(\d+\.) (.*)", flat, re.S)
        if m:
            w = textwrap.wrap(m.group(2), WRAP - 4)
            add([m.group(1) + " " + w[0]] + [dict(t=x, a="i") for x in w[1:]], "body"); continue
        add(textwrap.wrap(flat, WRAP), "body")
    return lines, parts


def theory(title, section, lines, says):
    return dict(kind="points", title=title, section=section, lines=lines,
                beats=[dict(show=i, say=s, en=e) for i, (s, e) in enumerate(says)])


# ------------------------------------------------------------------------------------------------- the letter house
HOUSE = {
    "roof": ('<svg width="470" height="132" viewBox="0 0 470 132"><polygon points="235,6 462,124 8,124" fill="#b9772e" '
             'stroke="#6e4210" stroke-width="5" stroke-linejoin="round"/><text x="235" y="98" text-anchor="middle" '
             'font-family="Noto Sans" font-size="26" font-weight="800" fill="#fff">LETTERHEAD</text></svg>', 380, 200),
    "wall": ('<div style="width:400px;height:214px;background:#fff3d6;border:5px solid #6e4210;box-sizing:border-box;'
             'font:800 22px Noto Sans;color:#6e4210;display:flex;flex-direction:column;justify-content:flex-end;padding:0 0 10px 16px">'
             'BODY<div style="font:600 15px Noto Sans">begin · middle · end</div></div>', 380, 372),
    "window": ('<div style="width:118px;height:82px;background:#cfe8ff;border:5px solid #6e4210;box-sizing:border-box;'
               'font:700 15px Noto Sans;color:#1f3b63;display:flex;align-items:center;justify-content:center;text-align:center">'
               'Ref. No.<br>+ Date</div>', 268, 330),
    "door": ('<div style="width:104px;height:134px;background:#7a5535;border:5px solid #4a2e14;border-radius:50px 50px 0 0;'
             'box-sizing:border-box;font:800 24px Noto Sans;color:#fff;display:flex;align-items:center;justify-content:center">To</div>',
             430, 410),
    "plate": ('<div style="width:150px;height:40px;background:#1f7a5a;border-radius:8px;font:700 15px Noto Sans;color:#fff;'
              'display:flex;align-items:center;justify-content:center">Dear Sir · Sub</div>', 430, 318),
    "base": ('<div style="width:480px;height:52px;background:#59616e;border-radius:6px;font:700 18px Noto Sans;color:#fff;'
             'display:flex;align-items:center;justify-content:center">Yours faithfully · Signature</div>', 380, 506),
}
house_els = [dict(id="h_" + k, kind="raw", html=v[0], x=v[1], y=v[2]) for k, v in HOUSE.items()]
house_els.append(dict(id="info", kind="card", title="", body="", x=960, y=300, w=520, color=GOLD))


def card(title, body):
    return f'<div class="ct">{title}</div><div class="cb">{body}</div>'


HOUSE_BEATS = [
    dict(do=[("in", "h_base", "drop"), ("in", "h_wall", "drop"), ("in", "info", "right"),
             ("swap", "info", card("One house for every letter", "Learn this once: it is the same for enquiry, quotation, order, complaint and reply."))],
         say="Here is the big secret of Part Two. Every business letter is the same house. Learn the house once, and you can write any letter. Let's build it, from the roof to the foundation!",
         en="Every business letter is the same house. Learn it once."),
    dict(do=[("in", "h_roof", "drop"), ("hl", "h_roof"),
             ("swap", "info", card("Roof = the letterhead", "Web …<br>E-mail …<br>Telephone …<br>Mobile …<br>(4 lines, one under the other, on the left)<br>Then the FIRM'S NAME and its address, in the centre."))],
         say="The roof is the letterhead. Four lines, one under the other, on the left: the website, the email, the telephone number, and the mobile number. Then the name of the firm in capitals, and its address, in the centre. This is exactly how your textbook sets it out.",
         en="Roof = letterhead: web, telephone, email, mobile, firm name, address."),
    dict(do=[("unhl", "h_roof"), ("in", "h_window", "pop"), ("hl", "h_window"),
             ("swap", "info", card("Window = Ref. No. and date", "Ref. No.: CBD/218/2025<br>12 August 2025<br>(day, full month, full year)"))],
         say="The window is the reference number and the date, on the left. The reference number is the letter's number, like C B D slash 218 slash 2025. Then the date: the day, the full month, and the full year.",
         en="Window = reference number and date."),
    dict(do=[("unhl", "h_window"), ("in", "h_door", "pop"), ("hl", "h_door"),
             ("swap", "info", card("Door = To + receiver's address", "To<br>The Manager<br>Name of the firm<br>Street, City – PIN"))],
         say="The door is To, and the name and address of the firm you are writing to. Write To on its own line, then the receiver, line by line.",
         en="Door = To, then the receiver's name and address."),
    dict(do=[("unhl", "h_door"), ("in", "h_plate", "pop"), ("hl", "h_plate"),
             ("swap", "info", card("Nameplate = Dear Sir + Subject", "Dear Sir,<br>Sub: Enquiry for cosmetic items.<br>(one line: what the letter is about)"))],
         say="On the door is the nameplate: Dear Sir, and then the subject in one short line, so the reader knows at once what the letter is about.",
         en="Nameplate = Dear Sir, and the one-line subject."),
    dict(do=[("unhl", "h_plate"), ("hl", "h_wall"),
             ("swap", "info", card("Rooms = the body", "Begin: why you write<br>Middle: the details (points or a table)<br>End: what you want next"))],
         say="Inside the house are the rooms, the body. Begin with why you are writing. In the middle give the details, as numbered points or a table. And end by saying what you want next.",
         en="Rooms = body: begin, middle, end."),
    dict(do=[("unhl", "h_wall"), ("hl", "h_base"),
             ("swap", "info", card("Foundation = the close", "Thank you.<br>Yours faithfully,<br>(Signature)<br>Proprietor"))],
         say="And the foundation holds it all up: Thank you, Yours faithfully, your signature, and your designation, like Proprietor or Sales Manager.",
         en="Foundation = Yours faithfully, signature, designation."),
    dict(do=[("unhl", "h_base"), ("pulse", "h_roof"), ("pulse", "h_window"), ("pulse", "h_door"), ("pulse", "h_plate"), ("pulse", "h_wall"), ("pulse", "h_base"),
             ("swap", "info", card("Remember the walk", "Roof → Window → Door → Nameplate → Rooms → Foundation"))],
         say="So walk through the house from top to bottom: roof, window, door, nameplate, rooms, foundation. That is the format of every letter, and it carries marks in every question!",
         en="Roof, window, door, nameplate, rooms, foundation."),
]

# ------------------------------------------------------------------------------------------------- the six letters
ENQ = dict(
    lh=("Let's write it! The roof first: Lakshmi Cosmetics' website, email, telephone and mobile, one under the other, then the shop's name and address in the centre.",
        "Letterhead of Lakshmi Cosmetics."),
    ref=("The window: our reference number, L C slash E N Q, enquiry, and the date.", "Ref. No. and date."),
    to=("The door: To, the Sales Manager of Karnataka Cosmetics, Hubli. That is the company we are asking.", "To: the supplier's Sales Manager."),
    sal=("The nameplate: Dear Sir, and the subject, Enquiry for cosmetic items.", "Dear Sir, subject."),
    body=[(0, 0, "Begin the body: who you are and what you want. I am the owner of a cosmetics shop in Davangere, and I wish to buy a stock. Please send your catalogue and quote.",
           "Begin: who you are, what you want."),
          (1, 4, "Then the details you ask for, as numbered points: the items and pack sizes, the price and discount, the quality and warranty, and the payment, supply time and transport charges. These are exactly the points your workbook lists.",
           "Middle: items, price and discount, quality and warranty, payment, supply time, transport."),
          (5, 5, "End by saying what happens next: I will order only after I get your catalogue and quotation. Please reply within a week.",
           "End: ask for an early reply.")],
    close=("And the foundation: Thank you, Yours faithfully, and Proprietor. A complete enquiry!", "Thank you, Yours faithfully, Proprietor."))

QUO = dict(
    lh=("Now the quotation. We are Chetan Books, so the roof is Chetan Books' letterhead, four contact lines and then the name.", "Letterhead of Chetan Books."),
    ref=("The window: reference number C B D slash Q U O, quotation, and the date.", "Ref. No. and date."),
    to=("The door: To, the Proprietor of Vinayaka Book House, Shimoga, the shop that asked us.", "To: the shop that asked for prices."),
    sal=("Dear Sir, and the subject: Quotation for books.", "Dear Sir, subject."),
    body=[(0, 1, "Begin by referring to their letter, and thank them. Thank you for your letter. We are pleased to quote for the books in our stock.",
           "Begin: refer to their letter, thank them."),
          (2, 2, "In the middle, the price list as a table: the book, the binding, and the price per copy. A clear description of the goods, as your workbook says.",
           "Middle: the price list as a table."),
          (3, 6, "Then the terms, point by point: the discount, the delivery and transport, the payment, and how long the quotation is valid.",
           "Discount, delivery, payment, validity."),
          (7, 7, "End by inviting the order: please send your order if the terms suit you. A catalogue is enclosed.",
           "End: invite the order.")],
    close=("Thank you, Yours faithfully, Proprietor. That's a quotation!", "Thank you, Yours faithfully, Proprietor."))

ORD = dict(
    lh=("Next, the order. Now we are Vinayaka Book House, Shimoga, so it's their letterhead on the roof.", "Letterhead of Vinayaka Book House."),
    ref=("Reference number V B H slash O R D, order, and the date.", "Ref. No. and date."),
    to=("To, the Manager of Chetan Books, Davangere, the firm that sent us the quotation.", "To: the supplier."),
    sal=("Dear Sir, and the subject: Order for books.", "Dear Sir, subject."),
    body=[(0, 1, "Begin by referring to their quotation: thank you for your quotation, please supply the following books.",
           "Begin: refer to the quotation."),
          (2, 2, "Then the order itself, as a table: each book, the number of copies, and the binding. Be exact, so there is no mistake.",
           "Middle: books, copies, binding, in a table."),
          (3, 5, "Then the terms you agree to: the discount, the payment, and the delivery with free transport.",
           "Discount, payment, delivery."),
          (6, 6, "End with your request: please pack the books securely and confirm the dispatch.",
           "End: pack securely, confirm dispatch.")],
    close=("Thank you, Yours faithfully, Proprietor. The order is placed!", "Thank you, Yours faithfully, Proprietor."))

COM = dict(
    lh=("Now the complaint. We are Sri Vinayaka Medicals, Shimoga. Their letterhead goes on the roof.", "Letterhead of Sri Vinayaka Medicals."),
    ref=("Reference number S V M slash C O M, complaint, and the date. Your workbook says a complaint must have a reference number, for follow-up.",
         "Ref. No. and date: a complaint needs a reference number."),
    to=("To, Nutan Medical Wholesale Dealers, Hubli, the dealers who sent the wrong goods.", "To: the dealer."),
    sal=("Dear Sir, and the subject: Complaint about improper execution of our order.", "Dear Sir, subject."),
    body=[(0, 1, "Begin by referring to your order number, then say exactly what went wrong: some medicines are not what we ordered, and the quantity is short. Clear and detailed, as the workbook says.",
           "Begin: order number, exactly what went wrong."),
          (2, 2, "Then say what you want: take back the wrong items at your cost, supply the right medicines in full, and confirm when.",
           "Middle: what you want done."),
          (3, 3, "End politely but firmly: we have dealt with you regularly, and hope you will set this right at once. Never be angry or rude.",
           "End: polite but firm.")],
    close=("Thank you, Yours faithfully, Proprietor. A complaint that gets results!", "Thank you, Yours faithfully, Proprietor."))

REP = dict(
    lh=("Now the reply to a complaint. We are Neelkamal Furniture, Mumbai, the seller who made the mistake.", "Letterhead of Neelkamal Furniture."),
    ref=("A reply has two reference numbers: Our Ref. No., and Your Ref. No., the number of their complaint letter. Then the date.",
         "Our Ref. No., Your Ref. No., date."),
    to=("To, Sai Garden Dhaba, Davanagere, the customer who complained.", "To: the customer."),
    sal=("Dear Sirs, and the subject: Reply to your complaint about furniture of inferior quality.", "Dear Sirs, subject."),
    body=[(0, 0, "Begin by thanking them for their letter, and say sorry. We sincerely apologise for the inconvenience.",
           "Begin: thank them and apologise."),
          (1, 1, "Then explain what happened: we investigated, and the chairs meant for another customer were sent to you by mistake.",
           "Explain the cause."),
          (2, 2, "Then the action you have taken: the replacement is already sent, and please return the wrong chairs at our cost.",
           "The action taken."),
          (3, 3, "End with an assurance: we value your business, and we will take extra care so this does not happen again.",
           "End: assure them for the future.")],
    close=("Thank you, Yours faithfully, for Neelkamal Furniture, the name, and Sales Manager. A reply that keeps the customer!",
           "Yours faithfully, firm, name, Sales Manager."))

CIR = dict(
    lh=("And the circular! We are Deepa Cosmetics, Davangere, the makers. Their letterhead on the roof, as always.", "Letterhead of Deepa Cosmetics."),
    ref=("But here is the change: no To and no receiver's address, because a circular goes to all customers. Instead write CIRCULAR, the date, and the circular number.",
         "Circular: CIRCULAR, Date, Circular No. No To."),
    to=None,
    sal=("Then Dear Customer, and the subject: Invitation to our stall.", "Dear Customer, subject."),
    body=[(0, 0, "Begin with interest: we make creams, soaps, shampoos and powders, and we have taken a stall in the exhibition in the first week of next month.",
           "Begin: catch interest, give the news."),
          (1, 1, "Then the details that keep the interest: visit our stall, see the full range, and our staff will explain the quality and prices.",
           "Middle: the details."),
          (2, 2, "End with a friendly push to act: we look forward to meeting you!", "End: invite them warmly.")],
    close=("Yours faithfully, Proprietor. A circular with a personal, friendly touch!", "Yours faithfully, Proprietor."))


def circular_slide():
    sheet, parts = letter("english-sem3-dec-2025", "Q3. (5)")
    says = dict(CIR)
    beats = []
    for key in ("lh", "ref", "sal"):
        a, b = parts[key]
        beats.append(dict(do=[("write", "sh", a, b), ("mark", "sh", a, b)], say=says[key][0], en=says[key][1]))
    for p0, p1, say, en in says["body"]:
        a, b = parts["body"][p0][0], parts["body"][p1][1]
        beats.append(dict(do=[("write", "sh", a, b)], say=say, en=en))
    a, b = parts["close"]
    beats.append(dict(do=[("write", "sh", a, b), ("mark", "sh", a, b)], say=says["close"][0], en=says["close"][1]))
    # unmark the previous part when the next one starts
    for k in range(1, len(beats)):
        prev = [x for x in beats[k - 1]["do"] if x[0] == "mark"]
        if prev:
            beats[k]["do"] = [("unmark",) + prev[0][1:4]] + beats[k]["do"]
    beats[0]["do"] = [("in", "q", "left"), ("in", "src", "up"), ("in", "sh", "up")] + beats[0]["do"]
    return dict(kind="scene", title="Circular: write it on the answer sheet", section="Circular", theme="paper", els=[
        dict(id="q", kind="card", title="Q3. (5) Circular",
             body="You manufacture various cosmetic items. Draft a circular inviting your customers to your stall in the exhibition next month.",
             x=215, y=200, w=360, color=PURPLE),
        dict(id="src", kind="text", t="Dec 2025 paper (54302)", x=215, y=380, w=340, size=19, color="#5a6577"),
        dict(id="sh", kind="sheet", label="Answer sheet · Q3. (5) Circular", x=840, y=300, w=760, h=500, rh=33, size=20, lines=sheet),
    ], beats=beats)


def worked(title, section, qcard, folder, q, color, says, label):
    sheet, parts = letter(folder, q)
    beats = []
    for key in ("lh", "ref", "to", "sal"):
        a, b = parts[key]
        beats.append(dict(do=[("write", "sh", a, b), ("mark", "sh", a, b)], say=says[key][0], en=says[key][1]))
    for p0, p1, say, en in says["body"]:
        a, b = parts["body"][p0][0], parts["body"][p1][1]
        beats.append(dict(do=[("write", "sh", a, b)], say=say, en=en))
    a, b = parts["close"]
    beats.append(dict(do=[("write", "sh", a, b), ("mark", "sh", a, b)], say=says["close"][0], en=says["close"][1]))
    for k in range(1, len(beats)):
        prev = [x for x in beats[k - 1]["do"] if x[0] == "mark"]
        if prev:
            beats[k]["do"] = [("unmark",) + prev[0][1:4]] + beats[k]["do"]
    beats[0]["do"] = [("in", "q", "left"), ("in", "src", "up"), ("in", "sh", "up")] + beats[0]["do"]
    return dict(kind="scene", title=title, section=section, theme="paper", els=[
        dict(id="q", kind="card", title=qcard[0], body=qcard[1], x=215, y=200, w=360, color=color),
        dict(id="src", kind="text", t=qcard[2], x=215, y=380, w=340, size=19, color="#5a6577"),
        dict(id="sh", kind="sheet", label=label, x=840, y=300, w=760, h=500, rh=33, size=20, lines=sheet),
    ], beats=beats)


# ------------------------------------------------------------------------------------------------- the lesson
LESSONS = [dict(n=4, id="eng-letters-all", file="english-letters-all-6-types",
                title="Business Letters: All 6 Types (Part II)",
                map=["Format", "Enquiry", "Quotation", "Order", "Complaint", "Reply", "Circular", "Recap"],
                lang="en-IN", pace=1.05, speaker="shreya", temperature=0.8, slides=[
 dict(kind="scene", title="Part II: 30 marks you can win every time", section="Format", theme="sky", els=[
   dict(id="hd", kind="head", t="Part II · Writing Skills", x=640, y=70, size=44),
   dict(id="six", kind="text", t="6 questions × 5 marks = 30 marks · no choice", x=640, y=128, w=900, size=26, color=RED),
   dict(id="c1", kind="chip", t="1 Enquiry", color=BLUE, x=300, y=215, size=24),
   dict(id="c2", kind="chip", t="2 Quotation", color=GREEN, x=640, y=215, size=24),
   dict(id="c3", kind="chip", t="3 Order", color=GOLD, x=980, y=215, size=24),
   dict(id="c4", kind="chip", t="4 Complaint", color=RED, x=300, y=300, size=24),
   dict(id="c4b", kind="chip", t="or Reply to complaint", color=TEAL, x=640, y=300, size=24),
   dict(id="c5", kind="chip", t="5 Circular", color=PURPLE, x=980, y=300, size=24),
   dict(id="c6", kind="chip", t="6 Commercial terms", color="#555", x=640, y=385, size=24),
   dict(id="note", kind="text", t="Dec 2025 asked a complaint · the 6 Nov 2026 model paper asked a reply", x=640, y=460, w=1000, size=22, color="#5a6577"),
  ], beats=[
   dict(do=[("in", "hd", "zoom"), ("in", "six", "up")],
        say="Hello friends! Welcome to Part Two of your English paper, Writing Skills. Six questions, five marks each, thirty marks, and no choice. The best part? These thirty marks are the easiest to win, because the questions come in the same pattern every year!",
        en="Part II: six questions, five marks each, thirty marks, no choice."),
   dict(do=[("in", "c1", "pop"), ("in", "c2", "pop"), ("in", "c3", "pop")],
        say="Question one is always an enquiry, question two a quotation, and question three an order.",
        en="Q1 enquiry, Q2 quotation, Q3 order."),
   dict(do=[("in", "c4", "pop"), ("in", "c4b", "pop"), ("in", "note", "up")],
        say="Question four is a complaint, or a reply to a complaint. Your December 2025 paper asked a complaint, and the model paper asked a reply. So we learn both!",
        en="Q4: complaint, or reply to a complaint. Learn both."),
   dict(do=[("in", "c5", "pop"), ("in", "c6", "pop"), ("key", "6 letters"), ("key", "1 format")],
        say="Question five is a circular, and question six is commercial terms. So that is six letter types to learn, and one format that all of them share. Let's start with the format!",
        en="Q5 circular, Q6 commercial terms. Six letters, one format."),
  ]),
 dict(kind="scene", title="The letter house: one format for every letter", section="Format", theme="gold", els=house_els, beats=HOUSE_BEATS),
 dict(kind="points", title="Small rules that win format marks", section="Format", lines=[
  "• **Date:** 12 August 2025 — day, full month, full year (no 12/8/25)",
  "• **Addresses:** no commas or full stops at the ends of the lines (open punctuation)",
  "• **Dear Sir,** for a firm · **Dear Customers,** in a circular",
  "• A **reply** has two numbers: **Our Ref. No.** and **Your Ref. No.**",
  "• Close on the left: **Yours faithfully,** → signature → designation"],
  beats=[
   dict(show=0, say="A few small rules that win format marks. Write the date in full: the day, the full month, and the full year. Never twelve slash eight slash twenty five.",
        en="Date in full: 12 August 2025."),
   dict(show=1, say="In the addresses, no commas or full stops at the ends of the lines. Your workbook calls this open punctuation.",
        en="Open punctuation in addresses."),
   dict(show=2, say="Dear Sir for a firm, and Dear Customers in a circular.", en="Dear Sir, or Dear Customers in a circular."),
   dict(show=3, say="A reply letter has two reference numbers, ours and theirs.", en="A reply: Our Ref. No. and Your Ref. No."),
   dict(show=4, say="And close on the left: Yours faithfully, your signature, and your designation.", en="Yours faithfully, signature, designation."),
  ]),
 # ---------------------------------------------------------------- 1 enquiry
 theory("1 · Enquiry: asking before you buy", "Enquiry", [
   "• **What:** you want to buy, so you ask the seller for details",
   "• **Begin:** who you are + what you want to buy",
   "• **Middle (points):** items · price & discount · quality & warranty · payment · supply time · transport",
   "• **End:** ask for a catalogue and an early reply",
   "🔗 **Chain:** Who → Want → Details → Catalogue → Reply"],
   [("The first letter, the enquiry. Every business deal begins with an enquiry. You want to buy something, so you write to the seller and ask for the details.",
     "Enquiry: you want to buy, so you ask for details."),
    ("Begin the body with who you are and what you want to buy.", "Begin: who you are, what you want."),
    ("In the middle, ask for the details as numbered points: the items, the price and discount, the quality and warranty, the payment, the supply time, and the transport. Your workbook lists exactly these.",
     "Middle: items, price, quality, payment, time, transport."),
    ("And end by asking for a catalogue and an early reply.", "End: catalogue, early reply."),
    ("Remember the chain: Who, Want, Details, Catalogue, Reply!", "Who, Want, Details, Catalogue, Reply.")]),
 worked("Enquiry: write it on the answer sheet", "Enquiry",
        ("Q3. (1) Enquiry", "You are the owner of a cosmetics shop. Write a letter of enquiry for the purchase of different items of cosmetics.", "Dec 2025 paper (54302)"),
        "english-sem3-dec-2025", "Q3. (1)", BLUE, ENQ, "Answer sheet · Q3. (1) Enquiry"),
 # ---------------------------------------------------------------- 2 quotation
 theory("2 · Quotation: the seller's price reply", "Quotation", [
   "• **What:** the seller's reply to an enquiry, with prices",
   "• **Begin:** refer to their letter + thank them",
   "• **Middle:** a price **table** + discount · delivery · payment",
   "• **End:** how long the quotation is valid + invite the order",
   "🔗 **Chain:** Thanks → Table → Terms → Valid → Order"],
   [("The second letter, the quotation. It is the seller's reply to an enquiry. A quotation is a statement of prices.",
     "Quotation: the seller's reply, with prices."),
    ("Begin by referring to their letter and thanking them.", "Begin: refer to their letter, thank them."),
    ("In the middle, the price list, best as a table, and then the terms: discount, delivery, and payment. Your workbook says prices and terms must be clearly stated.",
     "Middle: price table, discount, delivery, payment."),
    ("End with how long the quotation is valid, and invite them to place the order.", "End: validity, invite the order."),
    ("The chain: Thanks, Table, Terms, Valid, Order!", "Thanks, Table, Terms, Valid, Order.")]),
 worked("Quotation: write it on the answer sheet", "Quotation",
        ("Q3. (2) Quotation", "You have received a letter asking for a quotation for the books available with you. Draft the quotation and send it.", "Dec 2025 paper (54302)"),
        "english-sem3-dec-2025", "Q3. (2)", GREEN, QUO, "Answer sheet · Q3. (2) Quotation"),
 # ---------------------------------------------------------------- 3 order
 theory("3 · Order: placing the order", "Order", [
   "• **What:** the buyer accepts the quotation and orders the goods",
   "• **Begin:** refer to their quotation",
   "• **Middle:** a **table** of items + quantity · then discount · payment · delivery",
   "• **End:** ask them to pack well and confirm the dispatch",
   "🔗 **Chain:** Quote-ref → Items → Terms → Confirm"],
   [("The third letter, the order. The buyer liked the quotation, and now places the order.", "Order: the buyer places the order."),
    ("Begin by referring to their quotation.", "Begin: refer to the quotation."),
    ("In the middle, a clear table of the items and the quantity of each. Then the terms: discount, payment, and delivery. Your workbook says an order must describe the items, quantities and prices clearly, with the delivery and payment.",
     "Middle: items and quantities, then the terms."),
    ("End by asking them to pack the goods well and confirm the dispatch.", "End: pack well, confirm dispatch."),
    ("The chain: Quote reference, Items, Terms, Confirm!", "Quote-ref, Items, Terms, Confirm.")]),
 worked("Order: write it on the answer sheet", "Order",
        ("Q3. (3) Order", "As proprietor of a book store, place an order for the required books.", "Dec 2025 paper (54302)"),
        "english-sem3-dec-2025", "Q3. (3)", GOLD, ORD, "Answer sheet · Q3. (3) Order"),
 # ---------------------------------------------------------------- 4 complaint
 theory("4 · Complaint: when something goes wrong", "Complaint", [
   "• **What:** wrong, damaged, short or late goods — you tell the seller",
   "• **Begin:** your order number + exactly what went wrong",
   "• **Middle:** what you want done (take back, replace, refund)",
   "• **End:** polite but firm — never angry",
   "🔗 **Chain:** Order-ref → Problem → Remedy → Polite"],
   [("The fourth letter, the complaint. The goods came wrong, damaged, short, or late, and you tell the seller.",
     "Complaint: the goods came wrong, damaged, short or late."),
    ("Begin with your order number and say exactly what went wrong. Your workbook says a complaint must be clear and detailed.",
     "Begin: order number, exactly what went wrong."),
    ("Then say what you want done: take back the wrong goods, replace them, or refund.", "Middle: what you want done."),
    ("And end politely, but firmly. Never be angry or rude. It is human to make mistakes!", "End: polite but firm."),
    ("The chain: Order reference, Problem, Remedy, Polite!", "Order-ref, Problem, Remedy, Polite.")]),
 worked("Complaint: write it on the answer sheet", "Complaint",
        ("Q3. (4) Complaint", "As proprietor of Sri Vinayaka Medicals, Shimoga, write a letter of complaint to Nutan Medical Wholesale Dealers, Hubli, about the improper execution of your order.", "Dec 2025 paper (54302)"),
        "english-sem3-dec-2025", "Q3. (4)", RED, COM, "Answer sheet · Q3. (4) Complaint"),
 # ---------------------------------------------------------------- 5 reply to complaint
 theory("5 · Reply to a complaint: keep the customer", "Reply", [
   "• **What:** the seller answers a customer's complaint",
   "• **Begin:** thank them + apologise",
   "• **Middle:** explain what happened + the action taken",
   "• **End:** assure them it won't happen again",
   "🔗 **Chain:** Sorry → Reason → Action → Assure"],
   [("The fifth letter, the reply to a complaint. Now you are the seller, and a customer has complained.",
     "Reply: the seller answers a complaint."),
    ("Begin by thanking them for their letter and saying sorry.", "Begin: thank them, apologise."),
    ("Then explain what happened, and tell them the action you have already taken to put it right. Your workbook says: accept the error, act at once, and be polite.",
     "Middle: the reason, the action taken."),
    ("End with an assurance that it will not happen again, because you value their business.", "End: assure them."),
    ("The chain: Sorry, Reason, Action, Assure!", "Sorry, Reason, Action, Assure.")]),
 worked("Reply to complaint: write it on the answer sheet", "Reply",
        ("Q3. (4) Reply to complaint", "As Sales Manager of Neelkamal Furniture, Mumbai, reply to Sai Garden Dhaba's complaint about garden chairs of inferior quality.", "Model paper, 6 Nov 2026"),
        "english-model-6-nov-2026", "Q3. (4)", TEAL, REP, "Answer sheet · Q3. (4) Reply to complaint"),
 # ---------------------------------------------------------------- 6 circular
 theory("6 · Circular: one letter to everyone", "Circular", [
   "• **What:** news for ALL customers — a sale, a new product, a stall, a new branch",
   "• **Top:** CIRCULAR · Date · Circular No. — **no To** · **Dear Customers,**",
   "• **Begin:** catch interest with the news",
   "• **Middle → End:** the details, then invite them warmly",
   "🔗 **Chain:** Hook → News → Details → Invite"],
   [("The sixth letter, the circular. It is one letter for all customers, with news: a sale, a new product, a stall at an exhibition, or a new branch.",
     "Circular: news for all customers."),
    ("Its top is different: CIRCULAR, the date, and the circular number. There is no To and no receiver's address, and the greeting is Dear Customers.",
     "Top: CIRCULAR, Date, Circular No. No To."),
    ("Begin by catching their interest with the news.", "Begin: catch interest."),
    ("Then give the details, and end by inviting them warmly. Your workbook says a circular should be friendly and personal.",
     "Details, then a warm invitation."),
    ("The chain: Hook, News, Details, Invite!", "Hook, News, Details, Invite.")]),
 circular_slide(),
 # ---------------------------------------------------------------- recap
 dict(kind="scene", title="Recap: one house, six letters", section="Recap", theme="sky", els=[
   dict(id="r0", kind="card", title="The house (every letter)", body="Roof → Window → Door → Nameplate → Rooms → Foundation", x=640, y=98, w=900, color=GOLD),
   dict(id="r1", kind="card", title="1 Enquiry", body="Who → Want → Details → Catalogue → Reply", x=230, y=235, w=380, color=BLUE),
   dict(id="r2", kind="card", title="2 Quotation", body="Thanks → Table → Terms → Valid → Order", x=640, y=235, w=380, color=GREEN),
   dict(id="r3", kind="card", title="3 Order", body="Quote-ref → Items → Terms → Confirm", x=1050, y=235, w=380, color=GOLD),
   dict(id="r4", kind="card", title="4 Complaint", body="Order-ref → Problem → Remedy → Polite", x=230, y=390, w=380, color=RED),
   dict(id="r5", kind="card", title="4 Reply to complaint", body="Sorry → Reason → Action → Assure", x=640, y=390, w=380, color=TEAL),
   dict(id="r6", kind="card", title="5 Circular", body="Hook → News → Details → Invite · no To", x=1050, y=390, w=380, color=PURPLE),
  ], beats=[
   dict(do=[("in", "r0", "drop")], say="Let's revise! Every letter is the same house: roof, window, door, nameplate, rooms, and foundation.",
        en="The house: roof, window, door, nameplate, rooms, foundation."),
   dict(do=[("in", "r1", "pop"), ("in", "r2", "pop"), ("in", "r3", "pop")],
        say="Enquiry: who, want, details, catalogue, reply. Quotation: thanks, table, terms, valid, order. Order: quote reference, items, terms, confirm.",
        en="Enquiry, quotation, order: their chains."),
   dict(do=[("in", "r4", "pop"), ("in", "r5", "pop"), ("in", "r6", "pop")],
        say="Complaint: order reference, problem, remedy, polite. Reply: sorry, reason, action, assure. And the circular: hook, news, details, invite, with no To.",
        en="Complaint, reply, circular: their chains."),
   dict(do=[("pulse", "r0"), ("key", "House"), ("key", "6 chains")],
        say="Learn the house, learn the six chains, and you can write any letter they give you. Thirty easy marks are yours. All the best!",
        en="Learn the house and the six chains. Thirty marks are yours!"),
  ]),
])]
