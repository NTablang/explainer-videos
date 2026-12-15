#!/bin/zsh
# measure.sh <video.mp4> [out_dir]  -> <out_dir>/<id>/{words.json,transcript.txt,metrics.json,sheet.jpg,open.jpg,motion.csv}
# out_dir defaults to ./refs/measure (run from ROOT). Then run measure2.py <video.mp4> [out_dir] with the skill venv python.
set -u
while ! mkdir /tmp/shorts_measure_sh.lock 2>/dev/null; do sleep 5; done; trap "rmdir /tmp/shorts_measure_sh.lock" EXIT
V=$1; ID=${V:t:r}; D=${2:-$PWD/refs/measure}/$ID; mkdir -p $D
KIT=$HOME/claude-animation-skills/kit
[[ -s $D/words.json ]] || { ffmpeg -y -v error -i $V -vn -ac 1 -ar 16000 $D/a.wav && $KIT/.venv/bin/python $KIT/words.py $D/a.wav > $D/transcript.txt 2>/dev/null; mv $D/a.words.json $D/words.json 2>/dev/null; rm -f $D/a.wav; }
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V)
[[ -s $D/sheet.jpg ]] || ffmpeg -y -v error -i $V -vf "fps=2,scale=180:320,tile=10x$(( (${DUR%.*}*2/10)+1 )):padding=2" -frames:v 1 $D/sheet.jpg
[[ -s $D/open.jpg ]] || ffmpeg -y -v error -t 3 -i $V -vf "fps=5,scale=270:480,tile=5x3:padding=2" -frames:v 1 $D/open.jpg
ffmpeg -hide_banner -nostats -i $V -vf "select='gt(scene,0.3)',showinfo" -an -f null - 2>&1 | grep -oE 'pts_time:[0-9.]+' | cut -d: -f2 > $D/cuts.txt
ffmpeg -hide_banner -nostats -i $V -filter_complex ebur128 -f null - 2>&1 | grep -E '^\s+(I|LRA):' | awk '{print $2}' | paste -sd, - > $D/loud.txt
ffmpeg -hide_banner -nostats -i $V -af silencedetect=noise=-40dB:d=0.25 -f null - 2>&1 | grep -c silence_end > $D/silences.txt
[[ -s $D/motion.csv ]] || /Applications/Blender.app/Contents/Resources/5.1/python/bin/python3.13 -I ${0:A:h:h}/gates/motion.py $V $D/motion.csv >/dev/null 2>&1
python3 - $D $DUR <<'PY'
import json,sys,csv,math,statistics as st
D,dur=sys.argv[1],float(sys.argv[2])
w=json.load(open(f"{D}/words.json")) if __import__('os').path.exists(f"{D}/words.json") else []
gaps=[b['s']-a['s'] for a,b in zip(w,w[1:])]  # Parakeet e==next s, so use onset spacing
cuts=[float(x) for x in open(f"{D}/cuts.txt").read().split()]
I,LRA=(open(f"{D}/loud.txt").read().strip().split(',')+['',''])[:2]
m={"id":D.split('/')[-1],"duration":round(dur,2),"words":len(w),
   "wpm":round(len(w)/(dur/60),1) if w else None,
   "speech_start":w[0]['s'] if w else None,"speech_end":w[-1]['e'] if w else None,
   "onset_gaps_gt_0.7s(pauses)":sum(g>0.7 for g in gaps),"max_onset_gap":round(max(gaps),2) if gaps else None,"sentences":sum(x['w'][-1] in '.?!' for x in w),
   "hard_cuts_scene>0.3":len(cuts),"cut_times":[round(c,2) for c in cuts],
   "avg_shot_len_s":round(dur/(len(cuts)+1),2),"loudness_I":I,"LRA":LRA,
   "silences_gt_0.25s_below_-40dB":int(open(f"{D}/silences.txt").read().strip() or 0)}
try:
  rows=list(csv.DictReader(open(f"{D}/motion.csv")))
  sp=[math.hypot(float(r['dx_pct']),float(r['dy_pct'])) for r in rows]
  m["camera_still_pct(<0.05%/f)"]=round(100*sum(s<0.05 for s in sp)/len(sp),1)
  m["camera_motion_median"]=round(st.median(sp),3)
  m["mean_saturation"]=round(st.mean(float(r['sat']) for r in rows),1)
except Exception as e: m["motion_err"]=str(e)[:80]
json.dump(m,open(f"{D}/metrics.json","w"),indent=1)
PY
echo "measured $ID"
