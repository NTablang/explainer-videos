#!/usr/bin/env python3
"""Read the director's LOCKED control keys (director/camera_plan.py: control_keys()) without Blender, and derive the per-event
frames the sound needs, using the decoy's own sequencing laws (decoy/build_decoy.py):
  - light-train hops: decoy step index = floor(train_pos * (NSTEP + 0.999)) -> the frames where it changes
  - switch-off rows: band k (of NBAND) goes dark when off*1.15 crosses ot_k = 0.03 + 0.92 k/(NBAND-1) (OFFK law)
  - roofs rows: row on when roofs_on*1.15 crosses rt (hero block rows, approximated as evenly spread 0..0.82)
Writes work/director_keys.json. usage: keys_from_director.py"""
import ast, json, math
from pathlib import Path
H = Path(__file__).resolve().parents[1]; ROOT = H.parent
src = (ROOT / 'director' / 'camera_plan.py').read_text()
mod = ast.parse(src)
env = {'math': math}
for node in mod.body:   # simple numeric module constants (N, FPS, TRAIN_P0, TRAIN_V, TRACK_LEN, ...)
    if isinstance(node, ast.Assign):
        try:
            exec(compile(ast.Module([node], []), 'cp', 'exec'), env)
        except Exception:
            pass
fn = next(n for n in mod.body if isinstance(n, ast.FunctionDef) and n.name == 'control_keys')
exec(compile(ast.Module([fn], []), 'cp', 'exec'), env)
CK = env['control_keys']()
def curve(keys, interp):
    keys = sorted(keys)
    def v(f):
        if f <= keys[0][0]: return keys[0][1]
        for (fa, va), (fb, vb) in zip(keys, keys[1:]):
            if fa <= f <= fb:
                if interp == 'CONSTANT': return va
                return va + (vb - va) * (f - fa) / (fb - fa)
        return keys[-1][1]
    return v
ctl = {(o, p): (k, i) for o, p, k, i in CK}
dsrc = (ROOT / 'decoy' / 'build_decoy.py').read_text()
def dconst(name, default):
    for line in dsrc.splitlines():
        s = line.split('#')[0].strip()
        if s.startswith(name + ' =') or s.startswith(name + '='):
            try: return eval(s.split('=', 1)[1].split(';')[0], {})
            except Exception: pass
    return default
N = env.get('N', 1139)
out = dict(N=N, control_keys={f'{o}.{p}': dict(keys=k, interp=i) for o, p, k, i in CK})
# train hops
if ('DECOY_CTRL', 'train_pos') in ctl:
    NL = dconst('NL', None); TRN = dconst('TR_NLAMP', None)
    NSTEP = (NL - TRN) if (isinstance(NL, int) and isinstance(TRN, int)) else 617
    tp = curve(*ctl[('DECOY_CTRL', 'train_pos')])
    ton = curve(*ctl[('DECOY_CTRL', 'train_on')]) if ('DECOY_CTRL', 'train_on') in ctl else (lambda f: 1)
    hops, prev = [], None
    for f in range(1, N + 1):
        q = min(math.floor(tp(f) * (NSTEP + 0.999)), NSTEP)
        if prev is not None and q != prev and ton(f) > 0.5: hops.append(f)
        prev = q
    out['train'] = dict(NSTEP=NSTEP, hop_frames=hops, n=len(hops),
                        mean_period_frames=round((hops[-1] - hops[0]) / max(1, len(hops) - 1), 2) if hops else None)
# switch-off bands
if ('DECOY_CTRL', 'off') in ctl:
    NB = dconst('NBAND', 20); OFFK = dconst('OFFK', 150.0)
    of = curve(*ctl[('DECOY_CTRL', 'off')])
    bands = []
    for k in range(NB):
        ot = 0.03 + 0.92 * k / (NB - 1)
        f = next((f + 0.0 for f in range(1, N + 1) if of(f) * 1.15 >= ot + 0.5 / OFFK), None)
        if f is not None:   # sub-frame: linear interpolation between f-1 and f
            a, b = of(f - 1) * 1.15, of(f) * 1.15
            f = f - 1 + ((ot + 0.5 / OFFK) - a) / max(1e-9, b - a)
        bands.append(round(f, 2) if f else None)
    out['off_bands'] = bands
# roofs rows (relative row thresholds 0..0.82 spread; the hero bay's rows)
if ('DECOY_CTRL', 'roofs_on') in ctl:
    rf = curve(*ctl[('DECOY_CTRL', 'roofs_on')])
    rows = []
    for k in range(8):
        rt = 0.82 * (2 * k + 0.5) / 16 + 0.5 / 25
        f = next((f for f in range(1, N + 1) if rf(f) * 1.15 >= rt), None)
        rows.append(f)
    out['roof_rows_on'] = rows
json.dump(out, open(H / 'work' / 'director_keys.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'control_keys'}))
for k, v in out['control_keys'].items(): print(k, v['keys'], v['interp'])
