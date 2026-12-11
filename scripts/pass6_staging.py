"""Pass 6 staging layer called with the set builder's existing editable objects."""
base_camera=cam
def cam(frame,*args):
    for marker in list(s.timeline_markers):
        if marker.camera and marker.frame==frame:s.timeline_markers.remove(marker)
    return base_camera(frame,*args)
def expression(head,seq):
    previous=bpy.context.preferences.edit.keyframe_new_interpolation_type
    bpy.context.preferences.edit.keyframe_new_interpolation_type='CONSTANT'
    for frame,value in seq:
        head['expression']=value;head.keyframe_insert(data_path='["expression"]',frame=frame)
    bpy.context.preferences.edit.keyframe_new_interpolation_type=previous
def zoom(camera,start,end,a,b):
    key(camera.data,'lens',start,a);key(camera.data,'lens',end,b)
def poster(name,path,pos,width,height,parent=None,flat=False):
    bpy.ops.mesh.primitive_plane_add(size=1)
    obj=bpy.context.object;obj.name=name;obj.parent=parent;obj.location=pos
    obj.rotation_euler.x=math.pi/2;obj.scale=(width,height,1)
    m=bpy.data.materials.new(name);m.use_nodes=True
    tex=m.node_tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(path),check_existing=True);tex.image.pack()
    bs=m.node_tree.nodes.get('Principled BSDF');m.node_tree.links.new(tex.outputs['Color'],bs.inputs['Base Color'])
    if flat:
        em=m.node_tree.nodes.new('ShaderNodeEmission');m.node_tree.links.new(tex.outputs['Color'],em.inputs['Color'])
        m.node_tree.links.new(em.outputs[0],m.node_tree.nodes.get('Material Output').inputs['Surface'])
    obj.data.materials.append(m);return obj
def disk(name,pos,radius,depth,color):
    bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=radius,depth=depth,location=pos)
    o=bpy.context.object;o.name=name;o.rotation_euler.x=math.pi/2;o.data.materials.append(material(color));return o
def board(x,y,z,w,hh):
    block('Cork noticeboard',(x,y,z),(w,.12,hh),'wood')
    for j in range(5):
        px=x+(j%3-1)*w*.29;pz=z+(.30 if j<3 else -.28)*hh
        note=block('Pinned sheet',(px,y-.085,pz),(w*.22,.035,hh*.38),('cream','gold','mint')[j%3])
        note.rotation_euler.y=.065*(-1)**j
        block('Pin',(px,y-.123,pz+hh*.12),(.07,.03,.07),'red')
        for k in range(2):block('Ink line',(px,y-.109,pz-k*.10),(w*.12,.012,.025),'navy')
# Stronger directional keys and warmer practicals; retain a little modeling fill.
for lamp in [o for o in s.objects if o.type=='LIGHT']:
    lamp.data.energy*=.76 if lamp.location.x>0 else .94
    lamp.data.size*=.72
s.world.use_nodes=True
bg=s.world.node_tree.nodes.get('Background')
bg.inputs['Color'].default_value=(.016,.023,.075,1) if num==1 else (.19,.21,.24,1)
bg.inputs['Strength'].default_value=.42
if num==1:
    for lamp in [o for o in s.objects if o.type=='LIGHT' and o.location.y< -3]:
        lamp.data.energy*=.37
    # Dancers at the rails and a raised DJ booth form a third layer behind the front row.
    for i,(x,y) in enumerate([(-7.6,2),(7.5,1.8),(-6.4,-2.5),(6.4,-2.5),(-2.1,3.45),(2,3.45)]):
        root,hd,aa,ll=actor(2,(x,y,.55),2)
        root.scale=(.81,)*3
        for part in root.children_recursive:
            if part.name.startswith(('Printed cotton','Shirt','Sleeve','Knit crown','Folded brim')):
                part.data=part.data.copy();part.data.materials.clear();part.data.materials.append(material(('pink','gold','red','blue','plum','mint')[i]))
        for f in range(1+i,63,6):
            signum=(-1)**((f-i-1)//6)
            rot(root,f,0,10*signum,22*signum)
            key(root,'location',f,(x+.23*signum,y,.48+.26*(1+signum)))
            rot(aa[0],f,-95-65*signum,-18);rot(aa[1],f,-95+65*signum,18)
            rot(ll[0],f,-24*signum);rot(ll[1],f,24*signum)
    for i in range(11):
        color=('pink','mint','gold')[i%3];x=-6.4+i*1.27
        orb=disk('Party bulb',(x,.1,6.9+.13*abs(i-5)),.137,.16,color)
        glow=material(color).copy();orb.data.materials[0]=glow
        bs=glow.node_tree.nodes.get('Principled BSDF');bs.inputs['Emission Color'].default_value=glow.diffuse_color;bs.inputs['Emission Strength'].default_value=2
    # Scuffed boards underfoot catch the alternating light.
    for j in range(8):block('Porch plank joint',(0,-2.6+j*.73,.186),(15.6,.016,.008),'wood')
    c=s.objects['Camera 1'];c.location=(4.6,-13,6.8);aim(c,(0,.5,3.65));zoom(c,1,18,29,37)
    c=cam(36,(-.4,-6.5,4.65),(1.55,-.7,4.3),33);zoom(c,36,47,33,42)
    expression(h,[(35,2),(44,1),(49,2)])
if num==2:
    # Move the sheet to the far end of the writing grip. Follow its tip with the
    # rigid shoulder pivot, then take the hand out of the page-turn arc.
    book.location.y-=.55
    pencil.animation_data_clear();arms[0].animation_data_clear()
    for j,beat in enumerate((80,85,90)):
        s.frame_set(beat)
        tip=book.matrix_world@Vector((-.47,-.24,1.06-j*.31))
        for f,offset in [(beat-2,Vector((-.23,-.08,.35))),(beat,Vector((0,0,0)))]:
            pt=tip+offset
            key(pencil,'location',f,pt)
            grip=pt+Vector((-.36,0,.57))
            arm=arms[0]
            direction=grip-arm.matrix_world.translation
            key(arm,'rotation_euler',f,direction.to_track_quat('-Z','Y').to_euler())
    pencil.rotation_euler.y=-.48
    key(pencil,'location',96,(-1.92,-1.70,3.89))
    rot(arms[0],96,-94,22)
    board(-.95,4,5.1,3.35,1.9)
    disk('Desk clock',(2.2,3.96,5.55),.49,.12,'cream')
    block('Minute hand',(2.2,3.88,5.71),(.035,.024,.32),'navy')
    block('Hour hand',(2.30,3.88,5.56),(.23,.024,.04),'navy')
    c=s.objects['Camera 53'];zoom(c,53,64,42,52)
    expression(h,[(53,0),(64,3),(66,0),(96,1),(111,0)])
    page.animation_data_clear();rot(page,91);rot(page,97,z=-90);rot(page,104,z=-110)
    for j in range(3):block('Another unchecked box',(-.47,-.15,1.06-j*.31),(.17,.018,.15),'navy',book)
    c=cam(99,(-.65,-5.8,4.9),(0,0,4.48),49);zoom(c,99,107,47,55)
    rot(h,98,18);rot(h,103,-5,0,14);rot(h,118,2,0,18)
if num==3:
    for o in list(s.objects):
        if o.name.startswith(('Game screen','Game horizon','Game obstacle','CRT shell')):o.location.x-=.60
    runner=s.objects['Pixel runner'];runner.delta_location.x=-.60
    s.objects['NAP BRICK'].location.y=2.13
    sleeper=next(o for o in s.objects if o.type=='EMPTY' and o.name.startswith('Winter-break guest') and abs(o.location.x-6)<.1)
    sleeper.location.z+=.25
    for o in list(s.objects):
        if o.name.startswith(('Phone','Post')):o.delta_location.y-=.38
    board(1.4,4,5.3,2.85,1.7)
    for j in range(4):
        stripe=block('Quilt stripe',(6,-1.95+j*.72,1.756),(3.22,.15,.015),'pink')
    # Let the pillow peek from behind the head.
    s.objects['NAP BRICK'].scale.x=1.35
    disk('Alarm clock',(7.85,.8,2.38),.33,.25,'red')
    for i,p in enumerate([o for o in s.objects if o.name.startswith('Post')]):
        base=p.location.copy();key(p,'location',160,base);key(p,'location',169,base+Vector((0,0,.07)))
    rot(h,170,22,0,-15);expression(h,[(156,0),(172,1)])
    zoom(s.objects['Camera 156'],156,177,34,42)
if num==4:
    for label in s.objects:
        if label.type=='FONT' and label.data.body=='INVESTOMANIA':
            label.data.body='TRADESMANIA'
            label.name='TRADESMANIA'
    # Park the physical pencil on the left ledge; a moving chart cursor provides the tracking action.
    p=s.objects['Chart pointer'];p.parent=None;p.rotation_euler=(0,math.pi/2,0)

    key(p,'location',182,(-2.49,-1.96,2.103));key(p,'location',193,(-2.55,-1.96,2.103))
    block('Pencil tray',(-2.54,-1.96,2.036),(1.57,.27,.06),'cream')
    arms[1].animation_data_clear()
    for f in (182,195,214,250,266):rot(arms[1],f,-8 if f<214 else 3,-18,5)
    for f,tilt in [(182,-44),(196,-59),(211,-66),(218,-82),(231,-57),(242,-79)]:
        rot(arms[0],f,tilt)
    primary=s.objects['Practice terminal']
    block('Terminal foot',(0,.01,-.81),(.72,.38,.05),'ink',primary)
    block('Display neck',(0,.018,-.742),(.14,.13,.14),'navy',primary)
    s.objects['Practice terminal.001'].location.y=-2.55
    key(r,'location',264,(0,0,0));key(r,'location',271,(.89,.06,0))
    rot(h,272,-5,0,-22)
    cursor=block('Chart cursor',(-.64,-.222,-.26),(.045,.02,.51),'gold',primary)
    for f,x in [(182,-.64),(190,-.23),(199,-.23),(206,.23),(214,.63)]:key(cursor,'location',f,(x,-.222,-.04))
    board(-2.4,4,4.8,2.5,1.2)
    for x in [-1,0,1]:
        block('Quote strip',(x*1.55,4,5.15),(1.4,.08,.34),'ink')
        text(['ASK  42','BID  38','VOL  96'][x+1],(x*1.55,3.94,5.15),.19,'mint')
    cam(182,(1.6,-6.15,4.0),(.70,-.98,3.14),34)
    c=cam(216,(-2.4,-6.6,4.3),(-.2,-.63,3.4),35);zoom(c,216,243,34,39)
    c=cam(265,(1.1,-8.45,4.68),(0,-.85,3.94),34);zoom(c,265,277,34,43)
    expression(h,[(182,0),(248,0),(257,3),(259,1),(275,0)])
    # Assert bounds on every evaluated frame, including growing panels.

    def bounds(o):
        points=[o.matrix_world@Vector(v) for v in o.bound_box]
        return [(min(q[i] for q in points),max(q[i] for q in points)) for i in range(3)]
    screens=[o for o in s.objects if o.name.startswith(('Monitor','Chart','Candle','Wick')) and o!=p]
    for f in range(first,last+1):
        s.frame_set(f);pb=bounds(p)
        for ob in screens:
            bb=bounds(ob)
            if all(u[0]<=v[1] and v[0]<=u[1] for u,v in zip(pb,bb)):raise ValueError(f'Pencil overlap: {ob.name} F{f}')
if num==5:
    arms[1].animation_data_clear()
    for f,a in [(285,-25),(299,-57),(316,-42),(338,-35),(349,-72),(354,-42),(357,0)]:
        rot(arms[1],f,a,-35)
    rot(arms[0],356,-8,10)
    key(r,'location',357,(0,.95,-2.25))
    poster('Concept board',R/'assets/pass6/concepts.png',(-1.9,3.91,4.47),3.39,2.38)
    # Swatch chips against the pillow establish a design decision before the camera gag.
    for j,col in enumerate(['pink','gold','mint']):
        chip=block('Color sample',(-1.72+j*.51,-1.79,2.053),(.45,.63,.065),col)
        chip.rotation_euler.z=.09*(j-1)
    swatch=block('Chosen swatch',(.05,-1.80,2.53),(.47,.08,.75),'cream')
    block('Fabric chip',(0,-.052,.08),(.41,.025,.44),'mint',swatch)
    text('MINT',(0,-.055,-.245),.135,'navy',swatch)
    for f,pos in [(285,(-.3,-1.94,2.09)),(300,(.06,-1.96,2.75)),(315,(.09,-1.96,2.82)),(323,(-.26,-2,2.10))]:key(swatch,'location',f,pos)
    c=cam(285,(-2.65,-7.75,4.65),(-.43,-.02,3.60),31)
    c=cam(299,(1.5,-5.0,3.75),(.34,-1.40,2.70),35);zoom(c,299,314,34,39)
    c=cam(318,(-1.65,-7.4,4.36),(-.2,-.3,3.65),34)
    c=cam(358,(.87,-5.25,3.26),(.40,-1.6,2.88),30);zoom(c,358,369,30,35)
    expression(h,[(285,0),(305,3),(308,0),(339,2),(349,0)])
if num==7:
    for j,arm in enumerate(arms):
        for f,tilt,spread in [(457,-145,19),(460,-86,23),(478,-64,30)]:
            rot(arm,f,tilt,0,(-1 if j==0 else 1)*spread)
    # Replace both shipping-label faces with the same full-bleed print.
    for x,y,z,w,parent in [(0,-.68,0,1.83,carton),(12,-.185,3.38,3.2,None)]:
        for o in list(s.objects):
            if o.type not in {'FONT','MESH'}:continue
            if parent and o.parent==parent and not o.name.startswith('Carton'):o.hide_render=True
            if not parent and o.parent is None and abs(o.location.x-12)<.02 and o.name!='Kraft face':o.hide_render=True
        poster('BYES registration / print',R/'assets/pass6/registration.png',(x,y,z),w,4.54*w/3.2,parent,True)
    expression(h,[(457,2),(460,1),(472,3),(474,0),(484,2)])
    zoom(s.objects['Camera 457'],457,481,33,39)
    for i in range(5):
        block('Dispatch crate',(-3.1,1.4,.45+i*.86),(1.7,1.16,.84),'wood')
        block('Tape',(-3.1,.812,.45+i*.86),(.27,.016,.82),'gold')
s.render.resolution_x=540;s.render.resolution_y=960;s.eevee.taa_render_samples=24
s.render.filepath='//../../previews/pass6/frames/f'
s.frame_set(first)
