#!/bin/bash
# ASSEMBLY on a box (fresh, or the last render box before stopping it):
#   bash asm.sh <frames_dir> <N_frames> <asm_zip_url> <out_name.mp4> [WxH]   (PUT url for the mp4 in /tmp/put_url)
#   WxH defaults to 1080x1920; use 720x1280 for a pct-67 PREVIEW (frames ~723x1286, overlay 1080x1920: both get scaled)
# asm zip = overlay.mov (captions, qtrle argb, N frames) + master.wav (final mix). Frames are copied to local /tmp first:
# reading ~1,100 PNGs straight from /workspace took ~14 min on fake Paris (network storage).
set -e
FR=$1; N=$2; ZIP=$3; OUT=$4; WH=${5:-1080x1920}; W=${WH%x*}; H=${WH#*x}
command -v ffmpeg >/dev/null || { apt-get update -qq >/dev/null 2>&1; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffmpeg >/dev/null 2>&1; }
rm -rf /tmp/asm; mkdir -p /tmp/asm/fr; cd /tmp/asm
curl -sf -o asm.zip "$ZIP"; python3 -c "import zipfile;zipfile.ZipFile('asm.zip').extractall('.')"
cp "$FR"/frame_*.png fr/; echo "FRAMES $(ls fr | wc -l) / $N"
for f in $(seq -f "%04g" 1 $N); do [ -s fr/frame_$f.png ] || echo "MISSING $f"; done | head
ffmpeg -v error -y -framerate 30 -start_number 1 -i fr/frame_%04d.png -i overlay.mov -i master.wav \
  -filter_complex "[0:v]scale=$W:$H:flags=lanczos[b];[1:v]scale=$W:$H:flags=lanczos[o];[b][o]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 2:a \
  -c:v h264_nvenc -preset p7 -tune hq -rc vbr -cq 17 -b:v 0 -profile:v high -c:a aac -b:a 320k -frames:v $N -movflags +faststart "$OUT"
ls -la "$OUT"; ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 "$OUT"
curl -s -o /dev/null -w 'PUT %{http_code}\n' -X PUT -H "Content-Type: video/mp4" -H "If-None-Match: *" --data-binary @"$OUT" "$(cat /tmp/put_url)"
echo ASM_DONE
