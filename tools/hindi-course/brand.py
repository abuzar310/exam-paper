"""Stamps "Made by Abuzar" in the bottom-right corner of a lesson video (just above the English line).

python3 brand.py IN.mp4 [OUT.mp4]     (no OUT: replaces IN in place)
animate.py applies the same filter to every new video, so old and new videos look the same.
"""
import os, subprocess, sys

FONT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
TEXT = "Made by Abuzar"
# 1280x720 frames; the English line is the bottom 70 px
FILTER = (f"drawtext=fontfile={FONT}:text='{TEXT}':fontsize=18:fontcolor=white@0.95:"
          "box=1:boxcolor=0x1f3b63@0.78:boxborderw=7:x=w-tw-18:y=h-70-th-16")


def brand(src, dst):
    tmp = dst + ".branding.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", FILTER, "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "26", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, dst)


if __name__ == "__main__":
    brand(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else sys.argv[1])
