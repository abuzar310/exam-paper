#!/usr/bin/env python3
"""Draw formulas the way they are written in the exam (stacked fractions, roots, subscripts) as small PNGs
that render.py prints inside a line of text, at the answer text's size.

    python tools/formulas.py papers/<folder>/formulas.txt

formulas.txt holds one formula a line, `name = math` (matplotlib mathtext, the LaTeX subset):

    mean = \\bar{x} = A + \\dfrac{\\Sigma fd'}{N} \\times c

Each becomes <folder>/f/<name>.png at 600 dpi, black on white, 10 pt Liberation Sans (Arial's widths),
letters upright like the answer text, STIX Sans for big brackets and root signs. The PNG stores its dpi
and, as the text field "baseline", how many pixels hang below the baseline, so render.py can sit it on
the line.
In answers.md write it inside a line: `3. **Mean:** ![](f/mean.png)`.
Lines starting with # are comments.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import rcParams
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
import numpy as np
from PIL import Image, PngImagePlugin

DPI, SIZE = 600, 10  # 10 pt = the answer text (render.py BODY)
# letters and digits in the answer text's font; STIX only for the big brackets, root signs and Σ
rcParams.update({"mathtext.fontset": "stixsans", "mathtext.default": "regular", "font.family": "Liberation Sans"})


def draw(math, out, size=SIZE):
    """Draw on a big canvas with the baseline on a known pixel row, then crop to the ink (matplotlib's own
    crop cuts off the bottom of tall brackets and root signs)."""
    fig = Figure(figsize=(8, 2), dpi=DPI)
    FigureCanvasAgg(fig)
    base_row = DPI  # the baseline sits half-way down the 2-inch canvas
    fig.text(0.02, 0.5, f"${math}$", fontsize=size, va="baseline")
    fig.canvas.draw()
    grey = np.asarray(fig.canvas.buffer_rgba())[:, :, :3].min(axis=2)
    rows, cols = np.nonzero(grey < 250)
    top, bottom, left, right = rows.min() - 2, rows.max() + 3, cols.min() - 2, cols.max() + 3
    if top <= 0 or left <= 0 or bottom >= grey.shape[0] or right >= grey.shape[1]:
        raise SystemExit(f"{out.name}: the formula runs off the canvas")
    img = Image.fromarray(grey[top:bottom, left:right].astype(np.uint8), "L")
    depth = bottom - base_row
    meta = PngImagePlugin.PngInfo()
    meta.add_text("baseline", str(depth))
    img.save(out, dpi=(DPI, DPI), pnginfo=meta)
    return img.size, depth


def main(txt):
    txt = Path(txt)
    out = txt.parent / "f"
    out.mkdir(exist_ok=True)
    for line in txt.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        name, math = (s.strip() for s in line.split("=", 1))
        (w, h), depth = draw(math, out / f"{name}.png")
        print(f"{name:14} {w * 72 / DPI:6.1f} x {h * 72 / DPI:5.1f} pt, {depth * 72 / DPI:4.1f} pt below the line")


if __name__ == "__main__":
    main(sys.argv[1])
