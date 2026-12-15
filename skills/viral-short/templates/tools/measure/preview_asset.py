"""Append every object from a .blend and render an auto-framed preview + stats.
Blender --background --factory-startup --python preview_asset.py -- in.blend out.png
"""
import bpy, sys, math
from mathutils import Vector

src, out = sys.argv[sys.argv.index("--") + 1:][:2]
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
with bpy.data.libraries.load(src, link=False) as (f, t):
    t.objects = list(f.objects)
sc = bpy.context.scene
meshes = []
for o in t.objects:
    if o is None:
        continue
    sc.collection.objects.link(o)
    if o.type == "MESH":
        meshes.append(o)
bpy.context.view_layer.update()
pts = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
lo = Vector([min(p[i] for p in pts) for i in range(3)])
hi = Vector([max(p[i] for p in pts) for i in range(3)])
c, size = (lo + hi) / 2, max((hi - lo).length, 1e-3)
tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in meshes)
print("ASSET", src.split("/")[-1][:40], "objs", len(meshes), "tris", tris,
      "dims", tuple(round(x, 3) for x in hi - lo),
      "mats", sorted({m.name for o in meshes for m in o.data.materials if m})[:8])
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
sc.collection.objects.link(cam)
cam.location = c + Vector((0.9, -1.2, 0.6)).normalized() * size * 1.25
cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 50
cam.data.clip_end = size * 20
sc.camera = cam
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
sun.data.energy = 4
sun.rotation_euler = (math.radians(50), 0, math.radians(30))
sc.collection.objects.link(sun)
w = sc.world or bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.35, 0.4, 0.48, 1)
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x = sc.render.resolution_y = 512
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
