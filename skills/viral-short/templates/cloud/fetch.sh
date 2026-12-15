#!/bin/bash
# FETCH other boxes' shipped frames and merge with this box's own frames into /tmp/allfr, ready for asm.sh.
#   bash fetch.sh <cdn_base> <sha256> <own_frames_dir> <N_frames> <media_id_part1> [<media_id_part2> ...]
# Run several times (one per shipping box) with a different sha/parts list; /tmp/allfr accumulates.
set -e
CDN=$1; SHA=$2; OWN=$3; N=$4; shift 4
mkdir -p /tmp/allfr; cd /tmp && rm -f in.zip
for m in "$@"; do curl -sf "$CDN/$m.zip" >> in.zip; done
GOT=$(sha256sum in.zip | cut -c1-64); echo "sha $GOT expect $SHA"; [ "$GOT" = "$SHA" ] || { echo SHA_MISMATCH; exit 1; }
python3 -c "import zipfile;zipfile.ZipFile('/tmp/in.zip').extractall('/tmp/allfr')"; rm in.zip
cp -n "$OWN"/frame_*.png /tmp/allfr/ 2>/dev/null || true
echo "ALLFR $(ls /tmp/allfr | wc -l) / $N"
for f in $(seq -f "%04g" 1 $N); do [ -s /tmp/allfr/frame_$f.png ] || echo "MISSING $f"; done | head
echo FETCH_DONE
