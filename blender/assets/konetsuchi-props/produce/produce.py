"""Build a reusable Blender produce library (meters). Run: blender -b -t 4 --python produce.py -- --render"""
import bpy, math, random, json, sys, os
from mathutils import Vector
from pathlib import Path
from math import sin, cos, pi, tau
OUT=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.unit_settings.system='METRIC'
s.render.engine='CYCLES'; s.cycles.samples=18; s.cycles.use_denoising=False; s.cycles.max_bounces=5
s.render.resolution_x=1920; s.render.resolution_y=1180; s.render.resolution_percentage=100
s.view_settings.view_transform='AgX'
s.world=bpy.data.worlds.new('午前の売り場');s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.78,.85,1,1)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.25
rng=random.Random(1557)
current=s.collection
assets=[]
def col(hex):
    u=[int(hex[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in u)
def m(name,a,b=None,scale=19,rough=.68,bump=.12,sss=.034,axis=(1,1,1),distance=.0012):
    mat=bpy.data.materials.new('こね土｜'+name);mat.diffuse_color=(*col(a),1);mat.use_nodes=True
    n,l=mat.node_tree.nodes,mat.node_tree.links
    p=n.get('Principled BSDF');p.inputs['Roughness'].default_value=rough;p.inputs['Subsurface Weight'].default_value=sss
    o=n.new('ShaderNodeTexCoord');t=n.new('ShaderNodeVectorMath');t.operation='MULTIPLY';t.inputs[1].default_value=axis
    l.new(o.outputs['Generated'],t.inputs[0]);noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=scale
    noise.inputs['Detail'].default_value=2.0;l.new(t.outputs['Vector'],noise.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.17;r.color_ramp.elements[0].color=(*col(a),1)
    r.color_ramp.elements[1].position=.82;r.color_ramp.elements[1].color=(*col(b or a),1)
    l.new(noise.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],p.inputs['Base Color'])
    bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=distance
    l.new(noise.outputs['Fac'],bu.inputs['Height']);l.new(bu.outputs[0],p.inputs['Normal'])
    return mat
green=m('葉・青菜','3b6933','79964c');kale=m('葉・表','578545','a0b765');lime=m('葉・芯','a7b971','d9df9f')
vein=m('葉脈','97a971','b7c18c');darkgreen=m('深緑','254c38','599153',rough=.43)
broc=m('ブロッコリー蕾','294d30','67865a',scale=32,distance=.00065)
mint=m('白い葉脈','bbc5a0','e4e3bf');cream=m('大根','c8c8a9','fff2d7',rough=.51)
ori=m('にんじん','c35a27','e6943a',scale=10,rough=.55,axis=(1,1,.28))
oril=m('にんじんの小傷','9a4521','b7723a');egg=m('なすの皮','3f2659','6e477e',rough=.31)
eggcap=m('なすのへた','3a4334','627a47');red=m('トマト','ae312d','e05c43',rough=.41)
cherry=m('ミニトマト','c53826','f36535',rough=.38);pota=m('じゃがいもの皮','887052','c6a279',scale=15)
soil=m('皮のくぼみ','63513f','887057');onion=m('玉ねぎの皮','9d6234','d8a563',axis=(2.6,2.6,.15),rough=.50)
onions=m('玉ねぎの筋','b5824f','d4ad71',rough=.56);paprika=m('黄パプリカ','db8a32','f1c948',rough=.42)
leek=m('長ねぎの青','517f63','8eaf71',axis=(3,3,.12));white=m('長ねぎの白','c5cdb1','eeeac8',axis=(2,2,.12))
pump=m('かぼちゃの緑','2f5043','72865e',rough=.61);stripe=m('かぼちゃ縦筋','577353','899865')
root=m('根と蔓','95734b','c39e68');mush=m('しめじ傘','7d6653','bda385',rough=.64)
shime=m('しめじ軸','ccc3a3','f5ebd0');cedar=m('杉板・縦目','865d3e','c3966a',axis=(.17,8,6),bump=.15,distance=.002)
cedar2=m('杉木口','bf9971','d2b086',axis=(5,.22,3));metal=m('古い金具','545653','7b837e',rough=.42)
paper=m('段ボール','ad8a57','d9bd8c');ink=m('値札インク','874b39','874b39');chalk=m('値札紙','e8deb8','fff1ce')
tray=m('青果ケース樹脂','3f6d6d','648f86',rough=.67)
plinth=m('展示プレート','dfc9aa','ead8bc',bump=.02,sss=0)
sweet=m('紫いもの皮','744051','aa5d72',scale=19,rough=.67);redapple=m('りんごの皮','9f292d','df6250',scale=8,rough=.38);applef=m('赤に残る黄色','c88438','edb459',scale=17,rough=.46)
floor=m('背景','c9b9a4','d6c9b5',bump=.02,sss=0)
def obj(o,name,material):
    o.name=name
    for c in list(o.users_collection): c.objects.unlink(o)
    current.objects.link(o)
    if material: o.data.materials.append(material)
    return o
def mesh(name,v,f,ma,smooth=True):
    d=bpy.data.meshes.new(name);d.from_pydata(v,[],f);d.update()
    o=obj(bpy.data.objects.new(name,d),name,ma)
    if smooth:
        for p in d.polygons:p.use_smooth=True
    return o
def box(name,p,wh,ma,bevel=.002):
    x,y,z=p; a,b,c=(v/2 for v in wh)
    v=[(x+i*a,y+j*b,z+k*c) for k in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    o=mesh(name,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],ma,False)
    if bevel:
        b=o.modifiers.new('指で丸めたふち','BEVEL');b.width=bevel;b.segments=3
        b=o.modifiers.new('面法線','WEIGHTED_NORMAL')
    return o
def uv(name,p,r,ma,seg=14,ring=9,distort=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=ring,location=p)
    o=obj(bpy.context.object,name,ma)
    for v in o.data.vertices:
        d=1+distort*(sin(v.co.x*11+v.co.z*9)+cos(v.co.y*8-v.co.z*7))*.5
        for k in range(3):v.co[k]*=r[k]*d
    for poly in o.data.polygons:poly.use_smooth=True
    return o
def line(name,points,r,ma):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.resolution_u=10;c.bevel_depth=r;c.bevel_resolution=2
    sp=c.splines.new('BEZIER');sp.bezier_points.add(len(points)-1)
    for i,(a,p) in enumerate(zip(sp.bezier_points,points)):
        a.co=p;a.handle_left_type='AUTO';a.handle_right_type='AUTO';a.radius=max(.16,1-.75*i/(len(points)-1))
    return obj(bpy.data.objects.new(name,c),name,ma)
def form(name,rings,ma,lobes=0,amp=0,n=36):
    # rings contain z, x, y and radii; smallest tip is closed without a sharp singularity.
    v=[]
    for z,x,y,rx,ry in rings:
        for i in range(n):
            a=i*tau/n;l=1+amp*cos(lobes*a)+.014*sin(3*a+z*85)
            v.append((x+rx*cos(a)*l,y+ry*sin(a)*l,z))
    f=[tuple(reversed(range(n)))]
    f += [(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(rings)-1) for i in range(n)]
    f += [tuple(range(len(v)-n,len(v)))]
    o=mesh(name,v,f,ma); sub=o.modifiers.new('粘土の丸み','SUBSURF');sub.levels=1;sub.render_levels=1
    return o
def leaf(name,base,tip,width,ma,phase=0,arch=.012,veins=False):
    a,b=Vector(base),Vector(tip);d=b-a;side=d.cross(Vector((0,0,1))).normalized()
    if side.length<.01:side=Vector((1,0,0))
    v=[];mids=[];f=[]
    for j in range(10):
        t=j/9;mid=a+d*t;mid.z+=arch*sin(pi*t);mids.append(mid.copy())
        w=width*(.055+.945*sin(pi*t)**.87)*(1+.08*sin(j*2.8+phase))
        for k in [-1,-.5,0,.5,1]:
            q=mid+side*(k*w);q.z+=abs(k)**1.6*(.004*sin(j*1.95+phase)-w*.19)
            v.append(q)
        if j:
            for k in range(4):
                i=(j-1)*5+k;f.append((i,i+1,i+6,i+5))
    o=mesh(name,v,f,ma);mo=o.modifiers.new('葉の厚み','SOLIDIFY');mo.thickness=.00065
    mo=o.modifiers.new('手で丸める','SUBSURF');mo.levels=1;mo.render_levels=1
    if veins:
        line('葉の主脈',[p+Vector((0,0,.001)) for p in mids[::2]]+[mids[-1]],.0011,vein)
        for j in [2,4,6]:
            for sign in [-1,1]:
                p=mids[j]+Vector((0,0,.001));q=mids[j+1]+side*width*.55*sign
                line('葉脈の枝',[p,p.lerp(q,.49)+Vector((0,0,.001)),q],.00048,vein)
    return o
def star(name,x,y,z,R,ma,N=5):
    for j in range(N):
        a=j*tau/N+.38
        leaf(name,(x,y,z),(x+R*cos(a),y+R*sin(a),z-.004),R*.20,ma,a,.003)
    line('へたの軸',[(x,y,z-.002),(x+.001,y,z+.012),(x+.004,y+.002,z+.016)],R*.11,ma)
def patch(x,y,z,rings):
    return [(z+h,x+x2,y+y2,rx,ry) for h,x2,y2,rx,ry in rings]
def asset(id,jp,common,build,group='野菜'):
    global current
    current=bpy.data.collections.new('Produce | '+id);s.collection.children.link(current)
    build(); bpy.context.view_layer.update()
    deps=bpy.context.evaluated_depsgraph_get()
    pts=[]
    for ob in current.objects:
        if ob.type not in ('MESH','CURVE','FONT'):continue
        e=ob.evaluated_get(deps); me=e.to_mesh()
        if me:
            pts.extend(ob.matrix_world@v.co for v in me.vertices)
            e.to_mesh_clear()
    lo=Vector(tuple(min(p[i] for p in pts) for i in range(3)));hi=Vector(tuple(max(p[i] for p in pts) for i in range(3)))
    off=Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))
    for ob in current.objects:ob.location-=off
    dims=[round((hi[i]-lo[i])*100,1) for i in range(3)]
    current.asset_mark(); current.asset_data.description=f'{jp} / {common} / cm: {dims} / center base origin'
    current.asset_data.author='こね土の湯'
    for tag in ('Konetsuchi','Produce',group): current.asset_data.tags.new(tag)
    current['dimensions_cm']=dims;current['orientation']='Z up / centered footprint / bottom at Z=0'
    current.use_fake_user=True;s.collection.children.unlink(current)
    assets.append(dict(id=id,label=jp,english=common,collection=current.name,category=group,dimensions_cm=dims))
def daikon():
    form('曲がりのある根',[(0,0,0,.005,.006),(.012,-.003,0,.010,.011),(.055,-.010,0,.022,.025),(.155,-.006,0,.032,.034),(.245,.013,0,.034,.035),(.288,.021,0,.026,.025),(.295,.022,0,.011,.013)],cream)
    for i in range(6):
        a=i*tau/6;leaf('大根葉',(.022,0,.289),(.025+.093*cos(a),.086*sin(a),.363+rng.uniform(0,.035)),.014,kale,a,.026,True)
    for j in range(7):
        a=j*2.1; z=.042+j*.027;r=.019+j*.002
        x=-.007+r*cos(a);y=r*sin(a)
        line('細い根毛',[(x,y,z),(x+.006*cos(a),y+.007*sin(a),z-.009),(x+.009*cos(a),y+.010*sin(a),z-.014)],.00049,root)
def carrot():
    form('にんじん本体',[(0,-.024,0,.003,.004),(.018,-.020,0,.007,.006),(.075,-.011,0,.013,.015),(.124,0,0,.023,.023),(.173,.003,0,.025,.024),(.195,.006,0,.014,.015),(.198,.007,0,.007,.006)],ori)
    for k in range(10):
        a=k*2.33; z=.066+k*.011;r=.014+(z-.066)*.10;x=-.012+(z-.066)*.163
        points=[(x+r*cos(t+a),r*sin(t+a),z+t*.003) for t in [-.24,0,.28]]
        line('皮の浅い横筋',points,.00043,oril)
    for k in range(5):
        a=k*tau/5;A=Vector((.006,0,.191));B=Vector((.007+.051*cos(a),.049*sin(a),.253+rng.random()*.024))
        line('人参の細い軸',[A,A.lerp(B,.5)+Vector((0,0,.012)),B],.00175,green)
        for j in [.39,.56,.70,.86]:
            p=A.lerp(B,j);p.z+=.006
            for e in [-1,1]:leaf('切れ込み葉',p,p+Vector((.018*cos(a+e*.78),.018*sin(a+e*.78),.012)),.004,kale,a,.005)
def eggplant():
    form('なす・先太り',[(0,-.009,0,.014,.015),(.009,-.008,0,.026,.028),(.032,-.006,0,.036,.037),(.071,.001,0,.038,.041),(.111,.013,0,.031,.030),(.155,.020,0,.023,.024),(.182,.023,0,.017,.017),(.187,.022,0,.007,.007)],egg)
    star('紫なすのへた',.022,0,.181,.022,eggcap)
def tomato(ma=red,cx=0,cy=0,S=1):
    form('ふっくらした房',[(z*S,cx,cy,a*S,b*S) for z,a,b in [(0,.016,.016),(.007,.029,.029),(.024,.044,.043),(.052,.046,.041),(.069,.031,.030),(.070,.014,.014),(.064,.005,.005)]],ma,5,.051)
    star('トマトの星形へた',cx,cy,.069*S,.023*S,darkgreen)
def cherry_pack():
    for x,y,sc in [(-.041,-.020,.54),(0,-.012,.48),(.039,-.01,.53),(-.020,.024,.46),(.021,.028,.50)]:
        tomato(cherry,x,y,sc)
    line('房の曲がった蔓',[(-.032,-.018,.049),(-.018,.011,.061),(.017,.019,.059),(.038,-.011,.049)],.003,green)
def potato():
    for k,(x,y,z,r) in enumerate([(-.046,-.014,.035,.044),(.032,-.018,.035,.043),(.005,.040,.034,.037)]):
        o=uv('芋のいびつな形',(x,y,z),(r,r*.78,r*.74),pota,22,13,.13);o.rotation_euler.z=k*1.28
        for i in range(7):
            a=i*tau/7+k;f=.52+rng.random()*.38
            uv('芋の芽跡',(x+cos(a)*r*f,y+sin(a)*r*.72*f,z+r*.68*math.sqrt(1-f*f)),(.0037,.0028,.0018),soil,8,6,.16)
def bulb(x=0,y=0,S=1):
    form('玉ねぎの丸い鱗茎',[(z*S,x,y,a*S,b*S) for z,a,b in [(0,.011,.012),(.005,.024,.025),(.024,.041,.039),(.052,.046,.043),(.074,.036,.035),(.085,.019,.017),(.096,.009,.009),(.104,.006,.007)]],onion,7,.030)
    for i in range(12):
        a=i*tau/12
        pts=[(x+cos(a)*r*S,y+sin(a)*r*.96*S,z*S) for r,z in [(.022,.009),(.039,.032),(.044,.055),(.035,.077),(.010,.097)]]
        line('薄皮のすじ',pts,.00048,onions)
    for i in range(6):
        a=i*tau/6;line('玉ねぎ根',[(x,y,.006),(x+cos(a)*.010,y+sin(a)*.010,.001),(x+cos(a)*.016,y+sin(a)*.016,0)],.00065,root)
def cabbage():
    uv('キャベツの結球',(0,0,.083),(.083,.082,.075),lime,22,14,.055)
    for ring,N in enumerate((7,6,5)):
        for j in range(N):
            a=j*tau/N+ring*.58
            start=(.013*cos(a),.013*sin(a),.015+ring*.037)
            end=(cos(a)*(.086-ring*.024),sin(a)*(.084-ring*.022),.090+ring*.041+rng.uniform(-.009,.010))
            leaf('外葉の重なり',start,end,.053-ring*.007,[green,kale,lime][ring],a,.001,True)
    for j in range(5):
        a=j*tau/5
        leaf('淡い頂葉',(.024*cos(a),.024*sin(a),.141),(-.030*cos(a),-.029*sin(a),.148),.024,mint,a,.016)
def broccoli():
    form('ブロッコリー太い軸',[(0,0,0,.020,.019),(.029,0,0,.022,.019),(.074,0,0,.025,.022),(.112,0,0,.031,.031)],vein,n=24)
    for j in range(9):
        a=j*2.399;d=.018+.044*(j/9)**.7;x=d*cos(a);y=d*sin(a);z=.135-.032*j/9
        line('分岐した花茎',[(0,0,.055),(x*.67,y*.66,.086),(x,y,z)],.009,vein)
        blob=uv('濃い花蕾のかたまり',(x,y,z),(.032,.029,.027),broc,16,10,.14)
        for i in range(16):
            t=i*2.399 ;l=(i/15)**.64;H=math.sqrt(max(0,1-l*l))
            r=rng.uniform(.0039,.0072)
            uv('小さい蕾',(x+.030*l*cos(t),y+.027*l*sin(t),z+.025*H),(r,r*.90,r*.80),broc,8,6,.19)
    for a in [1,3,5]:leaf('ブロッコリーの小さな葉',(.007,0,.039),(.071*cos(a),.071*sin(a),.067),.017,green,a,.011,True)
def cucumber():
    form('微妙に曲がったきゅうり',[(z,x,0,a,b) for z,x,a,b in [(0,-.024,.006,.007),(.018,-.017,.014,.014),(.060,-.001,.015,.015),(.110,.010,.015,.015),(.165,.008,.014,.013),(.203,-.002,.011,.011),(.214,-.006,.006,.007)]],darkgreen,8,.04)
    for i in range(35):
        z=.018+i*.0052;a=i*2.399
        x=.011-.031*((z-.124)/.124)**2
        uv('細かなきゅうり突起',(x+.0136*cos(a),.0134*sin(a),z),(.0015,.0016,.0018),kale,8,6,.1)
    line('短いきゅうり軸',[(-.006,0,.213),(-.007,0,.222),(-.010,0,.228)],.0028,green)
def pepper():
    form('パプリカの黄いろい肩',[(z,0,0,a,b) for z,a,b in [(0,.017,.015),(.011,.032,.028),(.045,.036,.031),(.077,.039,.037),(.093,.029,.028),(.087,.016,.015),(.088,.005,.005)]],paprika,4,.118)
    line('折れ曲がる太いへた',[(0,0,.085),(.001,0,.100),(.008,-.004,.116),(.016,-.015,.121)],.007,green)
def squash():
    form('筋のある小かぼちゃ',[(z,0,0,a,b) for z,a,b in [(0,.039,.038),(.018,.073,.068),(.046,.100,.092),(.096,.103,.101),(.134,.084,.078),(.143,.055,.054),(.136,.024,.024),(.135,.009,.011)]],pump,9,.105)
    for j in range(9):
        a=(j+.5)*tau/9
        line('皮の縦筋',[(r*cos(a),r*sin(a),z) for r,z in [(.044,.009),(.081,.036),(.094,.074),(.084,.109),(.039,.137)]],.001, stripe)
    form('乾いた角ばりのある軸',[(.134,0,0,.015,.017),(.148,.003,0,.010,.009),(.169,.014,0,.009,.007)],root,5,.08,20)
def scallion():
    for i in range(3):
        x=.028*(i-1);y=.014*sin(i*2)
        line('長ねぎの白い軸',[(x,y,.002),(x+.004,y,.071),(x+.002,y,.154),(x-.005,y,.207)],.011,white)
        for j in range(2):
            p=x+(j-.5)*.010
            line('長ねぎのふたまた青葉',[(x,y,.155),(p,y,.231),(p+(j-.5)*.019,y-.006,.285),(p+(j-.5)*.034,y-.018,.332-i*.016)],.008,leek)
        for j in range(5):
            a=j*tau/5;line('根の糸',[(x,y,.009),(x+.008*cos(a),y+.009*sin(a),.004),(x+.014*cos(a),y+.012*sin(a),0)],.00066,root)
def shimeji():
    uv('株の土台',(0,0,.022),(.040,.029,.027),shime,16,10,.11)
    for j in range(11):
        a=j*2.399;f=((j+.5)/11)**.55;x=.066*f*cos(a);y=.051*f*sin(a);z=.107-.064*f+rng.uniform(.004,.020)
        line('湾曲した白い軸',[(x*.22,y*.27,.013),(x*.61,y*.64,z*.61),(x,y,z)],.0074,shime)
        w=rng.uniform(.014,.024)
        uv('白いひだ面',(x,y,z-.002),(w*.95,w*.84,w*.29),shime,16,10,.10)
        uv('傘の茶色い丸み',(x,y,z+.005),(w,w*.88,w*.50),mush,18,10,.10)
def radish():
    for j,(x,y) in enumerate([(-.033,-.008),(.037,-.014),(.003,.033)]):
        form('二十日大根',patch(x,y,0,[(0,0,0,.003,.003),(.011,0,0,.015,.017),(.029,0,0,.024,.025),(.048,0,0,.017,.018),(.054,0,0,.006,.005)]),red,3,.03)
        line('小さなひげ根',[(x,y,.011),(x-.006,y,.004),(x-.012,y+.003,0)],.0012,cream)
        for i in range(4):
            a=i*tau/4+j;leaf('ラディッシュ葉',(x,y,.049),(x+.033*cos(a),y+.033*sin(a),.095+i*.005),.012,kale,a,.010,True)
def crate():
    for i in range(6):
        x=-.215+i*.086;box('すのこ板',(x,0,.025),(.081,.34,.021),cedar2,.0028)
    for sx in [-1,1]:
        for sy in [-1,1]:
            box('四隅の支柱',(sx*.247,sy*.163,.087),(.036,.037,.173),cedar,.003)
    for i in range(3):
        z=.049+.046*i
        for sy in [-1,1]:
            box('長い横板',(0,sy*.179,z),(.530,.020,.035),cedar,.003)
            for sx in [-1,1]:
                uv('埋め込み釘',(sx*.244,sy*.191,z),(.0032,.0015,.0032),metal,10,6)
        for sx in [-1,1]:
            for y,D in ([(-.092,.153),(.092,.153)] if i==2 else [(0,.337)]):
                box('持ち手つき端板',(sx*.255,y,z),(.019,D,.035),cedar2,.003)
    for sy in [-1,1]:box('脚の横桟',(0,sy*.139,.010),(.510,.037,.020),cedar,.0035)
def plastic():
    box('トレイ底',(0,0,.012),(.354,.252,.024),tray,.007)
    for sy in [-1,1]:
        box('縁の横桟',(0,sy*.139,.088),(.384,.030,.028),tray,.006)
        for i in range(12):box('側面の格子',(-.163+i*.030,sy*.131,.052),(.012,.017,.065),tray,.0025)
    for sx in [-1,1]:
        box('縁の縦桟',(sx*.186,0,.087),(.030,.289,.030),tray,.006)
        for i in range(8):box('端面の格子',(sx*.178,-.105+i*.030,.052),(.018,.012,.065),tray,.0025)
def signs():
    for i,(x,st) in enumerate([(-.103,'98'),(0,'138'),(.103,'198')]):
        box('カード立ての木台',(x,0,.008),(.075,.046,.016),cedar,.003)
        card=box('厚紙の値札',(0,0,0),(.073,.003,.046),chalk,.001)
        card.location=(x,.005,.035);card.rotation_euler.x=-.21
        c=bpy.data.curves.new('金額','FONT');c.body=st;c.align_x='CENTER';c.align_y='CENTER';c.size=.023;c.extrude=.00012
        o=obj(bpy.data.objects.new('変更できる金額',c),'変更できる金額',ink);o.location=(x,.002,.035);o.rotation_euler.x=pi/2-.21
def apple():
    form('尻のえくぼと肩', [(z,0,0,a,b) for z,a,b in [(0,.019,.018),(.008,.028,.031),(.028,.041,.039),(.055,.049,.046),(.076,.041,.039),(.083,.027,.026),(.077,.013,.012),(.072,.003,.003)]],redapple,5,.035)
    line('りんごの細い軸',[(0,0,.074),(.004,0,.091),(.010,.002,.100)],.0042,root)
    for j in range(13):
        a=.045+j*.16; z=.041+rng.random()*.029
        r=.044* (1+.031*cos(a*5))
        uv('黄のそばかす',(r*cos(a),r*sin(a),z),(.0011,.0011,.0008),applef,8,6)
def sweet_potato():
    for j,(x,y,sz) in enumerate([(-.039,0,1.0),(.046,.035,.82)]):
        o=form('さつまいもの細長い根',[(z*sz,x+dx,y,r*sz,r*.89*sz) for z,dx,r in [(0,-.025,.005),(.017,-.020,.015),(.050,-.012,.031),(.108,.012,.035),(.156,.017,.025),(.187,.010,.010),(.199,.004,.004)]],sweet,4,.04)
        ob=bpy.data.objects.new('根の回転軸',None);current.objects.link(ob);ob.location=(x,y,0)
        # Keep one root near horizontal; transform mesh vertices around its contact point.
        angle=.92 if j else 1.12
        for v in o.data.vertices:
            d=v.co-Vector((x,y,0));v.co=(x+d.x,y+d.y*cos(angle)+d.z*sin(angle),.028-d.y*sin(angle)+d.z*cos(angle))
        bpy.data.objects.remove(ob,do_unlink=True)
        for k in range(4):
            zz=.04+k*.033; yy=y+zz*sin(angle); xx=x-.008+k*.006
            line('表皮の節',[(xx-.007,yy-.003,.018+zz*cos(angle)),(xx,yy,.020+zz*cos(angle)),(xx+.008,yy+.002,.021+zz*cos(angle))],.0008,soil)
def lettuce():
    uv('玉レタスの柔らかな芯',(0,0,.073),(.065,.063,.063),lime,20,14,.13)
    for i in range(16):
        a=i*tau/7.7;layer=i//6;d=.110-layer*.022
        leaf('ふちが波打つレタス葉',(.016*cos(a),.016*sin(a),.019+.025*layer),
             (d*cos(a),d*sin(a)*.93,.082+layer*.023+rng.uniform(-.016,.017)),
             .052-layer*.005,[kale,lime,mint][layer],a,.023,True)
for spec in [
 ('daikon','葉つき大根','Daikon',daikon),('carrot','葉つき人参','Carrot',carrot),
 ('eggplant','なす','Eggplant',eggplant),('tomato','完熟トマト','Tomato',tomato),
 ('cherry-tomatoes','房つきミニトマト','Cherry tomatoes',cherry_pack),('potatoes','じゃがいも3個','Potatoes',potato),
 ('onion','玉ねぎ','Onion',bulb),('cabbage','キャベツ','Cabbage',cabbage),
 ('broccoli','ブロッコリー','Broccoli',broccoli),('cucumber','きゅうり','Cucumber',cucumber),
 ('yellow-pepper','黄パプリカ','Yellow pepper',pepper),('kabocha','かぼちゃ','Kabocha',squash),
 ('scallions','長ねぎの束','Scallions',scallion),('shimeji','ぶなしめじ','Shimeji',shimeji),
 ('radish','ラディッシュの束','Radishes',radish),('apple','りんご','Apple',apple),('sweet-potato','さつまいも','Sweet potatoes',sweet_potato),('lettuce','レタス','Lettuce',lettuce),
 ('cedar-crate','杉の青果木箱','Cedar crate',crate,'売り場'),('plastic-tray','青果トレイ','Produce tray',plastic,'売り場'),
 ('price-cards','差し替え式値札','Price cards',signs,'売り場')]:asset(*spec)
def instance(name,collection,p):
    o=bpy.data.objects.new(name,None);current.objects.link(o);o.instance_type='COLLECTION';o.instance_collection=collection;o.location=p
    o.empty_display_size=.012
    return o
# Deliberately not an asset itself: a clean reference gallery of genuine collection instances.
current=bpy.data.collections.new('SHOWROOM | single props');s.collection.children.link(current)
for i,a in enumerate(assets):
    x=(i%7-3)*.46;y=(1-i//7)*.56;d=max(a['dimensions_cm'])
    inst=instance(a['label'],bpy.data.collections[a['collection']],(x,y,.032))
    inst.scale=[min(.84,.27/(d/100))]*3
    # Lay long produce on its side for the display ONLY; library remains upright.
    if a['id'] in ('daikon','carrot','eggplant','cucumber','scallions'):
        inst.rotation_euler=(.67,.53,(-1 if i%2 else 1)*.28)
    box('押し型の台',(x,y,.014),(.39,.42,.029),plinth,.016)
box('展示の床',(0,0,-.043),(20,20,.075),floor,.005)
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
rig=bpy.data.collections.new('SHOWROOM | camera lights');s.collection.children.link(rig)
def light(name,p,power,size,clr):
    d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=clr
    o=bpy.data.objects.new(name,d);rig.objects.link(o);o.location=p;aim(o,(0,0,0))
light('左から大きな窓',(-1.2,-1.7,3.1),225,3.0,(1.0,.88,.72))
light('白い壁の跳ね返り',(1.1,1.2,2.5),155,2.3,(.75,.86,1.0))
cam=bpy.data.cameras.new('卓上見本俯瞰');o=bpy.data.objects.new('卓上見本俯瞰',cam);rig.objects.link(o)
o.location=(0,-2.9,4.4);aim(o,(0,0,0));cam.type='ORTHO';cam.ortho_scale=3.50;s.camera=o
s['using_assets']='File > Append > produce.blend > Collection > Produce | ... ; meters, pivot at center bottom.'
s.render.image_settings.file_format='PNG'
s.render.filepath='//produce-catalog.png'
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'produce.blend'),compress=True)
(OUT/'produce.json').write_text(json.dumps(dict(edition='1.0',units='meter',asset_file='produce.blend',assets=assets),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
if '--render' in sys.argv: bpy.ops.render.render(write_still=True)
