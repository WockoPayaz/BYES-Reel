"""Build one editable set per story scene using the approved packed cast."""
import bpy, math, sys, csv
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
num=int(sys.argv[-1])
folder=R/'scenes/reel'
polished='--pass6' in sys.argv
redesign='--pass61' in sys.argv
if polished:folder=R/'scenes/pass6'
if redesign:folder=R/'scenes/pass61'
folder.mkdir(exist_ok=True)
packing_revision=redesign and num==6
if packing_revision:
    bpy.ops.wm.open_mainfile(filepath=str(R/'scenes/pass6/Scene-06.blend'))
else:
    bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
ranges=[(1,52),(53,121),(122,181),(182,284),(285,374),(375,456),(457,629)]
first,last=ranges[num-1]
palette={'night':'263659','wood':'ad693d','cream':'ffecbb','navy':'20243b','red':'db4038','gold':'ffbe37','mint':'79ceaa','pink':'e86c97','white':'fff9e9','blue':'3975aa','green':'298578','ink':'24202a','plum':'714482'}
def material(c):
    m=bpy.data.materials.get('set/'+c)
    if m:return m
    m=bpy.data.materials.new('set/'+c);m.use_nodes=True
    rgb=[(int(palette[c][i:i+2],16)/255)**2.2 for i in (0,2,4)]
    m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*rgb,1)
    m.diffuse_color=(*rgb,1);return m
def block(name,p,d,c,parent=None):
    bpy.ops.mesh.primitive_cube_add()
    o=bpy.context.object;o.name=name;o.dimensions=d
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    o.parent=parent;o.location=p;o.data.materials.append(material(c))
    mod=o.modifiers.new('Edge','BEVEL');mod.width=min(.04,min(d)*.1);mod.segments=2
    o.modifiers.new('Normals','WEIGHTED_NORMAL');return o
def empty(n,p):
    o=bpy.data.objects.new(n,None);s.collection.objects.link(o);o.location=p;return o
font=bpy.data.fonts.load('C:/Windows/Fonts/arialbd.ttf');font.pack()
def text(word,p,size,c,parent=None):
    bpy.ops.object.text_add();o=bpy.context.object;o.name=word;o.parent=parent;o.location=p;o.rotation_euler.x=math.pi/2
    o.data.body=word;o.data.font=font;o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.size=size;o.data.materials.append(material(c));return o
def key(o,k,f,v):
    setattr(o,k,v);o.keyframe_insert(data_path=k,frame=f)
def rot(o,f,x=0,y=0,z=0):key(o,'rotation_euler',f,tuple(map(math.radians,(x,y,z))))
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(f,p,target,lens=35):
    bpy.ops.object.camera_add(location=p);o=bpy.context.object;o.name=f'Camera {f}';aim(o,target);o.data.lens=lens
    s.timeline_markers.new(o.name,frame=f).camera=o
    if f==first:s.camera=o
    return o
def light(p,target,energy,color,size):
    bpy.ops.object.light_add(type='AREA',location=p);o=bpy.context.object;aim(o,target);o.data.energy=energy;o.data.color=color;o.data.shape='DISK';o.data.size=size
def actor(kind,p,face=0):
    name=['Dispatch captain','Late dancer','Winter-break guest'][kind]
    with bpy.data.libraries.load(str(R/'assets/pass3/Cast.blend'),link=False) as (a,b):b.collections=[name]
    coll=b.collections[0];s.collection.children.link(coll)
    root=next(o for o in coll.objects if not o.parent)
    parts=list(coll.objects)
    for o in parts:
        if o.type=='EMPTY':o.animation_data_clear();o.rotation_euler=(0,0,0)
    root.location=p
    head=next(o for o in parts if o.name.startswith('Head'));head['expression']=face
    arms=sorted([o for o in parts if o.name.startswith('Shoulder')],key=lambda o:o.location.x)
    legs=sorted([o for o in parts if o.name.startswith('Hip')],key=lambda o:o.location.x)
    return root,head,arms,legs
def room(c='cream'):
    block('Floor',(0,1,-.18),(32,22,.34),'wood')
    block('Wall',(0,4.4,5.5),(32,.3,11),c) if num!=1 else block('Porch facade',(0,4.4,4),(32,.3,8),c)
    block('Baseboard',(0,4.21,.35),(32,.15,.7),'navy')
    for x in (-6,5):
        block('Window frame',(x,4.16,4.4),(3.4,.18,3.0),'white')
        block('Dusk glass',(x,4.03,4.4),(3.12,.12,2.74),'night')
        block('Mullion',(x,3.94,4.4),(.12,.08,2.8),'white')
    for x in range(-10,11,2):block('Floor seam',(x,0,.001),(.017,16,.012),'navy')
def desk():
    block('Worktop',(0,-1.38,1.89),(7,2,.23),'wood')
    for x in [-2.9,2.9]:block('Leg',(x,-1.4,.9),(.28,1.3,1.8),'navy')
def sign(word,y,z,width,c='navy'):
    block('Fascia',(0,y,z),(width,.17,.83),c);text(word,(0,y-.095,z),.52,'cream')
def sit(a):
    for leg in a[3]:leg.rotation_euler.x=-math.pi/2
def glasses(parent,p,w=1):
    x,y,z=p
    for side in (-1,1):block('Lens',(x+side*.28*w,y,z),(.47*w,.13,.25*w),'ink',parent)
    block('Bridge',(x,y,z+.05*w),(.3*w,.13,.08),'ink',parent)
if num==1:
    room('plum')
    block('Porch deck',(0,.8,.09),(16,7,.18),'wood')
    for x in [-7,7]:block('Porch post',(x,0,3.4),(.33,.4,6.8),'cream')
    for i in range(17):
        x=(i-8)*.87;z=6.6+.008*x*x
        block('Cable',(x,1,z),(.90,.065,.07),'ink')
        block('Lantern',(x,1,z-.28),(.32,.30,.40),['pink','gold','mint'][i%3])
    sign('WINTER SOCIAL',4,6.25,8)
    for i,(x,y) in enumerate([(-3.7,1.9),(0,2.4),(3.6,2),(-5,-.1),(4.7,-.4),(-1.8,-.8),(1.6,-1)]):
        r,h,arms,legs=actor(1 if i%2==0 else 2,(x,y,.2),2)
        if i<5:
            tone=('red','blue','gold','mint','plum')[i]
            torso=next(o for o in r.children_recursive if o.name.startswith('Torso'))
            for o in r.children_recursive:
                if o.name.startswith(('Shirt','Sleeve','Printed cotton','Folded brim','Knit crown')):
                    o.data=o.data.copy();o.data.materials.clear();o.data.materials.append(material(tone))
                if o.name.startswith(('Crooked party hat','Pom')):o.hide_render=True
            if i%2==0:
                block('Side sweep',(0,.06,1.03),(1.48,1.36,.4),'wood' if i==0 else 'ink',h)
            for level in (.43,.58):
                block('Club stripe',(0,-.485,level),(1.84,.019,.068),'cream',torso)
        for f in range(-8+i%3*3,62,5):
            a=(-1)**((f+8-i%3*3)//5)
            rot(r,f,0,a*5,a*8);key(r,'location',f,(x+.13*a,y,.23+.17*(a+1)))
            for k,arm in enumerate(arms):rot(arm,f,-75-45*a*(-1)**k,(-1)**k*25)
    cam(1,(7,-17,9),(0,1,3.5),30);c=cam(20,(.1,-9.3,4.6),(0,0,3.9),32)
    key(c,'location',20,c.location.copy());key(c,'location',52,(1.1,-8.8,4.6))
    light((-4,-2,7),(0,0,3),900,(1,.22,.58),3);light((4,0,8),(0,0,3),900,(.32,.54,1),3)
    # Rooflines and lit upstairs windows give the party a town beyond the porch.
    for i in range(9):
        x=-16+i*3.9;high=9+(i%3)*1.3
        block('Townhouse',(x,7.6,high/2),(3.7,2,high),['night','plum','blue'][i%3])
        roof=block('Eaves',(x,7.6,high+.12),(3.98,2.4,.28),'navy')
        for dx in (-.9,.9):
            block('Upstairs glow',(x+dx,6.58,high-1.2),(.72,.12,.92),'gold' if i%2 else 'mint')
    for x in (-6,5.7):
        block('Loudspeaker',(x,.6,2),(1.45,1,3.7),'navy')
        for z in (1.4,2.7):block('Speaker grille',(x,.07,z),(1.12,.07,.85),'ink')
    for i in range(10):
        x=-4.5+i
        flag=block('Paper pennant',(x,3.4,6.8-.2*math.cos(i)),(.43,.055,.4),['red','gold','mint'][i%3]);flag.rotation_euler.y=.77
if num==2:
    room('green');desk();r,h,arms,_=actor(0,(0,0,0));rot(h,53);rot(h,65,18)
    # Notebook upright on a sloped reading stand, facing both viewer and working hand.
    book=empty('Planner',(-.72,-1.25,2.0));book.rotation_euler.x=math.radians(-32)
    block('Cover',(0,0,.85),(1.8,.22,1.7),'red',book);page=empty('Page hinge',(0,0,0));page.parent=book
    block('Page',(0,-.15,.85),(1.68,.04,1.59),'cream',page);text('TO DO',(0,-.18,1.4),.27,'navy',page)
    pencil=empty('Pencil',(-1.43,-1.57,3.7));block('Pencil barrel',(0,0,.38),(.14,.14,.78),'gold',pencil);block('Graphite',(0,0,-.035),(.085,.085,.12),'ink',pencil)
    for j,f in enumerate((80,85,90)):
        z=1.06-j*.31
        block('Box',(-.47,-.185,z),(.19,.03,.18),'navy',page)
        block('Rule',(.20,-.185,z),( .88,.03,.045),'wood',page)
        mark=text('X',(-.47,-.21,z),.21,'gold',page)
        key(mark,'scale',f-1,(0,)*3);key(mark,'scale',f,(1,)*3)
        bpy.context.view_layer.update();hit=page.matrix_world @ Vector((-.47,-.24,z))
        key(pencil,'location',f-2,hit+Vector((-.28,-.14,.42)));key(pencil,'location',f,hit);rot(arms[0],f-2,-96);rot(arms[0],f,-61)
    rot(page,91);rot(page,100,-170)
    block('Second page',(0,-.126,.85),(1.67,.02,1.59),'paper' if 'paper' in palette else 'cream',book)
    text('TO DO',(0,-.146,.92),.32,'navy',book)
    for x in (-2.65,2.55):
        for j,col in enumerate(('red','navy','mint')):
            block('Study manual',(x,-1.1,2.1+.14*j),(.91,.61,.14),col)
    cam(53,(.8,-8,4.9),(0,0,3.8),38);cam(73,(1.45,-5.5,4.62),(-.75,-1.13,2.95),36)
if num==3:
    room('blue')
    for x in (0,12):block('Couch',(x,.3,1.1),(4.9,2.3,1),'green');block('Backrest',(x,1.27,2.15),(5,.5,2),'mint')
    r,h,arms,_=a=actor(1,(0,0,-.24),2);sit(a)
    pad=block('Gamepad',(0,-1.48,2.58),(1.68,.58,.54),'navy')
    for x in (-.52,.52):block('Button',(x,-1.77,2.64),(.24,.08,.21),'red')
    for f in (122,127,130,134):rot(arms[0],f,-72 if f%2 else -54);rot(arms[1],f,-65)
    block('CRT shell',(-2.6,-1.5,2.6),(1.4,.6,1.5),'ink')
    block('Game screen',(-2.6,-1.82,2.6),(1.2,.04,1.15),'blue')
    avatar=block('Pixel runner',(-2.98,-1.86,2.55),(.21,.05,.33),'gold')
    key(avatar,'location',122,avatar.location.copy());key(avatar,'location',135,(-2.20,-1.86,2.55))
    block('Quilted bed',(6,.1,.92),(3.3,5.6,1.65),'red');block('NAP BRICK',(6,.95,1.99),(2.4,1.3,.47),'mint')
    r,h,arms,_=actor(2,(6,-2.2,2.35),4);rot(r,137,-90,0,-4);rot(r,149,-88,0,13)
    r,h,arms,_=a=actor(2,(12,0,-.2),0);sit(a);rot(arms[0],156,-80);rot(h,156);rot(h,165,19)
    phone=block('Phone',(11.14,-1.48,3.12),(.65,.14,1.05),'mint')
    for i in range(3):block('Post',(11.14,-1.56,2.89+.22*i),(.48,.025,.13),['white','gold','red'][i])
    block('Game horizon',(-2.6,-1.85,2.26),(1.16,.01,.13),'mint')
    block('Game obstacle',(-2.14,-1.86,2.44),(.13,.02,.36),'white')
    block('Bedside table',(7.9,.9,1.0),(1.05,1.1,1.96),'wood')
    block('Night light',(7.9,.9,2.32),(.64,.62,.67),'gold')
    cam(122,(-3,-7,4),(-1,-.3,2.9),30);cam(137,(6,-3.1,8),(6,.2,2),36);cam(156,(10.8,-5.4,3.86),(11.6,-.35,3.5),37)
if num==4 and not redesign:
    room('night');desk();r,h,arms,_=actor(0,(0,0,0));rot(h,182,10,-5);rot(h,215,15,0,-18)
    sign('INVESTOMANIA',4,5.98,7)
    def monitor(x,y,z):
        p=empty('Practice terminal',(x,y,z))
        block('Monitor',(0,0,0),(1.92,.22,1.39),'ink',p)
        block('Chart',(0,-.12,0),(1.7,.025,1.14),'navy',p)
        text('INVESTOMANIA',(0,-.146,.41),.16,'white',p)
        for j,height in enumerate([.19,.3,.17,.23,.36,.25,.38]):
            col='mint' if j%3 else 'red';u=-.67+.22*j;v=-.28+.068*j
            block('Wick',(u,-.15,v),(.022,.02,height+.15),col,p);block('Candle',(u,-.17,v),(.116,.02,height),col,p)
        return p
    monitor(.94,-1.51,2.84);block('Mouse',(-1.39,-1.39,2.12),(.65,.65,.24),'red')
    for j,f in enumerate((251,256,261)):
        rot(arms[0],f-2,-91);rot(arms[0],f,-35);rot(h,f,8,0,(-1)**j*18)
        x,y,z=[(-1.85,-1.6,3.25),(2,-1.63,3.7),(0,-1.87,4.39)][j]
        p=monitor(x,y,z);key(p,'scale',f+1,(.001,)*3);key(p,'scale',f+2,(1,)*3)
    pencil=block('Chart pointer',(0,0,0),(.08,.08,1.45),'gold',arms[1]);pencil.location=(0,-.36,-1.72);pencil.rotation_euler.y=-.52
    for f,a in [(182,-56),(190,-74),(203,-65),(214,-48)]:rot(arms[1],f,a)
    for x in (-2.8,2.8):block('Terminal speaker',(x,-.75,2.37),(.4,.45,.75),'navy')
    cam(182,(2,-7.4,4.1),(.36,-.85,3.4),34);cam(244,(0,-10.8,4.4),(0,0,3.68),33)
if num==5 and not redesign:
    room('pink');desk();r,h,arms,_=actor(0,(0,0,0));sign('MARKETING MADNESS',4,5.9,8)
    block('Product plinth',(.68,-1.55,2.18),(1.9,1.2,.34),'gold')
    pillow=block('NAP BRICK',(.68,-1.55,2.91),(1.68,.65,1.15),'mint')
    text('NAP BRICK',(.68,-2.17,2.18),.25,'navy')
    shutter=block('Shutter button',(-1.43,-1.51,2.21),(.72,.66,.42),'red')
    for x in (-3,3):
        block('Light stand',(x,1.4,2.2),(.11,.11,4.4),'ink');block('Softbox',(x,1.4,4.5),(1.2,.4,1.52),'white')
    g=empty('Sunglasses',(0,0,0));glasses(g,(0,0,0),1.25)
    key(g,'scale',348,(0,)*3);key(g,'scale',349,(1,)*3)
    key(g,'location',349,(0,-.72,4.55));key(g,'location',353,(0,-.72,4.55));key(g,'location',354,(.68,-1.92,3))
    key(r,'location',354,(0,0,0));key(r,'location',357,(0,0,-2.25))
    for j,f in enumerate((344,349,354)):
        rot(arms[0],f-2,-87);rot(arms[0],f,-39);rot(arms[1],f,-80,-15,j*7)
        key(shutter,'scale',f-1,(1,)*3);key(shutter,'scale',f,(1,1,.62));key(shutter,'scale',f+2,(1,)*3)
    rot(h,285,13,0,20);rot(h,320,0,0,-8)
    block('Photo booth apron',(0,-2.16,.91),(6.9,.12,1.78),'plum')
    # A miniature version of the photographed product on a countertop proof.
    proof=empty('Catalog proof',(-1.35,-1.65,2.09))
    block('Proof stock',(0,0,.77),(1.43,.12,1.51),'cream',proof)
    block('Pillow image',(0,-.07,.85),(1.05,.035,.64),'mint',proof);glasses(proof,(0,-.12,.91),.83)
    text('NAP BRICK',(0,-.13,.30),.19,'ink',proof)
    key(proof,'scale',353,(0,)*3);key(proof,'scale',354,(1,)*3)
    key(pillow,'rotation_euler',285,(0,0,.27));key(pillow,'rotation_euler',294,(0,0,0))
    cam(285,(-1.85,-8.5,4.75),(0,-.35,3.58),32);cam(337,(0,-7.8,3.9),(0,-.35,3.25),34)
if num==7:
    room('gold');sign('CARTCRAFT',4,5.94,7)
    r,h,arms,_=actor(1,(0,0,0),2);actor(0,(3.4,1.75,0),1)
    for j,a in enumerate(arms):rot(a,457,-145,(-1)**j*17);rot(a,460,-86);rot(a,478,-64)
    rot(h,460);rot(h,477,22)
    carton=empty('Registration carton',(0,-1.48,2.98));block('Carton',(0,0,0),(3.35,1.3,2.77),'wood',carton)
    key(carton,'location',457,(0,-3.7,4.4));key(carton,'location',460,(0,-1.49,3.02));rot(carton,457,-27,5,12);rot(carton,470,0,0,0)
    # Portrait label mounted on shipping carton. Large card shot uses its own matching parcel face.
    def card(x,y,z,w):
        d=w/3.2
        block('Shipping label',(x,y,z),(w,.02,4.54*d),'cream')
        logo=bpy.data.images.load(str(R/'assets/byes-logo-ink.png'));logo.pack()
        bpy.ops.mesh.primitive_plane_add(size=1,location=(x,y-.02,z+1.51*d),rotation=(math.pi/2,0,0));logo_plane=bpy.context.object;logo_plane.scale=(2.28*d,.59*d,1)
        m=bpy.data.materials.new('Printed BYES logo');m.use_nodes=True;tex=m.node_tree.nodes.new('ShaderNodeTexImage');tex.image=logo
        bs=m.node_tree.nodes.get('Principled BSDF');m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color']);m.node_tree.links.new(tex.outputs['Alpha'],bs.inputs['Alpha']);logo_plane.data.materials.append(m)
        for word,dz,sz,c in [('Register now',.76,.51,'navy'),('22–23 December 2026',.29,.28,'red'),('Teams of 3–5',-.96,.32,'navy'),('www.balochistanyes.site',-1.52,.277,'navy')]:text(word,(x,y-.024,z+dz*d),sz*d,c)
    before=set(s.objects)
    card(0,-2.161,3.02,1.83)
    for o in set(s.objects)-before:
        o.parent=carton;o.location-=Vector((0,-1.49,3.02))
    key(carton,'location',470,(0,-1.52,2.43))
    block('Kraft face',(12,0,3.3),(6,.28,8),'wood');card(12,-.155,3.38,3.2)
    cam(457,(.9,-9.7,4.74),(0,-.45,3.49),34);cam(491,(12,-7.23,3.38),(12,0,3.38),40)
if not packing_revision:
    light((-3,-6,8),(0,0,3),900,(1,.86,.71),4);light((4,-4,6),(0,0,3),560,(.83,.88,1),4)
    if num in (3,7):light((12,-5,7),(12,0,3),920,(1,.95,.87),4)
    s.world=bpy.data.worlds.new('Ambient');s.world.color=(.036,.046,.098) if num==1 else (.18,.18,.20)
    s.render.engine='BLENDER_EEVEE';s.eevee.taa_render_samples=16;s.view_settings.view_transform='Standard'
    s.render.resolution_x=288;s.render.resolution_y=512;s.render.resolution_percentage=100;s.render.fps=24
    s.frame_start=first;s.frame_end=last;s.frame_set(first)
    s.render.filepath='//../../previews/reel/frames/f';s.render.image_settings.file_format='PNG'
if polished:
    from runpy import run_path
    run_path(str(R/'scripts/pass6_staging.py'),init_globals=globals())
if redesign:
    from runpy import run_path
    run_path(str(R/'scripts/module_scenes.py'),init_globals=globals())
bpy.ops.wm.save_as_mainfile(filepath=str(folder/f'Scene-{num:02}.blend'))
