#!/usr/bin/env python3
"""Evaluate the director's camera (camera_plan.eval_camera) and bomber paths without Blender (tools/stub/mathutils.py):
per-frame camera translation speed (m/frame), angular speed (deg/frame, az+pitch), and distance camera->bomber A/B.
Finds fast-move peaks (whoosh candidates) and closest-approach frames. -> work/cam_events.json"""
import sys, json, math, importlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; ROOT = H.parent
sys.path.insert(0, str(H / 'tools' / 'stub')); sys.path.insert(0, str(ROOT / 'director'))
import numpy as np
cp = importlib.import_module('camera_plan')
r = cp.eval_camera()
P = np.asarray(r[0], float); az = np.asarray(r[1], float); pi = np.asarray(r[2], float)
N = len(P)
sp = np.r_[0, np.linalg.norm(np.diff(P, axis=0), axis=1)]
daz = np.r_[0, np.abs((np.diff(az) + 180) % 360 - 180)]; dpi = np.r_[0, np.abs(np.diff(pi))]
ang = np.hypot(daz, dpi)
def dist(which):
    d = []
    for f in range(1, N + 1):
        p = cp.bomber(which, f)[0]; d.append(float(np.linalg.norm(P[f - 1] - np.asarray(list(p), float))))
    return np.array(d)
dA, dB = dist('A'), dist('B')
# relative speed: camera speed relative to its own 1 s median (a whip = speed or rotation far above the local cruise)
out = dict(N=N, speed_m_per_f=sp.round(2).tolist(), ang_deg_per_f=ang.round(2).tolist(),
           dist_A=dA.round(1).tolist(), dist_B=dB.round(1).tolist())
pk = []
for f in range(2, N):
    s = sp[f - 1]; a = ang[f - 1]
    win = slice(max(0, f - 16), min(N, f + 15))
    if (s == sp[win].max() and s > 3 * max(1.0, np.median(sp[max(0, f - 60):f + 60]))) or (a == ang[win].max() and a > 4):
        pk.append(dict(f=f, speed=round(float(s), 1), ang=round(float(a), 1)))
out['fast_peaks'] = pk
out['closest_B'] = dict(f=int(np.argmin(dB[790:]) + 791), d=round(float(dB[790:].min()), 1))
json.dump(out, open(H / 'work' / 'cam_events.json', 'w'))
print('fast peaks:', pk); print('closest B', out['closest_B'])
for f in (1, 30, 90, 150, 194, 214, 260, 300, 336, 360, 812, 820, 840, 860, 875, 883):
    print(f, 'spd %.1f ang %.1f dA %.0f dB %.0f' % (sp[f - 1], ang[f - 1], dA[f - 1], dB[f - 1]))
