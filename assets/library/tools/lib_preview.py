"""Measure a library GLB and render its preview sheet (front + 3/4, sound-off recognisability check).

usage: tools_bl.sh -b -P lib_preview.py -- <model.glb> <out_dir>
writes <out_dir>/preview.jpg (1080x960, two views side by side) and <out_dir>/stats.json
(tris, dims_m, bones, actions, materials, texture sizes).
"""
import bpy, math, mathutils, sys, json, os

glb, out = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
sc = bpy.context.scene
meshes = [o for o in sc.objects if o.type == 'MESH']
arms = [o for o in sc.objects if o.type == 'ARMATURE']
dg = bpy.context.evaluated_depsgraph_get()
tris = 0
for o in meshes:
    m = o.evaluated_get(dg).to_mesh(); m.calc_loop_triangles(); tris += len(m.loop_triangles)
    o.evaluated_get(dg).to_mesh_clear()
mn = mathutils.Vector((1e9,) * 3); mx = -mn
for o in meshes:
    for c in o.bound_box:
        w = o.matrix_world @ mathutils.Vector(c)
        mn = mathutils.Vector(map(min, mn, w)); mx = mathutils.Vector(map(max, mx, w))
dims = mx - mn
stats = {
    "file": os.path.basename(glb), "mb": round(os.path.getsize(glb) / 1e6, 1), "tris": tris,
    "dims_m": [round(v, 3) for v in dims],
    "bones": sum(len(a.data.bones) for a in arms),
    "actions": [a.name for a in bpy.data.actions],
    "materials": sorted({s.material.name for o in meshes for s in o.material_slots if s.material}),
    "textures": sorted({f"{i.size[0]}x{i.size[1]}" for i in bpy.data.images if i.size[0]}),
}
os.makedirs(out, exist_ok=True)
json.dump(stats, open(os.path.join(out, "stats.json"), "w"), indent=1)
print("STATS", json.dumps(stats))

sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
sc.eevee.taa_render_samples = 16
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.render.film_transparent = False
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (0.62, 0.64, 0.68, 1)
sun = bpy.data.objects.new("s", bpy.data.lights.new("s", 'SUN')); sun.data.energy = 3
sc.collection.objects.link(sun); sun.rotation_euler = (0.7, 0.2, 0.8)
ctr = (mn + mx) / 2; size = dims.length
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 50
paths = []
for i, (az, el) in enumerate([(-90, 8), (-45, 18)]):  # glTF -> Blender: model faces -Y
    d = mathutils.Vector((math.cos(math.radians(az)) * math.cos(math.radians(el)),
                          math.sin(math.radians(az)) * math.cos(math.radians(el)), math.sin(math.radians(el))))
    cam.location = ctr + d * size * 1.9
    cam.rotation_euler = (ctr - cam.location).to_track_quat('-Z', 'Y').to_euler()
    p = os.path.join(out, f"_v{i}.png"); sc.render.filepath = p; bpy.ops.render.render(write_still=True); paths.append(p)
# stitch
a, b = [bpy.data.images.load(p) for p in paths]
W, H = a.size
img = bpy.data.images.new("sheet", W * 2, H)
pa, pb = list(a.pixels), list(b.pixels)
px = [0.0] * (W * 2 * H * 4)
for y in range(H):
    r = y * W * 4; R = y * W * 2 * 4
    px[R:R + W * 4] = pa[r:r + W * 4]; px[R + W * 4:R + W * 8] = pb[r:r + W * 4]
img.pixels = px
img.filepath_raw = os.path.join(out, "preview.jpg"); img.file_format = "JPEG"; img.save()
for p in paths: os.remove(p)
print("PREVIEW", os.path.join(out, "preview.jpg"))
