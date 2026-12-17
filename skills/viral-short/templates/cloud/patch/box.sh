# ON THE BOX: bash /tmp/box.sh <mode> <out_dir> <base_ids "id1 id2"> <base_blend_name> <patch_id|-> <raw_sha> [pct spp] [start end]
#   mode preview: render /tmp/fl0..2 (3 Blender procs) -> tar of exactly those frames -> PUT /tmp/put_url (application/octet-stream)
#   mode final:   same render, then nvenc-encode frames start..end into one mp4 chunk -> PUT /tmp/put_url (video/mp4)
# Needs in /tmp: render_list.py, fl0 fl1 fl2 (frame numbers, interleave them: k::3), put_url. Ship the kit INLINE (base64 tgz in the
# exec command; /workspace propagation between boxes can lag forever). Tested 2026-12-14: preview mode (342 frames, 3 boxes, 73 cr).
set -u; export DEBIAN_FRONTEND=noninteractive
B=https://d2ol7oe51mr4n9.cloudfront.net/$(cat /tmp/cdn_user)
MODE=$1; O=$2; IDS=$3; BASE=$4; PATCH=$5; SHA=$6; PCT=${7:-50}; SPP=${8:-16}; S=${9:-0}; E=${10:-0}
PK="zstd libxrender1 libxi6 libxkbcommon0 libxkbcommon-x11-0 libsm6 libice6 libxxf86vm1 libxfixes3 libxext6 libx11-6 libgl1 libegl1 libglx0 libopengl0 libvulkan1 libwayland-client0 libwayland-egl1 libxcursor1 libxinerama1 libxrandr2"
[ "$MODE" = final ] && PK="$PK ffmpeg"
apt-get install -y -qq $PK >/dev/null 2>&1 || { apt-get update -qq >/dev/null 2>&1; apt-get install -y -qq $PK >/dev/null 2>&1; }
echo "DEPS_OK nproc=$(nproc)"
BL=/workspace/blender-5.1.1-linux-x64/blender; L=/tmp/blend; mkdir -p $L; cd $L
rm -f job.zip; for m in $IDS; do curl -sf $B/$m.zip >> job.zip; done
python3 -c "import zipfile;zipfile.ZipFile('job.zip').extractall('.')"; rm job.zip
if [ "$PATCH" != - ]; then
  curl -sf -o p.zst $B/$PATCH.zip
  zstd -q -d -f "$BASE" -o a.raw && zstd -q -d -f --long=31 --patch-from=a.raw p.zst -o scene.blend && rm a.raw "$BASE"
else mv "$BASE" scene.blend; fi
GOT=$(sha256sum scene.blend | cut -c1-64); echo "sha $GOT expect $SHA"; [ "$GOT" = "$SHA" ] || { echo SHA_MISMATCH; exit 1; }
mkdir -p "$O" || exit 1
workers=()
for i in 0 1 2; do
  RENDER_CUDA=1 "$BL" -b scene.blend --python-exit-code 1 -P /tmp/render_list.py -- "/tmp/fl$i" "$O" "$PCT" "$SPP" > "/tmp/p$i.log" 2>&1 < /dev/null &
  workers+=("$!")
  sleep 1
done
failed=0
for pid in "${workers[@]}"; do
  wait "$pid" || failed=1
done
[ "$failed" = 0 ] || { echo RENDER_FAILED; exit 1; }
if [ "$MODE" = preview ]; then
  cd "$O" || exit 1
  awk '{for (i=1; i<=NF; i++) printf "frame_%04d.png\n", $i}' /tmp/fl{0,1,2} > /tmp/mine || exit 1
  [ -s /tmp/mine ] && tar -cf /tmp/out.bin -T /tmp/mine || exit 1
  echo "RENDERED $(wc -l < /tmp/mine)"
  CT=application/octet-stream
else
  mkdir -p /tmp/fr || exit 1
  for ((f=S; f<=E; f++)); do
    p=$(printf 'frame_%04d.png' "$f")
    [ -s "$O/$p" ] && cp "$O/$p" /tmp/fr/ || { echo "MISSING $f"; exit 1; }
  done
  N=$((E-S+1))
  # H.264 4:2:0 needs even dimensions. Conform 67% frames to the preview size.
  filters=(-vf "pad=ceil(iw/2)*2:ceil(ih/2)*2")
  if [ "$PCT" = 67 ]; then filters=(-vf scale=720:1280:flags=lanczos,setsar=1); fi
  encode() {
    ffmpeg -v error -y -framerate 30 -start_number "$S" -i /tmp/fr/frame_%04d.png \
      -frames:v "$N" "${filters[@]}" "$@" -pix_fmt yuv420p -f mp4 /tmp/out.bin
  }
  encode -c:v h264_nvenc -preset p7 -tune hq -rc vbr -cq 12 -b:v 0 \
    || encode -c:v libx264 -preset fast -crf 12 || exit 1
  count=$(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 /tmp/out.bin)
  echo "CHUNK $count/$N"
  [ "$count" = "$N" ] || exit 1
  CT=video/mp4
fi
for attempt in 1 2 3; do
  code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 600 -X PUT -H "Content-Type: $CT" \
    -H "If-None-Match: *" --data-binary @/tmp/out.bin "$(cat /tmp/put_url)") || code=000
  echo "PUT $code"
  [ "$code" = 200 ] && break
  sleep 5
done
[ "$code" = 200 ] || exit 1
echo BOX_DONE
