"""Build the revised competition scenes using the approved cast and the existing set kit."""
from mathutils import Vector
import bpy
import math

ART = R / 'assets/pass61'
rad = math.radians

def printed_panel(name, pos, width, height, prints, parent=None):
    """A single rigid display with packed artwork and keyed digital state changes."""
    bpy.ops.mesh.primitive_plane_add(size=1)
    obj=bpy.context.object
    obj.name=name
    obj.parent=parent
    obj.location=pos
    obj.rotation_euler.x=math.pi/2
    obj.scale=(width,height,1)
    mat=bpy.data.materials.new(name)
    mat.use_nodes=True
    tree=mat.node_tree
    emission=tree.nodes.new('ShaderNodeEmission')
    tree.links.new(emission.outputs[0],tree.nodes.get('Material Output').inputs['Surface'])
    signal=None
    for frame,filename in prints:
        tex=tree.nodes.new('ShaderNodeTexImage')
        tex.image=bpy.data.images.load(str(ART/filename),check_existing=True)
        tex.image.pack()
        if signal is None:
            signal=tex.outputs['Color']
            continue
        mix=tree.nodes.new('ShaderNodeMixRGB')
        tree.links.new(signal,mix.inputs[1])
        tree.links.new(tex.outputs['Color'],mix.inputs[2])
        control=mix.inputs[0]
        for f,value in [(frame-1,0),(frame,1)]:
            control.default_value=value
            control.keyframe_insert(data_path='default_value',frame=f)
        signal=mix.outputs[0]
    tree.links.new(signal,emission.inputs['Color'])
    obj.data.materials.append(mat)
    return obj

def face(head,keys):
    prefs=bpy.context.preferences.edit
    prev=prefs.keyframe_new_interpolation_type
    prefs.keyframe_new_interpolation_type='CONSTANT'
    for f,v in keys:
        head['expression']=v
        head.keyframe_insert(data_path='["expression"]',frame=f)
    prefs.keyframe_new_interpolation_type=prev

def track(camera,poses):
    for f,pos,focus,lens in poses:
        key(camera,'location',f,pos)
        aim(camera,focus)
        key(camera,'rotation_euler',f,camera.rotation_euler.copy())
        key(camera.data,'lens',f,lens)

def take(poses):
    f,pos,focus,lens=poses[0]
    camera=cam(f,pos,focus,lens)
    track(camera,poses)
    return camera

def aim_hand(arm,poses):
    # The R6 shoulder rotates as one rigid limb. The target is in stage space.
    arm.rotation_mode='QUATERNION'
    previous=None
    for f,target in poses:
        s.frame_set(f)
        local=arm.parent.matrix_world.inverted() @ Vector(target)-arm.location
        rotation=local.to_track_quat('-Z','Y')
        if previous is not None:rotation.make_compatible(previous)
        key(arm,'rotation_quaternion',f,rotation)
        previous=rotation

def arm_keys(arm,poses):
    for f,x,y,z in poses:rot(arm,f,x,y,z)

def make_can(x,y,z,scale=1):
    # Can origin is the base. The lid and ink stay attached to the package.
    anchor=empty('TILT / citrus soda',(x,y,z))
    palette.update({'tangerine':'ff731e','citrus':'c4ed65'})
    for name,r,depth,h,c in [('Can',.26,.76,.39,'tangerine'),('Can band',.262,.25,.43,'citrus'),
                              ('Lid',.257,.035,.78,'cream'),('Foot',.25,.04,.025,'cream')]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r,depth=depth)
        o=bpy.context.object;o.name=name;o.parent=anchor;o.location=(0,0,h);o.data.materials.append(material(c))
    text('TILT',(0,-.268,.44),.23,'ink',anchor)
    anchor.scale=(scale,)*3
    return anchor

def set_light():
    s.world.use_nodes=True
    s.world.node_tree.nodes['Background'].inputs[0].default_value=(.18,.21,.25,1)
    s.world.node_tree.nodes['Background'].inputs[1].default_value=.49
    light((-3,-3.5,6.4),(0,0,3.0),190,(.96,.78,.59),2.4)

if num==4:
    room('night')
    set_light()
    # Fixed trading terminal. Its screen is angled toward the trader on the left.
    station=empty('Fixed workstation',(1.03,1.64,3.60))
    station.rotation_euler.z=rad(-28)
    block('Screen housing',(0,0,0),(3.08,.18,2.54),'ink',station)
    printed_panel('Trading terminal',(0,-.095,0),2.94,2.35,
                  [(182,'trade-0.png'),(251,'trade-1.png'),(256,'trade-2.png'),(261,'trade-3.png')],station)
    cursor=block('Chart crosshair',(0,-.108,0),(.11,.012,.025),'cream',station)
    block('Crosshair stem',(0,0,0),(.025,.015,.13),'cream',cursor)
    for f,i,level in [(182,0,410),(194,3,346),(207,5,327),(217,8,319),(233,11,253),(251,12,228),(256,14,194)]:
        key(cursor,'location',f,((65+i*48-400)*2.94/800,-.108,(320-level)*2.35/640))
    block('Pedestal',(0,0,-1.39),(.28,.25,.40),'navy',station)
    block('Fixed desk',(0,0,-1.69),(3.6,1.18,.22),'wood',station)
    for x in [-1.36,1.36]:block('Steel leg',(x,0,-2.72),(.18,.64,2.05),'navy',station)
    sign('TRADESMANIA',4,5.85,7)
    for i,word in enumerate(['FOREX','CRYPTO']):
        block('Ticker tile',(-3.65+i*1.8,4,4.65),(1.64,.1,.47),'ink')
        text(word,(-3.65+i*1.8,3.94,4.65),.23,'mint')
    root,head,arms,legs=actor(0,(-1.55,-.46,0))
    root.rotation_euler.z=rad(58)
    body=head.parent
    for f,lean in [(182,0),(195,5),(209,9),(222,3),(240,8),(251,11),(256,8),(261,12),(267,-5),(282,1)]:
        rot(body,f,x=lean*.22,y=lean*.36)
    arm_keys(arms[0],[(182,-58,-4,0),(198,-69,-7,0),(214,-51,-8,0),(233,-65,-3,0),
        (246,-79,0,0),(251,-40,0,0),(254,-73,0,0),(256,-40,0,0),
        (259,-81,0,0),(261,-40,0,0),(265,-50,0,0),(277,-56,-5,0),(284,-52,-5,0)])
    aim_hand(arms[1],[(182,(-.1,.20,3.15)),(199,(.0,.25,3.5)),(215,(.1,.35,3.7)),
        (234,(-.1,.16,3.41)),(251,(-.2,.26,3.70)),(256,(-.05,.25,3.93)),
        (261,(-.13,.30,3.52)),(273,(-.3,.38,3.30)),(284,(-.34,.38,3.24))])
    arm_keys(head,[(182,8,0,-20),(198,14,-5,-7),(214,7,-3,9),(229,14,6,2),(248,6,-1,13),
        (251,14,2,6),(256,2,-3,15),(261,12,0,8),(268,-8,3,-31),(283,1,2,-20)])
    face(head,[(182,0),(204,3),(206,0),(256,1),(261,0),(269,2),(280,0)])
    # Place the physical control beneath the low edge of the clicking hand.
    s.frame_set(251)
    hand=next(o for o in arms[0].children if o.name.startswith('Forearm'))
    low=sorted((hand.matrix_world @ Vector(p) for p in hand.bound_box),key=lambda p:p.z)[:2]
    p=(low[0]+low[1])*.5
    block('Order pad base',(p.x,p.y,p.z-.166),(1.03,.84,.20),'ink')
    button=block('Trading dial',(p.x,p.y,p.z-.055),(.73,.57,.11),'mint')
    for f in range(182,285):
        s.frame_set(f)
        low_z=min((hand.matrix_world @ Vector(corner)).z for corner in hand.bound_box)
        key(button,'location',f,(p.x,p.y,min(p.z+.042,low_z)-.057))
    block('Control shelf',(p.x,p.y,p.z-.33),(1.4,1.13,.14),'wood')
    block('Control plinth',(p.x,p.y,(p.z-.40)/2),(.62,.67,p.z-.4),'navy')
    take([(182,(-1.70,-9.9,4.65),(-.02,.0,3.44),34),(207,(-1.36,-9.02,4.27),(-.05,.1,3.54),35)])
    take([(208,(-.70,-7.16,4.13),(.65,.14,3.65),35),(243,(-.51,-6.91,4.02),(.67,.14,3.63),36)])
    take([(244,(-1.56,-8.85,4.30),(-.05,.02,3.40),33),(261,(-1.32,-8.56,4.16),(.02,.05,3.44),34),
          (284,(-.94,-8.6,4.18),(.04,.06,3.50),35)])
    for f,n in [(251,'Trace trend'),(256,'Mark breakout'),(261,'Execute paper buy')]:s.timeline_markers.new(n,frame=f)

if num==5:
    room('plum');set_light()
    sign('MARKETING MADNESS',4,5.91,8)
    # A counterweighted print carriage draws the new layout onto the same sheet.
    s.objects['Wall'].scale.z=1.8
    frame=empty('Agency proof press',(.62,1.56,3.46))
    block('Proof board',(0,0,0),(2.34,.11,2.83),'cream',frame)
    panel=printed_panel('Agency print surface',(0,-.065,0),2.28,2.74,
                        [(285,'failed.png'),(349,'campaign.png')],frame)
    nodes=panel.active_material.node_tree
    selector=next(n for n in nodes.nodes if n.type=='MIX_RGB')
    uv=nodes.nodes.new('ShaderNodeTexCoord')
    separate=nodes.nodes.new('ShaderNodeSeparateXYZ')
    nodes.links.new(uv.outputs['UV'],separate.inputs[0])
    mask=nodes.nodes.new('ShaderNodeMath');mask.operation='LESS_THAN'
    nodes.links.new(separate.outputs['Y'],mask.inputs[0])
    nodes.links.new(mask.outputs[0],selector.inputs[0])
    rail=block('Ink carriage',(0,-.14,-1.41),(2.47,.11,.095),'navy',frame)
    for f,v in [(285,-.025),(344,-.025),(346,.18),(348,.77),(349,1.025),(374,1.025)]:
        mask.inputs[1].default_value=v;mask.inputs[1].keyframe_insert(data_path='default_value',frame=f)
        key(rail,'location',f,(0,-.14,(v-.5)*2.74))
    for x in (-.73,1.97):
        block('Easel upright',(x,1.56,2.55),(.14,.17,4.88),'wood')
        block('Easel foot',(x,1.56,.10),(.42,1.00,.18),'navy')
    for z in [1.91,5.0]:block('Press crossbar',(.62,1.56,z),(2.84,.22,.14),'wood')
    root,head,arms,legs=actor(0,(-2.37,-.14,0));root.rotation_euler.z=rad(27)
    body=head.parent
    for f,tilt in [(285,0),(302,8),(315,13),(328,5),(340,10),(344,16),(349,-6),(354,-10),(364,6),(374,2)]:
        rot(body,f,x=tilt*.25,y=tilt*.52)
    arm_keys(head,[(285,4,0,18),(297,13,6,21),(312,21,2,34),(330,8,-4,24),
        (344,19,-5,24),(349,0,4,8),(354,-9,0,34),(362,4,-6,43),(374,1,2,35)])
    aim_hand(arms[1],[(285,(-.62,-.60,3.34)),(304,(-.58,-.61,2.85)),(322,(-.59,-.62,2.68)),
        (338,(-.64,-.63,3.1)),(344,(-.50,-.72,3.96)),(346,(-.70,-.84,3.31)),
        (349,(-.86,-.88,2.46)),(354,(-.91,-.66,2.43)),(366,(-.83,-.59,2.48)),(374,(-.91,-.62,2.52))])
    arm_keys(arms[0],[(285,-15,-9,0),(310,-60,3,0),(327,-34,4,0),(344,-63,7,0),
        (349,-34,12,0),(354,-93,40,-20),(360,-86,35,-18),(374,-71,21,-10)])
    face(head,[(285,0),(299,1),(316,0),(345,3),(348,0),(354,2)])
    # Route the pull cord over two guides above the page. One end follows
    # the gripped handle and the other follows the carriage on its guide.
    cord=bpy.data.curves.new('Press drawcord','CURVE');cord.dimensions='3D'
    cord.bevel_depth=.025;cord.bevel_resolution=2
    cord.materials.append(material('gold'))
    cord_obj=bpy.data.objects.new('Press drawcord',cord);s.collection.objects.link(cord_obj)
    spline=cord.splines.new('POLY');spline.points.add(3)
    for j,point in enumerate([(-.86,-.63,4.96),(-.72,1.42,4.96)],1):
        spline.points[j].co=(*point,1)
        block('Cord guide',point,(.15,.14,.13),'navy')
    block('Guide bracket',(-.80,.44,4.98),(.085,2.22,.09),'wood')
    for f in range(285,375):
        s.frame_set(f)
        grip=arms[1].matrix_world @ Vector((0,-.40,-1.47))
        for i,point in [(0,grip),(3,(-.57,1.42,3.46+rail.location.z))]:
            spline.points[i].co=(*point,1)
            spline.points[i].keyframe_insert(data_path='co',frame=f)
    # The client watches from beside the easel and leans in to accept the pitch.
    client,ch,ca,cl=actor(2,(3.42,-.22,0),0);client.rotation_euler.z=rad(-57)
    for f,z in [(285,0),(319,-7),(344,1),(350,-6),(354,-14),(363,0),(372,-6)]:rot(ch,f,x=z,z=-15)
    arm_keys(ca[0],[(285,-6,4,0),(341,-14,4,0),(354,-35,9,0),(363,-83,8,0),(374,-68,7,0)])
    face(ch,[(285,0),(354,1),(360,2)])
    for j in range(3):
        block('Agency swatch',(-3.85+j*.59,4,4.55),(.50,.09,.57),['mint','gold','red'][j])
    take([(285,(-.24,-10.4,4.65),(-.49,.05,3.61),35),(303,(.02,-9.57,4.30),(-.43,.05,3.57),35)])
    take([(304,(-.04,-6.77,3.98),(.41,.12,3.52),36),(326,(-.17,-6.60,3.89),(.37,.12,3.49),36)])
    take([(327,(-.19,-9.85,4.18),(-.40,.06,3.54),34),(349,(-.14,-9.27,4.10),(-.27,.06,3.56),35)])
    take([(354,(2.1,-12.8,4.61),(.30,0,3.49),33),(374,(1.72,-11.76,4.40),(.28,0,3.52),33)])
    for f,n in [(344,'Diagnose failed ad'),(349,'Print the comeback layout'),(354,'Present comeback to client')]:s.timeline_markers.new(n,frame=f)

if num==6:
    terminal=s.objects['Store terminal']
    terminal.location=(3.08,-.87,2.78)
    terminal.scale=(1.36,)*3
    s.objects['Terminal foot'].location=(3.08,-.87,1.75)
    block('Terminal neck',(3.08,-.84,1.94),(.24,.20,.38),'navy')
    # Replace the listing on the same stationary terminal. Economics and order
    # status are large enough to read before the first packing gesture.
    old=s.objects['Order display'];old.hide_render=True;old.hide_viewport=True
    printed_panel('TILT store manager',(0,-.082,0),1.35,1.18,
                  [(1,'shop-0.png'),(18,'shop-1.png')],terminal)
    for x in [-3.71,-3.05,-2.39]:
        make_can(x,2.12,2.98,.87)
    block('Display shelf',(4.5,-.80,1.51),(1.2,1.06,.145),'wood')
    make_can(4.51,-.85,1.585,1.48)
    for o in list(s.objects):
        if o.name.startswith('Packed NAP BRICK'):
            o.name=o.name.replace('Packed NAP BRICK','TILT citrus case')
            text('TILT',(-.37,-.522,.34),.21,'ink',o)
    # Carry a pre-stacked shipment in from stage right. The parcel which falls
    # toward the dancer keeps its original trajectory after the belt settles.
    for o in list(s.objects):
        if not o.name.startswith('TILT citrus case') or not o.animation_data:continue
        s.frame_set(65);pos=o.location.copy();target=pos.copy();target.z+=.073
        angle=o.rotation_euler.copy()
        o.animation_data_clear();o.scale=(1,1,1)
        for f,dx in [(1,7.7),(39,7.7),(45,6.9),(50,3.70),(55,1.18),(60,0),(65,0)]:
            key(o,'location',f,(target.x+dx,target.y,target.z))
        if target.z>5.4:
            key(o,'rotation_euler',65,angle)
            # The base first slides past the carton underneath. Tip once its
            # center of mass passes the front edge of the supporting box.
            key(o,'location',71,(target.x,-2.53,target.z+.022))
            key(o,'rotation_euler',71,angle)
            key(o,'location',74,(target.x-.10,-3.28,target.z+.015))
            key(o,'rotation_euler',74,angle)
            rot(o,77,x=-29,z=2)
            key(o,'location',82,(.05,-7.30,4.17));rot(o,82,x=-76,y=12,z=-8)
    block('Dispatch belt',(4.67,-1.9,1.614),(9.0,1.14,.06),'navy')
    for x in (.30,1.20,2.10,3.00,3.90,4.80):
        block('Conveyor roller',(x,-1.9,1.644),(.07,1.16,.014),'cream')
    opening=s.objects['12 | Listing and workbench']
    opening.animation_data_clear();opening.data.animation_data_clear()
    # Match the campaign print to its listing, then follow the work to the parcel.
    track(opening,[(1,(3.84,-6.75,3.49),(3.37,-.82,2.70),35),
        (11,(3.80,-6.81,3.49),(3.37,-.82,2.70),35),
        (21,(3.56,-6.85,3.53),(3.11,-.78,2.79),35),
        (34,(1.42,-9.18,4.41),(.20,-.2,3.40),32),
        (38,(1.38,-9.29,4.42),(.16,-.22,3.38),32)])
    # Keep the free hand behind the terminal and turn from the paid order to the box.
    right=s.objects['Shoulder 1'];right.animation_data_clear()
    arm_keys(right,[(1,-44,18,0),(12,-66,18,0),(18,-40,18,0),(28,-48,16,0),(38,-26,14,0),
                    (50,-20,11,0),(55,-16,10,0),(62,-24,9,0),(82,-29,7,0)])
    # Give the stamp hand clearance above the parcel at the three low poses.
    hand=s.objects['Forearm']
    hand.data=hand.data.copy()
    for vertex in hand.data.vertices:
        if vertex.co.z<0:vertex.co.z+=.032
    s.timeline_markers.new('Paid order received',frame=18)

s.render.resolution_x=540
s.render.resolution_y=960
s.render.resolution_percentage=100
s.eevee.taa_render_samples=24
s.render.filepath='//../../previews/pass61/frames/'
s.frame_set(s.frame_start)
