#!/bin/bash
# FINISH on the SLOWEST render box (start it in the background right after go.sh; PLAYBOOK lesson 58):
#   (nohup setsid bash /tmp/fin.sh <cdn_base> <N> <asm_zip_url> <own_out_dir> <own_start> <id:start> [id:start ...] > /tmp/fin.log 2>&1 &)
# Waits for this box's go.sh, pulls every OTHER box's chunk mp4 from the CDN (retries until it exists), copies this box's own
# lossless PNGs (own_start..N), then asm.sh -> PUT to the URL in /tmp/put_url (write it via heredoc; never ship it in a bundle).
C=$1; N=$2; ZIP=$3; OWN=$4; OS=$5; shift 5
while pgrep -f 'bash /tmp/[g]o.sh' >/dev/null; do sleep 5; done
echo "OWN_DONE $(date +%T)"
for kv in "$@"; do
  id=${kv%:*}; s=${kv#*:}
  for i in $(seq 1 240); do curl -sfI "$C/$id.mp4" >/dev/null && break; sleep 5; done
  bash /tmp/unchunk.sh "$C/$id.mp4" $s || echo "UNCHUNK_FAIL $s"
done
for f in $(seq -f "%04g" $OS $N); do cp "$OWN/frame_$f.png" /tmp/allfr/; done
echo "ALLFR $(ls /tmp/allfr | wc -l)"
bash /tmp/asm.sh /tmp/allfr $N "$ZIP" /tmp/final.mp4
echo FIN_DONE
