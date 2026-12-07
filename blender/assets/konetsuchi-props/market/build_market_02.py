"""Generate the small-screen market-prop collection for Konetsuchi, including a calibrated counter demo."""
import bpy, math, random, json, sys
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
from math import sin, cos, tau
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from palette import surface
from game_scale import game_surface,DETAIL_EXAGGERATION as EX,METERS_PER_REFERENCE_CELL as CELL,TARGET_PX_PER_CELL as PX

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
S=bpy.context.scene; S.name='見本 / 素材一覧'
S.unit_settings.system='METRIC'
C=S.collection; RNG=random.Random(83107); assets={}; entries=[]

leaf=game_surface('leaf-dark','23562c','377547','foliage')
lime=game_surface('leaf-light','78922d','b9bf54','foliage')
jade=game_surface('leaf-blue','15583f','357758','foliage')
white=game_surface('root-ivory','e4d8ac','fff1d5','produce')
gold=game_surface('corn-gold','efa81b','ffcf45','glossy_skin')
red=game_surface('berry-red','b81f34','ed4051','glossy_skin')
purple=game_surface('eggplant-purple','261345','54226b','glossy_skin')
pepper=game_surface('pepper-green','206446','5a9b53','glossy_skin')
sand=game_surface('root-sand','ad733a','d49c5c','produce')
brown=game_surface('shiitake-brown','693321','a5643b','produce')
wood=game_surface('varnish-cedar','995d34','c48751','wood',direction=(.30,6,7))
enamel=game_surface('enamel-milky-teal','347f7e','57a1a0','enamel')
cloth=game_surface('canvas-crimson','923c37','b75b49','cloth')
paper=surface('paper.ivory')
dark=surface('ink.madder','874b39',finish='matte')
studio=surface('studio.bisque')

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
def body(n,rings,m,segments=18,lobes=0,amp=0):
    v=[]
    for z,x,y,rx,ry in rings:
        for i in range(segments):
            a=i*tau/segments;k=1+amp*cos(a*lobes)
            v.append((x+rx*cos(a)*k,y+ry*sin(a)*k,z))
    f=[tuple(reversed(range(segments)))]
    for j in range(len(rings)-1):
        for i in range(segments):
            k=j*segments;ni=(i+1)%segments
            f.append((k+i,k+ni,k+ni+segments,k+i+segments))
    f.append(tuple(range(len(v)-segments,len(v))))
    o=mesh(n,v,f,m)
    mod=o.modifiers.new('Soft body','SUBSURF');mod.levels=1;mod.render_levels=1
    return o
def pointed(n,p,q,w,m,roll=.010,vein=False):
    a,b=Vector(p),Vector(q);side=(b-a).cross(Vector((0,0,1))).normalized()
    if side.length<.1:side=Vector((1,0,0))
    verts=[];faces=[]
    for i in range(8):
        t=i/7;mid=a.lerp(b,t);mid.z+=roll*sin(math.pi*t)
        ww=w*(.07+.93*sin(math.pi*t)**.78)*(1+.065*sin(12*t))
        for edge in (-1,0,1):
            v=mid+side*ww*edge;v.z-=.18*ww*abs(edge)
            verts.append(v)
        if i:
            for e in range(2):
                j=(i-1)*3+e;faces.append((j,j+1,j+4,j+3))
    o=mesh(n,verts,faces,m)
    mo=o.modifiers.new('Visible edge','SOLIDIFY');mo.thickness=.0013
    mo=o.modifiers.new('Hand-shaped leaf','SUBSURF');mo.levels=1;mo.render_levels=1
    if vein:
        mid=a.lerp(b,.53);mid.z+=roll+.001
        reed(n+' rib',[a+Vector((0,0,.002)),mid,b+Vector((0,0,.003))],.0024,white)
    return o
def calyx(n,x,y,z,r,m):
    for i in range(5):
        a=i*tau/5
        pointed(n,(x,y,z),(x+r*cos(a),y+r*sin(a),z-r*.24),r*.26,m,r*.2)
    reed(n+' thick stem',[(x,y,z),(x+.004,y,z+r*.42),(x+.011,y+.002,z+r*.66)],r*.12,m)
def instance(c,arg,xyz,rot=(0,0,0),s=1):
    ob=bpy.data.objects.new(arg,None);c.objects.link(ob);ob.instance_type='COLLECTION'
    ob.instance_collection=assets[arg];ob.location=xyz;ob.rotation_euler=rot;ob.scale=[s]*3;ob.empty_display_size=.025
    return ob

def corn():
    body('Golden cob',[(0,0,0,.021,.019),(.014,0,0,.025,.024),(.058,0,0,.027,.026),(.130,.003,0,.024,.024),(.184,.006,0,.017,.017),(.201,.008,0,.003,.003)],gold)
    for row in range(7):
        for side in range(8):
            a=side*tau/8+.05*(row%2);z=.030+row*.023;r=.027-.0012*max(0,row-2)
            u=uv('Graphic rows of kernels',(.004+cos(a)*r,sin(a)*r,z),(.0090,.0064,.010),gold,10)
            u.rotation_euler.z=a+math.pi*.5
    for i in range(5):
        a=i*tau/5;p=(.015*cos(a),.015*sin(a),.011)
        q=(.063*cos(a),.061*sin(a),.102+.022*sin(a))
        pointed('Oversize peeling husk',p,q,.024,lime if i%2==0 else leaf,.026,True)
def napa():
    body('Compressed pale napa heart',[(0,0,0,.032,.028),(.021,0,0,.053,.049),(.099,0,0,.076,.061),(.171,.003,0,.065,.056),(.215,.003,0,.038,.036),(.223,.003,0,.008,.008)],white,22)
    for i in range(9):
        a=i*2.399;h=.16+(i%3)*.020
        pointed('Napa broad outer leaf',(.029*cos(a),.029*sin(a),.019),
                (.075*cos(a),.072*sin(a),h),.033,lime if i%3 else leaf,.004,True)
    for i in range(6):
        a=i*tau/6
        pointed('Overlapping bright lobes',(.064*cos(a),.050*sin(a),.119),(.020*cos(a),.020*sin(a),.219),.033,lime if i%2 else white,.007)
def eggplant():
    body('Deep violet curved fruit',[(0,-.018,0,.018,.018),(.016,-.016,0,.034,.035),(.064,-.007,0,.039,.042),
         (.108,.013,0,.034,.034),(.157,.029,0,.024,.025),(.193,.035,0,.017,.018),(.200,.034,0,.006,.007)],purple,22)
    calyx('Oversize green crown',.035,0,.194,.024*EX,jade)
def capsicum():
    body('Four readable lobes',[(0,0,0,.023,.023),(.012,0,0,.032,.029),(.034,0,0,.038,.030),(.068,0,0,.039,.037),
         (.092,0,0,.030,.028),(.085,0,0,.009,.009)],pepper,20,4,.13)
    reed('Thick hooked stem',[(0,0,.086),(.004,0,.102),(.016,-.008,.123),(.028,-.012,.123)],.006*EX,leaf)
def turnip():
    for j,(x,y,k) in enumerate([(-.044,-.026,1),(.040,-.014,.92),(.003,.039,.83)]):
        uv('Round white turnip',(x,y,.034*k),(.042*k,.041*k,.034*k),white,16)
        reed('Low trailing root',[(x,y,.016),(x+.027,y-.009,.006),(x+.039,y-.018,.003)],.003,sand)
        for i in range(4):
            a=i*tau/4+j
            pointed('Fan of turnip greens',(x,y,.060*k),(x+.030*EX*cos(a),y+.031*EX*sin(a),(.110+.016*(i%2))*k),.016*k,leaf if i%2 else lime,.011)
def ginger():
    uv('Knotted base',(0,0,.034),(.063,.023,.026),sand,16)
    for a,d,z in [(.3,.058,.053),(1.9,.053,.055),(3.3,.056,.037),(4.9,.049,.052)]:
        x,y=d*cos(a),d*sin(a);o=uv('Stubby ginger branches',(x,y,z),(.041,.023,.022),sand,14);o.rotation_euler.z=a
        uv('Pale broken tip',(x+.036*cos(a),y+.036*sin(a),z),(.010,.016,.015),white,12).rotation_euler.z=a
    for x in [-.037,-.018,.008,.029]:
        reed('Broad segment marks',[(x,-.018,.037),(x+.004,0,.062),(x+.006,.018,.039)],.0018,brown)
def lotus():
    # Actual pierced holes on a visibly chunky cross-section.
    n=36;holes=6;rose=[]
    for i in range(holes):
        a=i*tau/holes
        cx,cy=.032*cos(a),.032*sin(a)
        rose.append([(cx+.0105*cos(j*tau/10),cy+.0105*sin(j*tau/10)) for j in range(10)])
    outer=[(.061*cos(j*tau/n),.060*sin(j*tau/n)) for j in range(n)]
    center=[(.0065*cos(j*tau/10),.0065*sin(j*tau/10)) for j in range(10)]
    from mathutils.geometry import delaunay_2d_cdt
    from mathutils import Vector
    loops=[outer]+rose+[center];flat=[];edges=[]
    for r in loops:
        k=len(flat);flat.extend(Vector(x) for x in r);edges.extend((k+i,k+(i+1)%len(r)) for i in range(len(r)))
    vv,ee,ff,*_=delaunay_2d_cdt(flat,edges,[],0,.00002)
    v=[(q.x,q.y,z) for z in (.002,.036) for q in vv];ln=len(vv)
    def good(q):
        if q.length>.0615:return False
        radii=[(rr[0][0]-.0105,rr[0][1],.0099) for rr in rose]+[(0,0,.0059)]
        return all((q.x-x)**2+(q.y-y)**2>r*r for x,y,r in radii)
    top=[tuple(t) for t in ff if good(sum((vv[i] for i in t),Vector((0,0)))/len(t))]
    faces=[tuple(i+ln for i in t) for t in top]+[tuple(reversed(t)) for t in top]
    from collections import Counter
    borders=Counter(tuple(sorted((t[i],t[(i+1)%len(t)]))) for t in top for i in range(len(t)))
    faces.extend((a,b,b+ln,a+ln) for (a,b),count in borders.items() if count==1)
    o=mesh('Lotus root slice, eight open shapes',v,faces,white,False)
    b=o.modifiers.new('Rounded cut side','BEVEL');b.width=.0014;b.segments=2
    o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    for t in [-.002,.038]:
        reed('Tan rim of root',[(.061*cos(i*tau/18),.060*sin(i*tau/18),t) for i in range(19)],.0031,sand)
def shiitake():
    for x,y,r,z in [(-.046,-.014,.035,.041),(.034,-.014,.040,.048),(0,.042,.035,.037)]:
        uv('Pale stout stem',(x,y,z*.40),(.010,.011,z*.45),white,12)
        uv('Big brown shiitake cap',(x,y,z),(r,r*.88,.019),brown,18)
        for a in [0,tau/3,2*tau/3]:
            reed('Illustrated pale cap crack',[(x+.006*cos(a),y+.005*sin(a),z+.019),
                    (x+.015*cos(a+.10),y+.015*sin(a+.10),z+.017),
                    (x+.022*cos(a-.12),y+.020*sin(a-.12),z+.015)],.0015,white)
def berry():
    # A clean red mass first; nine seeds max, exaggerated leafy star.
    for i,(x,y) in enumerate([(-.040,-.019),(.040,-.019),(.0,.039)]):
        body('Tapered strawberry',[(0,x,y,.004,.004),(.014,x,y,.014,.014),(.032,x,y,.023,.022),
                             (.046,x,y,.026,.024),(.052,x,y,.014,.014)],red,15)
        calyx('Big strawberry star',x,y,.050,.013*EX,leaf)
        for k in range(9):
            a=k*2.399;z=.023+.023*(k/8);r=.018+.007*(k/8)
            uv('Few cream seed dots',(x+r*cos(a),y+r*sin(a),z),(.0018,.0018,.0025),white,8)
def edamame():
    for j,(x,y) in enumerate([(-.048,-.023),(.038,.014),(0,.043)]):
        pts=[(x-.035,y,.015),(x-.012,y+.006,.019),(x+.016,y+.006,.018),(x+.039,y-.012,.013)]
        reed('Tapered dark pod contour',pts,.011,leaf)
        for k,p in enumerate(pts[1:]):
            uv('Three bright beans under skin',p,(.016,.013,.010),lime,12)
        reed('Pod sharp tail',[(x+.022,y-.004,.018),(x+.043,y-.014,.014),(x+.060,y-.024,.008)],.0042,jade)
def tray():
    cube('Flat enamel tray', (0,0,.011),(.352,.247,.022),enamel)
    for sy in (-1,1):
        cube('Blue rolled edge',(0,sy*.123,.043),(.367,.019,.064),enamel,.006)
        cube('Ivory lip',(0,sy*.124,.076),(.359,.021,.013),white,.004)
    for sx in (-1,1):
        cube('Rounded handle end',(sx*.174,0,.043),(.021,.245,.064),enamel,.006)
        reed('Loopy handle',[(sx*.176,-.045,.064),(sx*.205,-.021,.075),(sx*.205,.020,.075),(sx*.176,.044,.064)],.005,enamel)
def crate():
    for i in range(5):
        cube('Soft cedar bottom',(0,-.102+i*.051,.016),(.420,.047,.030),wood,.004)
    for z in (.046,.105):
        for y in (-.142,.142):cube('Wide slat',(0,y,z),(.433,.022,.049),wood,.004)
        for x in (-.206,.206):cube('End slat',(x,0,z),(.023,.277,.049),wood,.004)
    for x in (-.199,.199):
        for y in (-.130,.130):cube('Corner block',(x,y,.074),(.027,.030,.142),wood,.004)
def tote():
    body('Canvas folded gusset',[(0,0,0,.134,.071),(.020,0,0,.158,.080),(.150,0,0,.167,.085),
         (.196,0,0,.168,.084),(.190,0,0,.140,.065),(.146,0,0,.12,.058)],cloth,18)
    for sign in (-1,1):
        reed('Wide fabric handle',[(-.088,sign*.062,.168),(-.078,sign*.071,.251),(0,sign*.076,.286),
               (.075,sign*.072,.251),(.087,sign*.062,.168)],.011,cloth)
    cube('Cream sew-on patch',(0,-.083,.111),(.090,.006,.063),paper,.002)
def counter():
    for x in (-.469,.469):
        for y in (-.190,.190):cube('Cedar cabinet foot',(x,y,.133),(.058,.059,.267),wood)
    cube('Main produce table',(0,0,.286),(1.010,.459,.046),wood,.008)
    cube('Lower basket rail',(0,-.186,.169),(.95,.048,.074),wood,.006)
    instance(C,'short-crate',(-.260,.030,.31));instance(C,'enamel-tray',(.255,.021,.31))
    for i in range(4):
        x=-.405+i*.093
        instance(C,'eggplant-dark',(x,-.095,.369),(-1.34,0,.18*i),.88)
        x=.133+i*.079
        instance(C,'strawberries',(x,-.055+.101*(i%2),.340),(0,0,.29*i),.66)
    for x in (-.300,.26):
        instance(C,'short-crate',(x,0,.122),s=.87)
        cube('Small ivory price marker',(x,-.221,.325),(.092,.015,.032),paper,.002)
def harvest_bin():
    instance(C,'short-crate',(0,0,0),s=1.24)
    for j in range(3):
        x=-.158+j*.144
        instance(C,'corn-husk',(x,-.104,.067),(-1.25,0,.14*j),.88)
        instance(C,'green-pepper',(x,.082,.059),(0,0,.52*j),1.0)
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
    C=bpy.data.collections.new('Market | '+id);S.collection.children.link(C)
    fn();bpy.context.view_layer.update()
    pivot,dims=measure(C)
    for ob in C.objects:ob.location-=pivot
    C.asset_mark();C.use_fake_user=True;C.asset_data.description=f'{jp} / meters / Game scale'; C.asset_data.author='こね土の湯'
    for tag in ['Konetsuchi','Market','40–50px']:C.asset_data.tags.new(tag)
    C["dimensions_m"]=dims
    S.collection.children.unlink(C)
    entries.append(dict(id=id,label_ja=jp,type=typ,collection=C.name,dimensions_m=dims))
    assets[id]=C
spec=[
 ('corn-husk','とうもろこし','produce',corn),('napa','白菜','produce',napa),
 ('eggplant-dark','濃紫のなす','produce',eggplant),('green-pepper','ピーマン','produce',capsicum),
 ('turnip-bunch','葉つきのかぶ','produce',turnip),('ginger','しょうが','produce',ginger),
 ('lotus-cut','れんこんの輪切り','produce',lotus),('shiitake','しいたけ','produce',shiitake),
 ('strawberries','いちご','produce',berry),('edamame','枝豆','produce',edamame),
 ('enamel-tray','ホーロートレイ','fixture',tray),('short-crate','杉の浅木箱','fixture',crate),
 ('canvas-market-tote','帆布の買い物袋','fixture',tote),
 ('summer-crate','とうもろこしとピーマンの箱','display',harvest_bin),
 ('market-counter','なすといちごの平台','display',counter)]
for a in spec:add(*a)

def rig(sc,res,scale,loc,target,filename):
    sc.unit_settings.system='METRIC'
    sc.world=bpy.data.worlds.new(sc.name);sc.world.use_nodes=True
    bg=sc.world.node_tree.nodes.get('Background')
    bg.inputs[0].default_value=(.78,.87,1,1);bg.inputs[1].default_value=.25
    sc.render.engine='CYCLES';sc.cycles.samples=48 if res[0]>1000 else 96;sc.cycles.use_denoising=False;sc.cycles.max_bounces=5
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

C=bpy.data.collections.new('SHOWROOM | catalogue');S.collection.children.link(C)
for j,e in enumerate(entries):
    x=(j%5-2)*.61;y=(1-j//5)*.63
    dims=e['dimensions_m'];k=.37/max(dims)
    r=(-.62,0,.22) if e['id'] in ('corn-husk','eggplant-dark') else (0,0,.21)
    instance(C,e['id'],(x,y,.028),r,k)
    cube('Catalog ceramic slab',(x,y,.009),(.53,.55,.033),studio,.012)
cube('Studio ground',(0,0,-.027),(20,20,.05),studio)
cam=rig(S,(1620,1200),3.28,(0,-3.0,4.75),(0,0,.018),'market-sheet')
G=bpy.data.scenes.new('ゲーム縮尺 / 45px参考')
G.unit_settings.system='METRIC'
C=G.collection
# Axis-aligned screen-X; world basis keeps a projected .26m floor interval at 45 pixels.
camera_game=rig(G,(720,405),720*CELL/PX,(0,-3.15,3.48),(0,0,.21),'market-at-45px')
for i in range(-9,10):
    for j in range(-5,6):
        cube('Simulator grout grid',(i*CELL,j*CELL,-.028),(CELL-.004,CELL-.004,.054),studio,.002)
cube('Game floor grout',(0,0,-.052),(8,6,.05),paper,0)
instance(C,'market-counter',(-.54,.39,0))
instance(C,'summer-crate',(.45,-.05,0))
instance(C,'canvas-market-tote',(.84,-.06,0),(0,0,.12))
# A friendly row of actual size units, each aligned to the same foam shelf and reference grid.
cube('Single samples table',(0,-.69,.179),(2.79,.256,.044),wood,.008)
for j,e in enumerate(entries[:10]):
    r=(-1.45,0,.30) if e['id'] in ('corn-husk','eggplant-dark') else (0,0,.21)
    instance(C,e['id'],((j-4.5)*CELL,-.70,.21),r)
bpy.context.window.scene=G;bpy.context.view_layer.update()
a=world_to_camera_view(G,camera_game,Vector((0,0,0)))
b=world_to_camera_view(G,camera_game,Vector((CELL,0,0)))
pixel=round((b.x-a.x)*G.render.resolution_x,2)
assert 44.9<=pixel<=45.1,pixel
bpy.context.window.scene=S
S['instructions']='File > Append > market-02.blend > Collection > Market | ... . Game preview scene contains genuine instances.'
G['reference_cell_width_px']=pixel;G['reference_cell_meters']=CELL
bpy.ops.wm.save_as_mainfile(filepath=str(HERE/'market-02.blend'),compress=True)
(HERE/'market-02.json').write_text(json.dumps(dict(asset_file='market-02.blend',profile='screen-readable-01',
      units='meters',reference_cell_meters=CELL,reference_cell_width_px=pixel,assets=entries),ensure_ascii=False,indent=2)+'\n')
if '--render' in sys.argv:
    for sc in (G,S):
        bpy.context.window.scene=sc
        bpy.ops.render.render(write_still=True)
