"""川辺の小公園 (river) — clay diorama. A gravel pocket park on the river, rice fields beyond.

Back: a row of dressed edge stones along the water, a short wooden rail at the centre, a slatted
bench on the right and a little roofed notice board with posters on the left. Beyond: the river with
sky and bank reflections, a far bank of stones and shrubs, green paddies, a village of two-storey
houses, a greenhouse, utility poles, wooded ridges, blue mountains and a sky with clouds (a painted
stage backdrop). Big leaning trees with real trunks and clustered foliage at both corners,
hydrangeas, yellow flowers and rocks on the grass banks, the curb and the lane road at the front.

Run:  blender --background --python blender/river.py -- [--preview]
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import town_parts as tp  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

RNG = random.Random(17)
R = Room('river', '川辺の小公園', '', cols=20, rows=9, wall_h=4.0, bg='#9cc4ea')
M, P, C, D = R.M, R.P, R.cols, R.rows
GL = clay.glass()
gravel = R.mat('gravel', '#cdbba0', rough=0.95, bump=1.2, scale=70)
pebble = [R.mat(f'pebble_{i}', h, rough=0.8, bump=0.4) for i, h in enumerate(('#b8a68e', '#d8cab4', '#a8988a', '#e2d6c2'))]
grass = R.mat('grass', '#8ab04a', rough=0.9, bump=1.0, scale=40)
grass_dk = R.mat('grass_dark', '#6f9a3c', rough=0.9, bump=1.0, scale=40)
asphalt = R.mat('asphalt', '#5f5c5f', rough=0.85, bump=0.7, scale=30)
paint = R.mat('road_paint', '#f2efe6', rough=0.6, bump=0.3)
curb = R.mat('curb', '#c8beac', rough=0.7, bump=0.5, scale=8)
curb_dk = R.mat('curb_dark', '#aea492', rough=0.7, bump=0.5, scale=8)
edge_stone = R.mat('edge_stone', '#a89c90', rough=0.6, bump=0.7, scale=6)
edge_stone_b = R.mat('edge_stone_b', '#b8aca0', rough=0.6, bump=0.7, scale=6)
water = R.mat('river_water', '#3f8f9a', rough=0.03, coat=1.0, bump=0.12, scale=5)
water_deep = R.mat('river_deep', '#2f7882', rough=0.05, coat=1.0, bump=0.1, scale=5)
glint = R.mat('water_glint', '#e8f4f0', emit=clay.hexrgb('#fff4dc'), emit_strength=0.8, rough=0.1)
refl_green = R.mat('water_refl_green', '#4f8a6a', rough=0.05, coat=1.0)
paddy = R.mat('paddy', '#a8d058', rough=0.9, bump=0.9, scale=40)
paddy_row = R.mat('paddy_row', '#8cbc48', rough=0.9, bump=0.8, scale=40)
shrub = R.mat('shrub', '#5f9440', rough=0.9, bump=1.0, scale=16, sss=0.15)
shrub_lt = R.mat('shrub_light', '#88b450', rough=0.9, bump=1.0, scale=16, sss=0.15)
leaves = R.mat('tree_leaves', '#a8c45c', rough=0.8, bump=0.9, scale=14, sss=0.25)
leaves_dk = R.mat('tree_leaves_dark', '#86a84a', rough=0.8, bump=0.9, scale=14, sss=0.2)
leaves_lt = R.mat('tree_leaves_light', '#c4d470', rough=0.8, bump=0.9, scale=14, sss=0.25)
bark = R.mat('bark', '#8a6044', rough=0.8, bump=1.0, scale=10)
house = R.mat('house', '#ece4d4', rough=0.8, bump=0.3)
house_b = R.mat('house_b', '#e4d8c0', rough=0.8, bump=0.3)
roof_dk = R.mat('roof_dark', '#5a5a64', rough=0.45, coat=0.4, bump=0.4)
win_dk = R.mat('window_dark', '#5a6470', rough=0.3, coat=0.5)
greenhouse = R.mat('greenhouse', '#eef2f2', rough=0.25, coat=0.7, sss=0.3)
pole = R.mat('pole_concrete', '#b8b0a4', rough=0.7, bump=0.5, scale=6)
hydr_b = R.mat('hydrangea_blue', '#8fa0e0', bump=0.6, scale=24, sss=0.2)
hydr_p = R.mat('hydrangea_pink', '#f0a0bc', bump=0.6, scale=24, sss=0.2)
hydr_v = R.mat('hydrangea_violet', '#b090d8', bump=0.6, scale=24, sss=0.2)
yellow = R.mat('flower_yellow', '#f4c838', bump=0.5, sss=0.2)
daisy = R.mat('daisy', '#f8f4ec', bump=0.3, sss=0.3)
kawara = R.mat('kawara_grey', '#6e6a72', rough=0.45, coat=0.35, bump=0.5, scale=5)
board_wood = R.mat('board_wood', '#a86a3e', rough=0.5, coat=0.3, bump=0.5, scale=8)
board_dk = R.mat('board_dark', '#7a4a2c', rough=0.5, coat=0.3, bump=0.5, scale=8)
posters = [R.mat(f'poster_{i}', h, rough=0.7, bump=0.1) for i, h in enumerate(('#f4ecd8', '#f0d8a8', '#d8e8f0', '#f4c8b8'))]
iron = R.mat('bench_iron', '#3e3a3a', rough=0.5, coat=0.3)

# ================================================================ ground: gravel plaza, grass banks, curb, road
rbox('base', -8, -2.4, -1.2, C + 8, D + 0.6, -0.15, M['stone'], r=0.08)
rbox('gravel', -8, 0.0, -0.2, C + 8, D + 0.5, 0.1, gravel, r=0.03)
for i in range(700):                                          # loose pebbles on the gravel
    x, y = RNG.uniform(0.5, C - 0.5), RNG.uniform(0.3, D - 0.2)
    s = RNG.uniform(0.05, 0.11)
    blob(f'pebble_{i}', x, y, 0.1, s, s * 0.8, s * 0.5, pebble[i % 4], rot=(0, 0, RNG.uniform(0, 3)))
# grass banks: thin strips up the sides, wider in the front corners
for side, sgn, xe in (('l', 1, 0.0), ('r', -1, C)):
    pts = [(0.0, 2.6), (2.0, 2.2), (4.0, 1.0), (6.5, 0.55), (D + 0.5, 0.35)]
    for k in range(len(pts) - 1):
        (y0, w0), (y1, w1) = pts[k], pts[k + 1]
        w = max(w0, w1)
        a, b = (xe - 8, xe + w) if sgn > 0 else (xe - w, xe + 8)
        rbox(f'grass_{side}_{k}', a, y0, -0.2, b, y1, 0.18, grass, r=0.1)
        for j in range(5):                                    # soft tufts along the gravel edge
            t = (j + 0.5) / 5
            yy = y0 + (y1 - y0) * t
            ww = w0 + (w1 - w0) * t
            blob(f'grass_{side}_{k}_tuft_{j}', xe + sgn * ww, yy, 0.18, 0.45, 0.4, 0.18, grass_dk if j % 2 else grass)
for i in range(int((C + 16) / 1.3)):                          # curb stones (a smooth slab at the path)
    x = -8 + i * 1.3
    if 6.9 < x + 0.65 < 13.1:
        continue
    rbox(f'curb_{i}', x + 0.03, -0.45, -0.2, x + 1.27, 0.0, 0.3, curb, r=0.06)
rbox('path_slab', 7.0, -0.45, -0.2, 13.0, 0.0, 0.14, curb_dk, r=0.04)
rbox('road', -8, -2.4, -0.2, C + 8, -0.45, 0.0, asphalt, r=0.03)
rbox('road_line_l', -8, -1.3, 0.0, 6.4, -1.15, 0.02, paint, r=0.01)
rbox('road_line_r', 13.8, -1.3, 0.0, C + 8, -1.15, 0.02, paint, r=0.01)

# ================================================================ river edge: stones, rail, bench, notice board
x = -6.0
i = 0
while x < C + 6:
    w = RNG.uniform(0.75, 1.05)
    rbox(f'edge_stone_{i}', x + 0.04, D + 0.02, 0.0, x + w - 0.04, D + 0.5, 0.38 + RNG.uniform(-0.03, 0.04),
         edge_stone if i % 3 else edge_stone_b, r=0.13)
    x += w
    i += 1
for i in range(int(C) + 12):                                  # moss + weeds between the stones
    blob(f'edge_moss_{i}', -6 + i * 1.0 + RNG.uniform(0, 0.5), D - 0.02, 0.12, 0.35, 0.15, 0.1, grass_dk)
RX0, RX1 = 7.2, 12.0                                          # wooden rail
for x in (RX0, (RX0 + RX1) / 2, RX1):
    rbox(f'rail_post_{x}', x - 0.14, D + 0.08, 0.3, x + 0.14, D + 0.36, 1.75, board_wood, r=0.05)
    blob(f'rail_post_cap_{x}', x, D + 0.22, 1.76, 0.3, 0.3, 0.12, board_wood)
for z in (0.9, 1.45):
    tp.rod(f'rail_bar_{z}', (RX0 - 0.1, D + 0.05, z), (RX1 + 0.1, D + 0.05, z), 0.085, board_wood, verts=12)
BX = 15.3                                                     # slatted bench with iron legs
for x in (BX - 1.0, BX + 1.0):
    rbox(f'bench_leg_{x}', x - 0.07, D - 0.85, 0.1, x + 0.07, D - 0.75, 0.82, iron, r=0.03)
    rbox(f'bench_leg_b_{x}', x - 0.07, D - 0.35, 0.1, x + 0.07, D - 0.25, 1.75, iron, r=0.03)
    rbox(f'bench_rail_{x}', x - 0.07, D - 0.85, 0.72, x + 0.07, D - 0.25, 0.8, iron, r=0.03)
    rbox(f'bench_foot_{x}', x - 0.09, D - 0.9, 0.1, x + 0.09, D - 0.2, 0.18, iron, r=0.03)
for k in range(4):
    rbox(f'bench_seat_{k}', BX - 1.3, D - 0.88 + k * 0.16, 0.8, BX + 1.3, D - 0.75 + k * 0.16, 0.9, M['wood_light'], r=0.035)
for k in range(3):
    rbox(f'bench_back_{k}', BX - 1.3, D - 0.36, 1.05 + k * 0.24, BX + 1.3, D - 0.25, 1.24 + k * 0.24, M['wood_light'], r=0.035)
R.block('river-bench', 14.0, D - 1.0, 17.0, D)
NX, NY = 2.9, D - 0.45                                        # roofed notice board
rbox('notice_base', NX - 0.4, NY - 0.35, 0.1, NX + 0.4, NY + 0.35, 0.5, edge_stone_b, r=0.06)
rbox('notice_post', NX - 0.14, NY - 0.12, 0.5, NX + 0.14, NY + 0.12, 1.7, board_wood, r=0.04)
rbox('notice_box', NX - 0.8, NY - 0.25, 1.6, NX + 0.8, NY + 0.2, 2.95, board_wood, r=0.05)
rbox('notice_back', NX - 0.68, NY - 0.27, 1.72, NX + 0.68, NY - 0.2, 2.83, M['card_a'], r=0.02)
for k, dx in enumerate((-0.34, 0.34)):
    rbox(f'notice_poster_{k}', NX + dx - 0.26, NY - 0.3, 1.82, NX + dx + 0.26, NY - 0.27, 2.72, posters[k], r=0.01)
    for j in range(5):
        rbox(f'notice_poster_{k}_line_{j}', NX + dx - 0.18, NY - 0.31, 2.0 + j * 0.12, NX + dx + (0.05 if j % 2 else 0.18), NY - 0.3,
             2.03 + j * 0.12, M['charcoal'], r=0.003)
    rbox(f'notice_poster_{k}_head', NX + dx - 0.2, NY - 0.31, 2.52, NX + dx + 0.2, NY - 0.3, 2.64, (hydr_b, M['maple'])[k], r=0.005)
    rbox(f'notice_glass_{k}', NX + dx - 0.31, NY - 0.36, 1.75, NX + dx + 0.31, NY - 0.33, 2.8, GL, r=0.004)
for (a, b, c, d) in ((NX - 0.8, NX - 0.68, 1.6, 2.95), (NX + 0.68, NX + 0.8, 1.6, 2.95), (NX - 0.05, NX + 0.05, 1.6, 2.95),
                     (NX - 0.8, NX + 0.8, 2.83, 2.95), (NX - 0.8, NX + 0.8, 1.6, 1.72)):
    rbox(f'notice_frame_{a:.2f}_{c:.2f}', a, NY - 0.4, c, b, NY - 0.25, d, board_dk, r=0.02)
for sgn in (-1, 1):                                           # little gabled tile roof
    r_ = rbox(f'notice_roof_{sgn}', -0.62, NY - 0.6, -0.07, 0.62, NY + 0.45, 0.07, kawara, r=0.04)
    r_.rotation_euler = (0, sgn * 0.42, 0)
    r_.location = (NX + sgn * 0.55, NY - 0.08, 3.2)
    for k in range(4):
        t = tp.rod(f'notice_tile_{sgn}_{k}', (NX + sgn * (0.12 + k * 0.27), NY - 0.62, 3.47 - (0.12 + k * 0.27) * 0.45),
                   (NX + sgn * (0.12 + k * 0.27), NY + 0.45, 3.47 - (0.12 + k * 0.27) * 0.45), 0.055, kawara, verts=8)
tp.rod('notice_ridge', (NX, NY - 0.65, 3.46), (NX, NY + 0.5, 3.46), 0.1, kawara, verts=12)
R.block('notice-board', 2.0, D - 1.0, 4.0, D)

# ================================================================ the river with reflections, and the far bank
RV1 = D + 7.5                                                 # far bank line
rbox('river_bed', -20, D + 0.4, -1.0, C + 20, RV1 + 0.2, -0.5, M['stone'], r=0.02)
rbox('river', -20, D + 0.4, -0.55, C + 20, RV1 + 0.2, -0.25, water, r=0.01)
rbox('river_far', -20, D + 3.5, -0.55, C + 20, RV1 + 0.2, -0.245, water_deep, r=0.01)
for i in range(70):                                           # sun glints on the water
    gx, gy = RNG.uniform(-6, C + 6), RNG.uniform(D + 0.8, RV1 - 0.4)
    blob(f'glint_{i}', gx, gy, -0.24, RNG.uniform(0.3, 1.0), 0.05, 0.015, glint)
for i in range(60):                                           # rippled reflection of the green bank
    gx, gy = RNG.uniform(-8, C + 8), RNG.uniform(RV1 - 1.6, RV1 - 0.2)
    blob(f'refl_{i}', gx, gy, -0.24, RNG.uniform(0.6, 1.4), 0.12, 0.01, refl_green)
x, i = -12.0, 0
while x < C + 12:                                             # far bank stones + shrubs
    w = RNG.uniform(0.6, 0.9)
    blob(f'far_stone_{i}', x + w / 2, RV1 + 0.25, -0.1, w, 0.45, 0.38, edge_stone if i % 2 else edge_stone_b)
    if i % 2 == 0:
        blob(f'far_shrub_{i}', x + RNG.uniform(0, 0.6), RV1 + 0.9, 0.45, RNG.uniform(1.1, 1.6), 0.9, RNG.uniform(0.9, 1.4),
             shrub if i % 4 else shrub_lt)
    x += w
    i += 1
BK = D + 17.0
rbox('far_fields', -30, RV1 + 0.2, -0.4, C + 30, BK, 0.05, paddy, r=0.02)
for k in range(11):
    rbox(f'paddy_row_{k}', -30, RV1 + 1.6 + k * 0.7, 0.05, C + 30, RV1 + 1.66 + k * 0.7, 0.13, paddy_row, r=0.02)
tp.rod('paddy_path', (9.0, RV1 + 1.4, 0.08), (9.6, BK - 2.2, 0.08), 0.12, pebble[1], verts=8)
for k in range(3):
    tp.rod(f'paddy_levee_{k}', (-30, RV1 + 2.6 + k * 2.4, 0.1), (C + 30, RV1 + 2.6 + k * 2.4, 0.1), 0.08, paddy_row, verts=8)


def village_house(n, x, y, w, mat, h=1.3):
    rbox(f'{n}', x - w / 2, y, 0.0, x + w / 2, y + 0.9, h, mat, r=0.03)
    rbox(f'{n}_eave', x - w / 2 - 0.1, y - 0.12, h * 0.48, x + w / 2 + 0.1, y + 1.0, h * 0.55, roof_dk, r=0.03)
    for sgn in (-1, 1):
        r_ = rbox(f'{n}_roof_{sgn}', -w / 4 - 0.12, y - 0.15, -0.05, w / 4 + 0.12, y + 1.05, 0.05, roof_dk, r=0.03)
        r_.rotation_euler = (0, sgn * 0.42, 0)
        r_.location = (x + sgn * w / 4, y + 0.45, h + 0.12)
    for k in range(int(w / 0.4)):
        for z in (h * 0.15, h * 0.62):
            rbox(f'{n}_win_{k}_{z:.2f}', x - w / 2 + 0.14 + k * 0.4, y - 0.02, z, x - w / 2 + 0.34 + k * 0.4, y, z + 0.22, win_dk, r=0.015)


VY = BK - 3.4
for i, (x, dy, w) in enumerate(((-7.0, 0.4, 1.6), (-3.8, -0.3, 1.3), (0.2, 0.2, 1.8), (2.6, 0.6, 1.2), (6.4, -0.2, 1.5),
                                (9.6, 0.5, 1.3), (12.6, -0.1, 1.8), (16.2, 0.4, 1.2), (23.4, 0.0, 1.7), (27.0, 0.5, 1.3))):
    village_house(f'house_{i}', x, VY + dy, w, house if i % 2 else house_b, h=1.1 + 0.25 * (i % 3 == 0))
for i in range(16):                                           # round trees between the houses
    x = -8.0 + i * 2.4 + RNG.uniform(-0.4, 0.4)
    y = VY + RNG.uniform(0.3, 1.3)
    hh = RNG.uniform(1.3, 2.0)
    cyl(f'village_tree_trunk_{i}', x, y, 0.0, hh * 0.5, 0.06, bark, verts=6)
    blob(f'village_tree_{i}', x, y, hh * 0.6, 1.0, 0.8, hh * 0.75, shrub if i % 2 else shrub_lt)
gh = cyl('greenhouse', 0, 0, -1.0, 1.0, 0.55, greenhouse, verts=24)
gh.rotation_euler = (0, math.pi / 2, 0)
gh.location = (19.8, VY + 0.2, 0.05)
for k in range(5):
    torus(f'greenhouse_rib_{k}', 19.0 + k * 0.4, VY - 0.36, 0.05, 0.56, 0.015, pole, arc=0.5, rot=(-math.pi / 2, 0, math.pi / 2))
for i, x in enumerate((-4.0, 4.5, 13.5, 22.0)):
    cyl(f'far_pole_{i}', x, VY - 0.6, 0.0, 2.6, 0.045, pole, verts=8)
    rbox(f'far_pole_arm_{i}', x - 0.3, VY - 0.62, 2.4, x + 0.3, VY - 0.58, 2.45, pole, r=0.01)
tp.wires('far_wire', [-12.5, -4.0, 4.5, 13.5, 22.0, 30.5], VY - 0.6, [2.4], M['charcoal'], sag=0.25)
tp.sky(R, BK, -40, C + 40,
       clouds=((-4.0, 4.6, 0.6), (4.5, 5.2, 0.5), (12.0, 4.8, 0.7), (19.5, 5.3, 0.5), (27.0, 4.6, 0.6)),
       mountains=((-8, 20, 8.0), (4, 18, 8.6), (15, 18, 9.2), (28, 20, 7.8)),
       ridges=((-6, 16, 5.4), (8, 20, 6.2), (23, 18, 5.6)),
       grove=(-24, C + 24, BK - 1.6, 0.0), rng=RNG, tops=(1.2, 2.6, 3.8, 5.0, 120))

# ================================================================ corner trees, hydrangeas, flowers, rocks
tp.tree(R, 'tree_l', -1.4, D - 0.3, 0.1, 8.6, 5.2, [leaves, leaves_dk, leaves_lt], bark, lean=0.45, n_clumps=20, rng=RNG, depth=0.8)
tp.tree(R, 'tree_r', C + 1.2, D - 0.6, 0.1, 8.6, 4.6, [leaves, leaves_dk, leaves_lt], bark, lean=-0.4, n_clumps=18, rng=RNG, depth=0.8)


def bush(name, x, y, mats, s=1.0, n=7):
    for i in range(5):
        a = i * 1.26
        blob(f'{name}_leaf_{i}', x + 0.4 * s * math.cos(a), y + 0.2 * s * math.sin(a), 0.35 * s, 0.6 * s, 0.45 * s, 0.4 * s,
             shrub if i % 2 else shrub_lt)
    tp.hydrangea(R, name, x, y - 0.1, 0.5 * s, mats, size=s, n=n)


def flowers(name, x, y, mat, s=1.0, n=8):
    for i in range(n):
        a = i * 2.39
        rr = 0.15 + 0.2 * (i % 3)
        fx, fy = x + rr * math.cos(a) * s, y + rr * math.sin(a) * s * 0.6
        tp.rod(f'{name}_stem_{i}', (fx, fy, 0.15), (fx, fy, 0.5 * s + 0.08 * (i % 3)), 0.015, grass_dk, verts=4)
        for k in range(5):
            b = k * 1.26
            blob(f'{name}_petal_{i}_{k}', fx + 0.06 * s * math.cos(b), fy - 0.03, 0.5 * s + 0.08 * (i % 3) + 0.06 * s * math.sin(b),
                 0.09 * s, 0.05 * s, 0.09 * s, mat)
        blob(f'{name}_eye_{i}', fx, fy - 0.05, 0.5 * s + 0.08 * (i % 3), 0.06 * s, 0.04, 0.06 * s, M['maple_b'])
    blob(f'{name}_foliage', x, y, 0.25, 1.0 * s, 0.6 * s, 0.35 * s, shrub_lt)


bush('hydr_back_l', 1.1, D - 0.5, [hydr_b, hydr_v, hydr_b], s=1.7)
flowers('daisies_back', 5.2, D - 0.35, daisy, s=1.0)
flowers('daisies_back_r', 13.0, D - 0.3, daisy, s=0.8, n=6)
bush('hydr_back_r', 17.9, D - 0.5, [hydr_p, M['blossom_white'], hydr_p], s=1.5)
bush('hydr_side_r', C - 0.2, D - 2.6, [hydr_v, hydr_b], s=1.4)
bush('hydr_front_l', 0.6, 2.3, [hydr_v, hydr_p, M['blossom_white']], s=1.8)
flowers('yellow_front_r', C - 0.7, 3.0, yellow, s=1.4, n=12)
bush('hydr_front_r', C - 0.3, 1.6, [hydr_b, hydr_v], s=1.3)
for x, y, s in ((1.2, 1.1, 1.0), (C - 1.4, 1.0, 1.1), (C - 0.9, D - 3.8, 0.8), (-0.2, D - 2.5, 0.8)):
    blob(f'rock_{x}_{y}', x, y, 0.22, 1.0 * s, 0.75 * s, 0.6 * s, edge_stone_b, rot=(0, 0, 0.3))
    blob(f'rock_moss_{x}_{y}', x - 0.1, y - 0.05, 0.45 * s, 0.5 * s, 0.4 * s, 0.12, grass_dk)
R.block('border-left', 0.0, 0.0, 3.0, 2.0)
R.block('border-right', 17.0, 0.0, C, 2.0)

R.lights(key=4.4, fill=420, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'river.json')))
R.title, R.desc = src_map['title'], src_map['description']
spots = [{k: v for k, v in sp.items() if k not in ('hit', 'fixture')} for sp in src_map['spots']]
{sp['id']: sp for sp in spots}['river-edge']['fixture3d'] = (10.0, D + 1.5, -0.2)
R.opening('river-entry', (7.3, -0.3, 0.1), (12.7, -0.3, 1.3))
R.wind((0.5, D - 0.3, 7.0), wide=0.4, fall=0.45, n=10, ink=('#a8c45c', '#c4d470', '#86a84a', '#e0c060'), scale=1.0)
R.camera(target=[[0.1254, 0.5712], [0.8746, 0.5712], [0.9789, 0.8991], [0.0211, 0.8991]])   # the painted map's floor corners (fixed: no drift)
R.finish(spots, spawn=src_map['spawn'])
