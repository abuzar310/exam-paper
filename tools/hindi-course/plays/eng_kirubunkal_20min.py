# English Lesson 2, Kirubunkal in about 20 minutes (his request, 4 Dec 2026): the same story as the full video, uncensored,
# every hard word with its plain meaning, but without the picture recaps, the author's details, the hard-words cards and
# the exam map. Built from plays/eng_kirubunkal_full.py: KEEP lists the lines kept in each scene (scene number: line
# numbers); a scene not listed is left out. Every line is word for word the full video's, so its voice can be reused.
import copy
from plays.eng_kirubunkal_full import SLIDES as FULL, MAP

KEEP = {
    0: [0], 3: [0, 1, 3], 4: [0, 1, 2, 3, 4], 5: [0, 2, 4], 6: [2],
    8: [0, 1, 2, 3, 4, 5, 6], 9: [0, 4],
    11: [2], 13: [3],
    15: [0], 16: [0, 1, 3], 17: [2, 3], 18: [1, 4],
    20: [1, 2, 3, 5], 21: [0, 3, 6], 22: [3, 4, 5],
    24: [4], 25: [3], 26: [2],
    28: [0, 1, 2], 29: [1, 2], 30: [0, 2], 31: [1, 2, 3, 4],
    32: [1], 33: [0, 2, 3, 4, 5], 34: [0, 1, 2, 3, 4],
    36: [0], 37: [2, 3], 38: [3], 39: [2], 40: [2, 3, 4, 5],
    44: [0, 1, 2, 3],
}


def shorten(slide, keep):
    """Keep the chosen lines; the actions of a dropped line move to the next kept line (or the last one), so every
    card and picture still appears."""
    s = copy.deepcopy(slide)
    out, carry = [], []
    for i, b in enumerate(s["beats"]):
        acts = [a for a in b["do"] if a[0] != "wait"]
        if i in keep:
            b["do"] = carry + b["do"]
            carry = []
            out.append(b)
        else:
            carry += acts
    if carry:
        out[-1]["do"] = out[-1]["do"] + carry
    s["beats"] = out
    return s


SLIDES = [shorten(FULL[k], set(v)) for k, v in sorted(KEEP.items())]

LESSONS = [dict(n=2, id="eng-kirubunkal-20", file="english-2-kirubunkal-20-minutes",
                title="Kirubunkal — Ravikumar Neha (in 20 minutes)", lang="en-IN", pace=1.05,
                speaker="shreya", temperature=0.8, map=MAP, slides=SLIDES)]
