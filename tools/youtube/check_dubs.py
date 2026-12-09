#!/usr/bin/env python3
"""Check the Kannada audio tracks on the 6 full Business Statistics videos (added in YouTube Studio, 9 Dec 2026).

For each video it lists the audio tracks YouTube serves, downloads the Kannada one, and compares it with the
file it should be (papers/business-statistics-problems-animated/videos/kannada/): same length, same speech
(loudness pattern every 20 ms), in sync (the lag that matches best). It also compares it with the other 5
files, so a track put on the wrong video shows up.

Run on a computer YouTube lets in (cloud machines get "Sign in to confirm you're not a bot"):

    pip install yt-dlp numpy          (ffmpeg on PATH)
    python tools/youtube/check_dubs.py [--js-runtimes node] [--cookies-from-browser chrome]

The extra options are passed to yt-dlp as they are (it may want a JavaScript runtime to read all formats).
Downloads go to .cache/check-dubs/ (gitignored), nothing else is changed. Tested on 9 Dec with a 96 kbps copy
shifted 40 ms: its own file matched 1.00 (others 0.01-0.06) and the shift read +40 ms.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
KN = ROOT / "papers/business-statistics-problems-animated/videos/kannada"
VIDEOS = [  # number, YouTube id, file name stem
    (1, "EVVlyMdjwGA", "business-statistics-1-mean-median-mode"),
    (2, "v2CR6yNmRgg", "business-statistics-2-standard-deviation-cv"),
    (3, "Kd7wMN529vU", "business-statistics-3-correlation-probable-error"),
    (4, "DAwm4y9Bmzs", "business-statistics-4-regression-equations"),
    (5, "yIlaMtSUHIM", "business-statistics-5-gm-hm-logs"),
    (6, "fyTblYMHgXM", "business-statistics-6-tables-diagrams"),
]
RATE, HOP = 8000, 160          # decode at 8 kHz, one loudness value every 20 ms
MAX_LAG = 250                  # look for the best match within ±5 s


def envelope(path):
    """Loudness every 20 ms (dB, mean removed), from ffmpeg-decoded mono audio."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32)
    n = len(x) // HOP
    rms = np.sqrt((x[: n * HOP].reshape(n, HOP) ** 2).mean(axis=1) + 1e-10)
    db = 20 * np.log10(rms)
    return db - db.mean(), len(x) / RATE


def match(a, b):
    """Best correlation of two loudness patterns over lags of ±5 s: (correlation, seconds b starts after a)."""
    best = (-1.0, 0)
    for lag in range(-MAX_LAG, MAX_LAG + 1, 1):
        x, y = (a[lag:], b) if lag >= 0 else (a, b[-lag:])
        n = min(len(x), len(y))
        if n < 500:
            continue
        x, y = x[:n] - x[:n].mean(), y[:n] - y[:n].mean()
        c = float((x * y).sum() / np.sqrt((x * x).sum() * (y * y).sum()))
        if c > best[0]:
            best = (c, lag)
    return best[0], -best[1] * HOP / RATE


def main(extra):
    cache = ROOT / ".cache" / "check-dubs"
    cache.mkdir(parents=True, exist_ok=True)
    refs = {n: envelope(KN / f"{stem}-kannada.m4a") for n, _, stem in VIDEOS}
    ok_all = True
    for n, vid, stem in VIDEOS:
        url = f"https://www.youtube.com/watch?v={vid}"
        info = json.loads(subprocess.run(["yt-dlp", "-J", *extra, url], capture_output=True, text=True, check=True).stdout)
        audio = [f for f in info["formats"] if f.get("acodec") not in (None, "none") and f.get("vcodec") in (None, "none")]
        tracks = sorted({(f.get("language") or "?", f.get("format_note") or "") for f in audio})
        kn = [f for f in audio if (f.get("language") or "").startswith("kn") or "kannada" in (f.get("format_note") or "").lower()]
        print(f"\nVideo {n} ({vid}) {info.get('title', '')}")
        print("  audio tracks: " + "; ".join(sorted({f"{l} {note}".strip() for l, note in tracks})))
        if not kn:
            print("  KANNADA TRACK: MISSING")
            ok_all = False
            continue
        f = max(kn, key=lambda f: f.get("abr") or 0)
        out = cache / f"{vid}-kn.{f.get('ext', 'm4a')}"
        if not out.exists():
            subprocess.run(["yt-dlp", "-q", *extra, "-f", f["format_id"], "-o", str(out), url], check=True)
        env, secs = envelope(out)
        scores = {m: match(refs[m][0], env) for m in refs}
        corr, lag = scores[n]
        best = max(scores, key=lambda m: scores[m][0])
        ref_secs = refs[n][1]
        good = best == n and corr > 0.8 and abs(lag) <= 0.1 and abs(secs - ref_secs) < 1.0
        ok_all &= good
        print(f"  Kannada on YouTube: {secs:.1f} s (file {ref_secs:.1f} s), matches its file {corr:.2f} "
              f"(best of the 6: video {best}), YouTube's starts {lag * 1000:+.0f} ms vs the file  ->  {'OK' if good else 'CHECK'}")
        others = ", ".join(f"{m}: {scores[m][0]:.2f}" for m in scores if m != n)
        print(f"  (match with the other files: {others})")
    print("\nAll 6 OK" if ok_all else "\nSomething needs a look (CHECK or MISSING above)")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
