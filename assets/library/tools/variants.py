"""Make crowd variants of ONE library character inside the current Blender scene (no new 3D generation).

Each variant = a linked-duplicate of the imported rig + mesh with:
  - its own material copy with a Hue/Saturation/Value tint on the base colour (clothes read as different people)
  - optional uniform scale jitter (+-4% default)
  - optional different action (any clip already in bpy.data.actions, e.g. from another library rig)
  - optional accessory (any object name, e.g. a BlenderKit helmet) parented to the head bone

Use from a scene-build script:
    import sys; sys.path.insert(0, "<repo>/assets/library/tools"); import variants
    src = variants.import_glb("<repo>/assets/library/generated/worker_flatcap_rig/model.glb")
    crowd = variants.make(src, n=6, seed=3, actions=["Armature|Male_Bend_Over_Pick_Up|baselayer"],
                          accessories={2: "Adrian_helmet"})
    for i, rig in enumerate(crowd): rig.location = (i * 1.2, 0, 0)

Test/preview standalone:
    tools_bl.sh -b -P variants.py -- <model.glb> <out.png> [n]
"""
import bpy, random, colorsys, sys, math, mathutils


def import_glb(path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    rig = next((o for o in new if o.type == 'ARMATURE'), None)
    root = rig or next(o for o in new if o.type == 'MESH')
    while root.parent: root = root.parent
    return root


def _tree(root):
    out = [root]
    for c in root.children_recursive: out.append(c)
    return out


def _tint(mat, h, s, v):
    m = mat.copy(); nt = m.node_tree
    bsdf = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not bsdf: return m
    inp = bsdf.inputs['Base Color']
    if not inp.links:
        c = list(inp.default_value); hh, ss, vv = colorsys.rgb_to_hsv(*c[:3])
        inp.default_value = (*colorsys.hsv_to_rgb((hh + h - 0.5) % 1, min(1, ss * s), min(1, vv * v)), c[3]); return m
    src = inp.links[0].from_socket
    hsv = nt.nodes.new('ShaderNodeHueSaturation')
    hsv.inputs['Hue'].default_value = h; hsv.inputs['Saturation'].default_value = s; hsv.inputs['Value'].default_value = v
    nt.links.new(src, hsv.inputs['Color']); nt.links.new(hsv.outputs['Color'], inp)
    return m


def make(root, n=4, seed=0, hue_jitter=0.08, sat=(0.6, 1.4), val=(0.6, 1.25), scale_jitter=0.04,
         actions=None, accessories=None, head_bone=None):
    rnd = random.Random(seed); out = []
    for i in range(n):
        objs = _tree(root); mp = {}
        for o in objs:
            c = o.copy()  # linked mesh data (cheap), own object transform/material slots
            bpy.context.scene.collection.objects.link(c); mp[o] = c
        for o, c in mp.items():
            if o.parent in mp: c.parent = mp[o.parent]
            for mod in c.modifiers:
                if mod.type == 'ARMATURE' and mod.object in mp: mod.object = mp[mod.object]
        h = 0.5 + rnd.uniform(-hue_jitter, hue_jitter); s = rnd.uniform(*sat); v = rnd.uniform(*val)
        for c in mp.values():
            if c.type == 'MESH':
                for slot in c.material_slots:
                    if slot.material:
                        m = _tint(slot.material, h, s, v); slot.link = 'OBJECT'; slot.material = m
        r = mp[root]; k = 1 + rnd.uniform(-scale_jitter, scale_jitter); r.scale = tuple(x * k for x in r.scale)
        if r.type == 'ARMATURE':
            r.animation_data_create()
            if actions:
                r.animation_data.action = bpy.data.actions[actions[i % len(actions)]]
            # desync identical clips so the crowd doesn't move in lockstep
            for tr in [r.animation_data.nla_tracks.new()] if r.animation_data.action else []:
                act = r.animation_data.action; st = tr.strips.new(act.name, int(rnd.uniform(0, act.frame_range[1])), act)
                st.repeat = 50; r.animation_data.action = None
        if accessories and i in accessories and r.type == 'ARMATURE':
            acc = bpy.data.objects[accessories[i]].copy(); bpy.context.scene.collection.objects.link(acc)
            hb = head_bone or next((b.name for b in r.data.bones if 'head' in b.name.lower()), None)
            if hb:
                acc.parent = r; acc.parent_type = 'BONE'; acc.parent_bone = hb
        out.append(r)
    return out


if __name__ == "__main__" and "--" in sys.argv:
    a = sys.argv[sys.argv.index("--") + 1:]
    glb, png, n = a[0], a[1], int(a[2]) if len(a) > 2 else 5
    bpy.ops.wm.read_factory_settings(use_empty=True)
    src = import_glb(glb)
    crowd = [src] + make(src, n=n - 1, seed=7)
    for i, r in enumerate(crowd): r.location.x = (i - (n - 1) / 2) * 0.9
    sc = bpy.context.scene; sc.frame_set(12)
    sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
    sc.eevee.taa_render_samples = 16; sc.render.resolution_x, sc.render.resolution_y = 1280, 720
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.62, 0.64, 0.68, 1)
    sun = bpy.data.objects.new("s", bpy.data.lights.new("s", 'SUN')); sun.data.energy = 3
    sc.collection.objects.link(sun); sun.rotation_euler = (0.7, 0.2, 0.8)
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
    cam.location = (0, -n * 1.5, 1.0); cam.rotation_euler = (math.radians(88), 0, 0); cam.data.lens = 35
    sc.render.filepath = png; bpy.ops.render.render(write_still=True); print("VARIANTS", png)
