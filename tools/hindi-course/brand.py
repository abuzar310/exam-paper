"""Finishes a lesson video: a small, faint "Made by Abuzar" in the corner, and a 3-second "Made by Abuzar" end card.

python3 brand.py SRC.mp4 OUT.mp4                       (SRC has picture + sound, no label yet)
python3 brand.py VIDEO.mp4 OUT.mp4 --audio AUDIO.wav    (animate.py's silent video + its raw voice track;
                                                         the voice is loudness-normalised on the way)
Always start from an unlabelled source, never from a finished video.
"""
import argparse, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
CARD = os.path.join(HERE, "assets", "end-card.png")        # 1280x720; HD cards are end-card-<width>.png
CARD_SECS = 3.2
# small and faint, bottom-right, just above the English line (frames are 1280x720, the line is the bottom 70 px)
def label(s=1.0):  # s = frame width / 1280
    r = lambda v: round(v * s)
    return (f"drawtext=fontfile={FONT}:text='Made by Abuzar':fontsize={r(13)}:fontcolor=white@0.8:"
            f"box=1:boxcolor=0x1f3b63@0.45:boxborderw={r(4)}:x=w-tw-{r(12)}:y=h-{r(70)}-th-{r(9)}")


FILTER = label()
CARD_HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
body{margin:0;width:1280px;height:720px;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;
 background:radial-gradient(circle at 50% 40%,#2c5d9e 0,#1f3b63 45%,#14213d 100%);font-family:'Noto Sans',sans-serif;color:#fff}
.m{font-size:30px;letter-spacing:6px;text-transform:uppercase;opacity:.75}
.n{font-size:110px;font-weight:800;line-height:1.1;margin-top:6px}
.l{width:180px;height:6px;border-radius:3px;background:#e0a400;margin-top:26px}
</style></head><body><div class="m">Made by</div><div class="n">Abuzar</div><div class="l"></div></body></html>"""


def end_card(width=1280):
    card = CARD if width == 1280 else CARD.replace(".png", f"-{width}.png")
    if os.path.exists(card):
        return card
    html = card + ".html"
    open(html, "w").write(CARD_HTML)
    subprocess.run(["node", "-e", "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
                    "const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:+process.argv[3]});await p.goto('file://'+process.argv[1]);"
                    "await p.evaluate(()=>document.fonts.ready.then(()=>1));await p.screenshot({path:process.argv[2]});await b.close();})()",
                    html, card, str(width / 1280)], check=True)
    os.remove(html)
    return card


def finalize(src, out, audio=None):
    width = int(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width",
                                         "-of", "csv=p=0", src]).split()[0])
    card = end_card(width)
    tmp = out + ".branding.mp4"
    a_in = ["-i", audio] if audio else []
    a_idx = 1 if audio else 0
    norm = "loudnorm=I=-16:TP=-1.5," if audio else ""
    fc = (f"[0:v]{label(width / 1280)},fps=25,format=yuv420p,setsar=1[v0];"
          f"[{a_idx + 1}:v]fade=t=in:st=0:d=0.6,fps=25,format=yuv420p,setsar=1[v1];"
          f"[{a_idx}:a]{norm}aresample=48000,aformat=sample_rates=48000:channel_layouts=mono[a0];"
          f"[{a_idx + 2}:a]aformat=sample_rates=48000:channel_layouts=mono[a1];"
          "[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, *a_in,
                    "-loop", "1", "-framerate", "25", "-t", str(CARD_SECS), "-i", card,
                    "-f", "lavfi", "-t", str(CARD_SECS), "-i", "anullsrc=r=48000:cl=mono",
                    "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-shortest",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20" if width > 1280 else "26", "-c:a", "aac", "-b:a", "128k",
                    "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--audio")
    a = ap.parse_args()
    finalize(a.src, a.out, a.audio)
