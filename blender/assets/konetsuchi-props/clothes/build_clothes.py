"""Generate the editable Konetsuchi clothes library. Blender 4.3+."""
import bpy, math, json, sys
from pathlib import Path
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
O=Path(A[0]).resolve() if A else Path.cwd()
O.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.name='KONETSUCHI • Clothes showroom'
S.unit_settings.system='METRIC'
bpy.context.preferences.filepaths.save_version=0
def mat(n,h,grain=False):
    m=bpy.data.materials.new(n); m.use_nodes=True
    c=tuple((int(h[i:i+2],16)/255)**2.2 for i in [0,2,4]);m.diffuse_color=(*c,1)
    t=m.node_tree;p=t.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1)
    p.inputs['Roughness'].default_value=.45 if n=='Brass' else .72
    if n=='Brass':
        p.inputs['Metallic'].default_value=.65
    else:
        v=t.nodes.new('ShaderNodeTexCoord')
        x=t.nodes.new('ShaderNodeVectorMath');x.operation='MULTIPLY';x.inputs[1].default_value=(5,6,.28) if grain else (1,1,1)
        f=t.nodes.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=34 if grain else 110
        d=t.nodes.new('ShaderNodeBump');d.inputs['Distance'].default_value=.0018;d.inputs['Strength'].default_value=.27
        t.links.new(v.outputs['Object'],x.inputs[0]);t.links.new(x.outputs[0],f.inputs['Vector']);t.links.new(f.outputs['Fac'],d.inputs['Height']);t.links.new(d.outputs[0],p.inputs['Normal'])
    return m
oat=mat('Oat linen','e7d4b2');blue=mat('Indigo denim','466b83');gold=mat('Mustard canvas','bf913f');sage=mat('Sage cotton','8fa786');rust=mat('Brick wool','b56961');dark=mat('Warm charcoal','494448');brass=mat('Brass','b18a52');thread=mat('Stitching','fae9ca');wood=mat('Oiled chestnut','9f7756',True);ivory=mat('Ivory rubber','ede2d6');teal=mat('Aged painted steel','607c77')
def put(o,n,m):
    o.name=n;o.data.materials.append(m);return o
def bevel(o,r):
    v=o.modifiers.new('Rounded hand-shaped edges','BEVEL');v.width=r;v.segments=3
    o.modifiers.new('Weighted normals','WEIGHTED_NORMAL');return o
def box(n,loc,dim,m,r=.012):
    bpy.ops.mesh.primitive_cube_add(size=2,location=loc);o=bpy.context.object;o.scale=tuple(d/2 for d in dim)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    return bevel(put(o,n,m),r)
def ell(n,loc,dim,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=loc);o=bpy.context.object;o.scale=tuple(d/2 for d in dim)
    for p in o.data.polygons:p.use_smooth=True
    return put(o,n,m)
def line(n,pts,m,r=.006,soft=True):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.resolution_u=10;c.bevel_resolution=3
    if soft:
        s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
        for p,v in zip(s.bezier_points,pts):p.co=v;p.handle_left_type=p.handle_right_type='AUTO'
    else:
        s=c.splines.new('POLY');s.points.add(len(pts)-1)
        for p,v in zip(s.points,pts):p.co=(*v,1)
    o=bpy.data.objects.new(n,c);S.collection.objects.link(o);return put(o,n,m)
def panel(n,points,y,m,depth=.035):
    d=bpy.data.meshes.new(n);d.from_pydata([(x,y,z) for x,z in points],[],[tuple(range(len(points)))]);d.update()
    o=bpy.data.objects.new(n,d);S.collection.objects.link(o);put(o,n,m)
    v=o.modifiers.new('Fabric volume','SOLIDIFY');v.thickness=depth;v.offset=0
    return bevel(o,min(depth*.34,.017))
def hanger(z,w=.19):
    line('Bentwood hanger',[(-w,.016,z-.095),(-.05,.008,z-.028),(0,0,z),(.053,.008,z-.028),(w,.016,z-.095)],wood,.010,False)
    line('Hanger hook',[(0,0,z),(.001,0,z+.053),(.024,0,z+.088),(.060,0,z+.068),(.053,0,z+.042)],brass,.006)
def top(kind,m,long=False):
    z=.72 if long else .65; h=.10 if long else .21
    l=.36 if long else .177; j=.19 if long else .128
    profile=[(-.070,z),(-.171,z-.028),(-.314,z-l),(-.248,z-l-.042),(-.164,z-j),(-.169,h),(-.07,h-.010),(.03,h-.004),(.168,h+.007),(.159,z-j),(.247,z-l-.041),(.311,z-l),(.171,z-.028),(.069,z),(.046,z-.048),(0,z-.061),(-.043,z-.046)]
    panel(kind+' outer cloth',profile,0,m,.046);hanger(z+.025)
    for x in [-.11,.115]:line('Fabric fall',[(x,-.021,h+.045),(x*.92,-.026,(z+h)/2),(x*.9,-.021,z-.16)],m,.007)
    line('Lower seam',[(-.15,-.027,h+.023),(0,-.028,h+.013),(.15,-.027,h+.026)],m,.004)
    if long:
        for s in [-1,1]:
            panel('Denim collar',[(s*.015,z-.051),(s*.068,z+.013),(s*.116,z-.025),(s*.062,z-.113)],-.035,blue,.020)
            panel('Denim breast pocket',[(s*.043,z-.17),(s*.13,z-.17),(s*.12,z-.245),(s*.075,z-.255),(s*.041,z-.23)],-.033,blue,.016)
            line('Contrast pocket topstitch',[(s*.048,-.044,z-.182),(s*.087,-.044,z-.181),(s*.124,-.044,z-.182)],gold,.003)
        line('Button placket',[(.002,-.035,h+.025),(0,-.035,z-.07)],m,.013)
        for i in range(5):ell('Brass button',(0,-.05,h+.05+i*.10),(.015,.011,.014),brass)
    else:
        line('Ribbed crew neck',[(-.069,-.025,z),(-.04,-.036,z-.049),(0,-.04,z-.063),(.04,-.036,z-.049),(.069,-.025,z)],oat,.010)
        panel('Chest patch pocket',[(-.117,z-.142),(-.038,z-.142),(-.038,z-.215),(-.079,z-.23),(-.115,z-.209)],-.029,m,.014)
def dress():
    panel('Linen dress',[(-.068,.86),(-.13,.85),(-.184,.68),(-.133,.57),(-.246,.035),(-.09,.014),(.04,.024),(.24,.044),(.131,.58),(.178,.684),(.125,.85),(.066,.86),(.043,.79),(0,.772),(-.043,.794)],0,rust,.041)
    hanger(.895,.126)
    for x in [-.105,0,.111]:line('Skirt drape',[(x*.54,-.023,.553),(x*.88,-.028,.23),(x,-.025,.059)],rust,.010)
    line('Waist tie',[(-.126,-.025,.575),(.056,-.044,.561),(.125,-.025,.577)],oat,.012)
    line('Bow tail',[(.057,-.045,.56),(.107,-.056,.497),(.091,-.04,.45)],oat,.007)
def jeans():
    for s in [-1,1]:
        panel('Trouser leg',[(s*.012,.88),(s*.195,.88),(s*.18,.617),(s*.15,.024),(s*.049,.025),(s*.033,.57)],0,blue,.052)
        line('Outside topstitch',[(s*.175,-.029,.846),(s*.167,-.03,.61),(s*.136,-.029,.045)],gold,.003)
        line('Pocket stitching',[(s*.155,-.032,.826),(s*.120,-.034,.798),(s*.102,-.032,.745)],gold,.004)
        box('Cuff',(s*.096,-.001,.049),(.116,.084,.048),blue,.009)
    box('Denim waistband',(0,-.002,.888),(.402,.081,.058),blue)
    ell('Waist button',(0,-.047,.89),(.020,.012,.019),brass);hanger(.972,.153)
    for x in [-.140,.140]:box('Hanger clip',(x,-.012,.910),(.033,.047,.063),wood,.007)
def folded():
    for i,m in enumerate([blue,oat,gold,sage]):
        b=box('Soft folded garment',(.006*((i%2)*2-1),0,.035+i*.053),(.386-i*.018,.277-i*.009,.064),m,.028);b.rotation_euler.z=.046*((i%2)*2-1)
        for j in range(2):
            z=.026+i*.053+j*.018
            line('Fold edge',[(-.153+i*.006,-.139+i*.005,z),(0,-.145+i*.005,z),(.154-i*.006,-.138+i*.005,z)],m,.004)
    line('Wool collar',[(-.052,-.083,.23),(0,-.117,.232),(.056,-.078,.23)],thread,.007)
def tote():
    left=[(-.172,.024),(-.191,.311),(.191,.311),(.172,.024),(.113,.010),(-.101,.009)]
    for y in [-.048,.048]:panel('Canvas side',left,y,oat,.018)
    box('Tote base',(0,0,.025),(.344,.097,.037),oat,.015)
    for x in [-.162,.162]:box('Tote gusset',(x,0,.15),(.023,.09,.268),oat,.012)
    for y in [-.052,.052]:line('Tote sewn handle',[(-.108,y,.224),(-.108,y,.373),(-.079,y,.445),(.079,y,.445),(.108,y,.369),(.108,y,.224)],blue,.016)
    panel('Patch pocket',[(-.070,.081),(-.076,.226),(.082,.226),(.070,.084),(0,.072)],-.058,sage,.014)
    line('Pocket seam',[(-.068,-.068,.20),(0,-.069,.199),(.076,-.068,.20)],thread,.004)
    box('Woven label',(.048,-.072,.147),(.034,.007,.021),oat,.002)
def hat():
    ell('Felt crown',(0,.022,.105),(.235,.230,.182),gold);ell('Felt brim',(0,0,.029),(.402,.342,.054),gold)
    line('Crown ribbon',[(.116*math.cos(i*math.tau/24),.022+.117*math.sin(i*math.tau/24),.093) for i in range(25)],rust,.012)
    box('Ribbon knot',(.10,-.043,.094),(.051,.028,.043),rust,.011)
def shoes():
    for x,y,m in [(-.079,-.028,sage),(.079,.019,oat)]:
        box('Rubber sole',(x,y,.024),(.122,.295,.042),ivory,.020)
        ell('Rounded shoe toe',(x,y-.080,.062),(.114,.144,.077),m);ell('Cloth quarter',(x,y+.035,.083),(.108,.179,.115),m)
        ell('Dark heel opening',(x,y+.077,.128),(.065,.077,.019),dark)
        for i in range(4):
            z=.109+i*.007; yy=y-.059+i*.016
            line('Lace',[(x-.037,yy,z),(x,yy+.006,z+.003),(x+.036,yy+.015,z+.004)],thread,.0035)
        line('Outsole seam',[(x-.056,y+.095,.034),(x-.06,y-.09,.034),(x,y-.145,.034),(x+.06,y-.09,.034),(x+.056,y+.097,.034)],dark,.002)
def rack():
    for s in [-1,1]:
        x=s*.57;box('Wood foot',(x,0,.042),(.108,.445,.084),wood);box('Upright frame',(x,.008,.77),(.062,.060,1.51),teal,.015)
        for y in [-.164,.164]:box('Floor glide',(x,y,.014),(.093,.066,.028),dark,.007)
        ell('Top cap',(x,.008,1.53),(.10,.085,.076),brass)
    line('Brushed rail',[(-.57,.008,1.50),(.57,.008,1.50)],brass,.021,False)
    box('Lower stiffener',(0,.014,.26),(1.1,.036,.049),teal,.012)
def bench():
    for s in [-1,1]:
        x=s*.38
        for y in [-.14,.14]:box('Furniture leg',(x,y,.178),(.059,.061,.355),wood,.009)
        box('Cross brace',(x,0,.113),(.046,.319,.042),wood,.008)
    for j in range(4):box('Seat board',(0,-.165+j*.109,.367),(.91,.101,.057),wood,.012)
    box('Removable linen pad',(.15,.015,.415),(.57,.371,.070),sage,.032)
    line('Pad piping',[(-.117,-.168,.426),(.15,-.178,.427),(.418,-.167,.426)],thread,.003)
def scarf():
    panel('Folded merino scarf',[(-.1,.014),(-.116,.543),(-.070,.662),(.084,.653),(.123,.555),(.104,.34),(.163,.128),(.015,.075),(-.023,.349),(-.022,.631),(-.049,.61),(-.052,.012)],0,rust,.042)
    for j in range(9):
        x=-.095+j*.005;line('Short wool fringe',[(x,0,.051),(x-.003,-.005,.010)],rust,.003)
        x=.019+j*.016;line('Angled wool fringe',[(x,-.007,.104+j*.005),(x+.007,-.011,.057+j*.006)],rust,.003)
    line('Scarf fold',[(-.03,-.024,.062),(-.04,-.025,.386),(-.04,-.03,.617),(.046,-.027,.647),(.086,-.026,.49),(.07,-.03,.35),(.128,-.022,.142)],rust,.008)
    hanger(.724,.106)
spec=[('denim-jacket','デニムジャケット',lambda:top('Denim jacket',blue,True)),('crew-shirt','セージ色のTシャツ',lambda:top('Crew shirt',sage)),('linen-dress','腰ひも付きワンピース',dress),('jeans','ストレートデニム',jeans),('folded-knit-stack','畳んだ服4枚',folded),('canvas-tote','帆布トート',tote),('felt-hat','フェルト帽',hat),('canvas-sneakers','帆布スニーカー',shoes),('clothes-rack','ハンガーラック',rack),('fitting-bench','試着用の木製ベンチ',bench),('wool-scarf','ウールマフラー',scarf)]
entries=[]; assets=[]
for k,j,fn in spec:
    before=set(S.objects);fn();bpy.context.view_layer.update();obj=sorted(set(S.objects)-before,key=lambda o:o.name)
    dg=bpy.context.evaluated_depsgraph_get()
    coords=[]
    for ob in obj:
        o=ob.evaluated_get(dg); geom=o.to_mesh()
        if geom:
            coords.extend(o.matrix_world@v.co for v in geom.vertices)
            o.to_mesh_clear()
    assert coords
    lo=[min(v[i] for v in coords) for i in range(3)];hi=[max(v[i] for v in coords) for i in range(3)]
    dims=[b-a for a,b in zip(lo,hi)]
    c=bpy.data.collections.new('Clothes '+k);c.asset_mark()
    c.asset_data.description=j+' / metric, base origin, front -Y';c.use_fake_user=True
    for o in obj:
        o.location-=Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2]));c.objects.link(o)
        for old in list(o.users_collection):
            if old!=c:old.objects.unlink(o)
    inst=bpy.data.objects.new(k,None);inst.instance_type='COLLECTION';inst.instance_collection=c
    S.collection.objects.link(inst);assets.append(inst)
    entries.append(dict(id=k,label_ja=j,collection=c.name,dimensions_m=[round(v,3) for v in dims],parts=len(obj),origin='center-base',front='-Y'))
for i,o in enumerate(assets):o.location=((i%4-1.5)*1.42,(1-i//4)*1.45,0)
background=mat('Studio bisque','cab8ad');floor=box('Preview floor',(0,0,-.045),(200,200,.08),background)
S.world=bpy.data.worlds.new('Studio ambient');S.world.use_nodes=True;S.world.node_tree.nodes.get('Background').inputs[1].default_value=.42
def point(o,xyz):o.rotation_euler=(Vector(xyz)-o.location).to_track_quat('-Z','Y').to_euler()
for n,xyz,p,size,color in [('Key',(-2,-3,5),480,5,(1,.81,.67)),('Fill',(4,-1,3),280,4,(.73,.85,1)),('Rim',(0,4,5),400,3,(1,.94,.8))]:
    d=bpy.data.lights.new(n,'AREA');d.energy=p;d.shape='DISK';d.size=size;d.color=color
    o=bpy.data.objects.new(n,d);S.collection.objects.link(o);o.location=xyz;point(o,(0,0,.4))
bpy.ops.object.camera_add(location=(2,-8,7));cam=bpy.context.object;point(cam,(0,0,.42));cam.data.type='ORTHO';cam.data.ortho_scale=6.9;S.camera=cam
S.render.engine='CYCLES';S.cycles.samples=12;S.cycles.use_denoising=False
S.render.resolution_x=1450;S.render.resolution_y=1050;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG'
S.view_settings.view_transform='AgX';S.render.filepath='//clothing-overview.png'
bpy.ops.wm.save_as_mainfile(filepath=str(O/'clothing.blend'),compress=True)
(O/'manifest.json').write_text(json.dumps(dict(schema=1,category='clothes',blend='clothing.blend',assets=entries),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if 'preview' in A:
    (O/'thumbs').mkdir(exist_ok=True);S.render.resolution_x=400;S.render.resolution_y=400;S.cycles.samples=24
    for i,(o,e) in enumerate(zip(assets,entries)):
        for a in assets:a.hide_render=a!=o
        o.location=(0,0,0);w,d,h=e['dimensions_m'];s=max(w,d,h);cam.location=(s*.38,-s*2.1,h*.58+s*.74)
        point(cam,(0,0,h*.51));cam.data.ortho_scale=s*1.30;S.render.filepath=str(O/'thumbs'/f'{i+1:02d}-{e["id"]}.png')
        bpy.ops.render.render(write_still=True)
print('CLOTHING_OK',len(entries),sum(e['parts'] for e in entries))
