# Motion gate on the animatic: runs motion.py on the 15 fps (no duplicate) copy, converts per-step motion to per-30fps-frame,
# reports fully-still %, longest still run, first change frame; hard cuts via ffmpeg scene > 0.3 on the 30 fps animatic.
import subprocess, sys, os, csv, math, re, json
# usage: gate_motion.py <animatic_30fps.mp4> <animatic_15fps.mp4> <out_dir>   (15 fps copy = every 2nd frame, no duplicates)
# gates (playbook lesson 23): fully-still <= 5 %, no still run > 0.5 s, first change by frame 3, no unintended cuts
PY = '/Applications/Blender.app/Contents/Resources/5.1/python/bin/python3.13'
MOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'motion.py')
v30, v15, G = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(G, exist_ok=True)
csv15 = os.path.join(G, 'motion_15fps.csv'); csv30 = os.path.join(G, 'motion_30fps.csv')
subprocess.run([PY, '-I', MOT, v15, csv15], check=True)
subprocess.run([PY, '-I', MOT, v30, csv30], check=True)
rows = list(csv.DictReader(open(csv15)))
still = []
for r in rows[1:]:
    pan = math.hypot(float(r['dx_pct']), float(r['dy_pct'])) / 2          # per 30 fps frame
    zm = abs(math.log(max(1e-6, float(r['zoom'])))) / 2
    rl = abs(float(r['roll_deg'])) / 2
    still.append(pan < 0.05 and zm < 0.0005 and rl < 0.02)
runs, cur = [], 0
for s in still:
    cur = cur + 1 if s else 0
    runs.append(cur)
first = next((int(r['frame']) for r in rows[1:] if float(r['diff']) > 2), None)
r30 = list(csv.DictReader(open(csv30)))
still30 = []
for r in r30[1:]:
    pan = math.hypot(float(r['dx_pct']), float(r['dy_pct'])); zm = abs(math.log(max(1e-6, float(r['zoom']))))
    still30.append(pan < 0.05 and zm < 0.0005)
sc = subprocess.run(['ffmpeg', '-hide_banner', '-i', v30, '-vf', "select='gt(scene,0.3)',showinfo", '-f', 'null', '-'], capture_output=True, text=True).stderr
cuts = [round(float(m), 2) for m in re.findall(r'pts_time:([0-9.]+)', sc)]
out = dict(fully_still_pct_15fps_steps=round(100 * sum(still) / len(still), 1), longest_still_run_s=round(max(runs) * 2 / 30, 2),
           first_change_frame_30fps=(first - 1) * 2 + 1 if first is not None else None,
           fully_still_pct_raw_30fps_hold_doubled=round(100 * sum(still30) / len(still30), 1),
           hard_cuts_scene_gt_0p3=cuts, median_diff=sorted(float(r['diff']) for r in rows[1:])[len(rows) // 2])
json.dump(out, open(os.path.join(G, 'motion_gate.json'), 'w'), indent=1)
print('MOTION', json.dumps(out))
