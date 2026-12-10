"""主人公（casual）のアクション用クレイ人形 — Claude's own try, side view facing right.

Run:  Blender --background --python blender/hero_action.py [-- only=run,guard]
Out:  public/art/hero-claude/<anim>/right/NN.webp + <anim>/manifest.json
      (same layout as dot's frames: 192x240, foot at [96,211], mirror for left).

A rigid clay figure on a pivot hierarchy (hips > spine > head / shoulders > elbows > hands,
hips > thighs > knees). Every pose is a dict of joint angles, so new moves are just new dicts.
Proportions follow art/visitor-casual.webp: a big round head, straight bob with a cut fringe,
mustard jacket over a striped shirt, wide olive trousers, chunky cream shoes.
World: 1 unit = 100 px, +x is forward, the camera looks from -y.
"""
import math
import os
import sys
import json

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
from clay import blob, cyl, hexrgb, rbox  # noqa: E402

bpy = clay.bpy
from mathutils import Vector  # noqa: E402
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402

W, H, FOOT = 192, 240, (96, 211)
OUT = os.path.join(clay.DEMO, 'public', 'art', 'hero-claude')
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ONLY = next((a.split('=', 1)[1].split(',') for a in args if a.startswith('only=')), None)

scene = clay.reset_scene()
clay.setup_render(scene, width=W, height=H, samples=48)
scene.world.node_tree.nodes['Background'].inputs['Color'].default_value = (0.55, 0.5, 0.7, 1)
scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.45
scene.view_settings.exposure = 0.1

C = {
    'skin': clay.clay('h_skin', hexrgb('#f3c6a2'), bump=0.12, sss=0.25),
    'cheek': clay.clay('h_cheek', hexrgb('#ef8f86'), bump=0.04, sss=0.2),
    'hair': clay.clay('h_hair', hexrgb('#6a4130'), rough=0.8, bump=0.3, scale=9),
    'eye': clay.clay('h_eye', hexrgb('#2a1a16'), rough=0.35, bump=0.0),
    'white': clay.clay('h_white', hexrgb('#fbf6ec'), rough=0.4, bump=0.0),
    'mouth': clay.clay('h_mouth', hexrgb('#9a4c40'), bump=0.0),
    'jacket': clay.clay('h_jacket', hexrgb('#cd9330'), bump=0.5, scale=18),
    'jacket_dk': clay.clay('h_jacket_dk', hexrgb('#a8741f'), bump=0.4, scale=18),
    'button': clay.clay('h_button', hexrgb('#5a3a26'), rough=0.5, bump=0.05),
    'shirt': clay.clay('h_shirt', hexrgb('#efe5cf'), bump=0.2, scale=12),
    'stripe': clay.clay('h_stripe', hexrgb('#7c5a48'), bump=0.1),
    'pants': clay.clay('h_pants', hexrgb('#566039'), bump=0.45, scale=16),
    'shoe': clay.clay('h_shoe', hexrgb('#efe7d8'), bump=0.2, scale=10),
    'sole': clay.clay('h_sole', hexrgb('#cdbfa8'), bump=0.1),
    'navy': clay.clay('h_navy', hexrgb('#24325c'), rough=0.6, bump=0.15, scale=8),
    'navy_lt': clay.clay('h_navy_lt', hexrgb('#3a4c84'), rough=0.6, bump=0.1),
    'wood': clay.clay('h_wood', hexrgb('#6e4a2c'), rough=0.5, bump=0.1),
    'paper': clay.clay('h_paper', hexrgb('#e9dcbf'), rough=0.7, bump=0.1),
}

# ---------------------------------------------------------------- the rig
J = {}


def joint(name, loc, parent=None):
    e = bpy.data.objects.new('j_' + name, None)
    scene.collection.objects.link(e)
    e.location = Vector(loc) - (J[parent].matrix_world.translation if parent else Vector())
    e.parent = J[parent] if parent else None
    e.rotation_mode = 'XYZ'
    J[name] = e
    bpy.context.view_layer.update()
    return e


def attach(name, *objs):
    bpy.context.view_layer.update()
    inv = J[name].matrix_world.inverted()
    for o in objs:
        o.parent = J[name]
        o.matrix_parent_inverse = inv


joint('root', (0, 0, 0))
joint('hips', (0, 0, 0.50), 'root')
joint('spine', (0, 0, 0.52), 'hips')
joint('head', (0.01, 0, 0.88), 'spine')
for side, y in (('R', -0.24), ('L', 0.24)):            # R is the near side (camera at -y)
    joint('sh' + side, (0.0, y, 0.83), 'spine')
    joint('el' + side, (0.0, y, 0.66), 'sh' + side)
    joint('hand' + side, (0.0, y, 0.50), 'el' + side)
    joint('th' + side, (0.0, y * 0.45, 0.48), 'hips')
    joint('kn' + side, (0.0, y * 0.45, 0.29), 'th' + side)
    joint('an' + side, (0.0, y * 0.45, 0.10), 'kn' + side)
joint('umb', (0.0, -0.27, 0.50), 'handR')

# ---------------------------------------------------------------- head
head = [blob('head', 0.02, 0, 1.25, 0.86, 0.82, 0.80, C['skin'])]
head += [
    blob('eye', 0.36, -0.22, 1.22, 0.07, 0.06, 0.12, C['eye'], rot=(0, 0, 0.6)),
    blob('eye_hi', 0.375, -0.25, 1.25, 0.025, 0.015, 0.035, C['white']),
    blob('cheek', 0.27, -0.32, 1.12, 0.16, 0.06, 0.10, C['cheek'], rot=(0, 0, 0.9)),
    blob('nose', 0.435, -0.05, 1.18, 0.05, 0.05, 0.045, C['skin']),
    blob('mouth', 0.41, -0.11, 1.10, 0.035, 0.02, 0.018, C['mouth'], rot=(0, 0, 0.5)),
    blob('ear', -0.07, -0.40, 1.17, 0.09, 0.06, 0.13, C['skin']),
    blob('ear_in', -0.07, -0.425, 1.17, 0.045, 0.02, 0.07, C['cheek']),
]
# straight bob: crown cap, a long back that stops at the shoulders, side curtains, a cut fringe
head += [
    blob('hair_cap', -0.07, 0, 1.39, 0.86, 0.88, 0.62, C['hair']),
    blob('hair_back', -0.22, 0, 1.12, 0.52, 0.9, 0.80, C['hair']),
    blob('hair_nape', -0.20, 0, 0.92, 0.46, 0.84, 0.26, C['hair']),
    blob('hair_side_far', -0.04, 0.33, 1.06, 0.46, 0.24, 0.60, C['hair']),
    blob('hair_side_near', -0.20, -0.32, 1.06, 0.30, 0.2, 0.56, C['hair']),
    blob('fringe', 0.20, -0.02, 1.50, 0.40, 0.84, 0.18, C['hair'], rot=(0, -0.45, 0)),
    blob('fringe_tip', 0.32, -0.02, 1.46, 0.16, 0.74, 0.10, C['hair'], rot=(0, -0.3, 0)),
]
attach('head', *head)

# ---------------------------------------------------------------- body
body = [
    rbox('torso', -0.20, -0.23, 0.52, 0.21, 0.23, 0.90, C['jacket'], r=0.14),
    rbox('hem', -0.23, -0.25, 0.44, 0.24, 0.25, 0.60, C['jacket'], r=0.09),
    rbox('shirt', 0.17, -0.08, 0.58, 0.215, 0.08, 0.88, C['shirt'], r=0.03),
    rbox('lapel', 0.17, -0.12, 0.74, 0.225, -0.07, 0.90, C['jacket_dk'], r=0.02),
    cyl('neck', 0.01, 0, 0.84, 0.94, 0.09, C['skin']),
    blob('pocket', 0.06, -0.225, 0.56, 0.16, 0.03, 0.08, C['jacket_dk']),
]
for i in range(5):
    body.append(rbox(f'stripe{i}', 0.205, -0.075, 0.6 + i * 0.055, 0.218, 0.075, 0.617 + i * 0.055, C['stripe'], r=0.004))
for i in range(3):
    body.append(blob(f'button{i}', 0.215, -0.11, 0.80 - i * 0.12, 0.04, 0.03, 0.04, C['button']))
attach('spine', *body)
attach('hips', blob('seat', -0.02, 0, 0.47, 0.42, 0.46, 0.22, C['pants']))

for side, s in (('R', -1), ('L', 1)):
    y = s * 0.24
    attach('sh' + side, blob('shoulder' + side, 0, y, 0.80, 0.17, 0.15, 0.17, C['jacket']),
           cyl('upper' + side, 0, y, 0.64, 0.82, 0.075, C['jacket'], r_top=0.07))
    attach('el' + side, cyl('fore' + side, 0, y, 0.53, 0.67, 0.072, C['jacket'], r_top=0.068),
           cyl('cuff' + side, 0, y, 0.51, 0.55, 0.078, C['jacket_dk']))
    attach('hand' + side, blob('hand' + side, 0.01, y, 0.47, 0.13, 0.12, 0.13, C['skin']))
    ly = y * 0.45
    attach('th' + side, cyl('thigh' + side, 0, ly, 0.27, 0.48, 0.10, C['pants'], r_top=0.105))
    attach('kn' + side, cyl('shin' + side, 0, ly, 0.10, 0.30, 0.095, C['pants'], r_top=0.10),
           cyl('turnup' + side, 0, ly, 0.10, 0.14, 0.102, C['pants']))
    attach('an' + side, blob('shoe' + side, 0.05, ly, 0.065, 0.32, 0.18, 0.13, C['shoe']),
           rbox('sole' + side, -0.10, ly - 0.085, 0.0, 0.20, ly + 0.085, 0.035, C['sole'], r=0.015),
           blob('lace' + side, 0.09, ly, 0.115, 0.1, 0.12, 0.04, C['white']))

# ---------------------------------------------------------------- umbrella (points along -z from the hand)
uy = -0.27
closed = [
    cyl('u_handle', 0, uy, 0.44, 0.56, 0.022, C['wood']),
    cyl('u_shaft', 0, uy, -0.05, 0.44, 0.014, C['wood']),
    cyl('u_canopy', 0, uy, -0.10, 0.40, 0.012, C['navy'], r_top=0.06, verts=12),
    cyl('u_band', 0, uy, 0.28, 0.31, 0.05, C['navy_lt']),
    cyl('u_tip', 0, uy, -0.16, -0.08, 0.008, C['paper'], r_top=0.014),
]
# opened bangasa for the third swing: a shallow cone whose rim faces along -z
opened = [cyl('u_open_handle', 0, uy, 0.38, 0.56, 0.022, C['wood']),
          cyl('u_open_shaft', 0, uy, 0.10, 0.40, 0.014, C['wood']),
          cyl('u_open', 0, uy, 0.08, 0.24, 0.36, C['navy'], r_top=0.03, verts=24),
          cyl('u_open_rim', 0, uy, 0.07, 0.09, 0.37, C['navy_lt'], verts=24)]
attach('umb', *closed, *opened)


def show_open(on):
    for o in closed:
        o.hide_render = on
    for o in opened:
        o.hide_render = not on


# ---------------------------------------------------------------- camera and light
TILT = math.radians(7)
cd = bpy.data.cameras.new('cam')
cd.type = 'ORTHO'
cd.ortho_scale = H / 100
cam = bpy.data.objects.new('cam', cd)
scene.collection.objects.link(cam)
scene.camera = cam
cam.rotation_euler = (math.pi / 2 - TILT, 0, 0)
cam.location = (0, -10, 10 * math.tan(TILT) + 0.9)


def align_camera():
    """Put the world origin (between the feet) on the foot anchor pixel."""
    for _ in range(3):
        bpy.context.view_layer.update()
        p = world_to_camera_view(scene, cam, Vector((0, 0, 0)))
        m = cam.matrix_world.to_quaternion()
        dx = (FOOT[0] / W - p.x) * cd.ortho_scale * (W / H)
        dy = ((1 - FOOT[1] / H) - p.y) * cd.ortho_scale
        cam.location -= m @ Vector((dx, dy, 0))


align_camera()
clay.sun('key', (math.radians(50), math.radians(-15), math.radians(-60)), 3.2, color=(1, 0.86, 0.74), angle=8)
clay.sun('rim', (math.radians(-60), math.radians(10), math.radians(150)), 4.0, color=(0.78, 0.7, 1.0), angle=4)
clay.area_light('fill', (1.5, -4, 1.5), (math.radians(75), 0, math.radians(20)), 3, 60, color=(1, 0.9, 0.82))

# ---------------------------------------------------------------- poses
# Angles in degrees, positive = forward swing (toward +x) for limbs, forward lean for spine/head.
REST = dict(root=(0, 0, 0), pivot=0.0, ground=None, hips=0, spine=0, head=0, shR=0, elR=0, handR=0, shL=0, elL=0, handL=0,
            thR=0, knR=0, anR=0, thL=0, knL=0, anL=0, umb=0, open=False)


def pose(**kw):
    p = dict(REST)
    p.update(kw)
    return p


def lowest_point():
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    zs = [(o.matrix_world @ Vector(c)).z for o in scene.objects
          if o.type == 'MESH' and not o.hide_render for c in o.evaluated_get(dg).bound_box]
    return min(zs)


def apply(p):
    dx, dz, rot = p['root']
    # turn the whole figure about a point `pivot` above the feet (a roll turns about the belly)
    t = math.radians(rot)
    c = p['pivot']
    J['root'].location = (dx + c * math.sin(t) * -1 + 0, 0, dz + c - c * math.cos(t))
    J['root'].location.x = dx - c * math.sin(t)
    J['root'].rotation_euler = (0, t, 0)
    for k, v in p.items():
        if k in ('root', 'open', 'pivot', 'ground'):
            continue
        sign = 1 if k in ('spine', 'head', 'hips') else -1
        if k.startswith('kn'):
            sign = 1          # knees bend backward for a positive angle
        J[k].rotation_euler = (0, math.radians(v * (sign if k not in ('spine', 'head', 'hips') else 1)), 0)
    show_open(p['open'])
    if p['ground'] is not None:            # rest the lowest point on the floor (+ a hop)
        J['root'].location.z -= lowest_point() - p['ground']


# guard: umbrella held low and forward in the near hand
G = dict(spine=2, head=-3, shR=18, elR=30, umb=12, shL=-8, elL=30, thR=6, knR=8, thL=-6, knL=6)


def run_frame(phase):
    a = math.sin(phase)
    c = math.cos(phase)
    return pose(root=(0, 0.03 * abs(c), 0), spine=7, head=-5,
                thR=36 * a, knR=20 + 34 * max(0, -a) + 12 * (1 - abs(c)), anR=-10 * a,
                thL=-36 * a, knL=20 + 34 * max(0, a) + 12 * (1 - abs(c)), anL=10 * a,
                shR=-30 * a - 5, elR=40, umb=-75, shL=34 * a, elL=60)


ANIMS = {
    'guard': [(pose(**G), 210, None), (pose(**{**G, 'spine': 6, 'shR': 30, 'root': (0, -0.008, 0)}), 210, None)],
    'run': [(run_frame(i / 6 * 2 * math.pi), d, None) for i, d in enumerate((78, 73, 72, 78, 73, 72))],
    # Umbrella direction = sh + el + umb - spine (0 down, 90 forward, 180 up, -90 back).
    # 1: horizontal sweep from up-back to forward
    'attack1': [(pose(spine=-6, shR=-100, elR=10, umb=-50, shL=30, elL=40, thR=10, knR=12, thL=-12, knL=10), 90, 'windup'),
                (pose(spine=-10, shR=-130, elR=10, umb=-30, shL=40, elL=40, thR=14, knR=16, thL=-14, knL=12), 70, 'windup'),
                (pose(spine=14, head=-4, shR=88, elR=10, umb=6, shL=-30, elL=30, thR=24, knR=20, thL=-20, knL=8, root=(0.04, 0, 0)), 90, 'active'),
                (pose(spine=8, shR=48, elR=20, umb=0, shL=-10, elL=30, thR=14, knR=14, thL=-12, knL=8, root=(0.02, 0, 0)), 95, 'recovery')],
    # 2: backhand, low behind to high in front
    'attack2': [(pose(spine=10, shR=-20, elR=20, umb=-40, shL=20, elL=40, thR=12, knR=16, thL=-10, knL=10), 90, 'windup'),
                (pose(spine=14, shR=-40, elR=20, umb=-40, shL=30, elL=40, thR=16, knR=22, thL=-12, knL=14), 70, 'windup'),
                (pose(spine=-4, head=-6, shR=120, elR=10, umb=14, shL=-20, elL=30, thR=20, knR=10, thL=-16, knL=6, root=(0.04, 0.01, 0)), 85, 'active'),
                (pose(spine=2, shR=90, elR=10, umb=8, shL=-10, elL=30, thR=12, knR=10, thL=-10, knL=6, root=(0.02, 0, 0)), 95, 'recovery')],
    # 3: open the umbrella toward the enemy and drive it forward
    'attack3': [(pose(spine=-4, shR=10, elR=70, umb=14, shL=20, elL=60, thR=6, knR=20, thL=-14, knL=20, open=True), 80, 'windup'),
                (pose(spine=-8, shR=0, elR=85, umb=13, shL=30, elL=70, thR=4, knR=28, thL=-18, knL=26, open=True, root=(-0.04, 0, 0)), 75, 'windup'),
                (pose(spine=18, head=-6, shR=98, elR=10, umb=0, shL=-40, elL=20, thR=34, knR=26, thL=-30, knL=6, open=True, root=(0.04, 0, 0)), 100, 'active'),
                (pose(spine=12, shR=86, elR=16, umb=0, shL=-30, elL=20, thR=26, knR=20, thL=-24, knL=6, open=True, root=(0.03, 0, 0)), 80, 'recovery'),
                (pose(spine=6, shR=30, elR=20, umb=0, shL=-10, elL=30, thR=10, knR=10, thL=-8, knL=6, root=(0.04, 0, 0)), 135, 'recovery')],
    # forward roll, tucked, turning about the belly
    'dodge': [(pose(spine=30, head=-20, shR=40, elR=80, umb=-60, shL=40, elL=80, thR=50, knR=90, thL=30, knL=100, ground=0), 70, None),
              (pose(spine=50, head=-30, shR=60, elR=100, umb=-80, shL=60, elL=100, thR=90, knR=130, thL=90, knL=130, root=(0.10, 0, 120), pivot=0.4, ground=0.06), 80, None),
              (pose(spine=50, head=-30, shR=60, elR=100, umb=-80, shL=60, elL=100, thR=90, knR=130, thL=90, knL=130, root=(0.20, 0, 250), pivot=0.4, ground=0.04), 80, None),
              (pose(spine=20, head=-10, shR=20, elR=60, umb=-40, shL=10, elL=60, thR=40, knR=60, thL=0, knL=50, root=(0.08, 0, 0), ground=0), 80, None)],
    'hurt': [(pose(spine=-18, head=14, shR=-40, elR=30, umb=40, shL=-50, elL=40, thR=-10, knR=10, thL=14, knL=20, root=(-0.04, 0, -6)), 145, None)],
    # knocked onto the back; the feet stay near the anchor, the head lands behind
    'down': [(pose(spine=-20, head=10, shR=-60, elR=20, umb=60, shL=-70, elL=20, thR=20, knR=30, thL=30, knL=20, root=(0.25, 0, -50), ground=0.05), 160, None),
             (pose(spine=-4, head=6, shR=-150, elR=10, umb=20, shL=-160, elL=10, thR=8, knR=12, thL=12, knL=16, root=(0.92, 0, -88), ground=0), 200, None)],
    'getup': [(pose(spine=40, head=-10, shR=60, elR=40, umb=-60, shL=50, elL=40, thR=80, knR=120, thL=70, knL=120, ground=0), 115, None),
              (pose(spine=16, head=-4, shR=30, elR=40, umb=-30, shL=10, elL=40, thR=30, knR=40, thL=10, knL=30, ground=0), 120, None)],
}


def render_all():
    os.makedirs(OUT, exist_ok=True)
    scene.render.image_settings.file_format = 'WEBP'
    scene.render.image_settings.quality = 92
    for name, frames in ANIMS.items():
        if ONLY and name not in ONLY:
            continue
        d = os.path.join(OUT, name, 'right')
        os.makedirs(d, exist_ok=True)
        entries = []
        for i, (p, ms, phase) in enumerate(frames, 1):
            apply(p)
            bpy.context.view_layer.update()
            scene.render.filepath = os.path.join(d, f'{i:02}.webp')
            bpy.ops.render.render(write_still=True)
            e = {'key': f'casual/{name}/right/{i:02}', 'file': f'right/{i:02}.webp', 'frame': i, 'duration_ms': ms}
            if phase:
                e['phase'] = phase
                e['active'] = phase == 'active'
            entries.append(e)
        manifest = {'id': f'casual/{name}', 'outfit': 'casual', 'direction': 'right', 'mirror_left': True,
                    'frame_px': [W, H], 'anchor_px': list(FOOT), 'loop': name in ('guard', 'run'), 'frames': entries,
                    'source': 'blender/hero_action.py'}
        with open(os.path.join(OUT, name, 'manifest.json'), 'w') as f:
            json.dump(manifest, f, indent=1)
        print('rendered', name, len(entries))


render_all()
