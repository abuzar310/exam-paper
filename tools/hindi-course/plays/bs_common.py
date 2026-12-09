# Shared parts of the Business Statistics problem videos (his request, 8 Dec 2026): helpers for numbers in the voice,
# answer-sheet scenes with camera zoom on the line being written, quizzes, step cards, an animated histogram, recaps.
# Voice for every video: bulbul:v4-flash, speaker shubh_en_numbers, en-IN, pace 0.9, temperature 0.8 (his choice).
from decimal import Decimal, ROUND_HALF_UP

BLUE, GREEN, RED, GOLD, PURPLE, TEAL, GREY = "#2c5d9e", "#1f7a5a", "#c0392b", "#b9772e", "#7b4bb3", "#0f7c8a", "#5a6577"
VOICE = dict(lang="en-IN", pace=0.9, speaker="shubh_en_numbers", temperature=0.8, model="bulbul:v4-flash")
SERIES = ["Mean, median and mode", "Standard deviation and CV", "Correlation and probable error",
          "Regression equations", "GM and HM with logs", "Tables and diagrams"]


def r(x, dp=2):
    """Round half up, the way it is done on paper (Python's round() rounds half to even)."""
    q = Decimal(1).scaleb(-dp)
    return float(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))


def f(x, dp=2):
    """A figure as written on the sheet: fixed decimals, a real minus sign."""
    s = f"{r(x, dp):.{dp}f}" if dp else str(int(r(x, 0)))
    return s.replace("-", "−")


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _int_words(n):
    def two(x):
        return ONES[x] if x < 20 else TENS[x // 10] + ("" if x % 10 == 0 else "-" + ONES[x % 10])

    def three(x):
        h, rest = divmod(x, 100)
        return " ".join(p for p in [ONES[h] + " hundred" if h else "", two(rest) if rest else ""] if p)
    if n == 0:
        return "zero"
    out = []
    lakh, n = divmod(n, 100000)
    th, n = divmod(n, 1000)
    if lakh:
        out.append(three(lakh) + " lakh")
    if th:
        out.append(two(th) + " thousand")
    if n:
        out.append(three(n))
    return " ".join(out)


def w(x, dp=None):
    """A number for the voice: 51.45 -> 'fifty-one point four five'; -27 -> 'minus twenty-seven'."""
    if isinstance(x, str):
        s = x.replace("−", "-")
    else:
        s = str(int(x)) if dp == 0 or (dp is None and float(x) == int(x)) else (f"{r(x, dp):.{dp}f}" if dp else repr(float(x)))
    neg = s.startswith("-")
    s = s.lstrip("-")
    if "." in s:
        a, b = s.split(".")
        out = _int_words(int(a or 0)) + " point " + " ".join(ONES[int(c)] for c in b)
    else:
        out = _int_words(int(s))
    return ("minus " if neg else "") + out


# ------------------------------------------------------------------------------------------------ scene builders
def hook(title, section, problem_html, line1, line2, say1, en1, say2, en2, say3, en3, color=RED):
    """The first 5-10 seconds: the problem itself on screen and one strong, true line; then the open question."""
    return dict(kind="scene", title=title, section=section, theme="night", els=[
        dict(id="qp", kind="raw", html=problem_html, x=640, y=200),
        dict(id="h1", kind="text", t=line1, x=640, y=405, w=1100, size=34, color="#ffd76a"),
        dict(id="h2", kind="text", t=line2, x=640, y=490, w=1100, size=27, color="#ffb199"),
    ], beats=[
        dict(do=[("in", "qp", "zoom"), ("cam", 640, 200, 1.12, 0.9)], say=say1, en=en1),
        dict(do=[("cam", 640, 282, 1, 0.8), ("in", "h1", "up"), ("pulse", "qp")], say=say2, en=en2),
        dict(do=[("in", "h2", "pop"), ("shake", "h2")], say=say3, en=en3),
    ])


def table_html(rows, head_bg="#ffd76a", size=24, width=None):
    """A small printed question table (first row = header) for cards and the hook."""
    style = f"border-collapse:collapse;font-size:{size}px;background:#fffdf6;color:#1d2433;border-radius:8px;overflow:hidden"
    if width:
        style += f";width:{width}px"
    out = [f'<table style="{style}">']
    for i, row in enumerate(rows):
        out.append("<tr>" + "".join(
            f'<td style="border:2px solid #9aa6b8;padding:6px 12px;text-align:center;{"background:" + head_bg + ";font-weight:700" if i == 0 or j == 0 else ""}">{c}</td>'
            for j, c in enumerate(row)) + "</tr>")
    out.append("</table>")
    return "".join(out)


def marks_scene(section, title, cards, say_beats):
    """'How it looks in the paper': cards appear one by one. cards = [(id, title, body, colour)]."""
    n = len(cards)
    xs = {1: [640], 2: [400, 880], 3: [240, 640, 1040]}[n]
    els = [dict(id=c[0], kind="card", title=c[1], body=c[2], x=x, y=250, w=360, color=c[3]) for c, x in zip(cards, xs)]
    beats = []
    for i, (say, en) in enumerate(say_beats):
        do = [("in", cards[i][0], "pop"), ("hl", cards[i][0])] if i < n else []
        if 0 < i <= n:
            do.insert(0, ("unhl", cards[i - 1][0]))
        beats.append(dict(do=do, say=say, en=en))
    return dict(kind="scene", title=title, section=section, theme="sky", els=els, beats=beats)


def steps_scene(section, title, steps, formula_lines, say_beats):
    """The one card with the steps and the formula. steps = [(title, body)], up to 5; formula_lines = pills."""
    xs = {3: [240, 640, 1040], 4: [170, 490, 810, 1130], 5: [140, 390, 640, 890, 1140]}[len(steps)]
    wd = {3: 360, 4: 290, 5: 235}[len(steps)]
    els = [dict(id=f"s{i}", kind="card", title=f"{i + 1} · {t}", body=b, x=x, y=140, w=wd, color=BLUE)
           for i, ((t, b), x) in enumerate(zip(steps, xs))]
    for j, fl in enumerate(formula_lines):
        els.append(dict(id=f"fm{j}", kind="chip", t=fl, x=640, y=330 + 70 * j, color=[RED, GREEN, PURPLE, TEAL][j % 4]))
    beats = []
    for say, en, do in say_beats:
        beats.append(dict(do=do, say=say, en=en))
    return dict(kind="scene", title=title, section=section, theme="sky", els=els, beats=beats)


def sheet_el(lines, label, x=840, w=760, h=500, size=20, rh=33):
    return dict(id="sh", kind="sheet", label=label, x=x, y=300, w=w, h=h, rh=rh, size=size, lines=lines)


def qcard(title, body, src, color, extra=None):
    els = [dict(id="q", kind="card", title=title, body=body, x=215, y=215, w=380, color=color),
           dict(id="src", kind="text", t=src, x=215, y=470, w=370, size=19, color=GREY)]
    return els + (extra or [])


def _focus(idx, rh=33, top=50, viewh=466):  # rh: the sheet's row height
    """Where line idx of the sheet sits on the stage while it is being written (the page scrolls at the bottom)."""
    scroll = max(0, (idx + 3) * rh + 10 - viewh)
    y = top + 34 + 6 + idx * rh - scroll + rh / 2
    return y


SUB_SAY = "If this helped, hit subscribe. The next one is even easier!"
SUB_EN = "🔔 Found this useful? Subscribe!"
SUB_EL = dict(id="sub", kind="chip", t="🔔 Subscribe: the next one is even easier!", x=640, y=520, size=26, color=RED)


def col(a, b, c, say, en, **o):
    """A table column step: column c of rows a..b, written top to bottom, the camera on the whole table."""
    return (a, b, say, en, dict(col=c, zoom=o.pop("zoom", True), **o))


def worked(title, section, cards, sheet, steps, theme="paper"):
    """steps: [(first line, last line or None, say, en, opts)], opts a dict: mark=True|(a,b), zoom=True, col=c (a column),
    ding=True (chime: a final answer), do=[extra actions], first=[actions before writing]."""
    beats, last, sub_out = [], None, False
    for i, st in enumerate(steps):
        a, b, say, en = st[:4]
        o = st[4] if len(st) > 4 and st[4] else {}
        do = list(o.get("first", []))
        if last:
            do.append(("unmark", "sh", last[0], last[1]))
            last = None
        if a is not None and o.get("cells") is not None:   # cells o["cells"] = (c0, c1) of row a, left to right
            do.append(("cells", "sh", a, o["cells"][0], o["cells"][1]))
        elif a is not None and o.get("col") is not None:   # write column o["col"] of table rows a..b, top to bottom
            do.append(("col", "sh", a, b, o["col"]))
        elif a is not None:
            do.append(("write", "sh", a, b if b is not None else a))
        mark = o.get("mark")
        if mark:
            m = mark if isinstance(mark, tuple) else (a, b if b is not None else a)
            do.append(("mark", "sh", m[0], m[1]))
            last = m
        if o.get("zoom") and a is not None:
            rh = sheet.get("rh", 33)
            y = _focus(b if b is not None else a, rh)
            if o.get("col") is not None:   # a column: keep the whole table in view, centred on its middle
                y = (_focus(a, rh) + _focus(b, rh)) / 2 + 40
            z = o.get("z", 1.25 if o.get("col") is not None else 1.4)
            half = 282 / z
            do.append(("cam", o.get("zx", 860), max(half, min(564 - half, y - 40)), z, 0.9))
        elif o.get("unzoom", True):
            do.append(("cam", 640, 282, 1, 0.8))
        if o.get("ding"):
            do.append(("ding",))
        do += o.get("do", [])
        if sub_out:  # the subscribe nudge leaves when the next step starts
            do.insert(0, ("out", "sub"))
            sub_out = False
        beats.append(dict(do=do, say=say, en=en))
        if o.get("subscribe"):  # one short beat right after the first boxed answer (his order, 8 Dec 2026)
            beats.append(dict(do=[("cam", 640, 282, 1, 0.8), ("in", "sub", "pop"), ("pulse", "sub")], say=SUB_SAY, en=SUB_EN))
            sub_out = True
    beats[0]["do"] = [("in", "q", "left"), ("in", "src", "up"), ("in", "sh", "up")] + beats[0]["do"]
    if any(len(st) > 4 and st[4] and st[4].get("subscribe") for st in steps):
        cards = cards + [SUB_EL]
    els = [c for c in cards if c.get("kind") != "quiz"] + [sheet] + [c for c in cards if c.get("kind") == "quiz"]  # a pause quiz sits above the sheet
    return dict(kind="scene", title=title, section=section, theme=theme, els=els, beats=beats)


def quiz(title, section, q, ans, say_q, en_q, say_a, en_a, secs=6):
    return dict(kind="scene", title=title, section=section, theme="night",
                els=[dict(id="qz", kind="quiz", t=q, ans=ans, x=640, y=250)],
                beats=[dict(do=[("quiz", "qz", secs)], say=say_q, en=en_q),
                       dict(do=[("reveal", "qz"), ("ding",)], say=say_a, en=en_a)])


def win(title, section, big, small, say, en, color=GREEN):
    """A mini win between parts: 'Mean done!'."""
    return dict(kind="scene", title=title, section=section, theme="gold", els=[
        dict(id="b", kind="head", t=big, x=640, y=230, size=70, color=color),
        dict(id="s", kind="text", t=small, x=640, y=360, w=1000, size=30, color=GREY)],
        beats=[dict(do=[("in", "b", "zoom"), ("rain", "⭐", 12), ("in", "s", "up"), ("ding",)], say=say, en=en)])


def recap(section, n, items, say1, en1, say2, en2):
    """The 15-second recap: the steps as cards, then the pointer to the next video."""
    xs = {3: [240, 640, 1040], 4: [170, 490, 810, 1130], 5: [140, 390, 640, 890, 1140]}[len(items)]
    wd = {3: 360, 4: 290, 5: 235}[len(items)]
    els = [dict(id=f"r{i}", kind="card", title=t, body=b, x=x, y=170, w=wd, color=[BLUE, GREEN, PURPLE, RED, GOLD][i % 5])
           for i, ((t, b), x) in enumerate(zip(items, xs))]
    nxt = SERIES[n] if n < len(SERIES) else None
    els.append(dict(id="nx", kind="card", title=("Next video: " + nxt) if nxt else "Series complete!",
                    body=f"Business Statistics problems · Part {n + 1} of 6" if nxt else "All 6 parts done: revise them once before the exam",
                    x=640, y=410, w=640, color=TEAL))
    return dict(kind="scene", title="Recap in 15 seconds", section=section, theme="sky", els=els, beats=[
        dict(do=[("in", f"r{i}", "pop") for i in range(len(items))], say=say1, en=en1),
        dict(do=[("in", "nx", "up"), ("pulse", "nx"), ("ding",)], say=say2, en=en2)])


# ------------------------------------------------------------------------------------------------ diagrams (SVG)
def histogram_layers(classes, freqs, mode=None, xlabel="Marks", ylabel="No. of students", W=560, H=400, ymax=None, ystep=5):
    """Animated histogram as stacked transparent SVG layers: [axes, bars, cross lines, mode line]. classes = [(lo, hi)].
    Returns (layers html, geometry) where the cross lines join the modal bar's corners to its neighbours' corners."""
    ml, mr, mt, mb = 62, 20, 20, 58
    pw, ph = W - ml - mr, H - mt - mb
    lo0, hi0 = classes[0][0], classes[-1][1]
    ymax = ymax or (max(freqs) // ystep + 1) * ystep
    X = lambda v: ml + (v - lo0) / (hi0 - lo0) * pw
    Y = lambda v: mt + ph - v / ymax * ph

    def svg(inner):
        return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block;overflow:visible;font-family:Noto Sans,sans-serif">{inner}</svg>'
    ax = [f'<rect x="0" y="0" width="{W}" height="{H}" rx="12" fill="#ffffff"/>',
          f'<line x1="{ml}" y1="{mt + ph}" x2="{ml + pw}" y2="{mt + ph}" stroke="#1d2433" stroke-width="2"/>',
          f'<line x1="{ml}" y1="{mt}" x2="{ml}" y2="{mt + ph}" stroke="#1d2433" stroke-width="2"/>']
    for v in range(0, ymax + 1, ystep):
        ax.append(f'<text x="{ml - 8}" y="{Y(v) + 6}" font-size="16" text-anchor="end" fill="#33405a">{v}</text>')
        ax.append(f'<line x1="{ml - 4}" y1="{Y(v)}" x2="{ml}" y2="{Y(v)}" stroke="#1d2433"/>')
    edges = [classes[0][0]] + [c[1] for c in classes]
    for v in edges:
        ax.append(f'<text x="{X(v)}" y="{mt + ph + 22}" font-size="16" text-anchor="middle" fill="#33405a">{v}</text>')
    ax.append(f'<text x="{ml + pw / 2}" y="{H - 8}" font-size="18" text-anchor="middle" font-weight="700" fill="#1d2433">{xlabel}</text>')
    ax.append(f'<text x="16" y="{mt + ph / 2}" font-size="18" text-anchor="middle" font-weight="700" fill="#1d2433" transform="rotate(-90 16 {mt + ph / 2})">{ylabel}</text>')
    imax = freqs.index(max(freqs))
    bars = []
    for i, ((a, b), fr) in enumerate(zip(classes, freqs)):
        fill = "#f5c26b" if (mode is not None and i == imax) else "#cfe0f3"
        bars.append(f'<rect x="{X(a)}" y="{Y(fr)}" width="{X(b) - X(a)}" height="{Y(0) - Y(fr)}" fill="{fill}" stroke="#1f3b63" stroke-width="2.5"/>')
    layers = [svg("".join(ax)), svg("".join(bars))]
    geo = {}
    if mode is not None:
        a, b = classes[imax]
        f1, f0, f2 = freqs[imax], freqs[imax - 1], freqs[imax + 1]
        # line 1: modal bar top-right corner (b, f1) to the previous bar's top-right corner (a, f0)
        # line 2: modal bar top-left corner (a, f1) to the next bar's top-left corner (b, f2)
        # the lines cross where x = a + (f1 - f0) / ((f1 - f0) + (f1 - f2)) * (b - a): the mode formula
        xm = a + (f1 - f0) / ((f1 - f0) + (f1 - f2)) * (b - a)
        assert abs(xm - mode) < 0.005, (xm, mode)
        t = (xm - a) / (b - a)
        ym = f0 + (f1 - f0) * t
        geo = dict(xm=xm, ym=ym)
        cross = (f'<line x1="{X(b)}" y1="{Y(f1)}" x2="{X(a)}" y2="{Y(f0)}" stroke="#c0392b" stroke-width="3.5"/>'
                 f'<line x1="{X(a)}" y1="{Y(f1)}" x2="{X(b)}" y2="{Y(f2)}" stroke="#c0392b" stroke-width="3.5"/>')
        drop = (f'<line x1="{X(xm)}" y1="{Y(ym)}" x2="{X(xm)}" y2="{Y(0)}" stroke="#c0392b" stroke-width="3" stroke-dasharray="8 6"/>'
                f'<circle cx="{X(xm)}" cy="{Y(ym)}" r="6" fill="#c0392b"/>'
                f'<rect x="{X(xm) - 70}" y="{Y(0) - 44}" width="140" height="32" rx="8" fill="#c0392b"/>'
                f'<text x="{X(xm)}" y="{Y(0) - 21}" font-size="19" font-weight="700" text-anchor="middle" fill="#fff">Mode = {f(mode)}</text>')
        layers += [svg(cross), svg(drop)]
    return layers, geo


SEG = ["#4e79a7", "#f28e2b", "#59a14f", "#e15759", "#b07aa1", "#edc948"]


def bar_layers(items, bars, percent=False, W=620, H=440, ymax=None, ystep=None, ylabel=None):
    """Sub-divided bar diagram as stacked transparent SVG layers: [axes, bar 1, bar 2, ..., index].
    items = segment names (bottom to top); bars = [(label, [values])]. percent=True: each bar is 100 tall."""
    ml, mr, mt, mb = 70, 190, 24, 50
    pw, ph = W - ml - mr, H - mt - mb
    tops = [100 if percent else sum(v) for _, v in bars]
    ymax = ymax or (100 if percent else max(tops))
    ystep = ystep or (10 if percent else 1000)
    Y = lambda v: mt + ph - v / ymax * ph

    def svg(inner):
        return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block;overflow:visible;font-family:Noto Sans,sans-serif">{inner}</svg>'
    ax = [f'<rect x="0" y="0" width="{W}" height="{H}" rx="12" fill="#ffffff"/>',
          f'<line x1="{ml}" y1="{mt + ph}" x2="{ml + pw}" y2="{mt + ph}" stroke="#1d2433" stroke-width="2"/>',
          f'<line x1="{ml}" y1="{mt}" x2="{ml}" y2="{mt + ph}" stroke="#1d2433" stroke-width="2"/>']
    for v in range(0, ymax + 1, ystep):
        ax.append(f'<text x="{ml - 8}" y="{Y(v) + 5}" font-size="14" text-anchor="end" fill="#33405a">{v:,}</text>')
        ax.append(f'<line x1="{ml - 4}" y1="{Y(v)}" x2="{ml}" y2="{Y(v)}" stroke="#1d2433"/>')
    yl = ylabel or ("Percentage" if percent else "Rs.")
    ax.append(f'<text x="16" y="{mt + ph / 2}" font-size="16" text-anchor="middle" font-weight="700" fill="#1d2433" transform="rotate(-90 16 {mt + ph / 2})">{yl}</text>')
    n = len(bars)
    slot = pw / n
    bw = min(110, slot * 0.5)
    layers = [None]
    for i, (lab, vals) in enumerate(bars):
        x0 = ml + slot * i + (slot - bw) / 2
        tot = sum(vals)
        parts, run = [], 0
        for j, v in enumerate(vals):
            h = (v / tot * 100) if percent else v
            y1, y2 = Y(run + h), Y(run)
            parts.append(f'<rect x="{x0}" y="{y1}" width="{bw}" height="{y2 - y1}" fill="{SEG[j % 6]}" stroke="#1d2433" stroke-width="1.5"/>')
            txt = f"{round(v / tot * 100)}%" if percent else f"{v:,}"
            if y2 - y1 >= 16:
                parts.append(f'<text x="{x0 + bw / 2}" y="{(y1 + y2) / 2 + 5}" font-size="14" font-weight="700" text-anchor="middle" fill="#fff">{txt}</text>')
            run += h
        parts.append(f'<text x="{x0 + bw / 2}" y="{mt + ph + 22}" font-size="16" font-weight="700" text-anchor="middle" fill="#1d2433">{lab}</text>')
        layers.append(svg("".join(parts)))
    ax.append(f'<text x="{ml + pw / 2}" y="{H - 6}" font-size="16" text-anchor="middle" font-weight="700" fill="#1d2433">Families</text>')
    layers[0] = svg("".join(ax))
    leg = [f'<text x="{ml + pw + 24}" y="{mt + 12}" font-size="16" font-weight="800" fill="#1d2433">Index</text>']
    for j, it in enumerate(reversed(items)):
        k = len(items) - 1 - j
        yy = mt + 30 + j * 30
        leg.append(f'<rect x="{ml + pw + 24}" y="{yy}" width="22" height="20" fill="{SEG[k % 6]}" stroke="#1d2433"/>'
                   f'<text x="{ml + pw + 54}" y="{yy + 15}" font-size="15" fill="#1d2433">{it}</text>')
    layers.append(svg("".join(leg)))
    return layers
