#!/bin/bash
# UNCHUNK on the last box: bash unchunk.sh <cdn_url_of_chunk_mp4> <start_frame>   -> /tmp/allfr/frame_####.png
set -e
U=$1; S=$2; mkdir -p /tmp/allfr; rm -f /tmp/uc.mp4
command -v ffmpeg >/dev/null || { apt-get update -qq >/dev/null 2>&1; DEBIAN_FRONTEND=noninteractive apt-get install -y -qq ffmpeg >/dev/null 2>&1; }
curl -sf -o /tmp/uc.mp4 "$U"
ffmpeg -v error -y -i /tmp/uc.mp4 -start_number $S /tmp/allfr/frame_%04d.png
echo "UNCHUNK $S ok, allfr $(ls /tmp/allfr | wc -l)"
