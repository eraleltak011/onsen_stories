"""パチンコ店 (pachinko) — clay diorama. A hushed room of old pachinko machines kept as a lamp exhibit.

Rows of cream machines with round dial faces and glowing bulbs line the back and both side walls,
with red-cushioned round stools in front. Back: a shutter, a cork board, a cabinet with a plant,
purple-and-cream flags and two purple paper lanterns. The tall exhibit machine glows on demand.

Run:  blender --background --python blender/pachinko.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('pachinko', 'パチンコ店', '', cols=14, rows=13)
M, P, C, D = R.M, R.P, R.cols, R.rows
cream = R.mat('machine_cream', '#ece0c0', rough=0.3, coat=0.7, bump=0.15)
sage = R.mat('machine_sage', '#9ab098', rough=0.3, coat=0.7, bump=0.15)
dial = R.mat('dial_face', '#f4d8a8', rough=0.3, coat=0.8, bump=0.3, scale=20)
violet = R.mat('violet', '#8f7ac8', rough=0.3, coat=0.6, bump=0.15)
bulb_p = R.mat('bulb_violet', '#c8b0ff', emit=clay.hexrgb('#a888ff'), emit_strength=3.0)
bulb_a = R.mat('bulb_amber', '#ffd890', emit=clay.hexrgb('#ffb44a'), emit_strength=3.0)
cushion = R.mat('stool_cushion', '#a8505a', rough=0.5, coat=0.5, bump=0.3)
chrome = R.mat('chrome', '#d8d8d0', rough=0.15, metallic=1.0, bump=0.05)
lantern_p = R.mat('lantern_violet', '#e8d8ff', emit=clay.hexrgb('#c8a8ff'), emit_strength=2.2, sss=0.4)
cork = R.mat('cork', '#c89a64', rough=0.9, bump=0.8, scale=30)
shutter = R.mat('shutter', '#a8a090', rough=0.5, metallic=0.3, bump=0.3)
floor_a = R.mat('pfloor_a', '#e0b07a', rough=0.25, coat=0.7, bump=0.25)
floor_b = R.mat('pfloor_b', '#d49e68', rough=0.25, coat=0.7, bump=0.25)

R.floor_tiles(floor_a, floor_b, size=1.3)
R.back_wall()
R.side_walls()
R.roof()


def machine(name, x, y, rot, h=2.4, w=1.05, mat=None):
    """A machine facing -y before rotation, standing at (x, y)."""
    objs = []
    objs.append(rbox(f'{name}_body', -w / 2, -0.3, 0.9, w / 2, 0.3, 0.9 + h, mat or cream, r=0.08))
    objs.append(rbox(f'{name}_base', -w / 2 - 0.05, -0.4, 0, w / 2 + 0.05, 0.35, 0.95, M['wood'], r=0.05))
    objs.append(rbox(f'{name}_tray', -w / 2 + 0.05, -0.55, 0.95, w / 2 - 0.05, -0.25, 1.15, chrome, r=0.05))
    d = cyl(f'{name}_dial', 0, -0.32, 0, 0.04, w * 0.38, dial, verts=28, rot=(math.pi / 2, 0, 0))
    d.location = (0, -0.31, 0.95 + h * 0.55)
    objs.append(d)
    t = torus(f'{name}_ring', 0, -0.33, 0.95 + h * 0.55, w * 0.38, 0.03, M['brass'])
    objs.append(t)
    for i in range(3):
        objs.append(blob(f'{name}_bulb_{i}', -w * 0.3 + i * w * 0.3, -0.1, 0.95 + h + 0.12, 0.13, 0.13, 0.13,
                         bulb_p if i % 2 == 0 else bulb_a))
    c, s = math.cos(rot), math.sin(rot)
    for o in objs:
        lx, ly, lz = o.location
        o.location = (x + lx * c - ly * s, y + lx * s + ly * c, lz)
        o.rotation_euler.z += rot
    return objs


def stool(name, x, y):
    cyl(f'{name}_post', x, y, 0, 0.7, 0.06, chrome, verts=10)
    cyl(f'{name}_foot', x, y, 0, 0.06, 0.25, chrome, verts=16)
    cyl(f'{name}_seat', x, y, 0.7, 0.88, 0.3, cushion, verts=20)


# ---------------------------------------------------------------- machines: back row + exhibit
for i, x in enumerate((3.6, 4.8, 6.0, 7.2)):
    machine(f'back_m{i}', x, D - 0.55, 0.0)
    stool(f'back_stool_{i}', x, D - 1.7)
EX = 9.0                                                     # tall exhibit machine (spot demo)
machine('exhibit', EX, D - 0.55, 0.0, h=2.9, w=1.3, mat=violet)
for side in (-1, 1):
    rbox(f'exhibit_lightbar_{side}', EX + side * 0.72 - 0.08, D - 0.75, 0.95, EX + side * 0.72 + 0.08, D - 0.35, 3.8,
         bulb_p, r=0.05)
torus('exhibit_arch', EX, D - 0.7, 3.85, 0.6, 0.06, M['brass'], arc=0.5, rot=(math.pi / 2, 0, 0))
stool('exhibit_stool', EX, D - 1.7)
rbox('cabinet', 10.3, D - 0.9, 0, 11.8, D - 0.2, 1.4, M['wood'], r=0.05)
props.plant('cabinet_plant', 11.05, D - 0.55, z=1.4, size=0.9)
rbox('cork_board', 10.2, D - 0.06, 2.4, 12.0, D, 3.7, M['wood'], r=0.03)
rbox('cork', 10.3, D - 0.09, 2.5, 11.9, D - 0.04, 3.6, cork, r=0.02)
for i, (x, z) in enumerate(((10.7, 3.0), (11.4, 3.15))):
    rbox(f'notice_{i}', x - 0.25, D - 0.11, z - 0.3, x + 0.25, D - 0.08, z + 0.3, M['paper'], r=0.01)
rbox('shutter', 1.3, D - 0.12, 0.25, 2.9, D - 0.04, 3.0, shutter, r=0.02)
for k in range(12):
    rbox(f'shutter_slat_{k}', 1.3, D - 0.15, 0.4 + k * 0.21, 2.9, D - 0.1, 0.44 + k * 0.21, M['charcoal'], r=0.01)
R.block('rear-cabinets-and-stools', 2.9, D - 2.05, 12.0, D)

# side rows (left and right walls), stools in front
for i, y in enumerate((10.4, 9.2, 8.0, 6.8, 5.6, 4.4)):
    machine(f'left_m{i}', 0.5, y, math.pi / 2)
    machine(f'right_m{i}', C - 0.5, y, -math.pi / 2)
    if i % 2 == 0 or i == 5:
        stool(f'left_stool_{i}', 1.55, y)
        stool(f'right_stool_{i}', C - 1.55, y)
R.block('left-machines-and-stools', 0.0, 3.5, 1.9, D)
R.block('right-machines-and-stools', C - 1.9, 3.5, C, D)

# ---------------------------------------------------------------- flags + paper lanterns
n = 10
for k in range(n):
    x0 = 1.2 + k * (C - 2.4) / n
    mat = violet if k % 2 else M['paper']
    rbox(f'flag_{k}', x0 + 0.04, D - 0.5, 4.0, x0 + (C - 2.4) / n - 0.04, D - 0.44, 4.6, mat, r=0.05)
for x in (4.8, 9.2):
    cyl(f'lantern_cord_{x}', x, D - 2.0, 3.8, 5.0, 0.015, M['wood_dark'], verts=6)
    blob(f'lantern_{x}', x, D - 2.0, 3.5, 0.45, 0.45, 0.4, lantern_p)
    clay.point_light(f'lantern_light_{x}', (x, D - 2.0, 3.3), 120, color=(0.85, 0.7, 1.0), radius=0.4)
    R.glow(x, D - 2.0, 3.5)
clay.point_light('machine_glow_back', (6.5, D - 2.5, 3.2), 260, color=(1, 0.8, 0.6), radius=2.0)

R.lamp(0.0, 2.4, sgn=1)
R.lamp(C, 2.4, sgn=-1)

R.front_rail((5.0, 9.0))
R.lights(key=2.8, fill=260, rim=200)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'pachinko.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 10]), ('lanes-door', [7, 12]), ('demo', [9, 3]), ('glass', [4, 3]), ('stools', [2, 5]),
                ('scale-front-stools', [2, 8]), ('scale-rear-stools', [6, 2])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[2]['fixture3d'] = (EX, D - 0.9, 3.0)
R.opening('lanes-door', (5.1, -0.3, 0), (8.9, -0.3, 1.3))
R.hit('demo', EX - 0.8, D - 0.8, 0.0, EX + 0.8, D - 0.3, 4.0)
R.camera(target=[[0.233, 0.576], [0.77, 0.576], [0.98, 0.932], [0.022, 0.932]])
R.finish(spots, spawn=[7, 10])
