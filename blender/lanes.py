"""裏通り (lanes) — clay diorama. The back lane of shop fronts behind the station road.

Left: the pink lamp-exhibit hall (old pachinko parlour): hipped tile roof, an arched gable ringed
with bulbs, a bulb-lined striped valance, tiled pilasters and glass doors onto rows of machines.
Centre: the second-hand shop: gabled roof, board siding, a scalloped olive awning and big windows
full of lamps, a radio, jars and a fan; crates of posters and books out front.
Right: the three-storey old building: lit blinds, a cornice, a steel door under a little canopy,
meter boxes, a louvre and a brick planter of hydrangeas. Bicycle, cone, utility poles, fields,
hills and a summer sky beyond; paving slabs, the curb and the road at the front.

Run:  blender --background --python blender/lanes.py -- [--preview | --meta-only]
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
if __name__ == '__main__':                                   # this street lives inside the long town plate now
    sys.exit('lanes.py is built inside blender/street.py: run that instead')
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

RNG = random.Random(7)
R = Room('lanes', '裏通り', '', cols=24, rows=10, wall_h=4.0, bg='#9cc4ea')
M, P, C, D = R.M, R.P, R.cols, R.rows
GL = clay.glass()
# ground + sky
asphalt = R.mat('asphalt', '#5f5c5f', rough=0.85, bump=0.7, scale=30)
paint = R.mat('road_paint', '#f2efe6', rough=0.6, bump=0.3)
slab_a = R.mat('slab_a', '#dccbb4', rough=0.75, bump=0.5, scale=10)
slab_b = R.mat('slab_b', '#d3c0a8', rough=0.75, bump=0.5, scale=10)
joint = R.mat('joint', '#b8a690', rough=0.8, bump=0.3)
curb = R.mat('curb', '#c4baa8', rough=0.7, bump=0.5, scale=8)
reflector = R.mat('reflector', '#f0b830', rough=0.3, coat=0.8)
skies = [R.mat(f'sky_{i}', h, emit=clay.hexrgb(h), emit_strength=1.15) for i, h in
         enumerate(('#c4dcee', '#aacdec', '#96c0ea', '#86b4e4', '#7aa8de'))]
cloud = R.mat('cloud', '#ffffff', emit=clay.hexrgb('#fffaf2'), emit_strength=1.2, sss=0.3)
mount = R.mat('mountain', '#7a9c9c', rough=0.9, bump=0.5, scale=6)
ridge = R.mat('ridge', '#5f8a68', rough=0.9, bump=0.6, scale=8)
grove = R.mat('grove', '#4f7a48', rough=0.9, bump=0.9, scale=12)
paddy = R.mat('paddy', '#9cc85a', rough=0.9, bump=0.9, scale=40)
paddy_row = R.mat('paddy_row', '#86b44c', rough=0.9, bump=0.8, scale=40)
leaves = R.mat('tree_leaves', '#a8c45c', rough=0.8, bump=0.9, scale=14, sss=0.25)
leaves_dk = R.mat('tree_leaves_dark', '#7fa448', rough=0.8, bump=0.9, scale=14, sss=0.2)
fence = R.mat('fence_wood', '#9a7454', rough=0.8, bump=0.6, scale=10)
# buildings
kawara = R.mat('kawara_terracotta', '#9a6e5e', rough=0.5, coat=0.3, bump=0.5, scale=5)
kawara_g = R.mat('kawara_grey', '#8a8488', rough=0.5, coat=0.3, bump=0.5, scale=5)
pink = R.mat('parlour_pink', '#e4b0a8', rough=0.8, bump=0.5, scale=4)
pink_tile = R.mat('parlour_tile', '#d08e8e', rough=0.35, coat=0.6, bump=0.3)
pink_dk = R.mat('parlour_pink_dark', '#b87078', rough=0.5, coat=0.4, bump=0.3)
stripe = R.mat('valance_stripe', '#c87a88', rough=0.8, bump=0.3, sheen=0.5)
bulb = R.mat('bulb', '#ffe8b0', emit=clay.hexrgb('#ffc868'), emit_strength=4.0)
sconce = R.mat('sconce', '#ffe0a0', emit=clay.hexrgb('#ffbc60'), emit_strength=3.0)
inside_wall = R.mat('inside_wall', '#e8c89a', emit=clay.hexrgb('#ffd8a0'), emit_strength=0.35, rough=0.9)
inside_floor = R.mat('inside_floor', '#c89870', rough=0.4, coat=0.5)
machine = R.mat('machine_cream', '#ece0c0', rough=0.3, coat=0.7)
dial = R.mat('machine_dial', '#f0b060', emit=clay.hexrgb('#ffb050'), emit_strength=1.2)
stool_red = R.mat('stool_red', '#b8505a', rough=0.5, coat=0.5)
board = R.mat('board_cream', '#e6dac4', rough=0.8, bump=0.4, scale=6)
siding = R.mat('siding', '#d8c4a4', rough=0.8, bump=0.6, scale=8)
trim = R.mat('trim_white', '#f0e8da', rough=0.6, bump=0.2)
awning = R.mat('awning_olive', '#c8c46a', rough=0.85, bump=0.4, sheen=0.5)
frame_dk = R.mat('frame_dark', '#6a4a38', rough=0.5, coat=0.4)
metal = R.mat('metal_grey', '#a8a8a4', rough=0.35, metallic=0.7)
concrete = R.mat('concrete', '#ddd2c0', rough=0.85, bump=0.7, scale=7)
concrete_dk = R.mat('concrete_dark', '#c8bba6', rough=0.85, bump=0.7, scale=7)
steel = R.mat('steel_grey', '#8a8e92', rough=0.4, metallic=0.4, bump=0.2)
blind = R.mat('blind_lit', '#f4e8cc', emit=clay.hexrgb('#ffe4b0'), emit_strength=0.9)
brick = R.mat('brick', '#b07a62', rough=0.8, bump=0.7, scale=10)
orange = R.mat('cone_orange', '#ec6a30', rough=0.4, coat=0.5)
crate_y = R.mat('crate_yellow', '#e8c040', rough=0.6, bump=0.3)
crate_b = R.mat('crate_blue', '#5a9ab8', rough=0.6, bump=0.3)
crate_g = R.mat('crate_green', '#6aa058', rough=0.6, bump=0.3)
terracotta = R.mat('terracotta', '#c07a58', rough=0.6, bump=0.5)
hydr_b = R.mat('hydrangea_blue', '#8fa0e0', bump=0.6, scale=24, sss=0.2)
hydr_p = R.mat('hydrangea_pink', '#f0a0bc', bump=0.6, scale=24, sss=0.2)
hydr_v = R.mat('hydrangea_violet', '#b090d8', bump=0.6, scale=24, sss=0.2)
bike = R.mat('bike_frame', '#9cc0a0', rough=0.3, metallic=0.4)
pole = R.mat('pole_concrete', '#b8b0a4', rough=0.7, bump=0.5, scale=6)
yellow_band = R.mat('pole_band', '#f0c030', rough=0.4, coat=0.5)
black = R.mat('black', '#2e2c2c', rough=0.6)
covers = [R.mat(f'cover_{i}', h, rough=0.6, bump=0.2) for i, h in
          enumerate(('#c8504a', '#4f7aa8', '#e8b84a', '#6a9a5a', '#8a5a8a', '#efe0c8'))]

# ================================================================ ground: paving, curb, road
rbox('base', -6, -3.0, -1.2, C + 6, D + 0.8, -0.15, M['stone'], r=0.08)
SL = 1.6                                                       # paving slabs, offset each row
for j, (y0, y1) in enumerate(((0.0, 1.8), (1.8, 3.6), (3.6, 5.4), (5.4, 7.2), (7.2, D + 0.8))):
    off = (j % 2) * SL / 2
    x = -6 - off
    i = 0
    while x < C + 6:
        rbox(f'slab_{j}_{i}', x + 0.03, y0 + 0.03, -0.2, x + SL - 0.03, y1 - 0.03, 0.12 + RNG.uniform(-0.01, 0.01),
             slab_a if (i + j) % 3 else slab_b, r=0.04)
        x += SL
        i += 1
rbox('slab_joints', -6, 0.0, -0.2, C + 6, D + 0.8, 0.09, joint, r=0.01)
for i in range(int((C + 12) / 1.2)):                          # curb stones
    x = -6 + i * 1.2
    rbox(f'curb_{i}', x + 0.02, -0.4, -0.2, x + 1.18, 0.0, 0.2, curb, r=0.05)
for x in (5.5, 13.0, 18.5):
    rbox(f'curb_reflector_{x}', x, -0.43, 0.08, x + 0.45, -0.38, 0.17, reflector, r=0.02)
rbox('drain_frame', 10.8, -0.45, 0.0, 12.2, 0.1, 0.21, metal, r=0.02)
for k in range(9):
    rbox(f'drain_slat_{k}', 10.9 + k * 0.145, -0.42, 0.0, 10.97 + k * 0.145, 0.06, 0.22, black, r=0.005)
rbox('road', -6, -3.0, -0.2, C + 6, -0.4, 0.0, asphalt, r=0.03)
rbox('road_line', -6, -1.3, 0.0, C + 6, -1.15, 0.02, paint, r=0.01)

# ================================================================ backdrop: a painted-stage sky close behind the street
BK = D + 9.0                                                  # backdrop plane (the camera is high: far skies fall off-frame)
for i, (z0, z1) in enumerate(((-2, 1.5), (1.5, 4), (4, 7), (7, 11), (11, 80))):
    rbox(f'sky_band_{i}', -20, BK, z0, C + 20, BK + 0.1, z1, skies[i], r=0.0)
for i, (x, z, s) in enumerate(((1.5, 7.4, 1.0), (6.0, 8.2, 0.8), (12.0, 7.8, 1.0), (16.0, 8.6, 0.7), (24, 7.6, 1.0), (-4, 8.0, 0.9))):
    for k in range(5):
        blob(f'cloud_{i}_{k}', x + (k - 2) * 0.9 * s, BK - 0.3, z + 0.45 * math.sin(k * 1.9) * s, 1.3 * s, 0.3, 0.8 * s, cloud)
for i, (x, w, h) in enumerate(((-6, 14, 11.0), (6, 16, 13.5), (18, 14, 12.0), (29, 14, 10.5))):
    blob(f'mountain_{i}', x, BK - 0.6, -0.5, w, 0.6, h, mount)
for i, (x, w, h) in enumerate(((-4, 12, 7.0), (10, 14, 8.0), (23, 12, 7.4))):
    blob(f'ridge_{i}', x, BK - 1.4, -0.5, w, 0.8, h, ridge)
for i in range(36):                                           # grove line at the foot of the hills
    x = -12 + i * 1.3
    blob(f'grove_{i}', x, BK - 2.4 + RNG.uniform(-0.3, 0.3), 0.6, 1.3, 0.8, 1.8 + RNG.uniform(0, 0.8), grove)
rbox('fields', -20, D + 0.8, -0.25, C + 20, BK, 0.05, paddy, r=0.02)
for k in range(8):
    rbox(f'paddy_row_{k}', -20, D + 1.3 + k * 0.85, 0.05, C + 20, D + 1.38 + k * 0.85, 0.14, paddy_row, r=0.02)
for i, x in enumerate((25.0, 28.5)):                          # farmhouses on the right
    rbox(f'farm_{i}', x - 0.8, BK - 3.6, 0.0, x + 0.8, BK - 2.8, 1.1, board, r=0.04)
    rbox(f'farm_roof_{i}', x - 1.0, BK - 3.7, 1.1, x + 1.0, BK - 2.7, 1.5, kawara_g, r=0.1)

# ---------------------------------------------------------------- left edge: fence and a big tree
for k in range(8):
    x = -2.4 + k * 0.33
    rbox(f'fence_plank_{k}', x, D + 0.1, 0.1, x + 0.3, D + 0.2, 1.9 + 0.05 * (k % 2), fence, r=0.02)
rbox('fence_rail', -2.5, D + 0.22, 1.2, 0.2, D + 0.3, 1.32, frame_dk, r=0.02)
for k in range(4):
    z0 = k * 1.4
    cyl(f'tree_trunk_{k}', -0.4 + 0.12 * k, D + 1.2, z0, z0 + 1.5, 0.32 - 0.04 * k, M['wood_dark'], verts=12)
for k in range(14):
    a = k * 0.62
    rr = 1.0 + 0.8 * (k % 3) / 2
    blob(f'tree_leaf_{k}', 0.2 + rr * math.cos(a), D + 1.2 + 0.6 * math.sin(a), 6.0 + 0.9 * math.sin(a * 1.7),
         1.4, 1.1, 1.0, leaves if k % 3 else leaves_dk)
for k in range(5):
    blob(f'left_bush_{k}', -1.6 + k * 0.5, D + 0.6, 0.6, 0.7, 0.5, 0.6, leaves_dk)

# ================================================================ lamp-exhibit hall (cols 0..7)
H0, H1 = 0.3, 7.4
HD = 3.0                                                      # interior depth
# interior seen through the doors
rbox('hall_in_floor', H0, D, 0.0, H1, D + HD, 0.13, inside_floor, r=0.01)
rbox('hall_in_back', H0, D + HD, 0.0, H1, D + HD + 0.1, 3.2, inside_wall, r=0.01)
for i in range(5):
    x = 2.4 + i * 0.85
    rbox(f'hall_in_machine_{i}', x - 0.35, D + HD - 0.6, 0.6, x + 0.35, D + HD - 0.1, 2.5, machine, r=0.06)
    cyl(f'hall_in_dial_{i}', x, D + HD - 0.62, 0, 0.03, 0.22, dial, verts=18, rot=(math.pi / 2, 0, 0)).location = (x, D + HD - 0.63, 1.8)
    blob(f'hall_in_bulb_{i}', x, D + HD - 0.4, 2.6, 0.12, 0.12, 0.12, bulb)
    cyl(f'hall_in_stool_{i}', x, D + HD - 1.2, 0.13, 0.8, 0.22, stool_red, verts=14)
clay.point_light('hall_inside', (4.0, D + 1.5, 2.4), 260, color=(1, 0.78, 0.55), radius=1.2)
# shell: body around the doorway, tiled skirt, pilasters
DX0, DX1 = 2.2, 6.0
rbox('hall_wall_l', H0, D - 0.05, 0.12, DX0 - 0.1, D + 0.3, 3.3, pink, r=0.04)
rbox('hall_wall_r', DX1 + 0.1, D - 0.05, 0.12, H1, D + 0.3, 3.3, pink, r=0.04)
rbox('hall_wall_top', DX0 - 0.1, D - 0.05, 2.85, DX1 + 0.1, D + 0.3, 3.3, pink, r=0.04)
rbox('hall_side_l', H0, D, 0.12, H0 + 0.3, D + HD + 0.1, 4.0, pink, r=0.04)
rbox('hall_side_r', H1 - 0.3, D, 0.12, H1, D + HD + 0.1, 4.0, pink, r=0.04)
for x0, x1 in ((H0 - 0.08, H0 + 0.55), (H1 - 0.55, H1 + 0.08), (DX0 - 0.42, DX0 - 0.05), (DX1 + 0.05, DX1 + 0.42)):
    rbox(f'hall_pilaster_{x0:.2f}', x0, D - 0.15, 0.12, x1, D + 0.05, 3.35, pink_tile, r=0.04)
    for k in range(11):                                       # tile courses
        rbox(f'hall_pilaster_{x0:.2f}_course_{k}', x0 - 0.01, D - 0.16, 0.4 + k * 0.27, x1 + 0.01, D - 0.14, 0.42 + k * 0.27,
             pink_dk, r=0.003)
for x0, x1 in ((H0 + 0.55, DX0 - 0.42), (DX1 + 0.42, H1 - 0.55)):
    rbox(f'hall_skirt_{x0:.1f}', x0, D - 0.1, 0.12, x1, D + 0.05, 0.9, pink_tile, r=0.03)
    for k in range(int((x1 - x0) / 0.3)):
        rbox(f'hall_skirt_{x0:.1f}_{k}', x0 + k * 0.3 + 0.28, D - 0.11, 0.12, x0 + k * 0.3 + 0.3, D - 0.09, 0.9, pink_dk, r=0.002)
# glass doors (pachinko-door at col 4)
HW = (DX1 - DX0) / 4
for k in range(4):                                             # the middle two leaves slide over the outer ones
    x0 = DX0 + k * HW
    x1 = x0 + HW
    yo = -0.12 if k in (1, 2) else 0.0
    for (a, b, c, d) in ((x0, x0 + 0.07, 0.12, 2.8), (x1 - 0.07, x1, 0.12, 2.8), (x0, x1, 2.72, 2.8), (x0, x1, 0.12, 0.3)):
        rbox(f'hall_door_{k}_{a:.2f}_{c:.2f}', a, D - 0.02 + yo, c, b, D + 0.06 + yo, d, metal, r=0.015)
    rbox(f'hall_door_glass_{k}', x0 + 0.05, D + yo, 0.3, x1 - 0.05, D + 0.03 + yo, 2.72, GL, r=0.005)
    rbox(f'hall_door_handle_{k}', x1 - 0.2 if k % 2 == 0 else x0 + 0.12, D - 0.08 + yo, 1.1, x1 - 0.12 if k % 2 == 0 else x0 + 0.2,
         D - 0.02 + yo, 1.8, metal, r=0.02)
R.slide_door('pachinko-door', [(('hall_door_1_', 'hall_door_glass_1', 'hall_door_handle_1'), -(HW - 0.08)),
                               (('hall_door_2_', 'hall_door_glass_2', 'hall_door_handle_2'), HW - 0.08)],
             [(x, D - 0.3, z) for x in (DX0, DX1) for z in (0.0, 2.85)])
rbox('hall_door_step', DX0 - 0.1, D - 0.4, 0.0, DX1 + 0.1, D, 0.16, pink_tile, r=0.03)
# lit sign box over the doors + striped valance with bulbs
rbox('hall_signbox', DX0 - 0.3, D - 0.25, 2.92, DX1 + 0.3, D - 0.02, 3.2, bulb, r=0.04)
NV = 16
for k in range(NV):
    x0 = H0 - 0.1 + k * (H1 - H0 + 0.2) / NV
    rbox(f'valance_{k}', x0, D - 0.65, 3.3, x0 + (H1 - H0 + 0.2) / NV, D - 0.05, 3.95, stripe if k % 2 else pink, r=0.04).rotation_euler = (0.35, 0, 0)
    blob(f'valance_scallop_{k}', x0 + (H1 - H0 + 0.2) / NV / 2, D - 0.72, 3.26, 0.24, 0.06, 0.12, stripe if k % 2 else pink)
for k in range(NV + 1):
    blob(f'valance_bulb_{k}', H0 - 0.1 + k * (H1 - H0 + 0.2) / NV, D - 0.7, 3.9, 0.13, 0.13, 0.13, bulb)
rbox('hall_cornice', H0 - 0.25, D - 0.35, 3.95, H1 + 0.25, D + 0.3, 4.2, pink_dk, r=0.05)
# arched gable with battens and a ring of bulbs
AC, AR = (H0 + H1) / 2, 3.1
rbox('hall_gable_base', H0, D - 0.05, 4.2, H1, D + 0.25, 4.6, pink, r=0.04)
for k in range(15):
    t = k / 14
    x = AC - AR + t * 2 * AR
    h = math.sqrt(max(0.0, AR ** 2 - (x - AC) ** 2)) * 0.62
    rbox(f'hall_batten_{k}', x - 0.2, D - 0.02, 4.55, x + 0.2, D + 0.2, 4.6 + h, pink if k % 2 else pink_dk, r=0.05)
for k in range(17):
    a = math.pi * k / 16
    blob(f'hall_arch_bulb_{k}', AC + (AR + 0.1) * math.cos(a), D - 0.1, 4.6 + (AR + 0.1) * 0.62 * math.sin(a), 0.16, 0.16, 0.16, bulb)
torus('hall_arch_rim', AC, D - 0.05, 4.6, AR + 0.1, 0.07, pink_dk, arc=0.5, rot=(math.pi / 2, 0, 0)).scale = (1, 0.62, 1)
# hipped terracotta roof behind the arch
rbox('hall_roof', H0 - 0.5, D + 0.3, 4.2, H1 + 0.5, D + HD + 0.6, 4.5, kawara, r=0.12)
clay.kawara_back('hall_roof_tiles', H0 - 0.4, H1 + 0.3, D + 0.6, 4.65, kawara)
rbox('hall_roof_ridge', H0 + 0.6, D + 1.5, 5.2, H1 - 0.6, D + 2.1, 5.5, kawara, r=0.15)
for x, rot in ((H0 + 0.6, 0.5), (H1 - 0.6, -0.5)):
    rbox(f'hall_roof_hip_{x}', x - 0.9, D + 0.5, 4.5, x + 0.9, D + 2.6, 5.3, kawara, r=0.15).rotation_euler = (0, rot, 0)
# wall sconces + hydrangea pot
for x in (H0 + 0.95, H1 - 0.95):
    rbox(f'hall_sconce_back_{x}', x - 0.22, D - 0.2, 1.9, x + 0.22, D - 0.05, 2.6, frame_dk, r=0.04)
    rbox(f'hall_sconce_{x}', x - 0.17, D - 0.34, 1.98, x + 0.17, D - 0.12, 2.52, sconce, r=0.05)
    R.glow(x, D - 0.4, 2.25)
    clay.point_light(f'hall_sconce_light_{x}', (x, D - 0.7, 2.2), 25, color=(1, 0.75, 0.45), radius=0.2)


def pot_hydrangea(name, x, y, mats, size=1.0, pot=terracotta):
    cyl(f'{name}_pot', x, y, 0.12, 0.12 + 0.55 * size, 0.3 * size, pot, verts=16, r_top=0.36 * size)
    cyl(f'{name}_rim', x, y, 0.12 + 0.5 * size, 0.12 + 0.6 * size, 0.38 * size, pot, verts=16)
    for i in range(9):
        a = i * 2.39
        rr = 0.15 + 0.12 * (i % 3)
        blob(f'{name}_head_{i}', x + rr * math.cos(a) * size, y + rr * math.sin(a) * size * 0.6,
             0.12 + (0.85 + 0.12 * (i % 2)) * size, 0.3 * size, 0.28 * size, 0.24 * size, mats[i % len(mats)])
    for i in range(4):
        blob(f'{name}_leaf_{i}', x + 0.3 * math.cos(i * 1.6) * size, y + 0.2 * math.sin(i * 1.6) * size, 0.12 + 0.7 * size,
             0.28 * size, 0.18 * size, 0.08 * size, M['moss'], rot=(0.4, 0, i * 1.6))


pot_hydrangea('hall_hydrangea', 1.5, D - 0.55, [hydr_v, hydr_p, hydr_b])
R.block('pachinko-hydrangea', 1.0, D - 1.0, 2.0, D)

# ================================================================ second-hand shop (cols 8..15)
S0, S1 = 7.8, 15.4
SD = 2.6
SC = (S0 + S1) / 2
rbox('shop_in_floor', S0, D, 0.0, S1, D + SD, 0.13, inside_floor, r=0.01)
rbox('shop_in_back', S0, D + SD, 0.0, S1, D + SD + 0.1, 3.0, inside_wall, r=0.01)
for z in (0.9, 1.6, 2.3):                                     # shelves along the back, full of things
    rbox(f'shop_in_shelf_{z}', S0 + 0.3, D + SD - 0.5, z - 0.05, S1 - 0.3, D + SD - 0.05, z, M['wood'], r=0.01)
    for i in range(16):
        x = S0 + 0.5 + i * (S1 - S0 - 1.0) / 16
        kind = (i + int(z * 10)) % 4
        if kind == 0:
            cyl(f'shop_in_jar_{z}_{i}', x, D + SD - 0.3, z, z + 0.32, 0.12, M['card_a'] if i % 2 else M['blossom_white'], verts=12)
        elif kind == 1:
            rbox(f'shop_in_box_{z}_{i}', x - 0.16, D + SD - 0.45, z, x + 0.16, D + SD - 0.1, z + 0.28, M['card_b'], r=0.02)
        else:
            for b in range(3):
                rbox(f'shop_in_book_{z}_{i}_{b}', x - 0.15 + b * 0.1, D + SD - 0.4, z, x - 0.07 + b * 0.1, D + SD - 0.12,
                     z + 0.3 + 0.04 * b, covers[(i + b) % len(covers)], r=0.01)
clay.point_light('shop_inside', (SC, D + 1.0, 2.4), 240, color=(1, 0.82, 0.55), radius=1.2)
# window displays: radio + lamp (left), lamp + fan (right), a little table each
for side, x0, x1 in (('l', 8.2, 10.9), ('r', 13.3, 15.0)):
    rbox(f'shop_table_{side}', x0 + 0.1, D + 0.15, 0.13, x1 - 0.1, D + 0.9, 0.85, M['wood'], r=0.03)
    lx = x0 + 0.55 if side == 'l' else x1 - 0.5
    cyl(f'shop_lamp_base_{side}', lx, D + 0.5, 0.85, 1.35, 0.06, M['brass'], verts=8)
    cyl(f'shop_lamp_shade_{side}', lx, D + 0.5, 1.3, 1.65, 0.3, sconce, verts=16, r_top=0.16)
    clay.point_light(f'shop_lamp_light_{side}', (lx, D + 0.3, 1.4), 40, color=(1, 0.75, 0.45), radius=0.2)
    R.glow(lx, D, 1.5)
rbox('shop_radio', 9.4, D + 0.3, 0.85, 10.5, D + 0.75, 1.45, M['wood'], r=0.12)
rbox('shop_radio_grille', 9.5, D + 0.27, 0.95, 10.05, D + 0.3, 1.35, M['card_b'], r=0.05)
for k in range(2):
    cyl(f'shop_radio_knob_{k}', 10.2 + k * 0.18, D + 0.27, 0, 0.04, 0.06, M['brass'], verts=10, rot=(math.pi / 2, 0, 0)).location = (10.2 + k * 0.18, D + 0.26, 1.15)
cyl('shop_fan_stand', 13.9, D + 0.5, 0.85, 1.4, 0.04, trim, verts=8)
torus('shop_fan_guard', 13.9, D + 0.4, 1.6, 0.3, 0.025, trim)
for k in range(3):
    blob(f'shop_fan_blade_{k}', 13.9 + 0.14 * math.cos(k * 2.1), D + 0.42, 1.6 + 0.14 * math.sin(k * 2.1), 0.2, 0.03, 0.1,
         crate_b, rot=(0, k * 2.1, 0))
for i in range(4):
    cyl(f'shop_window_vase_{i}', 8.5 + i * 0.25, D + 0.5, 0.85, 1.05 + 0.08 * i, 0.08, covers[i], verts=10)
# shell: walls around the openings, board siding, gable, roof
WIN = ((8.2, 10.9), (13.3, 15.0))
DR = (11.2, 13.0)
rbox('shop_wall_low', S0, D - 0.05, 0.12, S1, D + 0.25, 0.45, siding, r=0.03)
for x0, x1 in ((S0, 8.2), (10.9, 11.2), (13.0, 13.3), (15.0, S1)):
    rbox(f'shop_wall_post_{x0}', x0, D - 0.05, 0.12, x1, D + 0.25, 2.75, siding, r=0.03)
rbox('shop_wall_head', S0, D - 0.05, 2.75, S1, D + 0.25, 4.0, siding, r=0.03)
rbox('shop_side_l', S0, D, 0.12, S0 + 0.3, D + SD + 0.1, 4.0, siding, r=0.03)
rbox('shop_side_r', S1 - 0.3, D, 0.12, S1, D + SD + 0.1, 4.0, siding, r=0.03)
for k in range(int((S1 - S0) / 0.32)):                        # vertical boards above the awning
    x = S0 + 0.1 + k * 0.32
    rbox(f'shop_board_seam_{k}', x, D - 0.08, 3.05, x + 0.03, D - 0.03, 4.0, frame_dk, r=0.005)
for (x0, x1) in WIN:
    for (a, b, c, d) in ((x0, x0 + 0.08, 0.45, 2.75), (x1 - 0.08, x1, 0.45, 2.75), (x0, x1, 2.67, 2.75), (x0, x1, 0.45, 0.55)):
        rbox(f'shop_frame_{x0}_{a:.2f}_{c:.2f}', a, D - 0.1, c, b, D + 0.02, d, frame_dk, r=0.015)
    rbox(f'shop_glass_{x0}', x0 + 0.06, D - 0.05, 0.5, x1 - 0.06, D - 0.02, 2.7, GL, r=0.005)
# shop door: a fixed left leaf and a right leaf that slides across in front of it
DM = (DR[0] + DR[1]) / 2
for (a, b, c, d) in ((DR[0], DR[0] + 0.08, 0.45, 2.75), (DR[1] - 0.08, DR[1], 0.45, 2.75), (DR[0], DR[1], 2.67, 2.75)):
    rbox(f'shop_frame_door_{a:.2f}_{c:.2f}', a, D - 0.1, c, b, D + 0.02, d, frame_dk, r=0.015)
for leaf, a, b, yo in (('fixed', DR[0] + 0.06, DM + 0.03, 0.0), ('slide', DM - 0.03, DR[1] - 0.06, -0.1)):
    for (p, q, c, d) in ((a, a + 0.07, 0.45, 2.7), (b - 0.07, b, 0.45, 2.7), (a, b, 2.62, 2.7), (a, b, 0.45, 0.62)):
        rbox(f'shop_leaf_{leaf}_frame_{p:.2f}_{c:.2f}', p, D - 0.1 + yo, c, q, D - 0.02 + yo, d, frame_dk, r=0.012)
    rbox(f'shop_leaf_{leaf}_glass', a + 0.05, D - 0.07 + yo, 0.6, b - 0.05, D - 0.05 + yo, 2.64, GL, r=0.004)
    hx = DM - 0.15 if leaf == 'fixed' else DM + 0.15
    rbox(f'shop_leaf_{leaf}_handle', hx - 0.03, D - 0.16 + yo, 1.2, hx + 0.03, D - 0.1 + yo, 1.7, M['brass'], r=0.02)
R.slide_door('reuse-door', [(('shop_leaf_slide_',), -(DM - DR[0] - 0.1))],
             [(x, D - 0.3, z) for x in (DR[0], DR[1]) for z in (0.0, 2.8)])
rbox('shop_door_step', DR[0] - 0.1, D - 0.35, 0.0, DR[1] + 0.1, D, 0.18, M['stone'], r=0.03)
# gable: triangle of boards, white fascia, grey tile roof
GH = 1.6
for k in range(int((S1 - S0) / 0.32) + 1):
    x = S0 + k * 0.32
    h = max(0.0, GH * (1 - abs(x - SC) / ((S1 - S0) / 2)))
    if h > 0.05:
        rbox(f'shop_gable_board_{k}', x, D - 0.05, 4.0, x + 0.3, D + 0.2, 4.0 + h, siding if k % 2 else board, r=0.02)
for sgn in (-1, 1):
    ang = math.atan2(GH, (S1 - S0) / 2)
    f = rbox(f'shop_fascia_{sgn}', SC - 0.05 if sgn > 0 else S0 - 0.35, D - 0.25, 3.95, SC + 0.05 if sgn < 0 else S1 + 0.35, D - 0.05, 4.15,
             trim, r=0.03)
    f.rotation_euler = (0, sgn * ang, 0)
    f.location = (SC + sgn * ((S1 - S0) / 4 + 0.15), D - 0.15, 4.0 + GH / 2 + 0.1)
    r = rbox(f'shop_roof_{sgn}', SC - 0.05 if sgn > 0 else S0 - 0.45, D - 0.1, 4.1, SC + 0.05 if sgn < 0 else S1 + 0.45, D + SD + 0.4, 4.4,
             kawara_g, r=0.1)
    r.rotation_euler = (0, sgn * ang, 0)
    r.location = (SC + sgn * ((S1 - S0) / 4 + 0.2), D + SD / 2 + 0.15, 4.25 + GH / 2)
rbox('shop_ridge', SC - 0.35, D - 0.1, 4.0 + GH, SC + 0.35, D + SD + 0.4, 4.0 + GH + 0.35, kawara_g, r=0.15)
rbox('shop_gable_vent', SC - 0.35, D - 0.08, 4.5, SC + 0.35, D - 0.04, 4.95, frame_dk, r=0.03)
# downspouts
for x in (S0 + 0.12, S1 - 0.12):
    cyl(f'shop_downspout_{x}', x, D - 0.2, 0.12, 4.0, 0.06, metal, verts=10)
# scalloped awning
NA = 11
for k in range(NA):
    x0 = S0 + 0.3 + k * (S1 - S0 - 0.6) / NA
    w = (S1 - S0 - 0.6) / NA
    rbox(f'awning_{k}', x0 - 0.01, D - 1.0, 2.85, x0 + w + 0.01, D - 0.05, 3.1, awning, r=0.05).rotation_euler = (0.32, 0, 0)
    blob(f'awning_scallop_{k}', x0 + w / 2, D - 1.06, 2.66, w * 0.52, 0.06, 0.2, awning)
rbox('awning_bar', S0 + 0.3, D - 0.12, 3.15, S1 - 0.3, D - 0.04, 3.3, frame_dk, r=0.02)
# crates of posters and books, pots
for i, (x, mat) in enumerate(((8.6, crate_y), (9.6, crate_b))):
    rbox(f'shop_crate_{i}', x - 0.42, D - 0.85, 0.12, x + 0.42, D - 0.2, 0.68, mat, r=0.04)
    for s in range(3):
        rbox(f'shop_crate_{i}_slot_{s}', x - 0.43, D - 0.86, 0.22 + s * 0.15, x + 0.43, D - 0.83, 0.27 + s * 0.15, black, r=0.005)
    for k in range(6):
        cyl(f'shop_poster_{i}_{k}', x - 0.3 + k * 0.12, D - 0.5 + 0.05 * (k % 2), 0.5, 1.15 + 0.08 * (k % 3), 0.05,
            M['paper'] if k % 2 else M['card_a'], verts=8)
rbox('shop_crate_g', 13.5, D - 0.85, 0.12, 14.4, D - 0.2, 0.62, crate_g, r=0.04)
for k in range(6):
    rbox(f'shop_crate_g_book_{k}', 13.6 + k * 0.13, D - 0.7, 0.55, 13.7 + k * 0.13, D - 0.3, 0.92 + 0.04 * (k % 2), covers[k], r=0.01)
pot_hydrangea('shop_flowers', 7.9, D - 0.55, [hydr_p, M['blossom_white']], size=0.9)
R.block('reuse-planter-and-crates', 7.6, D - 0.9, 11.0, D)
R.block('reuse-green-crate', 13.4, D - 0.9, 14.6, D)

# ---------------------------------------------------------------- bicycle + cone (cols 15..17)
BX, BY = 16.4, D - 1.0
for dx in (-0.6, 0.6):
    torus(f'bike_wheel_{dx}', BX + dx, BY, 0.55, 0.42, 0.04, black, rot=(math.pi / 2, 0, 0))
    torus(f'bike_rim_{dx}', BX + dx, BY, 0.55, 0.36, 0.015, metal, rot=(math.pi / 2, 0, 0))
    blob(f'bike_hub_{dx}', BX + dx, BY, 0.55, 0.08, 0.08, 0.08, metal)
for (x0, z0, x1, z1) in ((BX - 0.6, 0.55, BX - 0.1, 1.05), (BX - 0.1, 1.05, BX + 0.5, 1.0), (BX - 0.1, 1.05, BX + 0.05, 0.55),
                         (BX + 0.05, 0.55, BX - 0.6, 0.55), (BX + 0.5, 1.0, BX + 0.6, 0.55), (BX + 0.05, 0.55, BX + 0.5, 1.0)):
    L = math.hypot(x1 - x0, z1 - z0)
    t = rbox(f'bike_tube_{x0:.2f}_{z0:.2f}_{x1:.2f}', -L / 2, -0.03, -0.03, L / 2, 0.03, 0.03, bike, r=0.02)
    t.location = ((x0 + x1) / 2, BY, (z0 + z1) / 2)
    t.rotation_euler = (0, -math.atan2(z1 - z0, x1 - x0), 0)
rbox('bike_seat', BX - 0.3, BY - 0.08, 1.12, BX + 0.02, BY + 0.08, 1.2, black, r=0.03)
cyl('bike_seat_post', BX - 0.12, BY, 1.0, 1.15, 0.025, metal, verts=6)
cyl('bike_bar_post', BX + 0.52, BY, 1.0, 1.3, 0.025, metal, verts=6)
rbox('bike_bar', BX + 0.47, BY - 0.32, 1.28, BX + 0.57, BY + 0.32, 1.34, metal, r=0.02)
rbox('bike_basket', BX + 0.6, BY - 0.22, 0.95, BX + 1.0, BY + 0.22, 1.28, M['wood_light'], r=0.04)
rbox('bike_fender', BX + 0.35, BY - 0.05, 0.98, BX + 0.85, BY + 0.05, 1.02, bike, r=0.02)
cyl('cone', 17.6, D - 1.3, 0.2, 1.05, 0.26, orange, verts=18, r_top=0.04)
rbox('cone_base', 17.25, D - 1.65, 0.12, 17.95, D - 0.95, 0.22, orange, r=0.04)
for z, rr in ((0.48, 0.2), (0.74, 0.13)):
    cyl(f'cone_stripe_{z}', 17.6, D - 1.3, z, z + 0.1, rr + 0.012, M['white'], verts=18, r_top=rr - 0.01)
R.block('bicycle-and-cone', 15.0, D - 2.0, 18.0, D)

# ================================================================ old three-storey building (cols 16..23)
O0, O1 = 15.6, C - 1.0
rbox('bldg_body', O0, D, 0.12, O1, D + 4.0, 9.2, concrete, r=0.06)
for x0, x1 in ((O0 - 0.12, O0 + 0.25), (O1 - 0.25, O1 + 0.12)):
    rbox(f'bldg_edge_{x0:.1f}', x0, D - 0.12, 0.12, x1, D + 0.1, 9.2, concrete_dk, r=0.04)
for z in (0.12,):
    rbox('bldg_plinth', O0 - 0.1, D - 0.15, z, O1 + 0.1, D + 0.05, 0.55, concrete_dk, r=0.03)
for z in (3.35, 6.35):
    rbox(f'bldg_band_{z}', O0 - 0.18, D - 0.25, z, O1 + 0.18, D + 0.05, z + 0.32, concrete_dk, r=0.05)
for z in (3.95, 6.95):
    for k in range(3):
        x0 = O0 + 0.65 + k * 2.15
        x1 = x0 + 1.75
        rbox(f'bldg_win_sill_{z}_{k}', x0 - 0.12, D - 0.34, z - 0.15, x1 + 0.12, D + 0.02, z, concrete_dk, r=0.03)
        rbox(f'bldg_win_back_{z}_{k}', x0, D - 0.1, z, x1, D - 0.04, z + 1.75, blind, r=0.01)
        for j in range(10):
            rbox(f'bldg_slat_{z}_{k}_{j}', x0 + 0.04, D - 0.14, z + 0.45 + j * 0.13, x1 - 0.04, D - 0.1, z + 0.5 + j * 0.13,
                 trim, r=0.005)
        for (a, b, c, d) in ((x0, x0 + 0.07, z, z + 1.75), (x1 - 0.07, x1, z, z + 1.75), (x0, x1, z + 1.68, z + 1.75),
                             ((x0 + x1) / 2 - 0.035, (x0 + x1) / 2 + 0.035, z, z + 1.75)):
            rbox(f'bldg_win_frame_{z}_{k}_{a:.2f}_{c:.2f}', a, D - 0.22, c, b, D - 0.1, d, metal, r=0.01)
        rbox(f'bldg_win_glass_{z}_{k}', x0 + 0.04, D - 0.18, z, x1 - 0.04, D - 0.16, z + 1.72, GL, r=0.003)
rbox('bldg_parapet', O0 - 0.15, D - 0.15, 9.2, O1 + 0.15, D + 4.0, 9.55, concrete_dk, r=0.05)
rbox('bldg_coping', O0 - 0.2, D - 0.2, 9.55, O1 + 0.2, D + 0.3, 9.65, metal, r=0.02)
cyl('bldg_downpipe', O1 - 0.4, D - 0.15, 0.12, 9.3, 0.06, metal, verts=10)
for z in (2.0, 5.0, 8.0):
    rbox(f'bldg_pipe_clip_{z}', O1 - 0.5, D - 0.22, z, O1 - 0.3, D - 0.08, z + 0.08, metal, r=0.01)
# ground floor: door, canopy, lamp, transom, meters, louvre
DX = 18.5                                                     # office-door at col 18
rbox('bldg_door_recess', DX - 0.7, D - 0.02, 0.12, DX + 0.7, D + 0.25, 2.95, concrete_dk, r=0.03)
for (a, b, c, d) in ((DX - 0.72, DX - 0.6, 0.12, 2.85), (DX + 0.6, DX + 0.72, 0.12, 2.85), (DX - 0.72, DX + 0.72, 2.75, 2.85)):
    rbox(f'bldg_door_frame_{a:.2f}_{c:.2f}', a, D - 0.12, c, b, D + 0.02, d, metal, r=0.01)
rbox('bldg_door', DX - 0.58, D - 0.06, 0.15, DX + 0.58, D + 0.02, 2.73, steel, r=0.03)
rbox('bldg_door_window', DX - 0.16, D - 0.09, 1.7, DX + 0.16, D - 0.05, 2.45, blind, r=0.02)
rbox('bldg_door_window_frame', DX - 0.2, D - 0.08, 1.66, DX + 0.2, D - 0.06, 2.49, metal, r=0.01)
blob('bldg_door_knob', DX + 0.42, D - 0.12, 1.3, 0.07, 0.07, 0.07, M['brass'])
rbox('bldg_door_step', DX - 0.85, D - 0.5, 0.0, DX + 0.85, D, 0.2, concrete_dk, r=0.03)
rbox('bldg_canopy', DX - 1.0, D - 0.7, 2.95, DX + 1.0, D, 3.1, concrete_dk, r=0.03)
rbox('bldg_lamp', DX - 0.22, D - 0.5, 2.8, DX + 0.22, D - 0.3, 2.95, sconce, r=0.03)
clay.point_light('bldg_lamp_light', (DX, D - 0.6, 2.6), 30, color=(1, 0.78, 0.5), radius=0.2)
R.glow(DX, D - 0.5, 2.8)
for k in range(2):
    for j in range(2):
        x0, z0 = 19.55 + k * 0.48, 1.75 + j * 0.55
        rbox(f'meter_{k}_{j}', x0, D - 0.16, z0, x0 + 0.4, D - 0.02, z0 + 0.45, R.mat('meter_box', '#8a6a52', rough=0.5), r=0.03)
        rbox(f'meter_face_{k}_{j}', x0 + 0.08, D - 0.18, z0 + 0.18, x0 + 0.32, D - 0.15, z0 + 0.36, trim, r=0.01)
for k in range(3):
    cyl(f'meter_pipe_{k}', 19.75 + k * 0.25, D - 0.1, 0.55, 1.75, 0.025, metal, verts=6)
rbox('louvre_frame', 21.0, D - 0.1, 2.1, 22.2, D, 3.1, concrete_dk, r=0.03)
for j in range(7):
    rbox(f'louvre_slat_{j}', 21.08, D - 0.14, 2.18 + j * 0.13, 22.12, D - 0.08, 2.24 + j * 0.13, metal, r=0.008)
# brick planter with hydrangeas and a shrub
rbox('planter_brick', 19.2, D - 1.0, 0.12, C - 0.1, D - 0.1, 0.75, brick, r=0.04)
for j in range(3):
    for k in range(int((C - 0.1 - 19.2) / 0.5)):
        x = 19.2 + k * 0.5 + (0.25 if j % 2 else 0)
        rbox(f'planter_course_{j}_{k}', x, D - 1.02, 0.12 + j * 0.2 + 0.18, x + 0.48, D - 1.0, 0.12 + j * 0.2 + 0.2, joint, r=0.003)
rbox('planter_cap', 19.15, D - 1.05, 0.75, C - 0.05, D - 0.05, 0.82, concrete_dk, r=0.03)
for i in range(10):
    x = 19.55 + i * 0.42
    for k in range(3):
        blob(f'planter_head_{i}_{k}', x + 0.12 * math.cos(k * 2.1), D - 0.55 + 0.1 * math.sin(k * 2.1), 1.05 + 0.08 * k,
             0.26, 0.24, 0.22, (hydr_b, hydr_p, hydr_v)[(i + k) % 3])
    blob(f'planter_leaf_{i}', x, D - 0.45, 0.88, 0.35, 0.3, 0.12, M['moss'])
props.plant('planter_shrub', C - 0.6, D - 0.55, z=0.82, size=1.4)

# ---------------------------------------------------------------- utility poles, transformers, wires
for i, x in enumerate((7.65, C - 0.5)):
    y = D + 0.35 if i == 0 else D - 0.45
    cyl(f'util_pole_{i}', x, y, 0.12, 10.0, 0.17, pole, verts=14, r_top=0.13)
    for k in range(6):                                        # yellow/black warning band
        cyl(f'util_band_{i}_{k}', x, y, 1.2 + k * 0.22, 1.42 + k * 0.22, 0.18, yellow_band if k % 2 == 0 else black, verts=14)
    rbox(f'util_arm_{i}', x - 1.0, y - 0.06, 9.2, x + 1.0, y + 0.06, 9.35, M['wood_dark'], r=0.02)
    for dx in (-0.8, 0.0, 0.8):
        cyl(f'util_insulator_{i}_{dx}', x + dx, y, 9.35, 9.6, 0.06, trim, verts=8)
    cyl(f'util_transformer_{i}', x + 0.4, y - 0.1, 7.0, 7.9, 0.26, metal, verts=14)
    rbox(f'util_transformer_strap_{i}', x + 0.1, y - 0.15, 7.3, x + 0.2, y - 0.05, 7.6, black, r=0.01)
for k in range(4):                                            # sagging wires as short tilted pieces
    z = 9.5 - k * 0.3
    for s in range(12):
        x0 = -6 + s * (C + 12) / 12
        x1 = x0 + (C + 12) / 12
        sag = 0.25 * math.sin(math.pi * ((s + 0.5) % 6) / 6)
        rbox(f'wire_{k}_{s}', x0, D + 0.3, z - sag - 0.012, x1, D + 0.32, z - sag + 0.012, black, r=0.0)
rbox('side_fence', C + 0.2, D - 3.2, 0.12, C + 0.32, D + 0.4, 1.3, fence, r=0.02)
for k in range(4):
    cyl(f'side_fence_post_{k}', C + 0.26, D - 3.2 + k * 1.2, 0.12, 1.45, 0.06, fence, verts=8)

# ---------------------------------------------------------------- home-lane sign at the front (spot home-lane at [21, 9])
HX = 21.5
for dx in (-0.6, 0.6):
    cyl(f'home_sign_post_{dx}', HX + dx, 0.45, 0.12, 1.75, 0.05, M['wood_dark'], verts=8)
rbox('home_sign', HX - 0.95, 0.38, 1.3, HX + 0.95, 0.5, 2.05, R.mat('sign_green', '#63775a', rough=0.6, bump=0.3), r=0.06)
clay.text('home_sign_text', '住宅', HX - 0.15, 0.34, 1.68, 0.42, M['paper'])
rbox('home_sign_arrow', HX + 0.45, 0.33, 1.45, HX + 0.55, 0.36, 1.9, M['paper'], r=0.02)
blob('home_sign_arrow_head', HX + 0.5, 0.34, 1.45, 0.16, 0.02, 0.12, M['paper'])

R.lights(key=4.4, fill=420, rim=280)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'lanes.json')))
R.title, R.desc = src_map['title'], src_map['description']
spots = [{k: v for k, v in sp.items() if k not in ('hit', 'fixture')} for sp in src_map['spots']]
R.opening('pachinko-door', (DX0, D - 0.1, 0.12), (DX1, D - 0.1, 2.8))
R.opening('reuse-door', (DR[0], D - 0.1, 0.12), (DR[1], D - 0.1, 2.7))
R.opening('office-door', (DX - 0.6, D - 0.1, 0.12), (DX + 0.6, D - 0.1, 2.7))
R.opening('road-door', (-0.3, 0.3, 0.12), (0.2, 2.5, 2.2))
R.opening('river-path', (C - 0.2, 3.5, 0.12), (C + 0.3, 6.5, 2.2))
R.opening('home-lane', (HX - 0.95, 0.4, 0.12), (HX + 0.95, 0.4, 2.05))
# ambient: the parlour's bulbs run in loops, the big tree sways
R.bulbs([(H0 - 0.1 + k * (H1 - H0 + 0.2) / NV, D - 0.78, 3.9) for k in range(NV + 1)], r=13, speed=0.7, period=4)
R.bulbs([(AC + (AR + 0.1) * math.cos(math.pi * k / 16), D - 0.18, 4.6 + (AR + 0.1) * 0.62 * math.sin(math.pi * k / 16))
         for k in range(17)], r=15, speed=-0.55, period=6)
R.sway_objects('tree_leaf_', amp=3.4)
R.camera(target=[[0.08, 0.625], [0.92, 0.625], [0.94, 0.88], [0.06, 0.88]], cy=-90.0, cz=40.0, lens=160, shift=-0.3)
R.finish(spots, spawn=src_map['spawn'])
