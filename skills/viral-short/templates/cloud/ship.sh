#!/bin/bash
# SHIP this box's frames to the CDN (lesson: /workspace never syncs reliably between boxes; upload cap ~140 MB/file).
#   bash ship.sh <frames_dir> <put_urls_file>
# put_urls_file: one presigned PUT url per line, from media_upload (filename partNN.zip); enough lines for size/115 MB.
# Prints "sha <sha256 of whole zip>", one "PUT <code>" per part, then SHIP_DONE. Confirm each media id (type file) after.
set -e
FR=$1; URLS=$2
cd /tmp && rm -f fr.zip fr.part.*
python3 - "$FR" <<'PY'
import zipfile,sys,os,glob
fs=sorted(glob.glob(os.path.join(sys.argv[1],'frame_*.png')))
with zipfile.ZipFile('/tmp/fr.zip','w',zipfile.ZIP_STORED) as z:
    for f in fs: z.write(f,os.path.basename(f))
print('ZIPPED',len(fs))
PY
echo "sha $(sha256sum fr.zip | cut -c1-64)"
split -b 115m -d -a 2 fr.zip fr.part.
i=0; for p in fr.part.*; do i=$((i+1)); u=$(sed -n "${i}p" "$URLS"); [ -n "$u" ] || { echo "NO URL for part $i"; exit 1; }
  curl -s -o /dev/null -w "PUT %{http_code} $p\n" -X PUT -H "Content-Type: application/octet-stream" -H "If-None-Match: *" --data-binary @"$p" "$u"; done
echo "PARTS $i"; echo SHIP_DONE
