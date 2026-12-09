"""Voice cache for batch renders (his rule, 9 Dec 2026: the script session voices every line once; each render session
downloads the pack, so it needs no Sarvam keys and every video uses the same audio).

python3 voice_pack.py pack   WORK_DIR OUT.tar  plays.<module> [...]   (the lines those plays use: WAV → FLAC, with .say keys)
python3 voice_pack.py unpack OUT.tar WORK_DIR                              (FLAC → the exact WAV files animate.py reuses)

The pack goes only to the private abuzar-video-studio repo as a release asset, never into exam-paper (public)."""
import glob, os, subprocess, sys, tarfile, tempfile


def pack(work, out, mods):
    import importlib
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    with tempfile.TemporaryDirectory() as tmp, tarfile.open(out, "w") as tar:
        n = 0
        for mod in mods:
          for L in importlib.import_module(mod).LESSONS:
            lid = L["id"]
            used = [os.path.join(work, lid, f"v{k:02d}_{bi:02d}.wav") for k, sl in enumerate(L["slides"]) for bi in range(len(sl["beats"]))]
            for w in used:
                say = w + ".say"
                if not os.path.exists(say):
                    continue
                rel = os.path.join(lid, os.path.basename(w))
                fl = os.path.join(tmp, rel[:-4] + ".flac")
                os.makedirs(os.path.dirname(fl), exist_ok=True)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-c:a", "flac", fl], check=True)
                tar.add(fl, arcname=rel[:-4] + ".flac")
                tar.add(say, arcname=rel + ".say")
                n += 1
    print(f"{out}: {n} voice lines, {os.path.getsize(out) / 1e6:.1f} MB")


def unpack(src, work):
    with tempfile.TemporaryDirectory() as tmp:
        with tarfile.open(src) as tar:
            tar.extractall(tmp, filter="data")
        n = 0
        for fl in glob.glob(os.path.join(tmp, "*", "*.flac")):
            lid, base = os.path.basename(os.path.dirname(fl)), os.path.basename(fl)[:-5]
            os.makedirs(os.path.join(work, lid), exist_ok=True)
            w = os.path.join(work, lid, base + ".wav")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", fl, "-c:a", "pcm_s16le", w], check=True)
            os.replace(os.path.join(tmp, lid, base + ".wav.say"), w + ".say")
            n += 1
    print(f"unpacked {n} voice lines into {work}")


if __name__ == "__main__":
    if sys.argv[1] == "pack":
        pack(sys.argv[2], sys.argv[3], sys.argv[4:])
    else:
        unpack(sys.argv[2], sys.argv[3])
