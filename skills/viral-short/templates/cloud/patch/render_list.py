# blender -b <scene>.blend -P render_list.py -- <framelist.txt> <outdir> [<percent> <spp>]
# Writes <outdir>/frame_####.png (GLOBAL frame numbers), resumes at missing or truncated frames, applies COMMON §6 final settings.
import os
import struct
import sys
import time

import bpy


def frame_complete(path, size):
    """Check PNG dimensions and the end marker before resuming an interrupted job."""
    try:
        with open(path, 'rb') as frame:
            header = frame.read(24)
            if not header.startswith(b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR') or len(header) < 24:
                return False
            if struct.unpack('>II', header[16:24]) != size:
                return False
            frame.seek(-12, os.SEEK_END)
            return frame.read(12) == b'\x00\x00\x00\x00IEND\xaeB\x60\x82'
    except FileNotFoundError:
        return False


argv = sys.argv[sys.argv.index('--') + 1:]
flist, outdir = argv[:2]
with open(flist) as frame_file:
    frames = [int(x) for x in frame_file.read().split()]
options = argv[2:]
pct = int(options[0]) if options else 100
spp = int(options[1]) if len(options) > 1 else 32
if not 1 <= pct <= 100 or spp < 1:
    raise ValueError('Expected a percentage from 1 to 100 and a positive sample count')
os.makedirs(outdir, exist_ok=True)

# Each worker receives just one standalone script. Keep both setups in sync.
sc = bpy.context.scene
r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, pct
r.fps = 30
if r.engine == 'BLENDER_EEVEE':
    ee = sc.eevee
    ee.taa_render_samples = spp
    ee.use_raytracing = True
    ee.volumetric_tile_size = '2'
    ee.volumetric_samples = 128
    ee.volumetric_shadow_samples = 32
    ee.volumetric_start = 1.0
    ee.volumetric_end = 40000
    ee.shadow_pool_size = '1024'
elif r.engine == 'CYCLES':
    sc.cycles.samples = spp
    if os.environ.get('RENDER_CUDA') == '1':
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.compute_device_type = 'CUDA'
        prefs.refresh_devices()
        for device in prefs.devices:
            device.use = device.type == 'CUDA'
        if not any(device.use for device in prefs.devices):
            raise RuntimeError('No CUDA device available for Cycles on this worker')
        sc.cycles.device = 'GPU'
else:
    raise ValueError(f'Expected EEVEE or Cycles, got {r.engine}')

r.image_settings.file_format = 'PNG'
r.image_settings.color_mode = 'RGB'
r.image_settings.color_depth = '8'
# The scene owns the approved look, including compositor and shutter.
view = sc.view_settings
print(f'LOOK engine={r.engine} {view.view_transform} {view.look} exposure={view.exposure} gamma={view.gamma} '
      f'compositor={r.use_compositing} blur={r.use_motion_blur} '
      f'shutter={r.motion_blur_shutter}', flush=True)
size = (r.resolution_x * pct // 100, r.resolution_y * pct // 100)
for f in frames:
    p = os.path.join(outdir, f'frame_{f:04d}.png')
    if frame_complete(p, size):
        continue
    t = time.time()
    sc.frame_set(f)
    r.filepath = p
    if 'FINISHED' not in bpy.ops.render.render(write_still=True) or not frame_complete(p, size):
        raise RuntimeError(f'Incomplete render for frame {f} at {p}')
    print(f'RENDERED {f} {time.time() - t:.1f}s', flush=True)
