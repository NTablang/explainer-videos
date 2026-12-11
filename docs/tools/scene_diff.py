"""Which frames actually changed between two versions of a scene?  (partial re-render planner)

1) DUMP (inside Blender, once per version; cheap, no rendering):
     tools_bl.sh -b old.blend -P scene_diff.py -- dump old.state.json
     tools_bl.sh -b new.blend -P scene_diff.py -- dump new.state.json
   For every frame it hashes everything that reaches the image: camera (matrix, lens, DOF), every object's world matrix,
   visibility and evaluated geometry (for skinned, sim and modifier objects), every material's node values and links (so
   animated material values count per frame), lights, and the world. It also writes one GLOBAL hash: render, colour management,
   EEVEE/Cycles settings, compositor nodes, image file paths and frame range.

2) DIFF (plain python, no Blender):
     python3 scene_diff.py diff old.state.json new.state.json [--margin 2] [--full-above 0.6]
   It prints the changed frame ranges (padded by +-margin for motion blur and temporal effects), what changed in each range
   (camera / object names / material names / world) and a verdict:
     PARTIAL <ranges>   re-render only these frames
     FULL <reason>      re-render everything (a global setting changed, the frame range differs, or more than --full-above of frames changed)
   Exit code 0 = PARTIAL or NOTHING, 2 = FULL.

3) RE-RENDER: copy the previous version's frames into the NEW out dir, delete the listed frames (`--rm-cmd <dir>` prints the rm),
   and run render.py over the full range: it skips frames that exist and renders only the missing ones. Then check the seams:
   render two extra frames at each range edge and diff them against the kept frames (or eyeball them); mean abs diff on a seam
   should match the neighbouring frame-to-frame diffs.

Limits (why FULL is sometimes right): changes to lighting, grade or camera curves touch every frame, so the diff will say FULL, and it should.
Sims and particles are hashed from their evaluated geometry, so re-bake them before dumping. Both versions must be dumped with the same
Blender version. Anything the render script sets at render time (render.py: resolution, spp, motion blur) is not in the blend, so keep
render.py identical between versions, or render FULL.
"""
import sys, json, hashlib

def H(*parts):
    h = hashlib.blake2b(digest_size=6)
    for p in parts: h.update(repr(p).encode())
    return h.hexdigest()

def _r(v, nd=5):
    try: return tuple(round(x, nd) for x in v)
    except TypeError:
        return round(v, nd) if isinstance(v, float) else v

# ----------------------------------------------------------------------------- dump (Blender)
def _node_tree_sig(nt):
    if nt is None: return None
    out = []
    for n in nt.nodes:
        vals = []
        for s in n.inputs:
            if hasattr(s, 'default_value'):
                try: vals.append((s.identifier, _r(s.default_value)))
                except Exception: pass
        props = []
        for k in ('blend_type', 'operation', 'interpolation', 'data_type', 'mode'):
            if hasattr(n, k): props.append((k, getattr(n, k)))
        img = getattr(n, 'image', None)
        if img is not None: props.append(('img', img.filepath, img.colorspace_settings.name))
        if n.type == 'GROUP': props.append(('grp', _node_tree_sig(n.node_tree)))
        if hasattr(n, 'color_ramp') and n.color_ramp:
            props.append(('ramp', [(_r(e.position), _r(e.color)) for e in n.color_ramp.elements]))
        out.append((n.name, n.type, vals, props))
    links = sorted((l.from_node.name, l.from_socket.identifier, l.to_node.name, l.to_socket.identifier) for l in nt.links)
    return H(out, links)

def _geo_sig(o, dg):
    """Evaluated geometry sample for deforming objects (armature, sims, geometry nodes, animated shape keys)."""
    try:
        e = o.evaluated_get(dg); m = e.to_mesh()
    except Exception:
        return None
    n = len(m.vertices); k = max(1, n // 300)
    s = H(n, [_r(m.vertices[i].co, 4) for i in range(0, n, k)])
    e.to_mesh_clear(); return s

DEFORM = {'ARMATURE', 'CLOTH', 'SOFT_BODY', 'NODES', 'PARTICLE_SYSTEM', 'FLUID', 'DYNAMIC_PAINT', 'OCEAN', 'WAVE',
          'MESH_CACHE', 'MESH_SEQUENCE_CACHE', 'HOOK', 'LATTICE', 'CURVE', 'SURFACE_DEFORM', 'MESH_DEFORM'}

def dump(out):
    import bpy
    sc = bpy.context.scene; r = sc.render; vs = sc.view_settings
    glob = [r.engine, r.resolution_x, r.resolution_y, r.resolution_percentage, r.fps, r.use_motion_blur,
            getattr(r, 'motion_blur_shutter', None), r.film_transparent, vs.view_transform, vs.look, _r(vs.exposure),
            _r(vs.gamma), sc.display_settings.display_device, r.use_compositing, sc.frame_start, sc.frame_end]
    for eng in ('eevee', 'cycles'):
        ob = getattr(sc, eng, None)
        if ob:
            glob.append([(p.identifier, _r(getattr(ob, p.identifier))) for p in ob.bl_rna.properties
                         if p.type in ('INT', 'FLOAT', 'BOOLEAN', 'ENUM') and not getattr(p, 'is_array', False)
                         and getattr(p, 'array_length', 0) == 0])
    comp = sc.node_tree if hasattr(sc, 'node_tree') else None
    comp = comp or getattr(sc, 'compositing_node_group', None)
    glob.append(_node_tree_sig(comp))
    deforming = set()
    for o in sc.objects:
        if o.type not in ('MESH', 'CURVE', 'FONT', 'SURFACE', 'META'): continue
        mods = any(m.type in DEFORM for m in getattr(o, 'modifiers', []))
        keys = o.type == 'MESH' and o.data.shape_keys is not None and o.data.shape_keys.animation_data is not None
        parts = len(getattr(o, 'particle_systems', [])) > 0
        if mods or keys or parts or o.type == 'META':
            deforming.add(o.name)
    frames = {}
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
        cam = sc.camera
        c = None
        if cam:
            d = cam.data
            c = H(_r([x for row in cam.matrix_world for x in row]), _r(d.lens), d.type, _r(d.sensor_width),
                  d.dof.use_dof, _r(d.dof.aperture_fstop), _r(d.dof.focus_distance),
                  d.dof.focus_object.name if d.dof.focus_object else None, _r(d.clip_start), _r(d.clip_end),
                  _r(d.shift_x), _r(d.shift_y))
        objs = {}
        for o in sc.objects:
            vis = o.visible_get() and not o.hide_render
            sig = [vis, _r([x for row in o.matrix_world for x in row], 4)]
            if vis and o.type == 'LIGHT':
                L = o.data; sig += [L.type, _r(L.energy), _r(L.color), _r(getattr(L, 'spot_size', 0)),
                                   _r(getattr(L, 'shadow_soft_size', 0)), _node_tree_sig(L.node_tree) if L.use_nodes else None]
            if vis and o.name in deforming: sig.append(_geo_sig(o, dg))
            if vis and o.type == 'MESH': sig.append([s.material.name if s.material else None for s in o.material_slots])
            objs[o.name] = H(sig)
        mats = {m.name: _node_tree_sig(m.node_tree) for m in bpy.data.materials if m.users and m.use_nodes}
        w = sc.world
        world = H(_node_tree_sig(w.node_tree) if w and w.use_nodes else None)
        frames[f] = {'cam': c, 'world': world, 'obj': objs, 'mat': mats}
        if f % 50 == 0: print('DUMPED', f, flush=True)
    json.dump({'global': H(glob), 'range': [sc.frame_start, sc.frame_end], 'frames': frames}, open(out, 'w'))
    print('DUMP', out, len(frames), 'frames')

# ----------------------------------------------------------------------------- diff (plain python)
def _ranges(fs):
    out = []
    for f in sorted(fs):
        if out and f <= out[-1][1] + 1: out[-1][1] = f
        else: out.append([f, f])
    return out

def diff(a_path, b_path, margin=2, full_above=0.6, rm_dir=None):
    A, B = json.load(open(a_path)), json.load(open(b_path))
    if A['range'] != B['range']:
        print(f"FULL frame range changed {A['range']} -> {B['range']}"); return 2
    if A['global'] != B['global']:
        print('FULL global render/colour/compositor settings changed'); return 2
    lo, hi = A['range']; changed = {}
    for f in range(lo, hi + 1):
        a, b = A['frames'][str(f)], B['frames'][str(f)]
        why = []
        if a['cam'] != b['cam']: why.append('camera')
        if a['world'] != b['world']: why.append('world')
        for k in ('obj', 'mat'):
            names = set(a[k]) | set(b[k])
            why += [f"{k}:{n}" for n in sorted(names) if a[k].get(n) != b[k].get(n)]
        if why: changed[f] = why
    if not changed:
        print('NOTHING changed: no frames need re-rendering'); return 0
    padded = {g for f in changed for g in range(max(lo, f - margin), min(hi, f + margin) + 1)}
    n, tot = len(padded), hi - lo + 1
    for s, e in _ranges(padded):
        whys = sorted({w for f in range(s, e + 1) for w in changed.get(f, [])})
        print(f"  {s}-{e} ({e - s + 1} f): {', '.join(whys[:8])}{' …' if len(whys) > 8 else ''}")
    frac = n / tot
    if frac > full_above:
        print(f"FULL {n}/{tot} frames ({frac:.0%}) changed: above {full_above:.0%}, so a partial render isn't worth the seam risk"); return 2
    rs = ' '.join(f'{s}-{e}' for s, e in _ranges(padded))
    print(f"PARTIAL {rs}   ({n}/{tot} frames = {frac:.0%}; saves ~{1 - frac:.0%} of render credits)")
    if rm_dir:
        print('rm -f ' + ' '.join(f'{rm_dir}/frame_{f:04d}.png' for f in sorted(padded)))
    return 0

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    if a[0] == 'dump':
        dump(a[1])
    elif a[0] == 'diff':
        opt = lambda k, d: type(d)(a[a.index(k) + 1]) if k in a else d
        sys.exit(diff(a[1], a[2], opt('--margin', 2), opt('--full-above', 0.6), opt('--rm-cmd', '') or None))
    else:
        print(__doc__); sys.exit(1)
