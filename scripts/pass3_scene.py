"""Build standalone character tests and a CartCraft-only camera scene, in factory-startup Blender."""
import bpy, math
from mathutils import Vector
from pathlib import Path
R=Path(__file__).resolve().parents[1]
P=R/"assets/pass3/prints"
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.name="CartCraft | audio locked"
colors={'blue':(.039,.071,.46),'navy':(.016,.025,.092),'pink':(.52,.068,.17),'green':(.06,.30,.17),
'skin':(.69,.36,.16),'tan':(.43,.19,.09),'gold':(.99,.58,.055),'mustard':(.67,.33,.025),
'paper':(.91,.81,.58),'white':(.98,.95,.80),'red':(.72,.047,.026),'ink':(.025,.023,.04),
'kraft':(.75,.40,.09),'tape':(.98,.22,.024),'wood':(.37,.16,.049),'mint':(.16,.59,.39)}
def mat(name):
    m=bpy.data.materials.get(name)
    if m:return m
    m=bpy.data.materials.new(name);m.use_nodes=True
    sh=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    sh.inputs['Base Color'].default_value=(*colors[name],1)
    sh.inputs['Roughness'].default_value=.78
    m.diffuse_color=(*colors[name],1)
    return m
def printmat(name):
    m=bpy.data.materials.get('Print '+name)
    if m:return m
    m=bpy.data.materials.new('Print '+name);m.use_nodes=True
    nodes=m.node_tree.nodes
    sh=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
    tex=nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(P/(name+'.png')),check_existing=True);tex.image.pack()
    m.node_tree.links.new(tex.outputs['Color'],sh.inputs['Base Color'])
    if name.startswith('face-'):m.node_tree.links.new(tex.outputs['Alpha'],sh.inputs['Alpha'])
    sh.inputs['Roughness'].default_value=.87
    return m
def empty(name,pos,parent=None):
    o=bpy.data.objects.new(name,None);scene.collection.objects.link(o);o.parent=parent;o.location=pos;o.empty_display_size=.12
    return o
def shape(name,pos,size,color,parent=None,kind='box',bevel=.045):
    if kind=='cyl':bpy.ops.mesh.primitive_cylinder_add(vertices=48)
    elif kind=='ball':bpy.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=20)
    elif kind=='cone':bpy.ops.mesh.primitive_cone_add(vertices=32)
    else:bpy.ops.mesh.primitive_cube_add()
    o=bpy.context.object;o.name=name;o.dimensions=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.parent=parent;o.location=pos;o.data.materials.append(mat(color))
    if kind=='ball':
        for face in o.data.polygons:face.use_smooth=True
    elif bevel:
        mod=o.modifiers.new('Molded edge','BEVEL');mod.width=bevel;mod.segments=3
        o.modifiers.new('Planar normals','WEIGHTED_NORMAL')
    return o
def quad(name,verts,uvs,material,parent=None):
    mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],[(i,i+1,i+3,i+2) for i in range(0,len(verts)-2,2)])
    mesh.update();uv=mesh.uv_layers.new()
    for poly in mesh.polygons:
        for k in poly.loop_indices:uv.data[k].uv=uvs[mesh.loops[k].vertex_index]
    o=bpy.data.objects.new(name,mesh);scene.collection.objects.link(o);o.parent=parent;o.data.materials.append(material);return o
def panel(name,x,y,z,w,h,graphic,parent=None):
    return quad(name,[(x-w/2,y,z-h/2),(x-w/2,y,z+h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2)],[(0,0),(0,1),(1,0),(1,1)],printmat(graphic),parent)
font=bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf');font.pack()
def label(name,pos,size,color,parent=None):
    bpy.ops.object.text_add();o=bpy.context.object;o.name=name;o.parent=parent;o.location=pos;o.rotation_euler.x=math.pi/2
    o.data.body=name;o.data.font=font;o.data.size=size;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.materials.append(mat(color));return o
def key(o,path,f,value):
    setattr(o,path,value);o.keyframe_insert(data_path=path,frame=f)
def rot(o,f,x=0,y=0,z=0):key(o,'rotation_euler',f,tuple(map(math.radians,(x,y,z))))
def rig(name,shirt,base,skin):
    root=empty(name,(0,0,0));torso=empty('Torso',(0,0,1.96),root)
    shape('Shirt',(0,0,.96),(1.94,.94,1.96),base,torso)
    panel('Printed cotton',0,-.473,.96,1.84,1.86,shirt,torso)
    legs=[];arms=[]
    for side in (-1,1):
        leg=empty('Hip '+str(side),(side*.49,0,1.98),root);legs.append(leg)
        shape('Trouser',(0,0,-.97),(.95,.92,1.92),'navy',leg)
        shape('Shoe band',(0,-.015,-1.84),(.96,.98,.22),'ink',leg)
        arm=empty('Shoulder '+str(side),(side*1.45,0,1.85),torso);arms.append(arm)
        shape('Sleeve',(0,0,-.37),(.94,.96,.94),base,arm)
        shape('Forearm',(0,0,-1.28),(.91,.91,.99),skin,arm,bevel=.082)
    head=empty('Head',(0,0,1.98),torso)
    shape('Molded cylinder',(0,0,.50),(1.42,1.37,1.14),skin,head,'cyl',.14)
    face=[]
    for mood in ('focus','shock','smile','blink','sleep'):
        v=[];uv=[]
        for i in range(25):
            a=math.radians(-60+120*i/24)
            for z,t in ((.105,0),(.89,1)):
                v.append((.714*math.sin(a),-.691*math.cos(a),z));uv.append((i/24,t))
        o=quad('Ink / '+mood,v,uv,printmat('face-'+mood),head);face.append(o)
        # Single integer selects a printed face in viewport and render.
        for prop in ('hide_render','hide_viewport'):
            fc=o.driver_add(prop);drv=fc.driver;var=drv.variables.new();var.name='expression';var.targets[0].id=head;var.targets[0].data_path='["expression"]';drv.expression='expression != '+str(len(face)-1)
    head['expression']=0
    head.id_properties_ui('expression').update(min=0,max=4,description='0 focus, 1 startled, 2 smile, 3 blink, 4 sleeping')
    if shirt=='dancer':
        hat=shape('Crooked party hat',(.12,0,1.45),(.97,.97,1.16),'gold',head,'cone')
        hat.rotation_euler.y=math.radians(15)
        shape('Pom',(.26,0,2.02),(.20,)*3,'pink',head,'ball')
        head['expression']=2
    else:
        hatcolor='navy' if shirt=='hero' else 'green'
        shape('Knit crown',(0,.015,1.02),(1.55,1.48,.87),hatcolor,head,'ball')
        shape('Folded brim',(0,0,.91),(1.57,1.50,.28),base,head,'cyl',.085)
        label('B' if shirt=='hero' else 'Z',(0,-.758,.91),.27,'gold',head)
    coll=bpy.data.collections.new(name);scene.collection.children.link(coll)
    for o in [root,*root.children_recursive]:
        for c in list(o.users_collection):c.objects.unlink(o)
        coll.objects.link(o)
    coll.asset_mark()
    return root,torso,head,arms,legs,coll
hero=rig('Dispatch captain','hero','blue','skin')
dancer=rig('Late dancer','dancer','pink','tan')
sleeper=rig('Winter-break guest','sleeper','green','skin')
def expression(head,f,i):
    old=bpy.context.preferences.edit.keyframe_new_interpolation_type;bpy.context.preferences.edit.keyframe_new_interpolation_type='CONSTANT'
    head['expression']=i;head.keyframe_insert(data_path='["expression"]',frame=f)
    bpy.context.preferences.edit.keyframe_new_interpolation_type=old
for r,x in [(hero,-4.5),(dancer,0),(sleeper,4.5)]:
    root,body,head,arms,legs,coll=r
    root.location.x=x
    for f,angle in [(1,0),(16,-32),(26,38),(36,0)]:rot(head,f,z=angle)
    for arm in arms:
        for f,angle in [(1,0),(16,-80),(20,-43),(24,-85),(28,-43),(36,-90)]:rot(arm,f,x=angle)
    for leg in legs:rot(leg,1);rot(leg,28);rot(leg,36,x=-90)
    key(root,'location',1,(x,0,0));key(root,'location',28,(x,0,0));key(root,'location',36,(x,0,-1))
    for f,i in [(1,2 if r==dancer else 0),(16,1),(24,3),(27,0),(36,4 if r==sleeper else 2)]:expression(head,f,i)
scene.frame_end=40;scene.frame_set(1)
studio=bpy.data.collections.new("Pose review studio");scene.collection.children.link(studio)
def studio_link(o):
    for coll in list(o.users_collection):coll.objects.unlink(o)
    studio.objects.link(o)
bpy.ops.object.camera_add(location=(.2,-19,5.2))
testcam=bpy.context.object;studio_link(testcam)
testcam.rotation_euler=(Vector((0,0,2.6))-testcam.location).to_track_quat('-Z','Y').to_euler()
testcam.data.type='ORTHO';testcam.data.ortho_scale=14;scene.camera=testcam
for pos,energy,size in [((-4,-7,8),1200,5),((5,-3,6),750,4)]:
    bpy.ops.object.light_add(type='AREA',location=pos)
    lamp=bpy.context.object;studio_link(lamp);lamp.data.energy=energy;lamp.data.size=size
    lamp.rotation_euler=(Vector((0,0,2.5))-lamp.location).to_track_quat('-Z','Y').to_euler()
scene.world=bpy.data.worlds.new('Pose backdrop');scene.world.color=(.20,.22,.26)
scene.render.engine='BLENDER_EEVEE';scene.eevee.taa_render_samples=32
scene.render.resolution_x=960;scene.render.resolution_y=460;scene.render.resolution_percentage=100
for r in [hero,dancer,sleeper]:r[-1].instance_offset=r[0].location
for f,name in [(1,'Standing'),(16,'Turn and react'),(24,'Blink / work'),(36,'Seated')]:scene.timeline_markers.new(name,frame=f)
bpy.data.libraries.write(str(R/'assets/pass3/Cast.blend'),{scene},fake_user=True)
# Detach guest collections from the prototype scene. Standalone library retains all pose tests.
scene.collection.children.unlink(studio)
for r in (dancer,sleeper):scene.collection.children.unlink(r[-1])
root,body,head,arms,legs,_=hero
for o in [root,head,*arms,*legs]:
    if o.animation_data:o.animation_data_clear()
    o.rotation_euler=(0,0,0)
root.location=(0,0,0);head['expression']=0
scene.timeline_markers.clear()
def box(x,y,z,angle=0):
    p=empty('Packed NAP BRICK',(x,y,z));p.rotation_euler.z=math.radians(angle)
    shape('Kraft carton',(0,0,.34),(1.33,1.03,.68),'kraft',p,bevel=.065)
    shape('Tape',(0,0,.341),(.22,1.044,.69),'tape',p,bevel=.024)
    shape('Slip',(.37,-.521,.33),(.44,.012,.25),'paper',p,bevel=.005)
    for i,w in enumerate([.018,.035,.015,.026,.015,.031,.012]):
        shape('Tracking mark',(.205+.047*i,-.53,.34),(w,.007,.13),'ink',p,bevel=0)
    return p
shape('Tile',(0,1,-.14),(24,22,.26),'paper')
for i in range(-6,7):
    shape('Grout',(1.6*i,0,0),(.021,16,.015),'wood',bevel=0)
    shape('Grout',(0,1.6*i,0),(19,.021,.015),'wood',bevel=0)
shape('Marigold walls',(0,3.4,3.8),(18,.3,7.6),'mustard')
shape('Ceiling',(0,0,7.3),(20,18,.25),'navy')
shape('Dark sign',(0,3.17,5.90),(11,.14,1.1),'ink')
shape('Painted pinstripe',(0,3.08,6.36),(11,.025,.055),'gold')
label('CARTCRAFT',(0,3.077,5.90),.71,'gold')
for x in (-4.25,4.25):label('PACK  /  SHIP',(x,3.077,5.90),.38,'paper')
shape('Worktop',(0,-1.43,1.48),(8.3,1.73,.20),'paper')
shape('Counter',(0,-1.42,.71),(8.1,1.62,1.44),'red')
shape('Desk mat',(-1.43,-1.47,1.604),(1.72,1.32,.048),'red')
target=box(-1.45,-1.55,1.628)
for j in range(2):
    box(-3.25,-1.44,1.58+j*.69,-3)
for x in (-3.35,3.35):
    shape('Stock ledge',(x,2.62,2.18),(2.9,1.0,.12),'wood')
    for i in range(2):box(x-.67+1.39*i,2.56,2.25,3*i)
# A real product thumbnail is visible from the first spoken word.
screen=empty('Store terminal',(1.70,-1.90,2.44));screen.rotation_euler.z=math.radians(-8)
shape('Terminal casing',(0,0,0),(1.44,.15,1.28),'ink',screen)
panel('Order display',0,-.08,0,1.35,1.18,'order',screen)
shape('Terminal foot',(1.70,-1.90,1.74),(.71,.54,.31),'navy')
stamp=empty('Held stamp',(0,-.09,-1.79),arms[0])
shape('Wood handle',(0,0,-.08),(.30,.32,.43),'wood',stamp)
shape('Rubber stamp',(0,0,-.25),(.84,.63,.19),'red',stamp)
shape('Ink pad',(0,0,-.36),(.79,.59,.06),'ink',stamp)
# At touchdown: shoulder Z=3.81, plate underside=2.308, local -Y offset=.09.
# Counter-rotate the stamp to leave the pad flat on the carton.
angle=-math.degrees(math.acos((3.81-2.308-.39)/math.hypot(1.79,.09))-math.atan2(.09,1.79))
def stroke(f,a):
    rot(arms[0],f,x=a);rot(stamp,f,x=-a)
start=375;end=456
local=lambda f:f-start+1
for f,a in [(375,-68),(386,-70),(396,-61),(409,-89),(416,-92),(419,angle),(420,angle),(422,-91),(424,angle),(425,angle),(427,-93),(429,angle),(430,angle),(437,-71),(450,-76)]:
    stroke(local(f),a)
for f,x,z in [(375,10,18),(391,15,18),(399,18,-19),(414,18,-19),(429,5,-5),(435,-8,23),(447,-11,28)]:rot(head,local(f),x=x,z=z)
for f,a in [(375,-46),(391,-62),(410,-48),(426,-52),(435,-97),(448,-106)]:rot(arms[1],local(f),x=a)
for f,i in [(375,0),(426,3),(429,0),(434,1)]:expression(head,local(f),i)
def appear(obj,f):
    key(obj,'scale',1,(.001,)*3);key(obj,'scale',local(f-1),(.001,)*3);key(obj,'scale',local(f),(1,)*3)
for j in range(7):
    p=box(.94,-1.9,1.58+j*.69,4*(-1)**j)
    appear(p,424 if j<2 else 429+j-2)
    if j==6:
        key(p,'location',local(439),tuple(p.location));rot(p,local(439),z=4)
        key(p,'location',local(456),(.05,-7.30,4.17));rot(p,local(456),x=-76,y=12,z=-8)
for i in range(2):appear(box(2.42+i*1.32,-1.91,1.58),424)
def area(name,pos,power,size,aim,color):
    bpy.ops.object.light_add(type='AREA',location=pos);o=bpy.context.object;o.name=name;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.data.color=color
    o.rotation_euler=(Vector(aim)-o.location).to_track_quat('-Z','Y').to_euler()
area('Window | hard left',(-3.8,-4,7),680,2.7,(0,0,2.6),(1,.90,.73))
area('Shop fill',(3,-3.5,4.8),225,3.4,(0,0,3),( .84,.88,1))
area('Counter rim',(0,2,6.7),510,2.3,(0,0,3),(1,.82,.57))
scene.world=bpy.data.worlds.new('Shop ambient');scene.world.color=(.22,.22,.23)
def camera(name,pos,aim,lens,f):
    bpy.ops.object.camera_add(location=pos);c=bpy.context.object;c.name=name
    c.rotation_euler=(Vector(aim)-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=lens
    scene.timeline_markers.new(name,frame=local(f)).camera=c
    return c
opening=camera('12 | Listing and workbench',(1.75,-9.7,4.98),(.1,-.1,3.42),33,375)
home=opening.location.copy();orientation=opening.rotation_euler.copy()
close=Vector((2.32,-7.05,4.0));aim=Vector((1.08,-1.32,2.95))
key(opening,'location',1,close);key(opening,'rotation_euler',1,(aim-close).to_track_quat('-Z','Y').to_euler())
key(opening,'location',local(400),home);key(opening,'rotation_euler',local(400),orientation)
key(opening.data,'lens',1,33);key(opening.data,'lens',local(405),36)
camera('13 | Contact',(-2.4,-6.75,4.64),(-.72,-.62,3.38),33,413)
camera('14 | Tower',(0,-8.0,4.20),(-.05,-.15,3.48),32,427)
scene.camera=opening
for i,f in enumerate((419,424,429)):scene.timeline_markers.new('H4.'+str(i+1)+' | contact',frame=local(f))
scene.render.engine='BLENDER_EEVEE';scene.eevee.taa_render_samples=96;scene.view_settings.view_transform='Standard'
scene.render.resolution_x=432;scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.fps=24
scene.frame_end=end-start+1;scene.frame_set(1)
scene.render.filepath='//../../previews/pass3/frames/cart_'
(R/'scenes/pass3').mkdir(exist_ok=True)
bpy.data.libraries.write(str(R/'scenes/pass3/CartCraft.blend'),{scene},path_remap='NONE',fake_user=True)

