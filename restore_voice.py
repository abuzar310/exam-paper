"""Puts the saved voice lines back where tools/hindi-course/animate.py looks for them, so a lesson re-renders
without asking the voice service again.

    python3 restore_voice.py OUTDIR            -> OUTDIR/work/<lesson id>/vKK_BB.wav + .wav.say
    cd tools/hindi-course && python3 animate.py OUTDIR plays.<module>     (e.g. plays.do_kalakar)
"""
import glob, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
out = os.path.abspath(sys.argv[1])
n = 0
for flac in sorted(glob.glob(os.path.join(HERE, "voice", "*", "*.flac"))):
    lid, base = flac.split(os.sep)[-2], os.path.basename(flac)[:-5]
    d = os.path.join(out, "work", lid); os.makedirs(d, exist_ok=True)
    wav = os.path.join(d, base + ".wav")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", flac, "-c:a", "pcm_s16le", wav], check=True)
    shutil.copy(flac[:-5] + ".say", wav + ".say")
    n += 1
print(f"restored {n} voice lines into {out}/work")
