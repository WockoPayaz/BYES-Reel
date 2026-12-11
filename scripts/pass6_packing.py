"""Refine the approved packing angles while retaining all contact poses."""
import bpy
from mathutils import Vector
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=bpy.context.scene
cam=s.objects['13 | Contact']
cam.location=(-2.65,-5.9,4.18)
cam.rotation_euler=(Vector((-1.04,-.97,2.97))-cam.location).to_track_quat('-Z','Y').to_euler()
for f,lens in [(39,32),(45,38),(50,40)]:cam.data.lens=lens;cam.data.keyframe_insert(data_path='lens',frame=f)
tower=s.objects['14 | Tower']
for f,lens in [(53,32),(60,36),(72,33)]:tower.data.lens=lens;tower.data.keyframe_insert(data_path='lens',frame=f)
s.objects['Shop fill'].data.energy*=.7
s.render.resolution_x=540;s.render.resolution_y=960;s.eevee.taa_render_samples=24
s.render.filepath='//../../previews/pass6/frames/cart';s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(R/'scenes/pass6/Scene-06.blend'))
