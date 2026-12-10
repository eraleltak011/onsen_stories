"""Render dot's 裏世界 alley props (intact / broken) to transparent sprites for the action prototype.

Blender --background --python urasekai_props.py
Writes public/art/urasekai/props/<id>.webp and props.json (foot anchor in px, px per metre).
Same camera for every prop: orthographic, a little above eye level, dusk key light from the left.
"""
import bpy, json, os, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'assets/konetsuchi-props/urasekai/urasekai-alley-pack.blend')
OUT = os.path.join(HERE, '..', 'public/art/urasekai/props')
IDS = ['crate-intact', 'crate-broken', 'trash-bags-intact', 'trash-bags-broken', 'bottles-intact', 'bottles-broken']
PX_PER_M = 180          # drawn at half size in the game: ~90 px per metre next to the 150 px hero
W, H = 256, 192
ORTHO = W / PX_PER_M

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
scene.render.resolution_x, scene.render.resolution_y = W, H
scene.render.film_transparent = True
scene.render.image_settings.file_format = 'WEBP'; scene.render.image_settings.quality = 90
scene.render.image_settings.color_mode = 'RGBA'
scene.view_settings.view_transform = 'Standard'
world = bpy.data.worlds.new('dusk'); scene.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (0.20, 0.16, 0.30, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 0.6

cam_data = bpy.data.cameras.new('cam'); cam_data.type = 'ORTHO'; cam_data.ortho_scale = ORTHO
cam = bpy.data.objects.new('cam', cam_data); scene.collection.objects.link(cam); scene.camera = cam
cam.rotation_euler = (1.30, 0, 0)            # ~15 degrees down, like the alley floor
cam.location = (0, -6 * 0.9636, 6 * 0.2675 + 0.22)
cam_data.shift_y = 0.0
for name, energy, rot, color in [('key', 3.2, (0.9, 0.2, -0.8), (1.0, 0.78, 0.66)), ('rim', 1.6, (1.1, 0, 2.4), (0.62, 0.55, 1.0))]:
    ld = bpy.data.lights.new(name, 'SUN'); ld.energy = energy; ld.color = color; ld.angle = 0.3
    lo = bpy.data.objects.new(name, ld); lo.rotation_euler = rot; scene.collection.objects.link(lo)

with bpy.data.libraries.load(SRC, link=False) as (src, dst):
    dst.collections = [c for c in src.collections if c.startswith('Urasekai | ')]

os.makedirs(OUT, exist_ok=True)
meta = {'px_per_m': PX_PER_M, 'size': [W, H], 'props': {}}
inst = None
for pid in IDS:
    coll = bpy.data.collections.get('Urasekai | ' + pid)
    if coll is None:
        print('missing', pid); sys.exit(1)
    if inst: bpy.data.objects.remove(inst)
    inst = bpy.data.objects.new(pid, None); inst.instance_type = 'COLLECTION'; inst.instance_collection = coll
    scene.collection.objects.link(inst)
    bpy.context.view_layer.update()
    p = world_to_camera_view(scene, cam, Vector((0, 0, 0)))
    foot = [round(p.x * W, 1), round((1 - p.y) * H, 1)]
    png = os.path.join(OUT, pid + '.webp')
    scene.render.filepath = png
    bpy.ops.render.render(write_still=True)
    meta['props'][pid] = {'foot': foot}
    print('rendered', pid, foot)

with open(os.path.join(OUT, 'props.json'), 'w') as f:
    json.dump(meta, f, indent=1)
