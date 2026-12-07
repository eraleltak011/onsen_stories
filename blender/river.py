"""川辺の小公園 (river) — clay diorama. A gravel pocket park on the river, rice fields beyond.

Back: a stone edge along the water, a short wooden rail at the centre, a bench on the right and a
roofed notice board on the left. Beyond: the river, a far bank of shrubs, green paddies, houses,
a greenhouse and wooded hills. Big trees and hydrangeas at the corners, the lane road at the front.

Run:  blender --background --python blender/river.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('river', '川辺の小公園', '', cols=20, rows=9, wall_h=4.0)
M, P, C, D = R.M, R.P, R.cols, R.rows
gravel = R.mat('gravel', '#c8b49a', rough=0.95, bump=1.0, scale=60)
grass = R.mat('grass', '#8ab050', rough=0.9, bump=0.8, scale=30)
asphalt = R.mat('asphalt', '#6a6668', rough=0.85, bump=0.6, scale=30)
paint = R.mat('road_paint', '#f2efe6', rough=0.6, bump=0.3)
curb = R.mat('curb', '#c8c0b0', rough=0.7, bump=0.4)
water = R.mat('river_water', '#3f8f98', rough=0.04, coat=1.0, bump=0.15, scale=6)
sky_lo = R.mat('sky_lo', '#f4e0c0', emit=clay.hexrgb('#ffe8c8'), emit_strength=1.3)
sky_hi = R.mat('sky_hi', '#a8c8e8', emit=clay.hexrgb('#a0c4ec'), emit_strength=1.1)
hill = R.mat('hill', '#5f8a58', rough=0.9, bump=0.6, scale=8)
hill_far = R.mat('hill_far', '#8aa8a0', rough=0.9, bump=0.4, scale=6)
field = R.mat('field', '#a8cc60', rough=0.9, bump=0.9, scale=40)
leaves = R.mat('tree_leaves', '#a8c060', rough=0.8, bump=0.8, scale=12, sss=0.2)
hydr_b = R.mat('hydrangea_blue', '#8f8fd8', bump=0.5, scale=20)
yellow = R.mat('flower_yellow', '#f0c840', bump=0.5)
house = R.mat('house', '#ece4d4', rough=0.8, bump=0.3)
greenhouse = R.mat('greenhouse', '#e8eef0', rough=0.3, coat=0.6)

# ---------------------------------------------------------------- ground: gravel plaza, grass corners, road front
rbox('base', -6, -2.2, -1.2, C + 6, D + 0.4, -0.15, M['stone'], r=0.08)
rbox('gravel', -6, 0.0, -0.2, C + 6, D + 0.3, 0.1, gravel, r=0.03)
for x0, x1, a in ((-6, 2.6, 1), (C - 2.6, C + 6, -1)):         # grass along the sides
    rbox(f'grass_{a}', x0, 0.0, -0.2, x1, D + 0.3, 0.16, grass, r=0.08)
rbox('curb_l', -6, -0.35, -0.2, 7.2, 0.0, 0.25, curb, r=0.05)
rbox('curb_r', 12.8, -0.35, -0.2, C + 6, 0.0, 0.25, curb, r=0.05)
for x in range(-6, int(C) + 6):
    if 7.2 < x + 0.5 < 12.8:
        continue
    rbox(f'curb_joint_{x}', x - 0.02, -0.37, 0.0, x + 0.02, 0.0, 0.26, M['stone'], r=0.005)
rbox('path_slab', 7.2, -0.35, -0.2, 12.8, 0.0, 0.12, curb, r=0.04)
rbox('road', -6, -2.2, -0.2, C + 6, -0.35, 0.0, asphalt, r=0.03)
rbox('road_line_l', -6, -1.0, 0.0, 6.0, -0.88, 0.02, paint, r=0.01)
rbox('road_line_r', 14.0, -1.0, 0.0, C + 6, -0.88, 0.02, paint, r=0.01)

# ---------------------------------------------------------------- river edge: stones, rail, bench, notice board
for i in range(int(C) * 2 + 8):
    x = -2 + i * 0.5
    blob(f'edge_stone_{i}', x + 0.1 * math.sin(i * 1.7), D + 0.1, 0.15, 0.55, 0.45, 0.32, M['stone'])
RX0, RX1 = 8.4, 11.6
for x in (RX0, (RX0 + RX1) / 2, RX1):
    rbox(f'rail_post_{x}', x - 0.1, D - 0.05, 0.1, x + 0.1, D + 0.15, 1.4, M['wood'], r=0.04)
for z in (0.75, 1.25):
    rbox(f'rail_bar_{z}', RX0 - 0.1, D - 0.02, z, RX1 + 0.1, D + 0.12, z + 0.14, M['wood'], r=0.04)
BX = 15.3
rbox('bench_seat', BX - 1.2, D - 0.8, 0.75, BX + 1.2, D - 0.3, 0.88, M['wood_light'], r=0.04)
for z in (1.1, 1.4):
    rbox(f'bench_back_{z}', BX - 1.2, D - 0.32, z, BX + 1.2, D - 0.22, z + 0.2, M['wood_light'], r=0.03)
for x in (BX - 1.0, BX + 1.0):
    rbox(f'bench_leg_{x}', x - 0.06, D - 0.75, 0.1, x + 0.06, D - 0.25, 0.75, M['charcoal'], r=0.02)
    rbox(f'bench_back_post_{x}', x - 0.06, D - 0.32, 0.75, x + 0.06, D - 0.22, 1.65, M['charcoal'], r=0.02)
R.block('river-bench', 14.0, D - 1.0, 17.0, D)
NX = 2.9
cyl('notice_post', NX, D - 0.4, 0.1, 1.6, 0.1, M['wood'], verts=8)
rbox('notice_base', NX - 0.35, D - 0.75, 0.1, NX + 0.35, D - 0.05, 0.4, M['stone'], r=0.05)
rbox('notice_box', NX - 0.7, D - 0.55, 1.5, NX + 0.7, D - 0.2, 2.6, M['wood'], r=0.05)
for dx in (-0.33, 0.33):
    rbox(f'notice_pane_{dx}', NX + dx - 0.28, D - 0.58, 1.65, NX + dx + 0.28, D - 0.53, 2.45, M['paper'], r=0.02)
rbox('notice_roof', NX - 0.95, D - 0.85, 2.6, NX + 0.95, D + 0.1, 2.85, M['roof'], r=0.08)
R.block('notice-board', 2.0, D - 1.0, 4.0, D)

# ---------------------------------------------------------------- the river and beyond
rbox('river_bed', -14, D + 0.3, -0.9, C + 14, D + 6.0, -0.4, M['stone'], r=0.02)
rbox('river', -14, D + 0.3, -0.45, C + 14, D + 6.0, -0.2, water, r=0.01)
for i in range(int(C) * 2 + 10):                             # far bank stones + shrubs
    x = -5 + i * 0.6
    blob(f'far_stone_{i}', x, D + 6.0, -0.1, 0.6, 0.4, 0.3, M['stone'])
    if i % 2 == 0:
        blob(f'far_shrub_{i}', x, D + 6.5, 0.4, 1.2, 0.8, 0.8, hill)
rbox('far_bank', -20, D + 6.0, -0.3, C + 20, D + 18.0, 0.2, field, r=0.02)
for k in range(10):
    rbox(f'paddy_row_{k}', -20, D + 7.2 + k * 1.0, 0.2, C + 20, D + 7.3 + k * 1.0, 0.28, grass, r=0.02)
for i, x in enumerate((-2.0, 3.0, 7.0, 11.5, 16.0, 21.0)):   # village row
    y = D + 17.0
    rbox(f'house_{i}', x - 1.0, y, 0.2, x + 1.0, y + 1.0, 1.5, house, r=0.04)
    rbox(f'house_roof_{i}', x - 1.2, y - 0.1, 1.5, x + 1.2, y + 1.1, 1.95, M['roof'], r=0.1)
    blob(f'house_tree_{i}', x + 1.6, y + 0.5, 1.2, 0.9, 0.7, 1.2, hill)
rbox('greenhouse', 13.0, D + 16.0, 0.2, 15.4, D + 17.2, 1.0, greenhouse, r=0.4)
for i, (x, w, h, mat) in enumerate(((-6, 12, 2.2, hill), (8, 14, 3.0, hill), (26, 12, 2.4, hill),
                                    (2, 14, 4.2, hill_far), (18, 16, 4.6, hill_far))):
    blob(f'hill_{i}', x, D + 24.0 + (4 if mat is hill_far else 0), 0.2, w, 3.0, h, mat)
rbox('sky_low', -40, D + 32.0, -2, C + 40, D + 32.1, 8.0, sky_lo, r=0.02)
rbox('sky_high', -80, D + 32.0, 8.0, C + 80, D + 32.1, 200.0, sky_hi, r=0.02)

# ---------------------------------------------------------------- corner trees, hydrangeas, rocks


def tree(name, x, y, lean):
    for k in range(5):
        z0 = k * 1.2
        cyl(f'{name}_trunk_{k}', x + lean * k * 0.25, y, z0, z0 + 1.3, 0.42 - 0.05 * k, M['wood_dark'], verts=12)
    for k in range(10):
        a = k * 0.7
        blob(f'{name}_leaf_{k}', x + lean * 1.6 + 1.8 * math.cos(a), y + 0.6 * math.sin(a), 6.2 + 0.8 * math.sin(a * 1.7),
             1.6, 1.3, 1.1, leaves)


tree('tree_l', 0.3, D - 0.6, 1)
tree('tree_r', C - 0.3, D - 1.2, -1)


def flowers(name, x, y, mats, n=7, s=1.0):
    for i in range(n):
        blob(f'{name}_{i}', x + 0.45 * s * math.cos(i * 1.3), y + 0.25 * s * math.sin(i * 1.3), 0.5 + 0.12 * (i % 2),
             0.42 * s, 0.38 * s, 0.34 * s, mats[i % len(mats)])
    blob(f'{name}_leaves', x, y, 0.3, 1.1 * s, 0.7 * s, 0.4 * s, M['moss'])


flowers('hydr_back_l', 1.9, D - 1.3, [hydr_b, M['pink']])
flowers('hydr_back_r', 17.3, D - 0.9, [M['pink'], M['blossom_white']])
flowers('hydr_front_l', 0.8, 1.8, [hydr_b, M['pink'], M['blossom_white']], s=1.2)
flowers('flowers_front_r', C - 0.8, 2.4, [yellow, M['moss']], s=1.1)
flowers('hydr_mid_r', C - 0.7, D - 3.0, [hydr_b, M['blossom_white']])
for x, y in ((1.6, 0.9), (C - 1.5, 1.0), (C - 1.2, D - 4.2)):
    blob(f'rock_{x}_{y}', x, y, 0.25, 0.9, 0.7, 0.5, M['stone'])
R.block('border-left', 0.0, 0.0, 3.0, 2.0)
R.block('border-right', 17.0, 0.0, C, 2.0)

R.lights(key=4.4, fill=420, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'river.json')))
R.title, R.desc = src_map['title'], src_map['description']
spots = [{k: v for k, v in sp.items() if k not in ('hit', 'fixture')} for sp in src_map['spots']]
{sp['id']: sp for sp in spots}['river-edge']['fixture3d'] = (10.0, D + 1.5, -0.2)
R.opening('river-entry', (7.3, -0.3, 0.1), (12.7, -0.3, 1.3))
R.camera(target=src_map['projection'])
R.finish(spots, spawn=src_map['spawn'])
