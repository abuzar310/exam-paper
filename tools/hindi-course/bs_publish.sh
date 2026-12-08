#!/bin/bash
# Copy a finished Business Statistics video into the course folder, write its chapters and 3 key frames.
# bash bs_publish.sh <lesson id> <file basename>
set -e
ID=$1; F=$2; R=/home/user/render/bs; C=/home/user/exam-paper/papers/business-statistics-problems-animated/videos
cp "$R/$F.mp4" "$C/$F.mp4"
cd /home/user/exam-paper/tools/hindi-course
if grep -q "\"$ID\"" bs_chapters.py; then python3 -c "
import bs_chapters as b; f,t=b.build('$R/work','$ID'); open('$C/'+f+'.chapters.txt','w').write(t); print(t)"; fi
K=/tmp/claude-0/s/772618624297/scratchpad/keys/$F; mkdir -p $K
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$C/$F.mp4")
for p in 0.03 0.35 0.62; do ffmpeg -v error -y -ss $(python3 -c "print($D*$p)") -i "$C/$F.mp4" -frames:v 1 -q:v 2 "$K/frame-$p.jpg"; done
ls -la "$C/$F.mp4"; python3 -c "print(round($D/60,1),'min')"
