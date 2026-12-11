import bpy, math, json, os, tempfile
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
from pathlib import Path
from math import sin, cos, pi
O=Path(os.environ.get('HOME_DECOR_OUT', str(Path(__file__).resolve().parents[4])))
R=Path(os.environ['HOME_DECOR_RENDER']) if 'HOME_DECOR_RENDER' in os.environ else Path(tempfile.mkdtemp(prefix='konetsuchi-home-decor-'))
P=O/'blender/assets/konetsuchi-props/home-decor'
S=O/'public/art/home-decor'
for p in (R,P,S): p.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.unit_settings.system='METRIC';sc.unit_settings.scale_length=1
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.use_denoising=False;sc.cycles.samples=40;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.08
sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=3;sc.cycles.glossy_bounces=2
sc.render.resolution_x=192;sc.render.resolution_y=240;sc.render.resolution_percentage=100
sc.render.film_transparent=True;sc.render.image_settings.color_mode='RGBA'
sc.render.threads_mode='FIXED';sc.render.threads=6
sc.view_settings.view_transform='AgX'
sc.world=bpy.data.worlds.new('Diffuse fill')
sc.world.use_nodes=True
sc.world.node_tree.nodes.get('Background').inputs[0].default_value=(.57,.51,.43,1)
sc.world.node_tree.nodes.get('Background').inputs[1].default_value=.32

def col(n): c=bpy.data.collections.new(n);sc.collection.children.link(c);return c
def rgba(h):
 v=[int(h[i:i+2],16)/255 for i in (0,2,4)]
 return tuple(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,lo,hi,rough=.48,scale=105,bump=.0017,coat=0,sheen=0,emission=None,wood=False):
 m=bpy.data.materials.new('Home decor | '+name);m.diffuse_color=rgba(hi);m.use_nodes=True
 n=m.node_tree.nodes;l=m.node_tree.links;b=n.get('Principled BSDF')
 b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat;b.inputs['Sheen Weight'].default_value=sheen
 tx=n.new('ShaderNodeTexCoord');nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=scale;nz.inputs['Detail'].default_value=2
 if wood:
  v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(1.05,.95,.34);l.new(tx.outputs['Object'],v.inputs[0]);l.new(v.outputs['Vector'],nz.inputs['Vector'])
 else:l.new(tx.outputs['Object'],nz.inputs['Vector'])
 cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.16;cr.color_ramp.elements[0].color=rgba(lo);cr.color_ramp.elements[1].position=.88;cr.color_ramp.elements[1].color=rgba(hi);l.new(nz.outputs['Fac'],cr.inputs[0]);l.new(cr.outputs['Color'],b.inputs['Base Color'])
 if bump:
  bp=n.new('ShaderNodeBump');bp.inputs['Distance'].default_value=bump;bp.inputs['Strength'].default_value=.13;l.new(nz.outputs['Fac'],bp.inputs['Height']);l.new(bp.outputs['Normal'],b.inputs['Normal'])
 if emission:
  b.inputs['Emission Color'].default_value=rgba(emission[0]);b.inputs['Emission Strength'].default_value=emission[1]
 return m
walnut=mat('honey walnut','754532','B48358',.41,62,.0015,.31,wood=True)
walnut_dark=mat('dark walnut','4D3128','6D4935',.46,54,.0014,.2,wood=True)
paper_off=mat('unlit washi','B6A57F','D6CDA7',.66,180,.0006)
paper_on=mat('lit amber washi','D49943','FFE1A1',.63,165,.0005,emission=('FFAB4B',1.45))
on_heart=mat('reed heart glow','EEC982','FFF1BC',.65,130,.0005,emission=('FFBA56',1.2))
pot=mat('ochre terracotta','A34E31','D58D54',.48,110,.0024,.15)
rim=mat('ochre clay rim','B56543','E9AF75',.43,90,.0014,.22)
soil=mat('dark earth','392C23','604C39',.79,97,.0030)
stalk=mat('olive stem','475732','788552',.58,120,.0006)
leafm=[mat('rubber leaf '+str(i),a,b,.43,125,.0005,.25) for i,(a,b) in enumerate([('315645','628659'),('324C3F','4A7758'),('5E7451','8BA168'),('556D47','7C9257')])]
vein=mat('leaf vein','62845B','9EAB75',.54,100,0)
cloth={}
for n,a,b,c,d in [('sage','506257','798F73','A6B291','CED4AA'),('persimmon','924F39','BB7855','D0A16B','F6D8A8')]:
 cloth[n]=(mat(n+' woven cotton',a,b,.73,220,.0011,sheen=.34),mat(n+' piping',c,d,.64,180,.0015,sheen=.3))

def link(o,c,name,m=None):
 o.name=name
 for u in list(o.users_collection): u.objects.unlink(o)
 c.objects.link(o)
 if m: o.data.materials.append(m)
 return o
def mesh(c,name,vs,fs,m):
 me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);me.update()
 o=bpy.data.objects.new(name,me);c.objects.link(o);me.materials.append(m);return o
def cube(c,n,loc,dim,m,be=.008):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.dimensions=dim
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 link(o,c,n,m)
 if be:
  b=o.modifiers.new('Rounded clay edges','BEVEL');b.width=be;b.segments=3
  o.modifiers.new('Weighted face normals','WEIGHTED_NORMAL')
 return o
def curve(c,n,pts,r,m,cyc=False,res=2):
 cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=res
 sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
 for p,v in zip(sp.points,pts):p.co=(*v,1)
 sp.use_cyclic_u=cyc;o=bpy.data.objects.new(n,cu);c.objects.link(o);cu.materials.append(m);return o
def smooth(o):
 for p in o.data.polygons:p.use_smooth=True
def lathe(c,n,profile,m,N=64):
 vs=[(r*cos(i*2*pi/N),r*sin(i*2*pi/N),z) for r,z in profile for i in range(N)];fs=[]
 for j in range(len(profile)-1):
  fs += [(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for i in range(N)]
 fs+=[tuple(reversed(range(N))),tuple(range((len(profile)-1)*N,len(profile)*N))]
 o=mesh(c,n,vs,fs,m);smooth(o);return o

def lamp(c,on):
 cube(c,'Ground plinth', (0,0,.021),(.286,.253,.042),walnut_dark,.012)
 cube(c,'Raised bottom frame',(0,0,.056),(.253,.226,.038),walnut,.009)
 cube(c,'Top frame',(0,0,.322),(.257,.23,.028),walnut,.009)
 cube(c,'Paper shade',(0,0,.194),(.219,.193,.246),paper_on if on else paper_off,.013)
 for i,x in enumerate((-.116,.116)):
  for j,y in enumerate((-.103,.103)):
   cube(c,'Structural post %s-%s'%(i,j),(x,y,.194),(.023,.023,.266),walnut,.005)
 for k,s in enumerate((-1,1)):
  for z in (.128,.255):
   cube(c,'Front or back shoji crossbar %.3f-side%s'%(z,k),(0,s*.101,z),(.218,.014,.014),walnut,.003)
   cube(c,'Side shoji crossbar %.3f-side%s'%(z,k),(s*.115,0,z),(.014,.191,.014),walnut,.003)
  cube(c,'Front or back mullion '+str(k),(0,s*.101,.193),(.013,.014,.235),walnut,.003)
  cube(c,'Side mullion '+str(k),(s*.115,0,.193),(.014,.013,.235),walnut,.003)
 # Rounded brass pull at the lower front, separate part.
 pull=mat('burnished brass','A98545','CBA465',.39,120,0,.35)
 for dx in (-.035,.035):
  cube(c,'Pull mount %.3f'%dx,(dx,-.116,.082),(.013,.014,.011),pull,.004)
 curve(c,'Pull handle',[(-.035,-.120,.081),(-.022,-.128,.075),(.022,-.128,.075),(.035,-.120,.081)],.004,pull)
 if on:
  # Intentionally no light object in Append collection; game owns its cast-light layer.
  for s in (-1,1):
   cube(c,'Soft inner light panel front %s'%s,(0,s*.096,.197),(.213,.004,.212),on_heart,.002)
   cube(c,'Soft inner light panel side %s'%s,(s*.109,0,.197),(.004,.187,.212),on_heart,.002)

def rubber_leaf(c,i,start,end,width,face,roll=.10):
 start=Vector(start);end=Vector(end);D=end-start
 lat=Vector((-D.y,D.x,0))
 if lat.length<.001:lat=Vector((1,0,0))
 lat.normalize();up=D.normalized().cross(lat).normalized()
 if up.z<0:up=-up
 lat=(lat+roll*up).normalized()
 vs=[];fs=[];ve=[]
 N=12;M=8
 for k in range(N+1):
  t=k/N
  center=start+D*t+up*(.021*sin(pi*t)-.013*t**3)
  veincenter=center+up*.002
  ve.append(veincenter)
  wid=width*max(.025,sin(pi*t)**.81)*(1.04-.18*t)
  for q in range(M+1):
   u=q*2/M-1
   v=center+lat*(u*wid)+up*(-.013*u*u*sin(pi*t)+.002*u*sin(pi*t)**2)
   vs.append(v)
 for k in range(N):
  for j in range(M):
   a=k*(M+1)+j
   fs.append((a,a+1,a+1+M+1,a+M+1))
 o=mesh(c,'Oval leaf %02d'%i,vs,fs,face);sol=o.modifiers.new('Hand rolled leaf thickness','SOLIDIFY');sol.thickness=.003;smooth(o)
 b=o.modifiers.new('Soft cut edge','BEVEL');b.width=.0009;b.segments=2
 curve(c,'Central leaf rib %02d'%i,ve[:11],.0017,vein)
def plant(c):
 lathe(c,'Underglazed pot',[(.101,0),(.110,.005),(.115,.019),(.125,.058),(.137,.127),(.138,.177),(.140,.185),(.132,.19),(.118,.183),(.116,.043),(.095,.016)],pot)
 lathe(c,'Glazed lip',[(.132,.17),(.141,.173),(.144,.179),(.143,.187),(.137,.193),(.123,.192),(.119,.189),(.120,.182),(.130,.178)],rim)
 lathe(c,'Incised shoulder stripe',[(.135,.129),(.137,.132),(.137,.136),(.135,.138)],rim)
 lathe(c,'Rich soil',[(.117,.158),(.119,.166),(.114,.172)],soil)
 main=[(0,0,.168),(.004,-.009,.242),(-.010,.012,.307),(.002,.016,.38),(.013,.027,.452),(-.004,.026,.505),(-.002,.029,.573)]
 curve(c,'Main branch',main,.008,stalk)
 specs=[
 ((.004,-.003,.249),(-.043,-.021,.278),(-.191,-.052,.292),.061,0,.22),
 ((-.004,.005,.294),(.045,-.014,.306),(.192,-.095,.318),.062,1,-.4),
 ((-.010,.012,.323),(-.038,.065,.352),(-.135,.170,.433),.054,2,.11),
 ((.005,.02,.364),(.057,.059,.367),(.180,.143,.392),.058,0,.22),
 ((.015,.026,.399),(-.027,-.011,.417),(-.149,-.120,.453),.064,1,-.3),
 ((.011,.028,.455),(.061,-.005,.469),(.188,-.045,.512),.062,2,.23),
 ((.002,.026,.485),(-.021,.058,.505),(-.116,.142,.581),.049,3,.51),
 ((-.004,.026,.521),(-.040,-.004,.54),(-.112,-.076,.614),.051,1,.27),
 ((-.002,.027,.555),(.024,.041,.567),(.103,.093,.675),.038,2,-.34)]
 for i,(a,b,d,w,m,rot) in enumerate(specs):
  mid=(Vector(a)+Vector(b))/2+Vector((.001,.001,.005))
  curve(c,'Leaf stem %02d'%i,[a,mid,b],.0038,stalk)
  rubber_leaf(c,i,b,d,w,leafm[m],rot)
 # Make a few separate small clay pebbles embedded in soil, easy to hide if preferred.
 import random
 rng=random.Random(12)
 for i in range(10):
  a=rng.uniform(0,2*pi);r=rng.uniform(.038,.106);v=rng.uniform(.006,.012)
  bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=v,location=(cos(a)*r,sin(a)*r,.171))
  o=link(bpy.context.object,c,'Soil chip %02d'%i,pot if i%3==0 else soil);o.scale=(1,.72,.37);smooth(o)

def cushion(c,key):
 m,t=cloth[key];N=80
 rows=[(.73,0),(.88,.002),(.97,.010),(1,.032),(.998,.048),(.95,.064),(.85,.078),(.65,.086),(.37,.086),(.13,.079),(.002,.076)]
 def xy(i,f):
  a=i*2*pi/N;gs=lambda b: math.copysign(abs(b)**.47,b)
  b=1+.012*sin(5*a+.2)+.009*cos(7*a)
  return (.255*gs(cos(a))*f*b,.227*gs(sin(a))*f*b)
 vs=[];fs=[]
 for f,z in rows:
  for i in range(N):
   x,y=xy(i,f)
   dz=(.0022*cos(i/N*4*pi)*f+.0014*sin(i/N*14*pi)*f) if z>.001 else 0
   vs.append((x,y,max(0,z+dz)))
 for j in range(len(rows)-1):
  for i in range(N):
   fs.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
 fs+= [tuple(reversed(range(N))),tuple(range((len(rows)-1)*N,len(rows)*N))]
 o=mesh(c,'Sewn cotton shell',vs,fs,m);smooth(o)
 pts=[(*xy(i,.999),.038+.0018*cos(i/N*4*pi)) for i in range(N)]
 curve(c,'Contrasting edge piping',pts,.0038,t,cyc=True)
 for i,s in enumerate((-1,1)):
  curve(c,'Pressed seam %s'%i,[(.218*s,y,.073+.008*(1-abs(y)/.149)) for y in (-.149,-.075,0,.075,.149)],.002,m)
 # small visible fabric maker tab kept against the front side
 cube(c,'Edge tag',(.121,-.225,.042),(.055,.019,.021),t,.004)
 # Short two-tone threads across the central crease.
 for i in range(3):
  curve(c,'Centre tuft thread %d'%i,[(x,-.008+i*.008,.0775+.004*abs(x)/.048) for x in (-.036,0,.036)],.0016,t)

fixtures={
 'andon-off':('Home Decor | Washi Andon - Off',lambda c:lamp(c,False),'和紙の行灯（消灯）',{'kind':'rect','size_m':[.286,.253],'blocks':True}),
 'andon-on':('Home Decor | Washi Andon - On',lambda c:lamp(c,True),'和紙の行灯（点灯）',{'kind':'rect','size_m':[.286,.253],'blocks':True}),
 'rubber-plant':('Home Decor | Rubber Plant',plant,'ゴムの木',{'kind':'circle','radius_m':.11,'blocks':True}),
 'zabuton-sage':('Home Decor | Zabuton - Sage',lambda c:cushion(c,'sage'),'座布団（よもぎ）',{'kind':'none','blocks':False}),
 'zabuton-persimmon':('Home Decor | Zabuton - Persimmon',lambda c:cushion(c,'persimmon'),'座布団（柿色）',{'kind':'none','blocks':False}),
}
preview=col('PREVIEW | Camera and lighting')
def spotlight(n,loc,power,size,hex):
 data=bpy.data.lights.new(n,'AREA');data.energy=power;data.shape='DISK';data.size=size;data.color=rgba(hex)[:3]
 o=bpy.data.objects.new(n,data);preview.objects.link(o);o.location=loc;o.rotation_euler=(Vector((0,0,.2))-o.location).to_track_quat('-Z','Y').to_euler()
spotlight('Softbox 1',(1.25,-1.8,2.05),100,1.47,'FFF0D9')
spotlight('Softbox 2',(-1.5,-.8,1.2),39,1.65,'DBE7FF')
spotlight('Window rim',(-.5,1.5,1.7),76,1.1,'FFE5BD')
camd=bpy.data.cameras.new('Sprite orthographic');camd.type='ORTHO';camd.ortho_scale=1.1
# 240 is the longer image axis, so 218.18 native px/m and 109.09 logical px/m.
cam=bpy.data.objects.new('Sprite orthographic',camd);preview.objects.link(cam);sc.camera=cam
dir=Vector((.39,-.89,.55)).normalized()
rot=(-dir).to_track_quat('-Z','Y');cam.rotation_euler=rot.to_euler()
# Move camera upward in its own frame until world origin projects to y=184.
cam.location=dir*3.4 + rot@Vector((0,(184-120)/240*camd.ortho_scale,0))
entries={}
for id,(n,create,label,collision) in fixtures.items():
 c=col(n);create(c);c.asset_mark();c.asset_data.description=label; c.asset_data.author='Dot'
 c['asset_id']=id;c['dimensions_unit']='m';c['origin']='bottom center, Z up, -Y front'
 c['blocks_movement']=collision['blocks'];c['declared_collision']=json.dumps(collision)
 bpy.context.view_layer.update()
 dg=bpy.context.evaluated_depsgraph_get()
 pts=[]
 for ob in c.objects:
  o=ob.evaluated_get(dg); me=o.to_mesh()
  if me: pts.extend(o.matrix_world@v.co for v in me.vertices);o.to_mesh_clear()
 b=[[round(f(v[k] for v in pts),5) for k in range(3)] for f in [min,max]]
 assert b[0][2] >= -.00001,(id,b)
 dims=[round(b[1][i]-b[0][i],4) for i in range(3)]
 entries[id]={'id':id,'label':label,'collection':n,'dimensions_m':dims,'bounds_m':b,'origin_m':[0,0,0],'collision':collision,'sprite':id+'.webp'}
 if id.startswith('andon'):entries[id].update(variant_group='andon',variant=id.split('-')[1])
 if id.startswith('zabuton'):entries[id].update(variant_group='zabuton',variant=id.split('-')[1],usage='walkable / optional seated interaction')
cmap={entry['collection']:bpy.data.collections[entry['collection']] for entry in entries.values()}
bpy.context.view_layer.update()
uv=world_to_camera_view(sc,cam,Vector((0,0,0)))
pix=[round(uv.x*192,3),round((1-uv.y)*240,3)];assert pix==[96.0,184.0],pix
for c in cmap.values():
 c.use_fake_user=True
 if c.name!=entries['rubber-plant']['collection']:sc.collection.children.unlink(c)
# Keep all collections appendable; hide alternates only in the showroom before saving.
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(P/'konetsuchi-home-decor.blend'),compress=True)
meta={'version':1,'units':'m','up':'+Z','front':'-Y','origin':'bottom center','blend':'konetsuchi-home-decor.blend','assets':list(entries.values())}
(P/'konetsuchi-home-decor.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
for id,d in entries.items():
 for c in cmap.values():
  if c.name in sc.collection.children:sc.collection.children.unlink(c)
 sc.collection.children.link(cmap[d['collection']])
 sc.render.filepath=str(R/(id+'.png'));bpy.ops.render.render(write_still=True)
