"""Render dot's 裏世界 alley assets to transparent sprites for the action prototype.

Blender --background --python urasekai_props.py
Writes public/art/urasekai/props/<id>.webp and props.json ({id: {size, foot, px_per_m}}).
Every asset gets the same camera: orthographic, ~15 degrees down like the alley floor,
dusk key light from the left and a violet rim. The canvas is fitted to each asset.
"""
import bpy, json, math, os, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, 'assets/konetsuchi-props/urasekai')
OUT = os.path.join(HERE, '..', 'public/art/urasekai/props')
TILT = 1.30                                   # camera pitch from straight down
# (blend file, collection id, px per metre). The game draws these at half size.
JOBS = [('urasekai-alley-pack.blend', i, 180) for i in
        ['crate-intact', 'crate-broken', 'trash-bags-intact', 'trash-bags-broken', 'bottles-intact', 'bottles-broken']]
JOBS += [('urasekai-dusk-environment.blend', i, 220) for i in
         ['shadow-inari-torii', 'vermilion-lantern-garland', 'broken-violet-vending-machine', 'mossy-stone-lantern', 'faded-alley-noren']]

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
engines = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in engines else 'BLENDER_EEVEE'
scene.render.film_transparent = True
scene.render.image_settings.file_format = 'WEBP'
scene.render.image_settings.quality = 90
scene.render.image_settings.color_mode = 'RGBA'
scene.view_settings.view_transform = 'Standard'
world = bpy.data.worlds.new('dusk'); scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.20, 0.16, 0.30, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 0.6

cam_data = bpy.data.cameras.new('cam'); cam_data.type = 'ORTHO'
cam = bpy.data.objects.new('cam', cam_data); scene.collection.objects.link(cam); scene.camera = cam
cam.rotation_euler = (TILT, 0, 0)
for name, energy, rot, color in [('key', 3.2, (0.9, 0.2, -0.8), (1.0, 0.78, 0.66)), ('rim', 1.6, (1.1, 0, 2.4), (0.62, 0.55, 1.0))]:
    ld = bpy.data.lights.new(name, 'SUN'); ld.energy = energy; ld.color = color; ld.angle = 0.3
    lo = bpy.data.objects.new(name, ld); lo.rotation_euler = rot; scene.collection.objects.link(lo)

for blend in sorted({j[0] for j in JOBS}):
    with bpy.data.libraries.load(os.path.join(LIB, blend), link=False) as (src, dst):
        dst.collections = [c for c in src.collections if c.startswith('Urasekai | ')]

def bounds(inst):
    # evaluated geometry of the placed instance (parents and modifiers applied)
    pts = []
    dg = bpy.context.evaluated_depsgraph_get()
    for d in dg.object_instances:
        if d.is_instance and d.parent and d.parent.original == inst and d.object.type in {'MESH', 'CURVE', 'FONT', 'SURFACE', 'META'}:
            pts += [d.matrix_world @ Vector(c) for c in d.object.bound_box]
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return lo, hi

os.makedirs(OUT, exist_ok=True)
meta = {}
inst = None
forward = Vector((0, math.sin(TILT), -math.cos(TILT)))          # the camera looks along this
up = Vector((0, math.cos(TILT), math.sin(TILT)))                 # screen up
for blend, pid, ppm in JOBS:
    coll = bpy.data.collections.get('Urasekai | ' + pid)
    if coll is None:
        print('missing', pid); sys.exit(1)
    if inst: bpy.data.objects.remove(inst)
    inst = bpy.data.objects.new(pid, None); inst.instance_type = 'COLLECTION'; inst.instance_collection = coll
    scene.collection.objects.link(inst)
    bpy.context.view_layer.update()
    lo, hi = bounds(inst)
    corners = [Vector((x, y, z)) for x in (lo.x, hi.x) for y in (lo.y, hi.y) for z in (lo.z, hi.z)]
    vs = [c.dot(up) for c in corners]
    wm, hm = (hi.x - lo.x) + 0.3, (max(vs) - min(vs)) + 0.3
    W, H = int(math.ceil(wm * ppm / 2) * 2), int(math.ceil(hm * ppm / 2) * 2)
    scene.render.resolution_x, scene.render.resolution_y = W, H
    cam_data.ortho_scale = max(wm, hm)
    centre = Vector(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, (lo.z + hi.z) / 2))
    cam.location = centre - forward * 8
    bpy.context.view_layer.update()
    p = world_to_camera_view(scene, cam, Vector((0, 0, 0)))
    foot = [round(p.x * W, 1), round((1 - p.y) * H, 1)]
    scene.render.filepath = os.path.join(OUT, pid + '.webp')
    bpy.ops.render.render(write_still=True)
    meta[pid] = {'size': [W, H], 'foot': foot, 'px_per_m': ppm}
    print('rendered', pid, W, H, foot)

with open(os.path.join(OUT, 'props.json'), 'w') as f:
    json.dump(meta, f, indent=1)
