"""Check the moving limbs against set geometry in one editable Pass 6.1 module."""
from itertools import product
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

scene = bpy.context.scene
number = int(Path(bpy.data.filepath).stem.split('-')[-1])
prefixes = {
    4: ('Screen housing', 'Fixed desk', 'Pedestal', 'Control shelf', 'Order pad',
        'Trading dial', 'Control plinth', 'Steel leg'),
    5: ('Proof board', 'Easel upright', 'Press crossbar', 'Ink carriage', 'Easel foot'),
    6: ('Kraft carton', 'Can', 'Terminal casing', 'Terminal neck', 'Worktop', 'Dispatch belt'),
}
def meshes(names):
    return [o for o in scene.objects if o.type == 'MESH' and o.name.startswith(names)]

def bounds(obj):
    pts = [obj.matrix_world @ Vector(p) for p in obj.bound_box]
    return [(min(p[i] for p in pts), max(p[i] for p in pts)) for i in range(3)]

def surface(obj):
    mesh = obj.data
    return BVHTree.FromPolygons([obj.matrix_world @ v.co for v in mesh.vertices],
                                [tuple(p.vertices) for p in mesh.polygons])

pairs = list(product(meshes(('Forearm','Sleeve','Shirt','Trouser')), meshes(prefixes[number])))
if number == 6:
    pairs.append((scene.objects['Kraft carton.013'],scene.objects['Kraft carton.012']))
for frame in range(scene.frame_start,scene.frame_end+1):
    scene.frame_set(frame)
    graph = bpy.context.evaluated_depsgraph_get()
    objects = {o:o.evaluated_get(graph) for pair in pairs for o in pair}
    boxes = {o:bounds(e) for o,e in objects.items()}
    for a,b in pairs:
        if all(lo < end and start < hi for (lo,hi),(start,end) in zip(boxes[a],boxes[b])):
            if surface(objects[a]).overlap(surface(objects[b])):
                raise ValueError(f'Frame {frame}: {a.name} intersects {b.name}')
    if number == 6 and frame in (45,50,55):
        pad = bounds(scene.objects['Ink pad'])[2][0]
        lid = boxes[scene.objects['Kraft carton']][2][1]
        assert abs(pad-lid)<.001, (frame,pad,lid)
print(f'PASS scene {number}, frames {scene.frame_start}-{scene.frame_end}')
