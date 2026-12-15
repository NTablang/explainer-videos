# FINAL RENDER (Linux L40S box):  blender -b <scene>.blend -P render.py -- <start> <end> <outdir>
# Writes <outdir>/frame_####.png (GLOBAL frame numbers), skips existing files > 10 kB (resumable), applies COMMON §6 final settings.
import bpy, sys, os, time
argv = sys.argv[sys.argv.index('--') + 1:]
# AUDIT variant: -- <framelist.txt> <outdir> <pct> <spp>   (renders the listed frames in ONE Blender session)
flist, outdir = argv[0], argv[1]
frames = [int(x) for x in open(flist).read().split()]
argv = [0, 0, outdir] + argv[2:]
# optional preview mode: -- <start> <end> <outdir> <percent> <spp>   e.g. 67 16 = 720x1280 at 16 spp (~16 credits per film)
pct = int(argv[3]) if len(argv) > 3 else 100
spp = int(argv[4]) if len(argv) > 4 else 32
os.makedirs(outdir, exist_ok=True)
sc = bpy.context.scene
r = sc.render; ee = sc.eevee
r.engine = 'BLENDER_EEVEE'
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, pct
r.fps = 30
ee.taa_render_samples = spp
r.use_motion_blur = True
try:
    r.motion_blur_shutter = 0.5
except Exception:
    pass
ee.use_raytracing = True
ee.volumetric_tile_size = '2'; ee.volumetric_samples = 128; ee.volumetric_shadow_samples = 32
ee.volumetric_start = 1.0; ee.volumetric_end = 40000
ee.shadow_pool_size = '1024'
r.use_compositing = True                      # Fog Glow (DIR_comp) is part of the look
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.color_depth = '8'
sc.view_settings.view_transform = 'AgX'
for f in frames:
    p = os.path.join(outdir, f'frame_{f:04d}.png')
    if os.path.exists(p) and os.path.getsize(p) > 10_000:
        continue
    t = time.time()
    sc.frame_set(f)
    r.filepath = p
    bpy.ops.render.render(write_still=True)
    print(f'RENDERED {f} {time.time() - t:.1f}s', flush=True)
