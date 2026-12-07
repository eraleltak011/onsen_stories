"""Create three map-ready vegetable displays from produce.blend. Run after produce.py."""
import bpy, math, json, random
from pathlib import Path
from mathutils import Vector, Matrix
p=Path(__file__).parent.resolve()
bpy.ops.wm.open_mainfile(filepath=str(p/'produce.blend'))
s=bpy.context.scene
bpy.data.collections.remove(bpy.data.collections['SHOWROOM | single props'])
rng=random.Random(62012)
bpy.context.preferences.filepaths.save_version=0
palette=bpy.data.materials
def light_box(name,at,dims,mat,col,bv=.008):
    bpy.ops.mesh.primitive_cube_add(size=1,location=at);o=bpy.context.object;o.name=name;o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    for c in list(o.users_collection):c.objects.unlink(o)
    col.objects.link(o);o.data.materials.append(palette['KN | '+mat])
    b=o.modifiers.new('手前の丸み','BEVEL');b.width=bv;b.segments=4
    o.modifiers.new('面法線','WEIGHTED_NORMAL')
    return o
def make_instance(col,asset,at,rot=(0,0,0),k=1):
    o=bpy.data.objects.new(asset,None);col.objects.link(o);o.instance_type='COLLECTION'
    o.instance_collection=bpy.data.collections[asset];o.location=at;o.rotation_euler=rot;o.scale=(k,k,k)
    o.empty_display_size=.014;return o
def prop(c,key,x,y,z,tilt=0,k=1,a=None):
    return make_instance(c,'Produce | '+key,(x,y,z),(tilt,0,rng.uniform(-.12,.12) if a is None else a),k)
def case(c,key,x,y,z,k=1):
    return prop(c,key,x,y,z,0,k,a=0)
def rootveg(c,key,x,y,z,k=1,a=0):
    return prop(c,key,x,y,z,-1.46,k,a)
def counter(c):
    name='wood.chestnut'
    for x in (-.52,.52):
        for y in (-.235,.235):
            light_box('杉のたな脚',(x,y,.313),(.059,.064,.626),name,c)
        light_box('台脚つなぎ',(x,0,.188),(.070,.52,.062),name,c)
    for i in range(5):
        light_box('天板の杉材',(0,-.248+i*.124,.647),(1.18,.119,.056),name,c)
        light_box('下段の杉材',(0,-.242+i*.121,.204),(1.075,.115,.035),name,c)
    light_box('天板手前の太い桟',(0,-.285,.589),(1.129,.051,.086),name,c)
    case(c,'cedar-crate',-.299,.052,.675,.96);case(c,'plastic-tray',.278,.071,.675,1.12)
    for j in range(2):
        for i in range(5):
            prop(c,'tomato',-.477+i*.087,-.043+j*.105,.724+.004*i,0,rng.uniform(.71,.90))
            prop(c,'yellow-pepper',.135+i*.073,-.007+j*.103,.698,0,rng.uniform(.77,.88))
    case(c,'price-cards',-.288,-.212,.675,.91);case(c,'price-cards',.280,-.211,.675,.91)
    for x in [-.307,.297]:case(c,'cedar-crate',x,.020,.222,.92)
    for x in [-.32,.32]:
        for j in range(2):
            prop(c,'potatoes',x+(j-.5)*.16,.023,.273,0,.94)
def longbox(c):
    case(c,'cedar-crate',0,0,0,1.23)
    for j in range(4):
        x=.132*(j-1.5)
        rootveg(c,'daikon' if j%2 else 'scallions',x,-.151,.096,.85,(-1)**j*.12)
    for j in range(4):
        rootveg(c,'carrot',(j-1.5)*.091,-.081,.130,.79,(j-1.5)*.19+.19)
    case(c,'price-cards',-.092,-.197,.205,.56)
def greens(c):
    case(c,'cedar-crate',0,0,0,1.18)
    for i,x in enumerate([-.185,.0,.184]):
        prop(c,'cabbage',x,.063,.068,+.08,1.02)
        prop(c,'broccoli',x,-.068,.074,-.24,.80)
    case(c,'price-cards',.096,-.19,.196,.55)
entries=[]
def display(id,n,fn):
    c=bpy.data.collections.new('Display | '+id);s.collection.children.link(c);fn(c)
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    def bounds(tree, parent):
        for ob in tree.objects:
            xform=parent @ ob.matrix_basis
            if ob.type in ('MESH','CURVE','FONT'):
                e=ob.evaluated_get(dg); m=e.to_mesh()
                if m:
                    for v in m.vertices: yield xform @ v.co
                    e.to_mesh_clear()
            elif ob.instance_collection:
                yield from bounds(ob.instance_collection, xform @ Matrix.Translation(-ob.instance_collection.instance_offset))
    points=list(bounds(c,Matrix.Identity(4)))
    low=[min(v[i] for v in points) for i in range(3)];high=[max(v[i] for v in points) for i in range(3)]
    off=Vector([(low[0]+high[0])/2,(low[1]+high[1])/2,low[2]])
    for o in c.objects:o.location-=off
    s.collection.children.unlink(c);c.use_fake_user=True;c.asset_mark();c.asset_data.description=n+' / center-base, art only'
    for t in ['Konetsuchi','Produce','Display']:c.asset_data.tags.new(t)
    entries.append(dict(id=id,collection=c.name,label=n,meters=[round(hi-lo,3) for lo,hi in zip(low,high)]))
    return c
bins=[display('long-vegetable-crate','大根・長ねぎ・人参の木箱',longbox),display('greens-crate','青菜の木箱',greens),display('vegetable-counter','スーパーの二段青果台',counter)]
show=bpy.data.collections.new('SHOWROOM | displays');s.collection.children.link(show)
for c,at in zip(bins,[(-.55,-.60,0),(.36,-.65,0),(0,.23,0)]):make_instance(show,c.name,at,(0,0,0),1)
light_box('展示の床',(0,0,-.032),(16,16,.055),'studio.bisque',show)
cam=s.camera;cam.location=(1.65,-3.9,3.1);cam.rotation_euler=(Vector((0,-.05,.27))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=2.56
s.render.resolution_x=1440;s.render.resolution_y=1100;s.cycles.samples=20
s.render.filepath='//produce-display-catalog.png'
s['using_assets']='File > Append > produce-displays.blend > Collection > Display | ... ; physical scale, placement only.'
bpy.ops.wm.save_as_mainfile(filepath=str(p/'produce-displays.blend'),compress=True)
(p/'produce-displays.json').write_text(json.dumps(dict(units='meter',asset_file='produce-displays.blend',assets=entries),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
bpy.ops.render.render(write_still=True)
