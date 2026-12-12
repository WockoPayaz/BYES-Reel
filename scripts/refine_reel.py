"""Apply Pass 6.2 camera, acting and registration edits to a copy of each source set."""
import math
import sys
from pathlib import Path
import bpy
from mathutils import Vector

ROOT=Path(__file__).resolve().parents[1]
scene=bpy.context.scene
number=int(sys.argv[-1])
destination=ROOT/'scenes/pass62'/f'Scene-{number:02}.blend'
destination.parent.mkdir(exist_ok=True)

def clear_track(obj,path):
    animation=obj.animation_data
    if not animation or not animation.action:return
    for layer in animation.action.layers:
        for strip in layer.strips:
            bag=strip.channelbag(animation.action_slot)
            if bag:
                for curve in list(bag.fcurves):
                    if curve.data_path==path:bag.fcurves.remove(curve)

def turn(obj,poses):
    clear_track(obj,'rotation_euler')
    for frame,x,y,z in poses:
        obj.rotation_euler=tuple(map(math.radians,(x,y,z)))
        obj.keyframe_insert(data_path='rotation_euler',frame=frame)

def camera(name,poses):
    data=bpy.data.cameras.new(name)
    obj=bpy.data.objects.new(name,data)
    scene.collection.objects.link(obj)
    for frame,pos,target,lens in poses:
        obj.location=pos
        obj.rotation_euler=(Vector(target)-obj.location).to_track_quat('-Z','Y').to_euler()
        data.lens=lens
        obj.keyframe_insert(data_path='location',frame=frame)
        obj.keyframe_insert(data_path='rotation_euler',frame=frame)
        data.keyframe_insert(data_path='lens',frame=frame)
    first=poses[0][0]
    scene.timeline_markers.new(name,frame=first).camera=obj
    if first==scene.frame_start:scene.camera=obj
    return obj

def acting(head):
    root=head.parent.parent
    start=scene.frame_start
    if number==1:return [(start,2)]
    if number==3:
        mood=2 if root.name.startswith('Late dancer') else 4 if root.location.x<9 else 0
        return [(start,mood)]
    if number==5 and root.name.startswith('Winter-break guest'):return [(start,0),(361,2)]
    if number==6:return [(start,0),(60,1)]  # Global frame 434: the tower overtakes his cap.
    if number==7 and root.name.startswith('Late dancer'):return [(start,0),(478,2)]
    return [(start,0)]

heads=[o for o in scene.objects if o.type=='EMPTY' and 'expression' in o]
prefs=bpy.context.preferences.edit
original=prefs.keyframe_new_interpolation_type
prefs.keyframe_new_interpolation_type='CONSTANT'
for head in heads:
    clear_track(head,'["expression"]')
    cues=acting(head)
    for frame,mood in cues:
        head['expression']=mood
        head.keyframe_insert(data_path='["expression"]',frame=frame)
        head.update_tag()
    if len(cues)>1:
        animation=head.animation_data
        for layer in animation.action.layers:
            for strip in layer.strips:
                bag=strip.channelbag(animation.action_slot)
                if bag:
                    for curve in bag.fcurves:
                        if curve.data_path=='["expression"]':
                            for point in curve.keyframe_points:point.interpolation='CONSTANT'
prefs.keyframe_new_interpolation_type=original

if number==2:
    # Follow the pencil grip through the lift using the same rotation convention
    # as the three strokes. A change of Euler branch sent the hand through the pad.
    arm=scene.objects['Shoulder -1']
    pencil=scene.objects['Pencil']
    scene.frame_set(90)
    previous=arm.rotation_euler.copy()
    for frame in range(91,97):
        scene.frame_set(frame)
        grip=pencil.matrix_world @ Vector((0,0,.68))
        offset=arm.parent.matrix_world.inverted() @ grip-arm.location
        previous=offset.to_track_quat('-Z','Y').to_euler('XYZ',previous)
        arm.rotation_euler=previous
        arm.keyframe_insert(data_path='rotation_euler',frame=frame)
    page=scene.objects['Page hinge']
    edge=Vector((.84,-.15,0))
    page.location=edge
    for child in page.children:child.location-=edge
    turn(page,[(92,0,0,0),(98,0,0,89),(104,0,0,137)])

if number in (4,5):
    for marker in list(scene.timeline_markers):
        if marker.camera:scene.timeline_markers.remove(marker)

if number==4:
    # The near shoulder frames the monitor, then the camera follows the gaze
    # down the candles, to the order key, and back to the filled order.
    turn(heads[0],[(182,6,0,33),(196,9,-2,49),(216,7,0,59),(232,10,0,51),
                    (241,17,2,-6),(249,8,0,48),(257,6,0,53),(261,14,0,4),
                    (269,6,0,50),(284,6,0,54)])
    resting=scene.objects['Shoulder 1']
    clear_track(resting,'rotation_quaternion')
    resting.rotation_mode='XYZ'
    turn(resting,[(182,-24,-9,0),(205,-34,-11,0),(232,-18,-9,0),
                  (248,-23,-10,0),(260,-17,-10,0),(276,-26,-9,0),(284,-25,-9,0)])
    base=scene.objects['Order pad base']
    bpy.ops.object.text_add()
    legend=bpy.context.object;legend.name='Printed order key'
    legend.parent=base;legend.location=(0,-.425,0);legend.rotation_euler.x=math.pi/2
    legend.data.body='SIM BUY';legend.data.align_x=legend.data.align_y='CENTER'
    legend.data.size=.126
    legend.data.font=scene.objects['TRADESMANIA'].data.font
    legend.data.materials.append(scene.objects['TRADESMANIA'].active_material)
    camera('01 • Read over shoulder',[(182,(-3.05,-6.32,5.99),(.66,1.18,3.75),32),
                                      (202,(-2.85,-6.02,5.80),(.78,1.21,3.72),34)])
    camera('02 • Follow the candles',[(203,(.48,-2.98,4.26),(1.03,1.56,3.65),28),
                                      (235,(.69,-2.75,4.13),(1.09,1.59,3.67),28)])
    camera('03 • Hand on the order dial',[(236,(.96,-4.82,3.82),(-1.47,-1.67,2.80),34),
                                          (248,(.78,-4.69,3.72),(-1.51,-1.78,2.68),35)])
    camera('04 • Trend and breakout',[(249,(.65,-2.52,4.07),(1.10,1.55,3.60),26),
                                      (258,(.66,-2.48,4.04),(1.12,1.55,3.59),26)])
    camera('05 • Execute on contact',[(259,(.52,-4.42,3.69),(-1.54,-1.91,2.59),33)])
    camera('06 • Order receipt',[(264,(.43,-3.19,4.14),(1.00,1.57,3.65),30),
                                 (284,(.56,-2.94,4.04),(1.02,1.56,3.70),29)])

if number==5:
    hero=next(h for h in heads if h.parent.parent.name.startswith('Dispatch captain'))
    client=next(h for h in heads if h!=hero)
    client.parent.parent.location=(4.75,.42,0)
    client_arm=next(o for o in client.parent.children if o.name.startswith('Shoulder -1'))
    turn(client_arm,[(285,-10,2,0),(344,-8,3,0),(354,3,4,0),
                     (362,8,5,0),(374,4,4,0)])
    turn(hero,[(285,5,0,32),(301,11,1,43),(321,15,1,48),(337,11,0,36),
               (344,13,0,31),(349,8,0,37),(354,1,-2,51),(368,3,0,60),(374,3,0,57)])
    turn(client,[(285,6,0,-19),(330,7,0,-22),(353,3,0,-16),(361,12,0,-14),(370,1,0,-15)])
    free=next(o for o in hero.parent.children if o.name.startswith('Shoulder -1'))
    turn(free,[(285,-17,-8,0),(311,-30,-8,0),(338,-32,-9,0),(346,-29,-7,0),
               (356,-62,6,-9),(366,-68,9,-12),(374,-61,7,-10)])
    # Keep the failed proof pinned beside the press for a direct comparison
    # during the client pitch. Both prints already belong to the campaign.
    source=scene.objects['Agency print surface']
    ref=source.copy()
    ref.data=source.data.copy()
    scene.collection.objects.link(ref)
    ref.parent=None
    ref.name='Client reference • failed proof'
    ref.location=(2.77,1.67,3.56)
    ref.scale=(1.31,1.57,1)
    mat=source.active_material.copy()
    mat.name='Original TILT proof'
    tree=mat.node_tree
    tex=next(n for n in tree.nodes if n.type=='TEX_IMAGE' and 'failed' in n.image.name)
    emit=next(n for n in tree.nodes if n.type=='EMISSION')
    tree.links.new(tex.outputs['Color'],emit.inputs['Color'])
    ref.data.materials.clear();ref.data.materials.append(mat)
    bpy.ops.mesh.primitive_cube_add(size=1,location=(2.77,1.75,3.56))
    backing=bpy.context.object;backing.name='Failed proof • pinned backing'
    backing.dimensions=(1.39,.12,1.65)
    backing.data.materials.append(scene.objects['Easel upright'].active_material)
    for z in (3.04,4.08):
        bpy.ops.mesh.primitive_cube_add(size=1,location=(2.04,1.68,z))
        hinge=bpy.context.object
        hinge.name='Proof hinge'
        hinge.dimensions=(.24,.22,.11)
        hinge.data.materials.append(scene.objects['Ink carriage'].active_material)
    # Hold the axis and scale through the print stroke, so the improvement
    # reads as a change to the ad itself. Reveal the client on the pitch.
    camera('01 • Agency diagnosis',[(285,(-1.15,-8.12,4.59),(-.60,.57,3.91),33),
                                    (300,(-.92,-7.66,4.46),(-.50,.74,3.88),34)])
    camera('02 • Failed proof and budget',[(301,(.42,-3.30,3.99),(.64,1.51,3.66),31),
                                           (326,(.42,-3.16,3.76),(.63,1.50,3.34),32)])
    camera('03 • Pull the new proof',[(327,(-.62,-5.93,4.11),(-.02,1.06,3.66),34),
                                      (340,(-.61,-5.76,4.07),(.03,1.08,3.62),34),
                                      (353,(-.61,-5.76,4.07),(.03,1.08,3.62),34)])
    camera('04 • Show the client both proofs',[(354,(4.36,-7.62,5.40),(2.18,1.40,3.46),30),
                                               (374,(4.20,-7.19,5.00),(2.21,1.40,3.43),30)])

if number==7:
    updated=bpy.data.images.load(str(ROOT/'assets/pass62/registration.png'),check_existing=False)
    updated.name='BYES • registration deadline';updated.pack()
    faces=[o for o in scene.objects if o.name.startswith('BYES registration / print')]
    assert len(faces)==2
    for obj in faces:
        tex=next(n for n in obj.active_material.node_tree.nodes if n.type=='TEX_IMAGE')
        tex.image=updated

# Validate the evaluated face drivers, including the constant expression holds.
moods=['focus','shock','smile','blink','sleep']
plans={h:acting(h) for h in heads}
for frame in range(scene.frame_start,scene.frame_end+1):
    scene.frame_set(frame)
    graph=bpy.context.evaluated_depsgraph_get()
    for head,cues in plans.items():
        mood=next(v for f,v in reversed(cues) if f<=frame)
        shown=[o for o in head.children if o.name.startswith('Ink /') and not o.evaluated_get(graph).hide_render]
        assert len(shown)==1 and shown[0].name.startswith('Ink / '+moods[mood]),(frame,head.name,mood,shown)
print('Verified expression holds',number,[(h.name,c) for h,c in plans.items()])
scene.render.filepath='//../../previews/pass62/frames/'
scene.frame_set(scene.frame_start)
bpy.ops.wm.save_as_mainfile(filepath=str(destination))
