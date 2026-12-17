"""Run in a factory Blender session with -b --factory-startup --python-exit-code 1 -P check_look.py."""
import runpy
import sys
import tempfile
from pathlib import Path

import bpy


def settings(scene):
    view = scene.view_settings
    render = scene.render
    return (render.engine, view.view_transform, view.look, view.exposure, view.gamma,
            render.use_compositing, render.use_motion_blur, render.motion_blur_shutter)


def check():
    folder = Path(__file__).resolve().parents[1]
    scene = bpy.context.scene
    view = scene.view_settings
    original = sys.argv
    try:
        with tempfile.TemporaryDirectory() as output:
            # Use empty frame selections to exercise the actual setup without rendering.
            empty = Path(output) / 'frames.txt'
            empty.write_text('')
            for name, args in [('render.py', ['2', '1']), ('patch/render_list.py', [str(empty)])]:
                for engine, transform, look, enabled in [
                    ('BLENDER_EEVEE', 'Standard', 'None', False),
                    ('CYCLES', 'AgX', 'AgX - Medium High Contrast', True),
                ]:
                    scene.render.engine = engine
                    view.view_transform = transform
                    view.look = look
                    view.exposure, view.gamma = -0.45, 1.05
                    scene.render.use_compositing = scene.render.use_motion_blur = enabled
                    scene.render.motion_blur_shutter = 0.25
                    before = settings(scene)
                    sys.argv = ['blender', '--', *args, output, '67', '13']
                    runpy.run_path(str(folder / name))
                    assert settings(scene) == before, (name, before, settings(scene))
                    samples = scene.cycles.samples if engine == 'CYCLES' else scene.eevee.taa_render_samples
                    assert samples == 13 and scene.render.resolution_percentage == 67
                    print('PASS', name, engine, transform, look)
    finally:
        sys.argv = original


if __name__ == '__main__':
    check()
