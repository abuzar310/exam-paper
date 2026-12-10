"""Kannada audio track for one Business Statistics video.
python3 build_kn.py <N> [--voice-only] [--no-preview]   (N = 1..6 Business Statistics, as-1..as-5 Accounting Standards)
Each Kannada line (text/<N>.json) starts where its English line starts (<base>.beats.json, read off the video's caption
strip) and must end before the next line; a "Pause and think" line must end where the English voice ended, because the
countdown ticks start there. The sound effects are the engine's (animate.py), at the same moments.
Output: out/<base>-kannada.wav (exactly the video's length: main part, then the silent 3.2 s end card),
out/<base>-kannada.m4a (for YouTube Studio) and out/<base>-kannada-preview.mp4 (the video with the Kannada sound)."""
import os, sys, json, subprocess, time, importlib, wave
import numpy as np
HC = "/home/user/exam-paper/tools/hindi-course"
S = os.path.dirname(os.path.abspath(__file__))
N = sys.argv[1]
sys.path.insert(0, HC); argv, sys.argv = sys.argv, ["x", f"{S}/out"]
from build import tts
sys.argv = argv
SR, PACE = 48000, 1.0
VOICE = dict(lang="kn-IN", speaker="shubh_en_numbers", temperature=0.8, model="bulbul:v4-flash")
MAX_SPEED = 1.10
GAP, TAIL = 0.35, 0.9

T = json.load(open(f"{S}/text/{N}.json"))
base = T["video"]
B = json.load(open(f"{S}/beats/{base}.beats.json"))
L = importlib.import_module(f"plays.{B['module']}").LESSONS[0]
VIDEO = (f"/home/user/exam-paper/papers/accounting-standards-problems-animated/{base}.mp4" if base.startswith("accounting-standards-")
         else f"/home/user/exam-paper/papers/business-statistics-problems-animated/videos/{base}.mp4")
W = f"{S}/work/{N}"; os.makedirs(W, exist_ok=True); os.makedirs(f"{S}/out", exist_ok=True)
kn = {r["id"]: r["kn"].strip() for r in T["lines"]}


def pcm(p, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", p] + (["-af", af] if af else []) + ["-f", "s16le", "-ac", "1", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.check_output(cmd), np.int16).astype(np.float32) / 32768


def voice(text, wv):
    key = json.dumps([text, PACE, VOICE], ensure_ascii=False)
    if os.path.exists(wv) and open(wv + ".say", encoding="utf-8").read() == key:
        return
    for attempt in range(4):
        try:
            tts(text, wv, VOICE["lang"], PACE, VOICE["speaker"], VOICE["temperature"], VOICE["model"])
            open(wv + ".say", "w", encoding="utf-8").write(key)
            with open(f"{W}/sarvam-chars.log", "a", encoding="utf-8") as lg:   # characters sent to Sarvam, to see how far a key lasts
                lg.write(f"{len(text)}\t{os.path.basename(wv)}\n")
            return
        except Exception as e:  # a dropped connection or a busy server: wait and try again
            print("  retry", os.path.basename(wv), e, flush=True); time.sleep(5 * (attempt + 1))
    raise SystemExit(f"no voice for {wv}")


lines = B["lines"]
for o in lines:  # the voice first, so a failed call stops before any mixing
    voice(kn[f"{o['slide']}-{o['line']}"], f"{W}/k{o['slide']:02d}_{o['line']:02d}.wav")
if "--voice-only" in sys.argv:
    raise SystemExit(0)

sfx = {k: pcm(f"{HC}/sfx/{k}.wav") for k in ("pop", "whoosh", "chime", "tick")}
main = int(round(B["main_end"] * SR))
track = np.zeros(main + SR, np.float32)


def add(x, t, gain):
    i = int(round(t * SR))
    track[i:i + len(x)] += x[:max(0, len(track) - i)] * gain


report, fails = [], []
for j, o in enumerate(lines):
    b = L["slides"][o["slide"]]["beats"][o["line"]]
    quiz = [a for a in b.get("do", []) if a[0] == "quiz"]
    qs = (quiz[0][2] if len(quiz[0]) > 2 else 5) if quiz else 0
    hold = b.get("hold", qs + 0.6 if quiz else 0)
    last = j + 1 == len(lines) or lines[j + 1]["slide"] != o["slide"]
    en_v = o["slot"] - (TAIL if last else GAP) - hold          # the English voice's length (animate.py's timing)
    avail = en_v + 0.1 if quiz else o["slot"] - 0.15
    wv = f"{W}/k{o['slide']:02d}_{o['line']:02d}.wav"
    v = pcm(wv)
    loud = np.flatnonzero(np.abs(v) > 0.006)                    # cut the trailing silence of the TTS file
    v = v[:min(len(v), loud[-1] + int(0.05 * SR))] if len(loud) else v
    d0 = len(v) / SR
    speed = 1.0
    if d0 > avail:
        speed = d0 / avail
        if speed > MAX_SPEED:
            fails.append((o["slide"], o["line"], round(d0, 2), round(avail, 2), round(speed, 3)))
        v = pcm(wv, f"atempo={speed:.4f}")
        loud = np.flatnonzero(np.abs(v) > 0.006)
        v = v[:min(len(v), loud[-1] + int(0.05 * SR))] if len(loud) else v
    report.append((o["slide"], o["line"], round(d0, 2), round(avail, 2), round(speed, 3)))
    st = o["start"]
    add(v, st, 1.0)
    kinds = {a[0] for a in b.get("do", [])}
    for q in range(qs):
        add(sfx["tick"], st + en_v + q, 0.25)
    if "reveal" in kinds: add(sfx["chime"], st, 0.12)
    if "cam" in kinds: add(sfx["whoosh"], st, 0.12)
    if "ding" in kinds: add(sfx["chime"], st + 0.25, 0.14)
    if "key" in kinds: add(sfx["chime"], st + 0.35, 0.09)
    if b.get("show") is not None or kinds - {"cam", "key"}: add(sfx["pop"], st, 0.07)
for s0 in sorted({o["slide_start"] for o in lines}):
    add(sfx["whoosh"], s0, 0.10)

track = track[:main]
track = np.clip(track / max(1.0, np.abs(track).max() / 0.95), -1, 1)
raw = f"{W}/main.wav"
with wave.open(raw, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((track * 32767).astype(np.int16).tobytes())
dur = B["duration"]
out = f"{S}/out/{base}-kannada"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", f"loudnorm=I=-16:TP=-1.5,aresample=48000,apad=whole_dur={dur:.3f},atrim=0:{dur:.3f}",
                "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", out + ".wav"], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", out + ".wav", "-c:a", "aac", "-b:a", "160k", out + ".m4a"], check=True)
if "--no-preview" not in sys.argv:  # audio only: skip the preview video
  subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", VIDEO, "-i", out + ".wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out + "-preview.mp4"], check=True)
sp = [r[4] for r in report]
print(f"{base}: {len(report)} lines, sped up {sum(s > 1 for s in sp)}, max x{max(sp):.3f}, over x{MAX_SPEED}: {len(fails)}")
for f in fails:
    print("  TOO LONG slide %d line %d: %.2fs for %.2fs (x%.3f)" % f)
json.dump(dict(report=report, fails=fails), open(f"{W}/report.json", "w"))
