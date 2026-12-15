#!/bin/bash
# CHUNK this box's rendered range into one near-lossless mp4 and PUT it (instead of shipping ~3 MB PNGs; 1080p finals
# would be ~2.9 GB of frames). Run after JOB_DONE:  bash chunk.sh <frames_dir> <start> <end> <put_url_file>
# The last box downloads every chunk and unpacks it back to frame_####.png with unchunk (see CLOUD.md), then runs asm.sh.
set -e
FR=$1; S=$2; E=$3; U=$4; N=$((E-S+1))
command -v ffmpeg >/dev/null || { apt-get update -qq >/dev/null 2>&1; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffmpeg >/dev/null 2>&1; }
rm -rf /tmp/ck; mkdir -p /tmp/ck; for f in $(seq -f "%04g" $S $E); do cp "$FR/frame_$f.png" /tmp/ck/ || echo "MISS $f"; done
ffmpeg -v error -y -framerate 30 -start_number $S -i /tmp/ck/frame_%04d.png -frames:v $N -c:v libx264 -preset slow -crf 8 -pix_fmt yuv444p /tmp/chunk.mp4
echo "CHUNK frames $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 /tmp/chunk.mp4) / $N size $(stat -c %s /tmp/chunk.mp4)"
curl -s -o /dev/null -w 'PUT %{http_code}\n' -X PUT -H "Content-Type: video/mp4" -H "If-None-Match: *" --data-binary @/tmp/chunk.mp4 "$(cat $U)"
echo CHUNK_DONE
