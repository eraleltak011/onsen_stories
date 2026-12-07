"""Build a metric, editable こね土 style record-shop prop library in Blender 4.3+.

blender -b -t 8 --python-exit-code 1 --python make_records.py -- /path/to/output
To build into another file from scripts, import and call build_assets() without resetting the scene.
Source collections are Asset Browser-ready, local axes front=-Y and up=+Z, origin at ground center.
"""
import bpy, sys, math, json
from pathlib import Path
from mathutils import Vector, Euler

P={}; ASSETS=[]; CURRENT=None
def lin(h):
    a=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(t/12.92 if t<.04045 else ((t+.055)/1.055)**2.4 for t in a)
def material(key,h,rough=.63,metal=0,wood=False):
    m=bpy.data.materials.new('Records / '+key); m.diffuse_color=(*lin(h),1);m.use_nodes=True
    n=m.node_tree.nodes; l=m.node_tree.links; p=n.get('Principled BSDF')
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    coord=n.new('ShaderNodeTexCoord'); tex=n.new('ShaderNodeTexNoise')
    tex.inputs['Scale'].default_value=9 if wood else 94
    if wood:
        v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY'
        v.inputs[1].default_value=(.6,4,25);l.new(coord.outputs['Generated'],v.inputs[0]);l.new(v.outputs['Vector'],tex.inputs['Vector'])
        cr=n.new('ShaderNodeValToRGB'); base=lin(h)
        cr.color_ramp.elements[0].color=(*(i*.51 for i in base),1)
        cr.color_ramp.elements[1].color=(*(i*1.28 for i in base),1)
        l.new(tex.outputs['Fac'],cr.inputs[0]);l.new(cr.outputs[0],p.inputs['Base Color'])
    else:l.new(coord.outputs['Generated'],tex.inputs['Vector'])
    b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.20 if wood else .14
    b.inputs['Distance'].default_value=.0012 if wood else .00065
    l.new(tex.outputs['Fac'],b.inputs['Height']);l.new(b.outputs[0],p.inputs['Normal'])
    P[key]=m;return m
def palette():
    for k,h,r,m,w in [
        ('ebony','35313a',.40,0,False),('groove','48434c',.34,.1,False),
        ('cream','f0dbb7',.74,0,False),('parchment','c4a17c',.75,0,False),
        ('rust','bc574d',.57,0,False),('mustard','db9b47',.59,0,False),
        ('sea','528a84',.59,0,False),('blue','526789',.62,0,False),
        ('lilac','956d89',.66,0,False),('dark_paper','534654',.75,0,False),
        ('walnut','a67a59',.65,0,True),('chestnut','785236',.63,0,True),
        ('silver','b7bec1',.33,.6,False),('brass','b98b57',.35,.52,False),
        ('rubber','353837',.83,0,False),('foam','554d58',.84,0,False)]:
        material(k,h,r,m,w)
def target(name,mat=None):
    o=bpy.context.object; o.name=name
    for coll in list(o.users_collection):coll.objects.unlink(o)
    CURRENT.objects.link(o)
    if mat:o.data.materials.append(P[mat])
    return o
def bevel(o,size=0.004):
    if size>0:
        v=o.modifiers.new('Soft clay edge','BEVEL');v.width=size;v.segments=3
    wn=o.modifiers.new('Weighted face normals','WEIGHTED_NORMAL');wn.keep_sharp=True
    return o
def box(n,x,y,z,w,d,h,m,r=.007,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x,y,z+h/2))
    o=target(n,m); o.scale=(w,d,h);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if rot:o.rotation_euler=Euler(rot)
    return bevel(o,min(r,w*.21,d*.21,h*.21))
def cyl(n,x,y,z,r,h,m,vert=False,r2=None):
    if r2 is None: r2=r
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=r,radius2=r2,depth=h,location=(x,y,z),rotation=(math.pi/2 if vert else 0,0,0))
    o=target(n,m)
    for f in o.data.polygons:
        if len(f.vertices)==4:f.use_smooth=True
    return bevel(o,min(.0018,h*.18))
def tor(n,x,y,z,r,t,m,vert=False):
    bpy.ops.mesh.primitive_torus_add(major_segments=48,minor_segments=10,major_radius=r,minor_radius=t,location=(x,y,z),rotation=(math.pi/2 if vert else 0,0,0))
    o=target(n,m)
    for f in o.data.polygons:f.use_smooth=True
    return o
def sphere(n,x,y,z,w,d,h,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=(x,y,z))
    o=target(n,m);o.scale=(w/2,d/2,h/2)
    for f in o.data.polygons:f.use_smooth=True
    return o
def line(n,pts,t,m,loop=False):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D'; c.bevel_depth=t;c.bevel_resolution=3
    s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,v in zip(s.points,pts):p.co=(*v,1)
    s.use_cyclic_u=loop
    o=bpy.data.objects.new(n,c);CURRENT.objects.link(o);c.materials.append(P[m]);return o
def label(n,s,x,y,z,sz,m,vertical=True):
    c=bpy.data.curves.new(n,'FONT');c.body=s;c.size=sz;c.align_x='CENTER';c.align_y='CENTER'
    o=bpy.data.objects.new(n,c);o.location=(x,y,z);CURRENT.objects.link(o);c.materials.append(P[m])
    if vertical:o.rotation_euler.x=math.pi/2
    return o
def asset(key,title,w,d,h):
    global CURRENT
    CURRENT=bpy.data.collections.new('REC / '+key);CURRENT.asset_mark();CURRENT.asset_data.description=title
    CURRENT.asset_data.author='dot';CURRENT.asset_data.tags.new('Konetsuchi');CURRENT.asset_data.tags.new('Records')
    CURRENT['title_ja']=title;CURRENT['units']='m';CURRENT['bounds_m']=(w,d,h)
    CURRENT['pivot']='center-base';CURRENT['front']='-Y'; CURRENT['asset_id']=key
    ASSETS.append((key,title,w,d,h,CURRENT))
def vinyl(x,y,z,vertical=False,color='rust',r=.15):
    def c(n,rr,h,m,offset):
        return cyl(n,x,y-offset if vertical else y,z if vertical else z+offset,rr,h,m,vertical)
    c('pressed vinyl',r,.004,'ebony',.002)
    for j in range(9):
        rr=r*(.50+j*.050)
        tor('pressed concentric groove', x, y-.0044 if vertical else y, z if vertical else z+.0044,rr,.00030,'groove',vertical)
    c('printed center label',r*.32,.00065,color,.0045)
    c('spindle hole impression',r*.021,.00065,'rubber',.00492)
def sleeve(x,y,z,base='cream',ink='sea',name='BLUE HOUR',style=0,s=.31):
    box('cardboard sleeve',x,y,z,s,.010,s,base,.004)
    y-=.0056
    if style==0:
        cyl('cover ink / moon',x,y,z+s*.63,s*.24,.001,ink,True)
        for i in range(6):box('cover ink / ripple',x,y-.001,z+s*(.23+i*.037),s*(.74-i*.078),.001,.0028,base)
    elif style==1:
        for i in range(5):
            box('cover ink / rising bar',x+(i-2)*s*.115,y,z+s*.30,s*.06,.001,s*(.14+i*.10),ink)
        tor('cover ink / sun ring',x+s*.18,y-.001,z+s*.69,s*.12,s*.010,base,True)
    else:
        for r,col in [(.31,ink),(.22,base),(.13,ink)]:
            cyl('cover ink / rings',x,y-(.33-r)*.01,z+s*.52,s*r,.001,col,True)
        for j in (-1,1):box('cover ink / bands',x+j*s*.26,y-.004,z+s*.20,s*.10,.001,.003,ink)
    label('album name',name,x,y-.005,z+s*.84,s*.092,'ebony' if base!='blue' else 'cream')
    label('catalog line','KONETSUCHI / 33 RPM',x,y-.005,z+s*.10,s*.038,'ebony' if base!='blue' else 'cream')
def speaker(x,y,z,wide=.23,high=.37,dep=.19):
    box('walnut cabinet',x,y,z,wide,dep,high,'walnut',.017)
    face=y-dep/2
    box('dark inset fascia',x,face-.003,z+.016,wide*.84,.007,high*.91,'ebony')
    for j,rad in ((.35,.34),(.74,.17)):
        d=wide*rad;zz=z+high*j
        cyl('speaker frame',x,face-.011,zz,d,.013,'rubber',True)
        cyl('terracotta paper cone',x,face-.018,zz,d*.79,.004,'rust',True)
        tor('circular surround',x,face-.022,zz,d*.81,.004,'foam',True)
        sphere('dust cap',x,face-.023,zz,d*.71,.016,d*.71,'ebony')
    box('metal maker badge',x,face-.013,z+.023,wide*.29,.007,.015,'brass')
def cabinet_feet(w,d):
    for x in (-w/2,w/2):
        for y in (-d/2,d/2):cyl('rubber isolation foot',x,y,.012,.018,.024,'rubber')
def crate(w,d,h,div=False):
    box('solid lower shelf',0,0,0,w,d,.028,'chestnut')
    for q in (-1,1):
        for x in [-w/2+.014,w/2-.014]:
            box('rounded upright',x,q*(d/2-.013),.017,.026,.026,h,'walnut')
        for n in range(3):
            z=.033+n*h*.245
            box('wood slat front/back',0,q*(d/2-.008),z,w,.015,h*.21,'walnut')
            box('wood slat sides',q*(w/2-.008),0,z,.016,d,h*.21,'chestnut')
    if div: box('center divider',0,0,.027,w-.034,.016,h*.90,'walnut')
    box('label plate',0,-d/2-.009,.12,.111,.018,.042,'brass')
    label('crate type','USED LP',0,-d/2-.020,.141,.021,'ebony')
def build_assets():
    global CURRENT
    ASSETS.clear();palette()
    asset('vinyl_12in','12インチ盤 / 朱ラベル',.300,.300,.006)
    vinyl(0,0,0)
    for key,jp,b,i,name,s in [
        ('sleeve_blue_hour','紙ジャケット / ブルーアワー','cream','sea','BLUE HOUR',0),
        ('sleeve_clay_beat','紙ジャケット / クレイ・ビート','mustard','rust','CLAY BEAT',1),
        ('sleeve_evening_line','紙ジャケット / 夕暮れ線','blue','cream','EVENING LINE',2)]:
        asset(key,jp,.315,.017,.315);sleeve(0,0,0,b,i,name,s,.315)
    asset('display_now_playing','試聴中のLPと木製スタンド',.39,.25,.37)
    box('walnut display foot',0,0,0,.39,.24,.027,'walnut')
    box('front lip',0,-.065,.025,.39,.019,.038,'chestnut')
    box('back support',0,.085,.025,.21,.019,.25,'walnut')
    sleeve(-.025,.026,.041,'cream','rust','SIDE A',0,.31)
    vinyl(.065,.018,.198,True,'mustard',.147)
    asset('bin_empty','木箱 / 空',.43,.44,.29);crate(.43,.44,.26)
    asset('bin_full','中古レコード木箱 / 12枚入り',.44,.49,.36)
    crate(.44,.49,.267,True)
    coats=['sea','cream','mustard','lilac','rust','parchment']
    for j in range(12):
        y=-.17+j*.031;s=.305+(j%3)*.006
        if j in (0,7):sleeve(0,y,.031,coats[j%6],'cream' if j==0 else 'rust','MOON MIX' if j==0 else 'CITY POP',j%3,s)
        else:box('browsable jacket '+str(j),((j%3)-1)*.013,y,.032,.316,.009,s,coats[j%6])
    asset('turntable','木台のレコードプレーヤー',.465,.37,.127)
    cabinet_feet(.376,.285)
    box('solid walnut plinth',0,0,.019,.46,.36,.063,'walnut',.016)
    box('aluminium top plate',0,0,.075,.435,.327,.012,'silver',.020)
    cyl('cast platter',-.062,0,.092,.154,.016,'rubber')
    vinyl(-.062,0,.102,False,'rust')
    cyl('center pin',-.062,0,.110,.004,.012,'silver')
    cyl('arm base',.157,.095,.095,.030,.020,'ebony')
    cyl('arm pivot',.157,.095,.115,.017,.027,'silver')
    line('polished bent tonearm',[(.157,.121,.128),(.157,.083,.129),(.127,-.028,.122),(.107,-.056,.115)],.0048,'silver')
    box('cartridge',.106,-.060,.108,.024,.037,.012,'ebony')
    cyl('motor selector',.153,-.12,.094,.015,.016,'rust')
    cyl('small status lamp',.187,-.12,.088,.004,.006,'mustard')
    asset('speaker_pair','ウォールナットのスピーカー / 2本',.53,.21,.37)
    speaker(-.144,0,0);speaker(.144,0,0)
    asset('amp','ステレオアンプ / アナログ針',.405,.27,.125)
    cabinet_feet(.32,.20)
    box('worn wood casing',0,0,.019,.405,.266,.106,'walnut',.013)
    box('brushed amplifier face',0,-.128,.031,.382,.021,.083,'silver')
    for j in (-1,1):
        x=j*.043-.024
        box('dark meter cover',x,-.140,.066,.073,.011,.035,'ebony')
        box('amber meter dial face',x,-.147,.072,.061,.009,.023,'mustard')
        line('delicate red VU needle',[(x-.009,-.153,.073),(x+.015,-.153,.091)],.0014,'rust')
    for j in range(4):
        cyl('knob',-.128+j*.060,-.147,.048,.010,.019,'ebony',True)
    cyl('big volume knob',.145,-.147,.073,.029,.022,'silver',True)
    for i in range(9):
        box('air cooling grooves',.068+i*.012,.033,.124,.005,.10,.0015,'ebony')
    asset('headphones','試聴用ヘッドフォンと木製台',.235,.21,.34)
    cyl('wood stand base',0,0,.016,.102,.032,'walnut')
    line('bent headphone stand',[(0,.035,.031),(0,.042,.22),(0,.026,.302),(0,-.023,.302)],.013,'walnut')
    line('padded headband',[(.088*math.cos(i*math.pi/24),-.030,.208+.110*math.sin(i*math.pi/24)) for i in range(25)],.012,'rubber')
    for j in (-1,1):
        x=j*.084
        box('headphone hanger',x,-.030,.155,.011,.027,.071,'silver')
        sphere('cups / clay shell',x,-.033,.163,.047,.084,.099,'sea')
        sphere('soft ear cushion',x*.83,-.035,.163,.021,.075,.091,'foam')
    line('record booth cable',[(.085,-.033,.12),(.106,-.048,.049),(.093,-.070,.021),(.047,-.085,.005),(.005,-.06,.004),(-.05,-.082,.004)],.0028,'rubber')
    asset('cleaning_kit','盤クリーナーとブラシ',.29,.15,.14)
    box('tray',0,0,0,.29,.14,.020,'chestnut')
    cyl('antistatic fluid bottle',-.077,.016,.077,.028,.103,'sea',r2=.027)
    cyl('sprayer cap',-.077,.016,.127,.015,.026,'ebony')
    cyl('paper wrap',-.077,.016,.080,.029,.038,'cream')
    box('velvet cleaner block',.049,0,.020,.141,.069,.038,'foam')
    box('wood brush grip',.049,0,.053,.129,.051,.021,'walnut')
    box('cloth fold',.065,-.036,.020,.106,.051,.008,'mustard')
    asset('genre_tabs','仕切り札 / JAZZ・SOUL・CITY POP',.322,.10,.357)
    for j,(name,m) in enumerate([('JAZZ','sea'),('SOUL','rust'),('CITY POP','mustard')]):
        x=(j-1)*.014;y=(j-1)*.039
        box('card separator',x,y,0,.280,.005,.297+j*.009,'cream')
        box('genre tab color',x-.078+j*.061,y,.293+j*.009,.104,.007,.046,m)
        label('category name',name,x-.078+j*.061,y-.004,.315+j*.009,.015,'ebony')
    asset('counter_sign','レコード店の卓上サイン',.256,.18,.305)
    box('wood feet',0,0,0,.25,.16,.021,'walnut')
    for x in (-.108,.108):line('sand cast sign stand',[(x,.059,.028),(x,.029,.151),(x,-.019,.251)],.008,'brass')
    box('rounded enamel tin',0,-.025,.078,.25,.015,.217,'sea',.016)
    box('cream keyline',0,-.034,.093,.219,.004,.189,'cream',.012)
    box('colored enamel insert',0,-.037,.103,.200,.004,.170,'sea',.012)
    tor('enamel LP illustration',0,-.041,.215,.034,.003,'cream',True)
    cyl('enamel LP label',0,-.043,.215,.011,.003,'mustard',True)
    label('record store enamel', 'RECORDS',0,-.044,.155,.033,'cream')
    label('open notice','OPEN / LISTENING',0,-.044,.120,.014,'cream')
    return {a[0]:a[-1] for a in ASSETS}

def build_preview(out):
    global CURRENT
    sc=bpy.context.scene
    sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='METERS'
    sc.render.engine='CYCLES';sc.cycles.samples=22
    sc.cycles.use_denoising=False
    sc.cycles.max_bounces=5
    sc.render.resolution_x=1680;sc.render.resolution_y=1390;sc.render.resolution_percentage=100
    sc.view_settings.view_transform='AgX'
    group=bpy.data.collections.new('Preview / scaled display only');sc.collection.children.link(group);CURRENT=group
    material('scene','d8c1a7',.86)
    material('pad','efe0c7',.78)
    material('catalog','503d3c',.79)
    box('studio floor',0,0,-.18,200,200,.16,'scene',.01)
    for k,(key,title,w,d,h,c) in enumerate(ASSETS):
        x=(k%4-1.5)*1.12;y=(1.5-k//4)*1.16
        empty=bpy.data.objects.new('Display / '+key,None);group.objects.link(empty)
        empty.instance_type='COLLECTION';empty.instance_collection=c
        empty.location=(x,y,.035);empty.rotation_euler.z=.20
        s=.57/max(w,.20, .85*h, d);empty.scale=(s,)*3
        box('ceramic catalog pad',x,y,0,.94,1.01,.034,'pad',.038)
        label('item '+key,f'{k+1:02d}   '+key.replace('_',' ').upper(),x,y-.428,.039,.048,'catalog',False)
    bpy.ops.object.camera_add(location=(0,-7.5,9.6));camera=target('Orthographic sheet')
    camera.rotation_euler=(Vector((0,0,.03))-camera.location).to_track_quat('-Z','Y').to_euler()
    camera.data.type='ORTHO';camera.data.ortho_scale=5.18;sc.camera=camera
    for k,loc,energy,size,color in [
        ('warm window',(-3.2,-3.8,6.3),630,4.0,(1,.83,.69)),
        ('winter sky fill',(3.8,-.7,4),360,4.5,(.69,.81,1)),
        ('soft rim',(1.2,3.2,5.4),480,3.2,(1,.9,.74))]:
        data=bpy.data.lights.new(k,'AREA');data.energy=energy;data.shape='DISK';data.size=size;data.color=color
        o=bpy.data.objects.new(k,data);group.objects.link(o);o.location=loc
        o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
    sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[1].default_value=.43
    sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
    sc.render.filepath='//records-preview.png'
    sc['readme']='Append REC / collections or use Asset Browser. Preview collections contain display-only scaled instances.'
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'konetsuchi-records.blend'),compress=True)
    sc.render.filepath=str(out/'records-preview.png')
    bpy.ops.render.render(write_still=True)

if __name__=='__main__':
    argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    out=(Path(argv[0]).resolve() if argv else Path(__file__).parent.resolve())
    out.mkdir(parents=True,exist_ok=True);bpy.ops.wm.read_factory_settings(use_empty=True)
    assets=build_assets()
    sc=bpy.context.scene
    if not sc.world:sc.world=bpy.data.worlds.new('studio world')
    assert len(assets)==14
    assert all(c.asset_data and len(c.objects)>0 and c.instance_offset.length==0 for c in assets.values())
    (out/'records.json').write_text(json.dumps({'category':'records','art_style':'Clay rounded forms and directional walnut texture','asset_count':len(ASSETS),'assets':[
       {'id':key,'name_ja':title,'collection':c.name,'nominal_size_m':[w,d,h],'pivot':[0,0,0],'front':'-Y','mesh_and_curve_parts':len(c.objects)}
       for key,title,w,d,h,c in ASSETS]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    build_preview(out)
