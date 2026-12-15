#!/bin/bash
# Side-by-side review video (run locally): reference LEFT | ours RIGHT, 540x960 each, OUR audio, the reference holds its
# last frame if it is shorter.   bash sbs.sh <reference.mp4> <ours.mp4> <out.mp4>
set -e
REF=$1; OURS=$2; OUT=$3
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OURS")
ffmpeg -v error -y -i "$REF" -i "$OURS" -filter_complex \
 "[0:v]fps=30,scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2,setsar=1,tpad=stop_mode=clone:stop_duration=120[a];[1:v]scale=540:960,setsar=1[b];[a][b]hstack=inputs=2[v]" \
 -map "[v]" -map 1:a -t "$D" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
ffprobe -v error -show_entries stream=width,height -show_entries format=duration -of compact "$OUT"
