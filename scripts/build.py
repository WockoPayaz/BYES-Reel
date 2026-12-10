"""Build an independent editable packing-counter shot. Run inside Blender."""
import bpy
from math import radians, sin, cos
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
scene = bpy.data.scenes.new("CartCraft • packing practice")
previous = bpy.context.window.scene
bpy.context.window.scene = scene
palette = dict(ink=(.019,.036,.084), teal=(.025,.31,.36), mint=(.28,.75,.66),
               red=(.79,.065,.035), skin=(.74,.42,.22), cream=(.98,.83,.57),
               card=(.69,.34,.115), tape=(.99,.66,.17), black=(.012,.009,.018),
               white=(1,.96,.86), floor=(.58,.56,.46))
mats = {}
for name, rgb in palette.items():
    m = bpy.data.materials.new("Packing / "+name)
    m.diffuse_color = (*rgb,1)
    m.use_nodes = True
    shader = next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
    shader.inputs["Base Color"].default_value = (*rgb,1)
    shader.inputs["Roughness"].default_value = .82
    mats[name] = m

def pivot(name, pos, parent=None):
    obj = bpy.data.objects.new(name,None)
    scene.collection.objects.link(obj)
    obj.parent = parent
    obj.location = pos
    obj.empty_display_size = .13
    return obj

def solid(name,pos,size,color,parent=None,form="block",edge=.045):
    if form=="round":
        bpy.ops.mesh.primitive_cylinder_add(vertices=48)
    elif form=="oval":
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12)
    else:
        bpy.ops.mesh.primitive_cube_add()
    o = bpy.context.object
    o.name = name
    if form == 'oval':
        for poly in o.data.polygons:
            poly.use_smooth = True
    o.dimensions = size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if edge and form!="oval":
        b=o.modifiers.new("Soft toy edge","BEVEL")
        b.width=edge
        b.segments=3
        o.modifiers.new("Flat faces","WEIGHTED_NORMAL")
    o.parent=parent
    o.location=pos
    o.data.materials.append(mats[color])
    return o

def lettering(word,pos,size,color,parent=None):
    bpy.ops.object.text_add()
    t=bpy.context.object
    t.name=word
    t.parent=parent
    t.location=pos
    t.rotation_euler.x=radians(90)
    t.data.body=word
    t.data.align_x='CENTER'
    t.data.align_y='CENTER'
    t.data.size=size
    t.data.materials.append(mats[color])
    return t

rig=pivot("Packer • root",(0,0,0))
body=pivot("Torso • lean",(0,0,1.36),rig)
solid("Zip jacket",(0,0,.71),(1.45,.76,1.44),"teal",body)
solid("Jacket hem",(0,-.005,.09),(1.46,.77,.16),"ink",body)
for x in [-.16,.16]:
    solid("Hood cord",(x,-.4,1.21),(.045,.035,.36),"cream",body)
solid("Chest patch",(.44,-.397,1.06),(.34,.04,.21),"cream",body)
lettering("B",(.44,-.423,1.06),.16,"ink",body)
for x in [-.37,.37]:
    leg=pivot("Hip",(x,0,1.39),rig)
    solid("Trouser",(0,0,-.67),(.71,.72,1.34),"ink",leg)
    solid("Sole",(0,-.035,-1.29),(.72,.79,.17),"cream",leg)
head=pivot("Head • swivel",(0,0,1.48),body)
solid("Head",(0,0,.44),(1.11,1.02,.95),"skin",head,"round",.13)
solid("Cap crown",(0,.015,.91),(1.23,1.12,.57),"red",head,"oval")
solid("Cap band",(0,0,.78),(1.23,1.14,.2),"red",head,"round")
solid("Cap bill",(0,-.42,.72),(1.12,.74,.088),"red",head,"oval")
for x in [-.215,.215]:
    solid("Ink eye",(x,-.473,.495),(.105,.065,.15),"black",head,"oval")
    solid("Eye glint",(x-.013,-.501,.53),(.032,.02,.038),"white",head,"oval")
mouth=solid("Mouth • expression",(0,-.506,.28),(.21,.035,.041),"black",head,"oval")
arms=[]
for x in [-1.02,1.02]:
    arm=pivot("Shoulder",(x,0,1.31),body)
    arms.append(arm)
    solid("Sleeve",(0,0,-.22),(.64,.76,.66),"teal",arm)
    solid("Block hand",(0,0,-.88),(.61,.70,.76),"skin",arm)
stamp=solid("Stamp handle",(0,-.26,-1.22),(.24,.32,.49),"ink",arms[0])
solid("Stamp plate",(0,-.40,-1.43),(.63,.56,.16),"red",arms[0])
library_scene=bpy.data.scenes.new("Packer model")
character=bpy.data.collections.new("Packer character")
library_scene.collection.children.link(character)
for part in [rig,*rig.children_recursive]:
    character.objects.link(part)
character.asset_mark()
bpy.data.libraries.write(str(ROOT/"assets/Packer.blend"),{library_scene},fake_user=True)
solid("Tiled floor",(0,0,-.12),(22,22,.23),"floor")
for i in range(-6,7):
    solid("Grout",(i*1.5,0,.002),(.015,18,.005),"card",edge=0)
    solid("Grout",(0,i*1.5,.002),(18,.015,.005),"card",edge=0)
solid("Shop wall",(0,3.4,3),(20,.3,6),"cream")
solid("Painted wainscot",(0,3.2,.75),(20,.12,1.5),"mint")
solid("Fascia",(0,3.12,4.1),(8,.21,.83),"ink")
lettering("C A R T C R A F T",(0,2.995,4.1),.34,"cream")
solid("Counter base",(0,-1.22,.66),(6.3,1.27,1.3),"teal")
solid("Countertop",(0,-1.22,1.38),(6.5,1.51,.17),"cream")
solid("Trim",(0,-1.875,1.11),(6.32,.065,.09),"mint")
def parcel(x,y,z,angle=0):
    p=pivot("Parcel",(x,y,z))
    p.rotation_euler.z=radians(angle)
    solid("Carton",(0,0,.22),(.95,.74,.44),"card",p)
    solid("Tape",(0,0,.222),(.19,.747,.453),"tape",p,edge=.016)
    solid("Label",(.26,-.375,.22),(.30,.012,.18),"white",p,edge=.009)
    for i,w in enumerate([.018,.009,.025,.012,.018]):
        solid("Barcode",(.16+i*.036,-.384,.22),(w,.008,.105),"ink",p,edge=0)
    return p
parcel(-1,-1.05,1.465)
for i in range(3):
    parcel(1.69,-1.15,1.465+i*.45,(-1)**i*5)
for x in [-3.1,2.75]:
    solid("Sort shelf",(x,2.5,2.3),(2.4,.9,.12),"teal")
    for i in range(2): parcel(x-.53+i,2.4,2.36,i*7)
def key(obj,prop,frame,value):
    setattr(obj,prop,value)
    obj.keyframe_insert(data_path=prop,frame=frame)
def rotate(obj,frame,x=0,y=0,z=0):
    key(obj,"rotation_euler",frame,tuple(map(radians,(x,y,z))))
for frame,tilt in [(1,-12),(17,-12),(21,11),(27,11),(32,0),(83,0),(87,25),(115,25)]:
    rotate(head,frame,z=tilt)
for f in [33,49,65]:
    for d,angle in [(0,-84),(5,-84),(8,-46),(10,-46),(15,-84)]:
        rotate(arms[0],f+d,x=angle)
    for d,lean in [(0,0),(8,6),(15,0)]: rotate(body,f+d,x=lean)
    box=parcel(.95,-1.46,1.465+((f-33)//16)*.45,5)
    for t,scale in [(1,.0001),(f+8,.0001),(f+9,1)]:
        key(box,"scale",t,(scale,)*3)
rotate(arms[0],1,x=-22)
rotate(arms[0],26,x=-22)
rotate(arms[1],1,x=-20)
rotate(arms[1],82,x=-20)
rotate(arms[1],88,x=-55)
for f,s in [(1,(1,1,1)),(84,(1,1,1)),(86,(.75,1,4.6))]: key(mouth,"scale",f,s)
def light(name,pos,power,size,target):
    bpy.ops.object.light_add(type='AREA',location=pos)
    o=bpy.context.object
    o.name=name
    o.data.energy=power
    o.data.shape='DISK'
    o.data.size=size
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
light("Shop window",(-3,-5,7),780,5,(0,0,2))
light("Counter fill",(3,-3,5),380,4,(0,0,2))
light("Ceiling bounce",(0,1.4,6),490,3,(0,0,2))
scene.world=bpy.data.worlds.new("Warm shop ambient")
scene.world.color=(.4,.4,.4)
def camera(name,pos,aim,lens,frame):
    bpy.ops.object.camera_add(location=pos)
    cam=bpy.context.object
    cam.name=name
    cam.rotation_euler=(Vector(aim)-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=lens
    scene.timeline_markers.new(name,frame=frame).camera=cam
    return cam
wide=camera("01 • Open for orders",(2,-8.8,4.25),(0,0,2.15),36,1)
insert=camera("02 • Stamp",(-2.2,-5.2,3.9),(-.52,-.6,2.1),34,33)
scene.timeline_markers.new("Parcel tower",frame=65).camera=wide
reaction=camera("03 • Inventory",(1.15,-5.4,3.62),(.23,0,2.99),47,83)
key(reaction.data,"lens",83,47)
key(reaction.data,"lens",89,56)
scene.camera=wide
scene.render.engine='BLENDER_EEVEE'
scene.eevee.taa_render_samples=48
scene.render.resolution_x=360
scene.render.resolution_y=640
scene.render.resolution_percentage=100
scene.render.fps=24
scene.frame_end=120
scene.frame_set(1)
scene.render.image_settings.file_format='PNG'
scene.render.filepath="//../previews/frames/pack_"
bpy.data.libraries.write(str(ROOT/"scenes/Packing.blend"),{scene},path_remap='NONE',fake_user=True)
bpy.context.window.scene=previous



