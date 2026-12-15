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
mkdir -p $O
for i in 0 1 2; do setsid nohup $BL -b scene.blend -P /tmp/render_list.py -- /tmp/fl$i $O $PCT $SPP > /tmp/p$i.log 2>&1 < /dev/null & sleep 1; done
sleep 30; while pgrep -f "[r]ender_list.py" >/dev/null; do sleep 5; done
if [ "$MODE" = preview ]; then
  cd $O; cat /tmp/fl0 /tmp/fl1 /tmp/fl2 | while read f; do printf 'frame_%04d.png\n' $f; done > /tmp/mine
  echo "RENDERED $(xargs ls < /tmp/mine 2>/dev/null | wc -l)/$(wc -l < /tmp/mine)"; tar -cf /tmp/out.bin -T /tmp/mine; CT=application/octet-stream
else
  mkdir -p /tmp/fr; for f in $(seq $S $E); do p=$(printf 'frame_%04d.png' $f); [ -s $O/$p ] && cp $O/$p /tmp/fr/ || echo "MISSING $f"; done
  N=$((E-S+1)); ffmpeg -v error -y -framerate 30 -start_number $S -i /tmp/fr/frame_%04d.png -frames:v $N -c:v h264_nvenc -preset p7 -tune hq -rc vbr -cq 12 -b:v 0 -pix_fmt yuv420p -f mp4 /tmp/out.bin \
   || ffmpeg -v error -y -framerate 30 -start_number $S -i /tmp/fr/frame_%04d.png -frames:v $N -c:v libx264 -preset fast -crf 12 -pix_fmt yuv420p -f mp4 /tmp/out.bin
  echo "CHUNK $(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 /tmp/out.bin)/$N"; CT=video/mp4
fi
for t in 1 2 3 4; do c=$(curl -s -o /dev/null -w '%{http_code}' --max-time 600 -X PUT -H "Content-Type: $CT" -H "If-None-Match: *" --data-binary @/tmp/out.bin "$(cat /tmp/put_url)"); echo "PUT $c"; [ "$c" = 200 ] && break; sleep 5; done
echo BOX_DONE
