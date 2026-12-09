# Shared parts of the Accounting Standards previous-year problem videos (his rules, 9 Dec 2026): a normal welcome,
# a rule card before each problem, detailed worked answers (tables column by column), quiz, mistakes, revision.
from plays.bs_common import (BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY, VOICE, col, sheet_el, worked, quiz)

PALETTE = [BLUE, GREEN, RED, PURPLE, TEAL]


def welcome(qs, say_list, total_marks_line):
    """qs = [(card title, card body)]; say_list = [(say, en)] for the 2nd beat; the welcome and today's questions."""
    n = len(qs)
    xs = {1: [640], 2: [400, 880], 3: [250, 640, 1030]}[n]
    els = [dict(id="hd", kind="head", t="Accounting Standards", x=640, y=70, size=54),
           dict(id="sub", kind="text", t="B.Com 3rd Sem · previous year paper Q.P. 54323", x=640, y=145, w=1000, size=28, color=GREY)]
    els += [dict(id=f"c{i}", kind="card", title=t, body=b, x=x, y=310, w=360, color=PALETTE[i]) for i, ((t, b), x) in enumerate(zip(qs, xs))]
    els.append(dict(id="mk", kind="chip", t=total_marks_line, x=640, y=470, size=26, color=GOLD))
    beats = [dict(do=[("in", "hd", "zoom"), ("in", "sub", "up")],
                  say="Hello friends, welcome! This is Accounting Standards, for B.Com third semester.",
                  en="Welcome! Accounting Standards, B.Com 3rd semester."),
             dict(do=[("in", f"c{i}", "pop") for i in range(n)], say=say_list[0][0], en=say_list[0][1]),
             dict(do=[("in", "mk", "up")], say=say_list[1][0], en=say_list[1][1])]
    return dict(kind="scene", title="Accounting Standards: previous year problems", section="Welcome", theme="sky", els=els, beats=beats)


def rules(title, section, cards, beats, bottom=None):
    """A rule card before a problem: cards = [(title, body)] shown one per beat (beats = [(say, en)])."""
    n = len(cards)
    xs = {1: [640], 2: [400, 880], 3: [250, 640, 1030], 4: [175, 490, 805, 1115]}[n]
    wd = {1: 520, 2: 420, 3: 340, 4: 280}[n]
    els = [dict(id=f"r{i}", kind="card", title=t, body=b, x=x, y=180, w=wd, color=PALETTE[i]) for i, ((t, b), x) in enumerate(zip(cards, xs))]
    if bottom:
        els.append(dict(id="bt", kind="text", t=bottom, x=640, y=430, w=1150, size=30, color=BLUE))
    bs = []
    for i, (say, en) in enumerate(beats):
        do = [("in", f"r{i}", "pop")] if i < n else ([("in", "bt", "up")] if bottom else [])
        bs.append(dict(do=do, say=say, en=en))
    return dict(kind="scene", title=title, section=section, theme="gold", els=els, beats=bs)


def qcard(title, body, color, marks):
    return [dict(id="q", kind="card", title=title, body=body, x=210, y=230, w=380, color=color),
            dict(id="src", kind="text", t=f"Q.P. 54323 · {marks} marks", x=210, y=480, w=360, size=21, color=GREY)]


def mistakes(lines, beats):
    return dict(kind="points", title="Mistakes that lose marks", section="Revision", lines=lines,
                beats=[dict(show=i, say=s, en=e) for i, (s, e) in enumerate(beats)])


def revision(cards, say1, en1, nxt_title, nxt_body, say2, en2):
    n = len(cards)
    xs = {1: [640], 2: [400, 880], 3: [250, 640, 1030]}[n]
    els = [dict(id=f"r{i}", kind="card", title=t, body=b, x=x, y=180, w=380, color=PALETTE[i]) for i, ((t, b), x) in enumerate(zip(cards, xs))]
    els.append(dict(id="nx", kind="card", title=nxt_title, body=nxt_body, x=640, y=420, w=620, color=TEAL))
    return dict(kind="scene", title="Revision in one screen", section="Revision", theme="sky", els=els, beats=[
        dict(do=[("in", f"r{i}", "pop") for i in range(n)], say=say1, en=en1),
        dict(do=[("in", "nx", "up"), ("ding",)], say=say2, en=en2)])
