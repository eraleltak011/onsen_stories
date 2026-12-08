"""Build modular record and everyday listening props for Konetsuchi."""
import bpy, math, json, sys
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
from math import sin, cos, tau
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from palette import surface
from game_scale import game_surface,METERS_PER_REFERENCE_CELL as CELL,TARGET_PX_PER_CELL as PX

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
S=bpy.context.scene; S.name='見本 / 素材一覧'
S.unit_settings.system='METRIC'
C=S.collection; assets={}; entries=[]

def mesh(n,v,f,m,smooth=True):
    d=bpy.data.meshes.new(n);d.from_pydata(v,[],f);d.update();o=bpy.data.objects.new(n,d);C.objects.link(o)
    d.materials.append(m)
    if smooth:
        for p in d.polygons:p.use_smooth=True
    return o
def cube(n,p,dims,m,r=.004):
    x,y,z=p;a,b,c=(d*.5 for d in dims)
    v=[(x+i*a,y+j*b,z+k*c) for k in (-1,1) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
    o=mesh(n,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,False)
    if r:
        b=o.modifiers.new("Rounded clay edge","BEVEL");b.width=r;b.segments=2
        o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o
def uv(n,p,s,m,detail=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=detail,ring_count=max(6,detail//2),location=p)
    o=bpy.context.object;o.name=n;o.data.materials.append(m);o.scale=s
    for x in list(o.users_collection):x.objects.unlink(o)
    C.objects.link(o)
    for poly in o.data.polygons:poly.use_smooth=True
    return o
def reed(n,pts,r,m):
    d=bpy.data.curves.new(n,'CURVE');d.dimensions='3D';d.resolution_u=5;d.bevel_resolution=1;d.bevel_depth=r
    sp=d.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
    for j,(b,co) in enumerate(zip(sp.bezier_points,pts)):
        b.co=co;b.handle_left_type='AUTO';b.handle_right_type='AUTO';b.radius=max(.33,1-j*.20)
    o=bpy.data.objects.new(n,d);C.objects.link(o);d.materials.append(m)
    return o
def instance(c,arg,xyz,rot=(0,0,0),s=1):
    ob=bpy.data.objects.new(arg,None);c.objects.link(ob);ob.instance_type='COLLECTION'
    ob.instance_collection=assets[arg];ob.location=xyz;ob.rotation_euler=rot;ob.scale=[s]*3;ob.empty_display_size=.025
    return ob

def measure(col):
    dg=bpy.context.evaluated_depsgraph_get()
    def walk(c,mat):
        for ob in c.objects:
            xf=mat@ob.matrix_basis
            if ob.instance_collection:
                yield from walk(ob.instance_collection,xf@Matrix.Translation(-ob.instance_collection.instance_offset))
            elif ob.type in {'MESH','CURVE','FONT'}:
                e=ob.evaluated_get(dg);m=e.to_mesh()
                if m:
                    for v in m.vertices:yield xf@v.co
                    e.to_mesh_clear()
    q=list(walk(col,Matrix.Identity(4)))
    lo=[min(v[k] for v in q) for k in range(3)]
    hi=[max(v[k] for v in q) for k in range(3)]
    return Vector(((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2])),[round(hi[k]-lo[k],4) for k in range(3)]
def add(id,jp,typ,fn):
    global C
    C=bpy.data.collections.new('Listening | '+id);S.collection.children.link(C)
    fn();bpy.context.view_layer.update()
    pivot,dims=measure(C)
    for ob in C.objects:ob.location-=pivot
    C.asset_mark();C.use_fake_user=True;C.asset_data.description=f'{jp} / meters / Game scale'; C.asset_data.author='こね土の湯'
    for tag in ['Konetsuchi','Listening','40–50px']:C.asset_data.tags.new(tag)
    C["dimensions_m"]=dims
    S.collection.children.unlink(C)
    entries.append(dict(id=id,label_ja=jp,type=typ,collection=C.name,dimensions_m=dims))
    assets[id]=C
def rig(sc,res,scale,loc,target,filename):
    sc.unit_settings.system='METRIC'
    sc.world=bpy.data.worlds.new(sc.name);sc.world.use_nodes=True
    bg=sc.world.node_tree.nodes.get('Background')
    bg.inputs[0].default_value=(.78,.87,1,1);bg.inputs[1].default_value=.25
    sc.render.engine='CYCLES';sc.cycles.samples=48 if res[0]>1000 else 80;sc.cycles.use_denoising=False;sc.cycles.max_bounces=5
    sc.render.resolution_x,sc.render.resolution_y=res
    sc.render.resolution_percentage=100
    cam=bpy.data.cameras.new(sc.name);ob=bpy.data.objects.new(sc.name,cam);sc.collection.objects.link(ob);sc.camera=ob
    ob.location=loc;ob.rotation_euler=(Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()
    cam.type='ORTHO';cam.ortho_scale=scale
    def light(n,at,power,size,tint):
        d=bpy.data.lights.new(n,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=tint
        ob=bpy.data.objects.new(n,d);sc.collection.objects.link(ob);ob.location=at
        ob.rotation_euler=(-ob.location).to_track_quat('-Z','Y').to_euler()
    light('Key, shop window',(-1.6,-2,2.8),240,2.20,(1,.96,.86))
    light('Edge, sky',(.8,1.8,2.9),220,2.0,(.80,.88,1))
    light('Counter fill',(1.8,-1.3,1.8),70,1.4,(1,.87,.75))
    sc.view_settings.view_transform='AgX'
    sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=-.10
    sc.render.image_settings.file_format='PNG';sc.render.filepath=f'//{filename}.png'
    return ob

wood=game_surface('varnish-cedar','995d34','c48751','wood',direction=(.30,6,7))
teal=game_surface('enamel-milky-teal','347f7e','57a1a0','enamel')
cloth=game_surface('canvas-crimson','923c37','b75b49','cloth')
paper=game_surface('listening-cream','f4dcab',kind='paper')
rust=game_surface('listening-vermilion','b43032',kind='paper')
navy=game_surface('listening-navy','173151',kind='paper')
sage=game_surface('listening-sage','537644',kind='paper')
yellow=game_surface('listening-mustard','eab13b',kind='paper')
violet=game_surface('listening-violet','644a82',kind='paper')
ivory=game_surface('listening-porcelain','efe0bd',kind='enamel')
vinyl=surface('listening.vinyl','1f222a',finish='vinyl',rough=.36,coat=.16,coat_rough=.32)
coffee=surface('listening.coffee','442316',finish='vinyl')
brass=surface('metal.brass')
studio=surface('studio.bisque')

def ring(n,p,outer,inner,depth,m,N=32,front=False):
    x,y,z=p
    if inner==0:
        v=[(r*cos(tau*i/N),r*sin(tau*i/N),a) for a in (-depth/2,depth/2) for i in range(N) for r in (outer,)]
        f=[tuple(reversed(range(N))),tuple(range(N,N*2))]
        f.extend((i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N))
    else:
        v=[(r*cos(tau*i/N),r*sin(tau*i/N),a) for r,a in ((outer,-depth/2),(outer,depth/2),(inner,-depth/2),(inner,depth/2)) for i in range(N)]
        f=[]
        for i in range(N):
            j=(i+1)%N
            f.extend(((i,j,N+j,N+i),(N+i,N+j,3*N+j,3*N+i),(2*N+j,2*N+i,3*N+i,3*N+j),(j,i,2*N+i,2*N+j)))
    o=mesh(n,v,f,m,False);o.location=p
    if front:o.rotation_euler.x=math.pi/2
    for poly in o.data.polygons:
        if abs(poly.normal.z)<.10:poly.use_smooth=True
    return o

def print_shape(n,xz,mat,y=-.009):
    mesh(n,[(x,y,z) for x,z in xz],[tuple(range(len(xz)))],mat,False)

def print_dot(n,x,z,r,m,y=-.010):
    ring(n,(x,y,z),r,0,.001,m,24,True)

def jacket(theme):
    bg,fg,alt={
      'moon':(navy,paper,yellow),'train':(sage,paper,navy),
      'beans':(rust,paper,yellow),'peaks':(paper,navy,sage),
      'groove':(violet,yellow,paper),
    }[theme]
    cube('Soft cardstock jacket',(0,0,.1575),(.315,.017,.315),bg,.005)
    cube('Bold title stripe',(-.037,-.009,.277),(.194,.002,.021),fg,.001)
    cube('Spine keyline',(-.141,-.009,.159),(.012,.002,.273),alt,.001)
    if theme=='moon':
        print_dot('Full moon',.037,.174,.064,alt)
        print_dot('Crescent mask',.067,.190,.056,bg,-.011)
        for i in range(3):
            cube('Oblique evening skyline',(.020,-.011,.064+i*.014),(.184-i*.04,.001,.005),fg,.0007)
    elif theme=='train':
        print_shape('Big cream train silhouette',[(-.103,.090),(.122,.090),(.122,.146),(.078,.198),(-.103,.198)],fg)
        for i in range(3):cube('Wide train windows',(-.065+i*.057,-.010,.161),(.041,.002,.044),alt,.002)
        for x in (-.063,.078):print_dot('Train wheel',x,.089,.024,alt,-.011)
    elif theme=='beans':
        print_shape('Wide cylindrical cup',[(-.081,.106),(.080,.106),(.090,.196),(-.091,.196)],fg)
        ring('Cup handle in print',(.084,-.010,.150),.041,.026,.001,fg,24,True)
        for x in (-.036,.036):cube('Steam mark',(x,-.011,.228),(.014,.001,.041),alt,.003)
        cube('Saucer line',(0,-.010,.087),(.213,.001,.012),alt,.002)
    elif theme=='peaks':
        print_shape('Broad mountain',[(-.120,.076),(-.024,.224),(.088,.076)],fg)
        print_shape('Second peak',[(-.027,.076),(.063,.187),(.139,.076)],alt,-.010)
        print_shape('Snowline',[(-.060,.169),(-.024,.224),(.017,.171),(-.024,.180)],paper,-.011)
    else:
        ring('Bold sleeve arcs',(.021,-.010,.155),.094,.070,.001,fg,32,True)
        print_dot('Center of spiral',.021,.155,.035,alt,-.011)
        print_shape('Open stroke',[(-.101,.049),(-.086,.031),(.151,.243),(.136,.262)],bg,-.012)

def single():
    ring('7-inch pressed disc',(0,0,.003),.089,.019,.006,vinyl,52)
    ring('Oversize cream label',(0,0,.006),.043,.019,.001,paper,40)
    ring('Cherry label ring',(0,0,.007),.035,.029,.001,rust,36)
    for i in range(4):
        r=.056+.008*i
        ring('Highlight groove',(0,0,.0061),r,r-.001,.0005,coffee,40)

def radio():
    cube('Cream radio body',(0,0,.108),(.365,.152,.181),ivory,.027)
    cube('Dark speaker and tuning bezel',(0,-.077,.105),(.318,.019,.137),vinyl,.011)
    for i in range(5):
        cube('Speaker slot',(-.085,-.088,.065+i*.017),(.103,.006,.006),wood,.002)
    cube('Readable tuner glass',(.080,-.088,.141),(.125,.006,.037),paper,.004)
    for i in range(4):cube('Bold tuning ticks',(.042+i*.024,-.092,.139),(.006,.003,.018),navy,.001)
    ring('Knob',(.089,-.098,.079),.029,0,.023,brass,24,True)
    for x in (-.121,.121):cube('Feet',(x,.022,.010),(.056,.09,.020),vinyl,.005)
    reed('Folded radio handle',[(-.107,.030,.195),(-.088,.030,.239),(.088,.030,.239),(.107,.030,.195)],.008,vinyl)

def cassette():
    cube('Cassette shell',(0,0,.007),(.107,.068,.014),navy,.004)
    cube('Apricot label',(0,.008,.015),(.085,.030,.003),yellow,.001)
    cube('Tape window',(0,-.001,.018),(.060,.013,.004),vinyl,.002)
    for x in (-.019,.019):
        ring('Oversize reel windows',(x,-.001,.021),.009,.004,.003,paper,16)

def case():
    cube('Travel case bottom',(0,0,.072),(.378,.309,.144),cloth,.017)
    cube('Travel case lid',(0,0,.154),(.380,.312,.030),cloth,.014)
    cube('Cream binding stripe',(0,-.156,.145),(.345,.009,.010),paper,.002)
    for x in (-.116,.116):cube('Square brass clasp',(x,-.161,.133),(.041,.012,.036),brass,.004)
    reed('Thick carry handle',[(-.078,-.162,.091),(-.057,-.206,.089),(.057,-.206,.089),(.078,-.162,.091)],.010,vinyl)

def cup():
    ring('Saucer broad white lip',(0,0,.010),.077,0,.020,ivory,36)
    ring('Cafe cup base',(0,0,.032),.041,0,.030,ivory,36)
    ring('Cafe cup wall',(0,0,.051),.045,.039,.060,ivory,36)
    ring('Coffee surface',(0,0,.070),.039,0,.003,coffee,36)
    ring('Teal piping on rim',(0,0,.082),.0455,.040,.004,teal,36)
    h=ring('Cup handle',(.046,0,.051),.027,.018,.011,ivory,24,True)
    h.location.x+=.007

def tin():
    ring('Teal coffee can',(0,0,.078),.054,0,.156,teal,32)
    ring('Cream paper band',(0,0,.081),.0545,.054,.063,paper,32)
    ring('Rolled brass lid',(0,0,.156),.056,0,.016,brass,32)
    ring('Coffee roundel',(0,-.055,.081),.030,0,.003,rust,24,True)
    print_shape('Tin logo',[(-.011,.072),(.010,.072),(.015,.090),(-.015,.090)],paper,-.058)

def mags():
    for i,(m,r,x) in enumerate(((navy,-.13,-.010),(sage,.18,.019),(yellow,-.08,.005))):
        p=i*.018
        for name,at,sz,b in [('Cover',(x,0,p+.009),(.216,.277,.018),m),
                             ('Page block',(x,0,p+.009),(.207,.279,.011),paper)]:
            cube(name,at,sz,b,.003).rotation_euler.z=r
    cube('Headline strip',(-.012,.077,.055),(.153,.024,.003),rust,.002)
    cube('Large cover illustration',(.003,-.005,.055),(.120,.097,.003),navy,.002)

def side_table():
    cube('Soft edge varnished top',(0,0,.274),(.53,.355,.042),wood,.012)
    for x in (-.214,.214):
        for y in (-.132,.132):
            cube('Squat tapered reading table leg',(x,y,.130),(.054,.051,.260),wood,.010).rotation_euler.y=.083*(1 if x>0 else -1)
    cube('Magazine lower tray',(0,0,.089),(.474,.303,.030),wood,.006)

def rack():
    cube('Display front bar',(0,-.063,.027),(.389,.035,.054),wood,.008)
    cube('Display rear block',(0,.049,.072),(.386,.083,.144),wood,.008)
    cube('Rail bottom',(0,0,.017),(.390,.162,.03),wood,.006)
    for x in (-.172,.172):
        cube('Side brass button',(x,-.082,.034),(.025,.006,.017),brass,.004)

def jukebox():
    cube('Jukebox cabinet',(0,0,.388),(.48,.26,.722),wood,.065)
    ring('Biscuit rounded head',(0,-.137,.652),.228,0,.043,ivory,36,True)
    cube('Aqua selector face',(0,-.153,.551),(.348,.024,.220),teal,.020)
    for y,z in [(-.169,.622),(-.171,.567)]:
        for i in range(4):cube('Oversize selection keys',(-.112+i*.075,y,z),(.044,.016,.032),paper if i%2 else yellow,.006)
    cube('Wine cloth speaker grille',(0,-.151,.289),(.316,.027,.277),cloth,.023)
    for x in (-.093,0,.093):cube('Speaker bars',(x,-.168,.280),(.020,.017,.238),brass,.006)
    cube('Heavy chassis plinth',(0,0,.045),(.52,.287,.09),navy,.014)

def listening_shelf():
    instance(C,'side-table',(0,0,0))
    instance(C,'sleeve-rack',(0,.038,.298))
    instance(C,'jacket-midnight',(-.096,.022,.320),(-.22,0,-.10),.77)
    instance(C,'jacket-coffee',(.103,.049,.341),(-.25,0,.16),.71)
    instance(C,'jacket-train',(.055,.104,.342),(-.20,0,-.17),.64)
    instance(C,'magazines',(0,-.045,.108),s=.80)
    instance(C,'seven-inch',(.134,-.113,.299),s=.68)

def cafe_corner():
    instance(C,'side-table',(0,0,0))
    instance(C,'radio',(-.095,.040,.298),(0,0,-.13),.82)
    instance(C,'coffee-cup',(.151,-.075,.298),s=.90)
    instance(C,'coffee-tin',(.150,.082,.298),s=.83)
    instance(C,'cassette',(-.110,-.114,.298),(0,0,.28))
    instance(C,'cassette',(-.053,-.120,.319),(0,0,-.31),.95)

spec=[
 ('jacket-midnight','LPジャケット：夜更けの月','record',lambda:jacket('moon')),
 ('jacket-train','LPジャケット：田園鉄道','record',lambda:jacket('train')),
 ('jacket-coffee','LPジャケット：喫茶時間','record',lambda:jacket('beans')),
 ('jacket-peaks','LPジャケット：雪山の朝','record',lambda:jacket('peaks')),
 ('jacket-groove','LPジャケット：紫のグルーヴ','record',lambda:jacket('groove')),
 ('seven-inch','穴あり7インチ盤','record',single),
 ('sleeve-rack','木製ジャケットスタンド','fixture',rack),
 ('record-case','布張りのレコードケース','fixture',case),
 ('radio','クリーム色の卓上ラジオ','object',radio),
 ('cassette','カセットテープ','object',cassette),
 ('coffee-cup','喫茶カップと受け皿','object',cup),
 ('coffee-tin','ホーローのコーヒー缶','object',tin),
 ('magazines','雑誌三冊','object',mags),
 ('side-table','ニス木目のローテーブル','fixture',side_table),
 ('jukebox','丸窓ジュークボックス','fixture',jukebox),
 ('listening-shelf','LP試聴棚セット','set',listening_shelf),
 ('cafe-corner','喫茶店のラジオ卓セット','set',cafe_corner),
]
for args in spec:add(*args)
C=bpy.data.collections.new('SHOWROOM | catalogue');S.collection.children.link(C)
for j,e in enumerate(entries):
    x=(j%5-2)*.65;y=(1.5-j//5)*.70
    k=.45/max(e['dimensions_m'])
    instance(C,e['id'],(x,y,.032),(0,0,.14),k)
    cube('Ceramic display tile',(x,y,.013),(.58,.62,.032),studio,.012)
cube('Studio ground',(0,0,-.027),(20,20,.050),studio)
rig(S,(1480,1320),3.55,(0,-3.05,4.8),(0,0,.070),'listening-sheet')
G=bpy.data.scenes.new('ゲーム縮尺 / 45px参考');C=G.collection
cam=rig(G,(720,405),720*CELL/PX,(0,-3.15,3.48),(0,0,.22),'listening-at-45px')
for i in range(-8,9):
    for j in range(-5,6):
        cube('45px floor reference',(i*CELL,j*CELL,-.027),(CELL-.004,CELL-.004,.054),studio,.001)
cube('Game grout',(0,0,-.052),(8,6,.05),paper,0)
instance(C,'listening-shelf',(-.88,.11,0),(0,0,.12))
instance(C,'jukebox',(-.18,.28,0),(0,0,.20))
instance(C,'cafe-corner',(.44,.03,0),(0,0,.12))
instance(C,'record-case',(1.12,.17,0),(0,0,-.10))
cube('Long timber jacket table',(0,-.72,.19),(2.37,.43,.057),wood,.010)
for j,e in enumerate(entries[:5]):
    instance(C,e['id'],((j-2)*.384,-.68,.22),(-.31,0,.07))
instance(C,'seven-inch',(1.08,-.69,.220))
bpy.context.window.scene=G;bpy.context.view_layer.update()
a=world_to_camera_view(G,cam,Vector((0,0,0)));b=world_to_camera_view(G,cam,Vector((CELL,0,0)))
pixel=round((b.x-a.x)*G.render.resolution_x,2)
assert pixel==45.0,pixel
G['reference_cell_width_px']=pixel
bpy.context.window.scene=S
S['instructions']='File > Append > listening.blend > Collection > Listening | ...'
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'listening.blend'),compress=True)
(HERE/'listening.json').write_text(json.dumps(
    dict(asset_file='listening.blend',units='meters',reference_cell_meters=CELL,reference_cell_width_px=pixel,assets=entries),
    ensure_ascii=False,indent=2)+'\n')
if '--render' in sys.argv:
    for sc in (G,S):
        bpy.context.window.scene=sc
        bpy.ops.render.render(write_still=True)
