# Collision gate: per frame, the camera's near-plane centre + 4 corners must keep >= 2 m clearance from ALL evaluated geometry
# (Paris, decoy, world, people, bombers, cloud cards; the haze volume box is excluded), and the camera centre must not pass
# THROUGH geometry between consecutive frames. Uses the evaluated scene BVH via scene.ray_cast (instances included):
# from each of the 5 points, 26 rays of length CLEAR; plus a segment cast from the previous frame's centre.
# Run: tools_bl.sh -b <scene>.blend -P gate_collide.py -- [--from 1 --to N --step 1] [--clear 2.0] [--out DIR]
# Rename DIR_haze / steam_vol below to your own volume-only helper objects.
import bpy, sys, os, math, json, time
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def arg(k, d):
    return type(d)(argv[argv.index(k) + 1]) if k in argv else d
F0, F1, STEP, CLEAR = arg('--from', 1), arg('--to', bpy.context.scene.frame_end), arg('--step', 1), arg('--clear', 2.0)
D = os.path.dirname(os.path.abspath(__file__))
sc = bpy.context.scene
cam = sc.camera
# exclude volume-only helpers from the cast (the haze box encloses everything)
for o in bpy.data.objects:
    if o.name.startswith('DIR_haze') or 'steam_vol' in o.name.lower():
        o.hide_viewport = True
dirs = []
for x in (-1, 0, 1):
    for y in (-1, 0, 1):
        for z in (-1, 0, 1):
            if (x, y, z) != (0, 0, 0):
                dirs.append(Vector((x, y, z)).normalized())
viol = []; mins = []; t0 = time.time(); prev = None
for f in range(F0, F1 + 1, STEP):
    sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    M = cam.matrix_world
    cs = cam.data.clip_start
    fr = [Vector(v) for v in cam.data.view_frame(scene=sc)]
    pts = [M @ Vector((0, 0, -cs))] + [M @ (v * (cs / -v.z)) for v in fr]
    best = (1e9, None)
    for p in pts:
        for d in dirs:
            hit, loc, nrm, idx, ob, mx = sc.ray_cast(dg, p, d, distance=CLEAR + 0.5)
            if hit:
                dist = (loc - p).length
                if dist < best[0]:
                    best = (dist, ob.name)
    c = M.translation.copy()
    through = None
    if prev is not None and (c - prev).length > 1e-4:
        seg = c - prev
        hit, loc, nrm, idx, ob, mx = sc.ray_cast(dg, prev, seg.normalized(), distance=seg.length)
        if hit:
            through = ob.name
    prev = c
    mins.append((f, round(best[0], 2) if best[1] else None, best[1]))
    if (best[1] and best[0] < CLEAR) or through:
        viol.append(dict(frame=f, clearance=round(best[0], 2) if best[1] else None, nearest=best[1], passes_through=through))
out = dict(frames=f'{F0}-{F1} step {STEP}', clearance_m=CLEAR, violations=len(viol), first=viol[:40],
           closest=sorted([m for m in mins if m[1] is not None], key=lambda m: m[1])[:15], seconds=round(time.time() - t0, 1))
p = os.path.join(arg('--out', os.path.join(os.getcwd(), 'gates')), f'collide_{F0}_{F1}.json')
os.makedirs(os.path.dirname(p), exist_ok=True)
json.dump(out, open(p, 'w'), indent=1)
print('COLLIDE', json.dumps(out))
