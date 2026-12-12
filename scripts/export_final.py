"""Render approved Pass 6.2 sets and assemble the native master. Rerun to resume."""
import argparse
from itertools import groupby
from pathlib import Path
import os
import struct
import subprocess

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "exports" / "native-1080p-48s"
BLENDER = os.environ.get("BLENDER", "D:/Blender/blender.exe")
# (first global frame, last distinct picture, global to scene offset)
SETS = [(1, 52, 0), (53, 121, 0), (122, 181, 0), (182, 284, 0),
        (285, 374, 0), (375, 456, 374), (457, 491, 0)]
SETTINGS = """
import bpy
s = bpy.context.scene
assert s.render.engine == 'BLENDER_EEVEE'
s.render.resolution_x, s.render.resolution_y = 1080, 1920
s.render.resolution_percentage = 100
s.eevee.taa_render_samples = 48
s.render.image_settings.file_format = 'PNG'
s.render.image_settings.color_mode = 'RGB'
s.render.image_settings.color_depth = '8'
s.render.image_settings.compression = 12
s.render.use_overwrite = True
s.render.use_file_extension = True
"""


def picture(frame):
    # CartCraft keeps its original local timeline. The label holds from F491,
    # but the caption layer continues to advance independently through F629.
    if 375 <= frame <= 456:
        return WORK / f"cart{frame - 374:04}.png"
    return WORK / f"f{min(frame, 491):04}.png"


def complete(frame, source_time):
    path = picture(frame)
    if not path.exists() or path.stat().st_mtime_ns < source_time:
        return False
    with path.open("rb") as stream:
        header = stream.read(24)
        if header[16:] != struct.pack(">II", 1080, 1920):
            return False
        stream.seek(-8, 2)
        return stream.read(8) == bytes.fromhex("49454e44ae426082")


def render():
    WORK.mkdir(parents=True, exist_ok=True)
    for index, (first, last, offset) in enumerate(SETS, 1):
        scene = ROOT / "scenes/pass62" / f"Scene-{index:02}.blend"
        timestamp = scene.stat().st_mtime_ns
        needed = [i for i in range(first, last + 1) if not complete(i, timestamp)]
        for _, block in groupby(enumerate(needed), lambda pair: pair[1] - pair[0]):
            frames = [i for _, i in block]
            print(f"Set {index}: F{frames[0]}-{frames[-1]}", flush=True)
            prefix = WORK / ("cart" if offset else "f")
            with (WORK / f"render-{index}.log").open("a") as log:
                subprocess.run([BLENDER, "-b", scene, "--python-exit-code", "1",
                                "--python-expr", SETTINGS, "-o", prefix,
                                "-s", str(frames[0] - offset), "-e", str(frames[-1] - offset),
                                "-a"], stdout=log, stderr=subprocess.STDOUT, check=True)
            if any(not complete(i, timestamp) for i in frames):
                raise RuntimeError(f"Check native output for set {index}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-only", action="store_true")
    args = parser.parse_args()
    render()
    if not args.render_only:
        from assemble_final import assemble
        assemble(ROOT, picture)
