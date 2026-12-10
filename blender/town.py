"""町 (town) — clay diorama. The street in front of the bathhouse, on a late summer afternoon.

Back left: the bathhouse front — a tiled kawara roof with ridge and eaves, brick chimney, timber frame
and plastered walls, the indigo noren with the onsen mark over a lit doorway with wooden steps, wall
lanterns, a stave reception counter with flowers, a vending machine full of drinks, potted hydrangea,
a flower planter and a plank fence. Back centre: the bus stop bench, sign and timetable, a pipe rail
onto tall rice, a farmhouse and the hills. Back right: the little grocery — board-and-batten walls,
a gable roof, the green scalloped awning, glass doors onto lit shelves, crates of real produce,
two bicycles, the curve mirror. Utility poles and wires, big trees, a painted-stage sky with clouds.
Front: the road with white lines, curb markers, a drain and the crosswalk on the right.

Run:  blender --background --python blender/town.py -- [--preview]
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
if __name__ == '__main__':                                   # this street lives inside the long town plate now
    sys.exit('town.py is built inside blender/street.py: run that instead')
import clay  # noqa: E402
import goods  # noqa: E402
import town_parts as tp  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

RNG = random.Random(11)
R = Room('town', '町', '', cols=24, rows=15, wall_h=4.0, bg='#9cc4ea')
M, P, C, D = R.M, R.P, R.cols, R.rows
G = goods.Goods(R)
GL = clay.glass()
# ground
asphalt = R.mat('asphalt', '#5f5c5f', rough=0.85, bump=0.7, scale=30)
paint = R.mat('road_paint', '#f2efe6', rough=0.6, bump=0.4, scale=20)
slab_a = R.mat('slab_a', '#d8cfc0', rough=0.75, bump=0.5, scale=10)
slab_b = R.mat('slab_b', '#cfc5b4', rough=0.75, bump=0.5, scale=10)
joint = R.mat('joint', '#aea494', rough=0.8, bump=0.3)
curb = R.mat('curb', '#c4baa8', rough=0.7, bump=0.5, scale=8)
reflector = R.mat('reflector', '#f0b830', rough=0.3, coat=0.8)
metal = R.mat('metal_grey', '#a8a8a4', rough=0.35, metallic=0.7)
black = R.mat('black', '#2e2c2c', rough=0.6)
# landscape
paddy = R.mat('paddy', '#9cc85a', rough=0.9, bump=0.9, scale=40)
paddy_row = R.mat('paddy_row', '#86b44c', rough=0.9, bump=0.8, scale=40)
rice = R.mat('rice', '#8cbc48', rough=0.8, bump=1.0, scale=50, sss=0.2)
rice_dk = R.mat('rice_dark', '#74a23e', rough=0.8, bump=1.0, scale=50, sss=0.2)
leaves = R.mat('tree_leaves', '#a8c45c', rough=0.8, bump=0.9, scale=14, sss=0.25)
leaves_dk = R.mat('tree_leaves_dark', '#86a84a', rough=0.8, bump=0.9, scale=14, sss=0.2)
leaves_lt = R.mat('tree_leaves_light', '#c4d470', rough=0.8, bump=0.9, scale=14, sss=0.25)
bark = R.mat('bark', '#7a5a42', rough=0.8, bump=0.9, scale=10)
fence = R.mat('fence_wood', '#9a7454', rough=0.8, bump=0.6, scale=10)
pole = R.mat('pole_concrete', '#b8b0a4', rough=0.7, bump=0.5, scale=6)
yellow_band = R.mat('pole_band', '#f0c030', rough=0.4, coat=0.5)
trim = R.mat('trim_white', '#f0e8da', rough=0.6, bump=0.2)
# bathhouse
kawara = R.mat('kawara', '#8e6252', rough=0.45, coat=0.35, bump=0.5, scale=5)
kawara_dk = R.mat('kawara_dark', '#6e4a3e', rough=0.45, coat=0.35, bump=0.5, scale=5)
brick = R.mat('brick', '#b0604a', rough=0.8, bump=0.7, scale=10)
mortar = R.mat('mortar', '#d8c8b0', rough=0.9, bump=0.3)
plaster = R.mat('bath_plaster', '#efd2a0', rough=0.95, bump=0.6, scale=3.5)
timber = R.mat('timber', '#9a5a34', rough=0.5, coat=0.3, bump=0.5, scale=8)
timber_dk = R.mat('timber_dark', '#6e3e24', rough=0.5, coat=0.3, bump=0.5, scale=8)
indigo = R.mat('noren_indigo', '#3a4678', rough=0.9, bump=0.4, scale=20, sheen=0.6)
inside_warm = R.mat('inside_warm', '#f0c890', emit=clay.hexrgb('#ffc880'), emit_strength=0.7, rough=0.9)
floor_lit = R.mat('floor_lit', '#d8a060', emit=clay.hexrgb('#ffb060'), emit_strength=0.45, rough=0.4, coat=0.5)
lantern_glow = R.mat('lantern_glow', '#ffe0a0', emit=clay.hexrgb('#ffbc60'), emit_strength=3.0)
vend_white = R.mat('vend_white', '#f2f0ea', rough=0.3, coat=0.8, bump=0.1)
vend_blue = R.mat('vend_blue', '#3f6cb8', rough=0.3, coat=0.7)
vend_back = R.mat('vend_back', '#d8ecff', emit=clay.hexrgb('#cfe6ff'), emit_strength=0.6)
drinks = [R.mat(f'drink_{i}', h, rough=0.25, coat=0.7, emit=clay.hexrgb(h), emit_strength=0.25) for i, h in
          enumerate(('#e84a3a', '#f0a030', '#3a8ad8', '#58b048', '#f0d040', '#e8e8e8', '#8a5ab0', '#40b0b0'))]
hydr_b = R.mat('hydrangea_blue', '#8fa0e0', bump=0.6, scale=24, sss=0.2)
hydr_p = R.mat('hydrangea_pink', '#f0a0bc', bump=0.6, scale=24, sss=0.2)
hydr_v = R.mat('hydrangea_violet', '#b090d8', bump=0.6, scale=24, sss=0.2)
marigold = R.mat('marigold', '#f4c430', bump=0.5, sss=0.2)
daisy = R.mat('daisy', '#f8f4ec', bump=0.3, sss=0.3)
blossom = R.mat('blossom', '#f2a4b8', bump=0.4, sss=0.3)
terracotta = R.mat('terracotta', '#c07a58', rough=0.6, bump=0.5)
# grocery
board = R.mat('shop_board', '#ece4d2', rough=0.75, bump=0.4, scale=6)
batten = R.mat('shop_batten', '#e0d6c0', rough=0.75, bump=0.4, scale=6)
gable_trim = R.mat('gable_trim', '#7a8a78', rough=0.5, coat=0.4)
roof_metal = R.mat('roof_metal', '#8a948a', rough=0.45, coat=0.5, bump=0.3)
awning = R.mat('awning', '#98b888', rough=0.85, bump=0.4, sheen=0.5)
awning_dk = R.mat('awning_dark', '#7fa070', rough=0.85, bump=0.4, sheen=0.5)
steel = R.mat('steel_frame', '#c4c4bc', rough=0.3, metallic=0.6)
shop_back = R.mat('shop_back', '#f0e2c4', emit=clay.hexrgb('#fff0d0'), emit_strength=0.55, rough=0.9)
shop_floor = R.mat('shop_floor', '#c8b498', rough=0.4, coat=0.5)
tube = R.mat('tube_light', '#ffffff', emit=clay.hexrgb('#fff6e0'), emit_strength=4.0)
packs = [R.mat(f'pack_{i}', h, rough=0.5, bump=0.2) for i, h in
         enumerate(('#d8503a', '#e8b040', '#5a8ac0', '#6aa050', '#f0e0c0', '#c87a40', '#b04a6a', '#e8d070'))]
crate_g = R.mat('crate_green', '#5a9a50', rough=0.55, bump=0.3)
crate_y = R.mat('crate_yellow', '#e0c43a', rough=0.55, bump=0.3)
orange_fruit = R.mat('orange_fruit', '#f08a1c', rough=0.3, coat=0.6, bump=0.5, scale=30)
bike_g = R.mat('bike_green', '#a8c898', rough=0.3, coat=0.6, metallic=0.2)
bike_b = R.mat('bike_blue', '#8a9cb0', rough=0.3, coat=0.6, metallic=0.2)
R.mat('bike_saddle', '#6a4a36', rough=0.5)
mirror_orange = R.mat('pole_orange', '#e8782e', rough=0.4, coat=0.5)
sign_red = R.mat('sign_red', '#c8403a', rough=0.3, coat=0.7)

# ================================================================ ground: road, curb, sidewalk slabs
SW = 8.0                                                      # sidewalk starts at y = SW (rows 0..6)
rbox('base', -6.0, -0.6, -1.2, C + 6.0, D + 0.6, -0.15, M['stone'], r=0.08)
rbox('road', -6.0, -0.6, -0.2, C + 6.0, SW - 0.3, 0.0, asphalt, r=0.03)
for i in range(int((C + 12) / 1.6)):                         # curb stones
    x = -6 + i * 1.6
    rbox(f'curb_{i}', x + 0.03, SW - 0.3, -0.2, x + 1.57, SW + 0.1, 0.22, curb, r=0.05)
for i in range(7):                                            # yellow curb reflectors
    x = 0.6 + i * 3.8
    rbox(f'curb_mark_{i}', x, SW - 0.34, 0.08, x + 0.45, SW - 0.28, 0.18, reflector, r=0.02)
rbox('drain_frame', 11.4, SW - 0.36, 0.0, 12.8, SW + 0.1, 0.23, metal, r=0.02)
for k in range(9):
    rbox(f'drain_slat_{k}', 11.5 + k * 0.145, SW - 0.33, 0.0, 11.57 + k * 0.145, SW + 0.06, 0.24, black, r=0.005)
SL = 2.0
for j, (y0, y1) in enumerate(((SW + 0.1, SW + 2.4), (SW + 2.4, SW + 4.7), (SW + 4.7, D + 0.6))):
    off = (j % 2) * SL / 2
    x, i = -6 - off, 0
    while x < C + 6:
        rbox(f'slab_{j}_{i}', x + 0.03, y0 + 0.03, -0.2, x + SL - 0.03, y1 - 0.03, 0.14 + RNG.uniform(-0.01, 0.01),
             slab_a if (i + j) % 3 else slab_b, r=0.04)
        x += SL
        i += 1
rbox('slab_joints', -6, SW + 0.1, -0.2, C + 6, D + 0.6, 0.1, joint, r=0.01)
rbox('edge_line', -6.0, SW - 1.0, 0.0, C + 6.0, SW - 0.85, 0.02, paint, r=0.01)
for i in range(5):
    x = -1.6 + i * 4.2
    rbox(f'centre_dash_{i}', x, 3.9, 0.0, x + 2.8, 4.05, 0.02, paint, r=0.01)
rbox('centre_dash_far', 21.6, 3.9, 0.0, C + 6, 4.05, 0.02, paint, r=0.01)
for i in range(5):                                            # crosswalk (cols 19..21)
    y = 0.5 + i * 1.45
    rbox(f'zebra_{i}', 18.9 + 0.06 * i, y, 0.0, 21.9 + 0.06 * i, y + 0.7, 0.025, paint, r=0.02)
cyl('manhole', 4.0, 2.0, 0.0, 0.03, 0.55, M['charcoal'], verts=32)
for k, rr in enumerate((0.45, 0.33, 0.21, 0.09)):
    torus(f'manhole_ring_{k}', 4.0, 2.0, 0.035, rr, 0.018, metal, rot=(0, 0, 0))
for k in range(-4, 5):
    rbox(f'manhole_bar_{k}', 4.0 + k * 0.1 - 0.012, 1.55, 0.03, 4.0 + k * 0.1 + 0.012, 2.45, 0.045, metal, r=0.004).scale = (1, math.sqrt(max(0.05, 1 - (k / 4.6) ** 2)), 1)

# ================================================================ backdrop: painted-stage sky, hills, paddies
BK = D + 9.0
tp.sky(R, BK, -24, C + 24,
       clouds=((-3.0, 3.3, 0.55), (5.5, 3.7, 0.45), (13.6, 3.45, 0.6), (20.5, 3.8, 0.45), (28.0, 3.3, 0.55)),
       mountains=((-6, 16, 6.4), (8, 18, 7.4), (17, 14, 6.6), (30, 16, 6.0)),
       ridges=((-4, 14, 4.0), (11, 16, 4.8), (26, 14, 4.2)),
       grove=(-14, C + 14, BK - 2.6, 0.0), rng=RNG, tops=(0.5, 1.5, 2.6, 3.6, 80))
rbox('fields', -20, D + 0.6, -0.25, C + 20, BK, 0.05, paddy, r=0.02)
for k in range(8):
    rbox(f'paddy_row_{k}', -20, D + 1.6 + k * 0.85, 0.05, C + 20, D + 1.68 + k * 0.85, 0.14, paddy_row, r=0.02)
for k in range(3):                                            # tall rice right behind the bus stop gap
    for i in range(30):
        x = 9.6 + i * 0.18 + RNG.uniform(-0.05, 0.05)
        blob(f'rice_{k}_{i}', x, D + 0.9 + k * 0.45, 0.6, 0.22, 0.2, 1.1 + RNG.uniform(0, 0.25), rice if (i + k) % 3 else rice_dk)
for i, (x, y) in enumerate(((12.4, BK - 1.9), (6.5, BK - 2.2), (28.0, BK - 2.0))):   # farmhouses on the paddies
    rbox(f'farm_{i}', x - 0.9, y, 0.0, x + 0.9, y + 0.9, 1.1, board, r=0.04)
    rbox(f'farm_roof_{i}', x - 1.15, y - 0.15, 1.1, x + 1.15, y + 1.05, 1.55, kawara_dk, r=0.12)
    rbox(f'farm_ridge_{i}', x - 1.0, y + 0.35, 1.5, x + 1.0, y + 0.6, 1.75, kawara_dk, r=0.1)
    for k in range(2):
        rbox(f'farm_win_{i}_{k}', x - 0.6 + k * 0.8, y - 0.03, 0.35, x - 0.2 + k * 0.8, y, 0.8, timber_dk, r=0.02)
    blob(f'farm_tree_{i}', x + 1.6, y + 0.4, 0.9, 1.2, 0.9, 1.8, leaves_dk)

# big trees framing the top corners
tp.tree(R, 'tree_l', -1.8, D + 2.6, 0.0, 6.2, 3.8, [leaves, leaves_dk, leaves_lt], bark, lean=0.25, n_clumps=16, rng=RNG)
tp.tree(R, 'tree_r', C + 0.4, D + 3.2, 0.0, 6.6, 4.2, [leaves, leaves_dk, leaves_lt], bark, lean=-0.2, n_clumps=18, rng=RNG)

# ================================================================ bathhouse (cols 0..10)
BX0, BX1, BY, WT = -2.8, 10.3, D - 2.0, 4.6                   # front wall plane y=BY, wall top WT
DX0, DX1 = 4.5, 7.5                                           # doorway
# lit interior behind the doorway: raised wooden floor, lattice screens, shoji back
ID = 2.2
rbox('bath_in_floor', DX0, BY, 0.0, DX1, BY + ID, 0.95, floor_lit, r=0.02)
for k in range(6):
    rbox(f'bath_in_board_{k}', DX0, BY + 0.05 + k * 0.36, 0.95, DX1, BY + 0.07 + k * 0.36, 0.97, timber, r=0.005)
rbox('bath_in_back', DX0 - 0.3, BY + ID, 0.0, DX1 + 0.3, BY + ID + 0.1, WT, inside_warm, r=0.01)
for k in range(7):
    rbox(f'bath_in_shoji_v_{k}', DX0 + 0.2 + k * 0.43, BY + ID - 0.05, 0.95, DX0 + 0.25 + k * 0.43, BY + ID, 3.4, timber, r=0.005)
for k in range(5):
    rbox(f'bath_in_shoji_h_{k}', DX0, BY + ID - 0.05, 1.3 + k * 0.5, DX1, BY + ID, 1.34 + k * 0.5, timber, r=0.005)
for side, x in (('l', DX0 + 0.1), ('r', DX1 - 0.1)):     # koshi lattice screens either side inside
    rbox(f'bath_in_screen_{side}_rail', x - 0.06, BY + 0.2, 0.95, x + 0.06, BY + ID - 0.1, 1.05, timber_dk, r=0.01)
    rbox(f'bath_in_screen_{side}_top', x - 0.06, BY + 0.2, 2.75, x + 0.06, BY + ID - 0.1, 2.85, timber_dk, r=0.01)
    for k in range(8):
        rbox(f'bath_in_screen_{side}_{k}', x - 0.04, BY + 0.3 + k * 0.24, 0.95, x + 0.04, BY + 0.36 + k * 0.24, 2.8, timber_dk, r=0.01)
clay.point_light('bath_inside', ((DX0 + DX1) / 2, BY + 1.2, 2.4), 220, color=(1, 0.75, 0.45), radius=0.8)
R.glow((DX0 + DX1) / 2, BY + 0.5, 1.8)
# plaster walls around the doorway and a shallow side return
rbox('bath_wall_l', BX0, BY, 0.12, DX0, BY + 2.6, WT, plaster, r=0.04)
rbox('bath_wall_r', DX1, BY, 0.12, BX1, BY + 2.6, WT, plaster, r=0.04)
rbox('bath_wall_top', DX0, BY, 3.45, DX1, BY + 2.6, WT, plaster, r=0.04)
rbox('bath_found', BX0 - 0.05, BY - 0.08, 0.1, BX1 + 0.05, BY + 0.2, 0.38, M['stone'], r=0.04)
for k in range(int((BX1 - BX0) / 0.7)):                       # foundation stone joints
    x = BX0 + 0.35 + k * 0.7
    if DX0 - 0.1 < x < DX1 + 0.1:
        continue
    rbox(f'bath_found_joint_{k}', x - 0.015, BY - 0.1, 0.1, x + 0.015, BY - 0.07, 0.38, joint, r=0.003)
# timber frame: posts, sill, tie beams, head beam with beam ends, braces
for x in (BX0, 0.9, DX0 - 0.25, DX1, BX1 - 0.25):
    rbox(f'bath_post_{x:.2f}', x, BY - 0.14, 0.12, x + 0.25, BY + 0.12, WT + 0.05, timber, r=0.04)
rbox('bath_sill', BX0, BY - 0.12, 0.36, BX1, BY + 0.1, 0.52, timber_dk, r=0.03)
rbox('bath_tie_beam', BX0 - 0.1, BY - 0.16, 3.35, BX1 + 0.1, BY + 0.1, 3.6, timber, r=0.04)
rbox('bath_head_beam', BX0 - 0.25, BY - 0.22, WT - 0.4, BX1 + 0.25, BY + 0.12, WT - 0.05, timber_dk, r=0.04)
for x in (BX0 - 0.45, BX1 + 0.2):
    rbox(f'bath_beam_end_{x:.1f}', x, BY - 0.24, WT - 0.38, x + 0.25, BY + 0.6, WT - 0.07, timber, r=0.04)
for k in range(int((BX1 - BX0) / 0.55)):                       # transom panel boards between tie and head beam
    x = BX0 + 0.25 + k * 0.55
    rbox(f'bath_transom_{k}', x, BY - 0.06, 3.6, x + 0.05, BY - 0.02, WT - 0.4, timber, r=0.01)
# under-eave rafters + fascia
for k in range(int((BX1 - BX0 + 1.2) / 0.45)):
    x = BX0 - 0.6 + k * 0.45
    rbox(f'bath_rafter_{k}', x, BY - 1.15, WT - 0.05, x + 0.14, BY + 0.1, WT + 0.12, timber_dk, r=0.02)
rbox('bath_fascia', BX0 - 0.9, BY - 1.3, WT + 0.05, BX1 + 0.9, BY - 1.05, WT + 0.35, timber, r=0.04)
# kawara roof: front slope of rolled tiles, eave discs, course lines, ridge with caps and end tiles
EY, EZ, RY, RZ = BY - 1.05, WT + 0.35, BY + 1.0, WT + 1.8       # eave line -> ridge line
ang = math.atan2(RZ - EZ, RY - EY)
L = math.hypot(RY - EY, RZ - EZ)
slab = rbox('bath_roof_slab', BX0 - 0.9, -L / 2, -0.12, BX1 + 0.9, L / 2, 0.12, kawara_dk, r=0.06)
slab.rotation_euler = (ang, 0, 0)
slab.location = (0.5 * (BX0 + BX1), (EY + RY) / 2, (EZ + RZ) / 2)
n_roll = int((BX1 - BX0 + 1.6) / 0.4)
nx, nz = -math.sin(ang), math.cos(ang)                          # slope normal (y, z)
for k in range(n_roll):
    x = BX0 - 0.8 + k * 0.4
    tp.rod(f'bath_tile_roll_{k}', (x, EY + nx * 0.12, EZ + nz * 0.12), (x, RY + nx * 0.12, RZ + nz * 0.12), 0.1, kawara, verts=10)
    c = cyl(f'bath_tile_end_{k}', 0, 0, -0.06, 0.06, 0.15, kawara, verts=16)
    c.rotation_euler = (math.pi / 2 + ang, 0, 0)
    c.location = (x, EY + nx * 0.12 - 0.04, EZ + nz * 0.12 - 0.02)
    torus(f'bath_tile_end_ring_{k}', x, EY + nx * 0.12 - 0.1, EZ + nz * 0.12 - 0.04, 0.1, 0.02, kawara_dk, rot=(math.pi / 2 + ang, 0, 0))
for j in range(1, 7):                                         # course steps across the slope
    t = j / 7
    y, z = EY + (RY - EY) * t + nx * 0.2, EZ + (RZ - EZ) * t + nz * 0.2
    st = rbox(f'bath_roof_course_{j}', BX0 - 0.85, -0.05, -0.03, BX1 + 0.85, 0.05, 0.03, kawara_dk, r=0.02)
    st.rotation_euler = (ang, 0, 0)
    st.location = (0.5 * (BX0 + BX1), y, z)
back = rbox('bath_roof_back', BX0 - 0.9, -1.6, -0.12, BX1 + 0.9, 1.6, 0.12, kawara_dk, r=0.06)
back.rotation_euler = (-ang, 0, 0)
back.location = (0.5 * (BX0 + BX1), RY + 1.25, RZ - 0.85)
rbox('bath_ridge', BX0 - 0.6, RY - 0.35, RZ - 0.1, BX1 + 0.6, RY + 0.35, RZ + 0.45, kawara_dk, r=0.12)
tp.rod('bath_ridge_cap', (BX0 - 0.7, RY, RZ + 0.45), (BX1 + 0.7, RY, RZ + 0.45), 0.2, kawara, verts=16)
for k in range(int((BX1 - BX0 + 1.2) / 0.5)):
    x = BX0 - 0.55 + k * 0.5
    rbox(f'bath_ridge_band_{k}', x, RY - 0.37, RZ, x + 0.05, RY - 0.33, RZ + 0.4, kawara, r=0.01)
for x in (BX0 - 0.75, BX1 + 0.75):                            # onigawara end tiles
    rbox(f'bath_oni_{x:.1f}', x - 0.3, RY - 0.25, RZ - 0.2, x + 0.3, RY + 0.25, RZ + 0.95, kawara_dk, r=0.12)
    blob(f'bath_oni_top_{x:.1f}', x, RY - 0.1, RZ + 0.95, 0.5, 0.4, 0.4, kawara)
for side, x in (('l', BX0 - 0.95), ('r', BX1 + 0.95)):        # hip end barge boards
    tp.rod(f'bath_barge_{side}', (x, EY - 0.05, EZ + 0.15), (x + (0.35 if side == 'l' else -0.35), RY, RZ + 0.3), 0.12, kawara_dk, verts=10)
# brick chimney behind the ridge
CX, CY = 1.6, RY + 0.7
rbox('chimney', CX - 0.5, CY - 0.5, RZ - 1.0, CX + 0.5, CY + 0.5, RZ + 1.5, brick, r=0.04)
for k in range(int(2.5 / 0.22)):
    z = RZ - 0.9 + k * 0.22
    rbox(f'chimney_course_{k}', CX - 0.52, CY - 0.52, z, CX + 0.52, CY + 0.52, z + 0.03, mortar, r=0.005)
    for j in range(3):
        xx = CX - 0.5 + (j + (0.5 if k % 2 else 0)) * 0.34
        if CX - 0.5 < xx < CX + 0.5:
            rbox(f'chimney_head_{k}_{j}', xx - 0.012, CY - 0.53, z, xx + 0.012, CY - 0.51, z + 0.22, mortar, r=0.003)
rbox('chimney_cap', CX - 0.62, CY - 0.62, RZ + 1.5, CX + 0.62, CY + 0.62, RZ + 1.72, brick, r=0.05)
# noren with the onsen mark over the doorway, wooden steps
clay.noren('noren', DX0 + 0.05, DX1 - 0.05, BY - 0.2, 3.3, 1.15, indigo, timber_dk, indigo, panels=3)
clay.text('noren_mark', '♨', (DX0 + DX1) / 2, BY - 0.27, 2.72, 0.75, M['white'], depth=0.02)
for k in range(3):
    rbox(f'bath_step_{k}', DX0 - 0.55 - 0.08 * k, BY - 0.38 - k * 0.38, 0.1, DX1 + 0.55 + 0.08 * k, BY + 0.1 - k * 0.38,
         0.95 - k * 0.28, M['wood_light'], r=0.04)
    rbox(f'bath_step_nose_{k}', DX0 - 0.55 - 0.08 * k, BY - 0.42 - k * 0.38, 0.88 - k * 0.28, DX1 + 0.55 + 0.08 * k,
         BY - 0.3 - k * 0.38, 0.97 - k * 0.28, timber, r=0.03)
for x in (DX0 - 0.6, DX1 + 0.6):
    rbox(f'bath_step_cheek_{x:.1f}', x - 0.08, BY - 1.2, 0.1, x + 0.08, BY, 0.4, M['stone'], r=0.03)
# wall lanterns either side
for x in (2.6, 9.0):
    rbox(f'bath_lamp_back_{x}', x - 0.32, BY - 0.08, 2.35, x + 0.32, BY, 3.25, timber_dk, r=0.04)
    rbox(f'bath_lamp_frame_{x}', x - 0.27, BY - 0.42, 2.45, x + 0.27, BY - 0.08, 3.15, timber_dk, r=0.04)
    rbox(f'bath_lamp_glow_{x}', x - 0.22, BY - 0.46, 2.52, x + 0.22, BY - 0.1, 3.08, lantern_glow, r=0.04)
    rbox(f'bath_lamp_cap_{x}', x - 0.34, BY - 0.48, 3.12, x + 0.34, BY - 0.04, 3.24, timber_dk, r=0.04)
    for dx in (-0.08, 0.08):
        rbox(f'bath_lamp_bar_{x}_{dx}', x + dx - 0.015, BY - 0.48, 2.52, x + dx + 0.015, BY - 0.46, 3.08, timber_dk, r=0.004)
    clay.point_light(f'bath_lamp_light_{x}', (x, BY - 0.8, 2.8), 30, color=(1, 0.72, 0.42), radius=0.2)
    R.glow(x, BY - 0.5, 2.8)
# a small sign board over the noren
clay.sign('bath_sign', 6.0, BY - 0.24, 3.95, 2.0, 0.5, timber_dk, 'ゆ', M['paper'], size=0.38)
# stave reception counter with a bell, a book and a vase of blossoms
KX0, KX1, KY0, KY1 = 8.0, 10.0, BY - 0.6, BY + 0.05
for k in range(3):                                            # stone base
    blob(f'counter_stone_{k}', KX0 + 0.35 + k * 0.65, KY0 + 0.3, 0.25, 0.7, 0.5, 0.36, M['stone'])
rbox('counter_body', KX0 + 0.05, KY0, 0.35, KX1 - 0.05, KY1, 1.55, M['wood_light'], r=0.08)
for k in range(int((KX1 - KX0) / 0.18)):
    x = KX0 + 0.12 + k * 0.18
    rbox(f'counter_stave_{k}', x - 0.01, KY0 - 0.02, 0.4, x + 0.01, KY0 + 0.02, 1.5, timber, r=0.004)
for z in (0.55, 1.35):
    rbox(f'counter_hoop_{z}', KX0, KY0 - 0.04, z, KX1, KY1, z + 0.07, timber_dk, r=0.02)
rbox('counter_top', KX0 - 0.1, KY0 - 0.12, 1.55, KX1 + 0.1, KY1 + 0.05, 1.68, timber, r=0.04)
cyl('counter_bell_base', KX0 + 0.45, KY0 + 0.25, 1.68, 1.73, 0.13, timber_dk, verts=14)
blob('counter_bell', KX0 + 0.45, KY0 + 0.25, 1.78, 0.18, 0.18, 0.14, M['brass'])
for k in range(2):
    b = rbox(f'counter_book_{k}', -0.18, -0.13, 0, 0.18, 0.13, 0.03, M['paper'] if k else M['card_b'], r=0.01)
    b.location = (KX0 + 0.85 + k * 0.08, KY0 + 0.3, 1.7 + k * 0.03)
    b.rotation_euler = (0, 0, 0.15)
cyl('counter_vase', KX1 - 0.45, KY0 + 0.3, 1.68, 1.95, 0.13, M['white'], verts=16, r_top=0.08)
blob('counter_vase_belly', KX1 - 0.45, KY0 + 0.3, 1.8, 0.3, 0.3, 0.22, M['white'])
for i in range(12):
    a = i * 2.39
    tp.rod(f'counter_twig_{i}', (KX1 - 0.45, KY0 + 0.3, 1.95), (KX1 - 0.45 + 0.35 * math.cos(a), KY0 + 0.3 + 0.12 * math.sin(a), 2.45 + 0.2 * (i % 3)),
           0.012, timber_dk, verts=4)
    for k in range(3):
        blob(f'counter_blossom_{i}_{k}', KX1 - 0.45 + (0.18 + 0.1 * k) * math.cos(a), KY0 + 0.3 + 0.1 * math.sin(a) - 0.05,
             2.2 + 0.12 * k + 0.2 * (i % 3) * (k / 2), 0.12, 0.1, 0.1, blossom if (i + k) % 3 else M['blossom_white'])
# plank fence + shrubs at the far left
for k in range(10):
    x = -5.6 + k * 0.3
    rbox(f'fence_plank_{k}', x, BY + 0.1, 0.1, x + 0.27, BY + 0.2, 2.2 + 0.05 * (k % 2), fence, r=0.02)
rbox('fence_rail', -5.7, BY + 0.2, 1.5, BX0, BY + 0.28, 1.62, timber_dk, r=0.02)
for k in range(4):
    blob(f'fence_shrub_{k}', -5.3 + k * 0.7, BY - 0.2, 0.5, 0.9, 0.6, 0.8, leaves_dk)
R.block('bathhouse-wall', 0.0, D - 2.0, 10.0, D)

# vending machine (left of the doorway)
VX, VY = 1.75, BY - 0.05                                      # back face y
V0, V1 = VX - 0.85, VX + 0.85
rbox('vend_body', V0, VY - 0.72, 0.12, V1, VY, 2.95, vend_white, r=0.08)
rbox('vend_lower', V0, VY - 1.0, 0.12, V1, VY - 0.6, 1.3, vend_white, r=0.06)
rbox('vend_upper', V0, VY - 1.0, 2.68, V1, VY - 0.6, 2.95, vend_white, r=0.06)
for sx0, sx1 in ((V0, V0 + 0.13), (V1 - 0.13, V1)):
    rbox(f'vend_cheek_{sx0:.2f}', sx0, VY - 1.0, 0.12, sx1, VY - 0.6, 2.95, vend_white, r=0.04)
rbox('vend_top', V0 - 0.03, VY - 1.03, 2.75, V1 + 0.03, VY + 0.02, 2.98, vend_white, r=0.06)
rbox('vend_base', V0 - 0.02, VY - 1.03, 0.12, V1 + 0.02, VY - 0.2, 0.95, vend_blue, r=0.06)
rbox('vend_display_back', V0 + 0.12, VY - 0.75, 1.3, V1 - 0.12, VY - 0.7, 2.68, vend_back, r=0.02)
for row in range(4):
    z = 1.38 + row * 0.33
    rbox(f'vend_shelf_{row}', V0 + 0.12, VY - 1.0, z - 0.03, V1 - 0.12, VY - 0.72, z, M['white'], r=0.005)
    for i in range(7):
        x = V0 + 0.3 + i * 0.185
        m = drinks[(i + row * 3) % len(drinks)]
        if (i + row) % 3 == 0:
            cyl(f'vend_can_{row}_{i}', x, VY - 0.88, z, z + 0.22, 0.065, m, verts=12)
        else:
            cyl(f'vend_bottle_{row}_{i}', x, VY - 0.88, z, z + 0.17, 0.06, m, verts=12)
            cyl(f'vend_bottle_neck_{row}_{i}', x, VY - 0.88, z + 0.17, z + 0.25, 0.06, m, verts=12, r_top=0.03)
            cyl(f'vend_bottle_cap_{row}_{i}', x, VY - 0.88, z + 0.25, z + 0.28, 0.032, M['white'], verts=8)
        rbox(f'vend_button_{row}_{i}', x - 0.05, VY - 1.04, z - 0.03, x + 0.05, VY - 1.0, z + 0.0, drinks[(i + 4) % len(drinks)], r=0.01)
rbox('vend_glass', V0 + 0.12, VY - 1.02, 1.3, V1 - 0.12, VY - 0.99, 2.68, GL, r=0.005)
for (a, b, c, d) in ((V0 + 0.08, V0 + 0.14, 1.26, 2.72), (V1 - 0.14, V1 - 0.08, 1.26, 2.72), (V0 + 0.08, V1 - 0.08, 2.66, 2.72),
                     (V0 + 0.08, V1 - 0.08, 1.24, 1.3)):
    rbox(f'vend_frame_{a:.2f}_{c:.2f}', a, VY - 1.06, c, b, VY - 0.98, d, vend_white, r=0.01)
rbox('vend_panel', V1 - 0.55, VY - 1.06, 0.98, V1 - 0.12, VY - 1.0, 1.22, M['charcoal'], r=0.02)
rbox('vend_coin', V1 - 0.42, VY - 1.08, 1.04, V1 - 0.3, VY - 1.04, 1.16, metal, r=0.01)
rbox('vend_bill', V1 - 0.27, VY - 1.08, 1.04, V1 - 0.16, VY - 1.04, 1.16, vend_back, r=0.01)
rbox('vend_slot', V0 + 0.25, VY - 1.08, 0.3, V1 - 0.25, VY - 1.0, 0.62, M['charcoal'], r=0.03)
rbox('vend_slot_flap', V0 + 0.3, VY - 1.1, 0.35, V1 - 0.3, VY - 1.06, 0.55, black, r=0.02)
rbox('vend_stripe', V0 - 0.02, VY - 1.04, 0.95, V1 + 0.02, VY - 0.2, 1.0, M['white'], r=0.01)
clay.point_light('vend_light', (VX, VY - 1.8, 1.9), 45, color=(0.85, 0.95, 1.0), radius=0.4)
R.block('vending-footprint', 0.0, D - 3.0, 4.0, D - 2.0)
# potted hydrangea by the steps
tp.pot_hydrangea(R, 'bath_hydrangea', 3.35, BY - 0.6, [hydr_v, hydr_b, hydr_p], size=1.0, pot=M['stone'])
# planter with yellow and white flowers (front left)
PX0, PX1, PY0, PY1 = -0.8, 1.8, D - 4.8, D - 3.4
rbox('planter_box', PX0, PY0, 0.12, PX1, PY1, 0.95, curb, r=0.06)
rbox('planter_lip', PX0 - 0.06, PY0 - 0.06, 0.85, PX1 + 0.06, PY1 + 0.06, 0.97, slab_b, r=0.04)
rbox('planter_soil', PX0 + 0.1, PY0 + 0.1, 0.9, PX1 - 0.1, PY1 - 0.1, 0.99, M['charcoal'], r=0.02)
for i in range(14):
    x = PX0 + 0.3 + (i % 7) * 0.33 + RNG.uniform(-0.05, 0.05)
    y = PY0 + 0.4 + (i // 7) * 0.6
    blob(f'planter_leaf_{i}', x, y, 1.08, 0.42, 0.32, 0.2, M['moss'])
    fl = marigold if i % 3 else daisy
    for k in range(5):
        a = k * 1.26
        blob(f'planter_petal_{i}_{k}', x + 0.07 * math.cos(a), y - 0.05, 1.3 + 0.07 * math.sin(a) + 0.04 * (i % 2), 0.1, 0.06, 0.1, fl)
    blob(f'planter_eye_{i}', x, y - 0.08, 1.3 + 0.04 * (i % 2), 0.07, 0.05, 0.07, M['wood'] if fl is daisy else M['maple_b'])
R.block('planter', 0.0, D - 5.0, 2.0, D - 3.0)

# ================================================================ bus stop (cols 11..13) + field gap
for i, x in enumerate((10.5, 12.3, 14.1)):                     # pipe fence along the field
    cyl(f'field_rail_post_{i}', x, D + 0.35, 0.1, 1.35, 0.05, metal, verts=10)
for z in (0.75, 1.3):
    tp.rod(f'field_rail_{z}', (10.4, D + 0.35, z), (14.2, D + 0.35, z), 0.045, metal, verts=10)
BB0, BB1, BBY = 11.4, 13.6, D - 0.55
for x in (BB0 + 0.25, BB1 - 0.25):
    rbox(f'bus_bench_leg_{x}', x - 0.12, BBY - 0.3, 0.1, x + 0.12, BBY + 0.3, 0.6, curb, r=0.04)
for k in range(3):
    rbox(f'bus_bench_slat_{k}', BB0, BBY - 0.3 + k * 0.2, 0.6, BB1, BBY - 0.13 + k * 0.2, 0.72, M['wood_light'], r=0.03)
for k in range(3):
    rbox(f'bus_bench_back_{k}', BB0, BBY + 0.28, 0.85 + k * 0.22, BB1, BBY + 0.36, 1.02 + k * 0.22, M['wood_light'], r=0.03)
for x in (BB0 + 0.25, BB1 - 0.25):
    rbox(f'bus_bench_back_post_{x}', x - 0.05, BBY + 0.3, 0.6, x + 0.05, BBY + 0.4, 1.5, timber_dk, r=0.02)
R.block('bus-bench', 11.0, D - 1.0, 14.0, D)
SX, SY = 13.75, D - 1.15
cyl('bus_sign_base', SX, SY, 0.1, 0.3, 0.32, curb, verts=18)
cyl('bus_sign_pole', SX, SY, 0.3, 3.6, 0.055, metal, verts=10)
s = cyl('bus_sign', 0, 0, -0.04, 0.04, 0.56, sign_red, verts=32)
s.rotation_euler = (math.pi / 2, 0, 0)
s.location = (SX, SY - 0.1, 3.6)
torus('bus_sign_rim', SX, SY - 0.15, 3.6, 0.56, 0.035, M['white'])
rbox('bus_sign_bar', SX - 0.4, SY - 0.17, 3.52, SX + 0.4, SY - 0.13, 3.68, M['white'], r=0.02)
rbox('timetable_frame', SX - 0.32, SY - 0.12, 1.45, SX + 0.32, SY - 0.04, 2.55, metal, r=0.03)
rbox('timetable', SX - 0.26, SY - 0.15, 1.52, SX + 0.26, SY - 0.12, 2.42, M['paper'], r=0.01)
for k in range(9):
    rbox(f'timetable_line_{k}', SX - 0.2, SY - 0.16, 1.62 + k * 0.08, SX + (0.05 if k % 2 else 0.18), SY - 0.15, 1.64 + k * 0.08,
         M['charcoal'], r=0.003)
rbox('timetable_head', SX - 0.26, SY - 0.16, 2.3, SX + 0.26, SY - 0.15, 2.4, sign_red, r=0.005)
tp.hydrangea(R, 'gap_hydrangea', 14.3, D - 0.2, 0.7, [hydr_v, hydr_p, hydr_b], size=1.1)
tp.hydrangea(R, 'gap_hydrangea_b', 10.6, D + 0.15, 0.6, [hydr_b, hydr_v], size=0.9)

# ================================================================ grocery (cols 14..23)
GX0, GX1, GY, GT, GH = 14.2, 27.4, D - 1.5, 5.0, 2.1        # front y, wall top, gable height
GC = (GX0 + GX1) / 2
W_L, DOOR, W_R = (15.7, 17.9), (18.05, 20.55), (20.7, 22.9)
# interior: floor, lit back wall, shelves of goods, ceiling tube lights
GD = 1.9
rbox('shop_in_floor', GX0, GY, 0.0, GX1, GY + GD, 0.13, shop_floor, r=0.01)
rbox('shop_in_back', GX0, GY + GD, 0.0, GX1, GY + GD + 0.1, 3.4, shop_back, r=0.01)
for side, (x0, x1) in (('l', W_L), ('r', W_R)):
    for z in (0.75, 1.3, 1.85, 2.4):
        rbox(f'shop_in_shelf_{side}_{z}', x0 + 0.05, GY + 0.5, z - 0.04, x1 - 0.05, GY + 0.95, z, M['wood_light'], r=0.01)
        n = int((x1 - x0) / 0.2)
        for i in range(n):
            x = x0 + 0.15 + i * (x1 - x0 - 0.2) / n
            m = packs[(i * 3 + int(z * 7)) % len(packs)]
            if (i + int(z * 10)) % 3 == 0:
                cyl(f'shop_in_jar_{side}_{z}_{i}', x, GY + 0.72, z, z + 0.3, 0.075, m, verts=12)
                cyl(f'shop_in_lid_{side}_{z}_{i}', x, GY + 0.72, z + 0.3, z + 0.35, 0.078, M['white'], verts=12)
            else:
                rbox(f'shop_in_box_{side}_{z}_{i}', x - 0.075, GY + 0.6, z, x + 0.075, GY + 0.88, z + 0.36, m, r=0.015)
    for x in (x0 + 0.05, x1 - 0.05):
        rbox(f'shop_in_upright_{side}_{x:.2f}', x - 0.03, GY + 0.5, 0.13, x + 0.03, GY + 0.95, 2.6, M['wood_light'], r=0.01)
for z in (0.8, 1.5, 2.2):                                     # shelves along the back seen through the door
    rbox(f'shop_in_back_shelf_{z}', GX0 + 0.3, GY + GD - 0.5, z - 0.04, GX1 - 0.3, GY + GD - 0.05, z, M['wood_light'], r=0.01)
    for i in range(int((DOOR[1] - DOOR[0] + 1.0) / 0.22)):
        x = DOOR[0] - 0.4 + i * 0.22
        rbox(f'shop_in_back_box_{z}_{i}', x, GY + GD - 0.4, z, x + 0.17, GY + GD - 0.12, z + 0.3 + 0.04 * (i % 3), packs[(i + int(z * 3)) % len(packs)], r=0.015)
rbox('shop_in_table', DOOR[0] + 0.3, GY + 1.2, 0.13, DOOR[1] - 0.3, GY + 1.9, 0.85, M['wood_light'], r=0.03)
for i in range(6):
    rbox(f'shop_in_table_box_{i}', DOOR[0] + 0.45 + i * 0.3, GY + 1.35, 0.85, DOOR[0] + 0.68 + i * 0.3, GY + 1.75, 1.1, packs[i], r=0.02)
for i, x in enumerate((16.8, 19.3, 21.8)):
    rbox(f'shop_in_tube_{i}', x - 0.75, GY + 0.4, 3.05, x + 0.75, GY + 0.55, 3.15, tube, r=0.03)
clay.point_light('shop_inside', (19.3, GY + 1.2, 2.6), 260, color=(1, 0.94, 0.8), radius=1.2)
clay.point_light('shop_inside_l', (16.8, GY + 0.9, 2.6), 90, color=(1, 0.94, 0.8), radius=0.6)
clay.point_light('shop_inside_r', (21.8, GY + 0.9, 2.6), 90, color=(1, 0.94, 0.8), radius=0.6)
# front wall pieces around the openings
rbox('shop_wall_low_l', W_L[0], GY, 0.12, W_L[1], GY + 0.25, 0.7, board, r=0.03)
rbox('shop_wall_low_r', W_R[0], GY, 0.12, W_R[1], GY + 0.25, 0.7, board, r=0.03)
for x0, x1 in ((GX0, W_L[0]), (W_L[1], DOOR[0]), (DOOR[1], W_R[0]), (W_R[1], GX1)):
    rbox(f'shop_wall_{x0:.2f}', x0, GY, 0.12, x1, GY + 0.25, 3.1, board, r=0.03)
rbox('shop_wall_head', GX0, GY, 3.1, GX1, GY + 0.25, GT, board, r=0.03)
rbox('shop_side', GX0, GY, 0.12, GX0 + 0.25, GY + 1.3, GT, board, r=0.03)
rbox('shop_side_low', GX0, GY, 0.12, GX0 + 0.25, GY + GD + 0.1, 3.4, board, r=0.03)
for k in range(int((GX1 - GX0) / 0.5) + 1):                   # battens
    x = GX0 + 0.05 + k * 0.5
    for (z0, z1) in ((3.1, GT), (0.12, 3.1)):
        if z0 < 3 and any(a - 0.05 < x < b + 0.05 for a, b in (W_L, DOOR, W_R)):
            continue
        rbox(f'shop_batten_{k}_{z0}', x, GY - 0.06, z0, x + 0.08, GY + 0.02, z1, batten, r=0.015)
rbox('shop_plinth', GX0, GY - 0.08, 0.1, GX1, GY + 0.1, 0.3, curb, r=0.03)
# window + door frames and glass
for nm, (x0, x1), z0 in (('wl', W_L, 0.7), ('wr', W_R, 0.7), ('door', DOOR, 0.13)):
    for (a, b, c, d) in ((x0, x0 + 0.1, z0, 3.1), (x1 - 0.1, x1, z0, 3.1), (x0, x1, 3.0, 3.12), (x0, x1, z0, z0 + 0.1)):
        rbox(f'shop_frame_{nm}_{a:.2f}_{c:.2f}', a, GY - 0.1, c, b, GY + 0.04, d, steel, r=0.015)
    if nm != 'door':
        rbox(f'shop_glass_{nm}', x0 + 0.06, GY - 0.05, z0, x1 - 0.06, GY - 0.03, 3.05, GL, r=0.004)
DM = (DOOR[0] + DOOR[1]) / 2
# automatic bi-parting door: each leaf is glass + stile + kick plate + pull, sliding apart in front of the windows
for leaf, a, b, sx in (('l', DOOR[0] + 0.05, DM, DM - 0.06), ('r', DM, DOOR[1] - 0.05, DM + 0.06)):
    rbox(f'shop_leaf_{leaf}_glass', a, GY - 0.17, 0.13, b, GY - 0.15, 3.0, GL, r=0.004)
    rbox(f'shop_leaf_{leaf}_stile', sx - 0.06, GY - 0.19, 0.13, sx + 0.06, GY - 0.13, 3.0, steel, r=0.01)
    rbox(f'shop_leaf_{leaf}_top', a, GY - 0.19, 2.92, b, GY - 0.13, 3.0, steel, r=0.01)
    rbox(f'shop_leaf_{leaf}_kick', a, GY - 0.19, 0.13, b, GY - 0.13, 0.4, steel, r=0.01)
    hx = DM - 0.2 if leaf == 'l' else DM + 0.2
    rbox(f'shop_leaf_{leaf}_handle', hx - 0.03, GY - 0.26, 1.2, hx + 0.03, GY - 0.19, 1.75, metal, r=0.02)
rbox('shop_door_mat', DOOR[0] + 0.1, GY - 0.48, 0.2, DOOR[1] - 0.1, GY - 0.2, 0.215, M['charcoal'], r=0.02)
LEAF = DM - DOOR[0] - 0.12
R.slide_door('market-door', [(('shop_leaf_l_',), -LEAF), (('shop_leaf_r_',), LEAF)],
             [(x, GY - 0.3, z) for x in (DOOR[0] - 0.2, DOOR[1] + 0.2) for z in (0.0, 3.15)])
rbox('shop_door_sign', DM - 0.3, GY - 0.12, 3.2, DM + 0.3, GY - 0.06, 3.38, M['charcoal'], r=0.03)
rbox('shop_step', DOOR[0] - 0.15, GY - 0.5, 0.0, DOOR[1] + 0.15, GY, 0.2, curb, r=0.03)
# wall lamp, downspout, meter box
LX = W_L[0] - 0.65
rbox('shop_lamp_back', LX - 0.2, GY - 0.08, 2.3, LX + 0.2, GY, 3.0, M['charcoal'], r=0.03)
rbox('shop_lamp', LX - 0.17, GY - 0.36, 2.38, LX + 0.17, GY - 0.08, 2.92, lantern_glow, r=0.05)
rbox('shop_lamp_cap', LX - 0.22, GY - 0.4, 2.9, LX + 0.22, GY - 0.05, 3.0, M['charcoal'], r=0.03)
clay.point_light('shop_lamp_light', (LX, GY - 0.7, 2.6), 25, color=(1, 0.75, 0.45), radius=0.2)
R.glow(LX, GY - 0.4, 2.6)
cyl('shop_downspout', GX0 + 0.25, GY - 0.18, 0.12, GT + 0.2, 0.07, metal, verts=10)
for z in (1.0, 2.4, 3.8):
    rbox(f'shop_downspout_clip_{z}', GX0 + 0.15, GY - 0.26, z, GX0 + 0.35, GY - 0.1, z + 0.06, metal, r=0.01)
rbox('shop_meter', 23.3, GY - 0.16, 1.9, 23.8, GY - 0.02, 2.5, trim, r=0.03)
rbox('shop_meter_face', 23.4, GY - 0.18, 2.1, 23.7, GY - 0.15, 2.35, M['card_a'], r=0.01)
# gable: batten triangle, trim fascia, metal roof
for k in range(int((GX1 - GX0) / 0.5) + 1):
    x = GX0 + k * 0.5
    h = max(0.0, GH * (1 - abs(x + 0.25 - GC) / ((GX1 - GX0) / 2)))
    if h > 0.05:
        rbox(f'shop_gable_board_{k}', x, GY - 0.02, GT - 0.05, x + 0.5, GY + 0.22, GT + h, board, r=0.02)
        rbox(f'shop_gable_batten_{k}', x + 0.45, GY - 0.07, GT - 0.05, x + 0.53, GY + 0.0, GT + h, batten, r=0.015)
gang = math.atan2(GH, (GX1 - GX0) / 2)
glen = math.hypot(GH, (GX1 - GX0) / 2) + 0.8
for sgn in (-1, 1):
    f = rbox(f'shop_fascia_{sgn}', -glen / 2, -0.1, -0.13, glen / 2, 0.1, 0.13, gable_trim, r=0.04)
    f.rotation_euler = (0, sgn * gang, 0)
    f.location = (GC + sgn * ((GX1 - GX0) / 4 + 0.2), GY - 0.3, GT + GH / 2 + 0.1)
    rf = rbox(f'shop_roof_{sgn}', -glen / 2, GY - 0.35, -0.1, glen / 2, GY + 1.3, 0.1, roof_metal, r=0.05)
    rf.rotation_euler = (0, sgn * gang, 0)
    rf.location = (GC + sgn * ((GX1 - GX0) / 4 + 0.2), (GY - 0.35 + GY + 1.3) / 2, GT + GH / 2 + 0.2)
rbox('shop_ridge', GC - 0.3, GY - 0.4, GT + GH + 0.1, GC + 0.3, GY + 1.3, GT + GH + 0.4, gable_trim, r=0.1)
rbox('shop_gable_vent', GC - 0.4, GY - 0.06, GT + 0.6, GC + 0.4, GY - 0.02, GT + 1.1, gable_trim, r=0.03)
for k in range(4):
    rbox(f'shop_gable_vent_slat_{k}', GC - 0.34, GY - 0.09, GT + 0.67 + k * 0.11, GC + 0.34, GY - 0.05, GT + 0.71 + k * 0.11, board, r=0.005)
# scalloped green awning
A0, A1 = W_L[0] - 0.2, W_R[1] + 0.2
NA = 14
for k in range(NA):
    x0 = A0 + k * (A1 - A0) / NA
    w = (A1 - A0) / NA
    rbox(f'awning_{k}', x0 - 0.01, GY - 1.1, 3.4, x0 + w + 0.01, GY - 0.05, 3.62, awning if k % 2 else awning_dk, r=0.05).rotation_euler = (0.3, 0, 0)
    blob(f'awning_scallop_{k}', x0 + w / 2, GY - 1.13, 3.2, w * 0.55, 0.07, 0.24, awning if k % 2 else awning_dk)
rbox('awning_valance', A0, GY - 1.16, 3.16, A1, GY - 1.08, 3.34, awning, r=0.03)
rbox('awning_bar', A0, GY - 0.12, 3.68, A1, GY - 0.04, 3.82, gable_trim, r=0.02)
for x in (A0 + 0.1, A1 - 0.1):
    rbox(f'awning_side_{x:.1f}', x - 0.04, GY - 1.05, 3.25, x + 0.04, GY - 0.05, 3.75, awning_dk, r=0.02).rotation_euler = (0.3, 0, 0)
R.block('shop-front-wall', 14.0, D - 2.0, C, D)


# produce crates (cols 14..16)
def plastic_crate(n, x0, y0, x1, y1, z, h, mat):
    rbox(f'{n}_body', x0, y0, z, x1, y1, z + h, mat, r=0.04)
    for s in range(int((x1 - x0) / 0.14)):
        xx = x0 + 0.08 + s * 0.14
        rbox(f'{n}_hole_{s}', xx, y0 - 0.01, z + 0.1, xx + 0.07, y0 + 0.02, z + h - 0.12, M['charcoal'], r=0.01)
    rbox(f'{n}_rim', x0 - 0.02, y0 - 0.02, z + h - 0.06, x1 + 0.02, y1 + 0.02, z + h, mat, r=0.02)
    return z + h - 0.12


def orange(n, x, y, z, s=1.0):
    blob(n, x, y, z + 0.13 * s, 0.26 * s, 0.26 * s, 0.24 * s, orange_fruit)
    blob(f'{n}_calyx', x, y, z + 0.25 * s, 0.05 * s, 0.05 * s, 0.02 * s, G.c['calyx'])


def daikon(n, x, y, z, s=1.0, rot=0.0):
    ob = cyl(n, 0, 0, -0.3 * s, 0.3 * s, 0.07 * s, G.c['radish'], verts=12, r_top=0.035 * s)
    ob.rotation_euler = (math.pi / 2 - 0.5, 0, rot)
    ob.location = (x, y, z + 0.25 * s)
    for k in range(4):
        blob(f'{n}_leaf_{k}', x + 0.04 * (k - 1.5) * s, y + 0.25 * s, z + 0.55 * s, 0.07 * s, 0.07 * s, 0.4 * s, G.c['leafy'],
             rot=(-0.4, 0.2 * (k - 1.5), 0))


# back row on a low stand: tomatoes, oranges, daikon
rbox('crate_stand', 14.75, D - 2.15, 0.12, 17.3, D - 1.5, 0.75, M['wood_light'], r=0.03)
for k, (x0, kind) in enumerate(((14.8, 'tomato'), (15.65, 'orange'), (16.5, 'daikon'))):
    zf = G.crate(f'crate_back_{k}', x0, D - 2.1, x0 + 0.78, D - 1.55, 0.75, h=0.32)
    if kind == 'tomato':
        G.heap(f'crate_back_tom_{k}', 'tomato', x0 + 0.06, D - 2.04, x0 + 0.72, D - 1.6, zf, rows=2, s=0.9)
    elif kind == 'orange':
        for i in range(8):
            orange(f'crate_back_or_{i}', x0 + 0.15 + (i % 4) * 0.16, D - 1.95 + (i // 4) * 0.2, zf + 0.12 * (i // 4), 0.9)
        for i in range(3):
            orange(f'crate_back_or_top_{i}', x0 + 0.23 + i * 0.16, D - 1.85, zf + 0.25, 0.9)
    else:
        for i in range(5):
            daikon(f'crate_back_dk_{i}', x0 + 0.12 + i * 0.13, D - 1.95, zf, 1.0, rot=0.1 * (i - 2))
# front row: hydrangea pot, green crate of cabbages, yellow crate of tomatoes
tp.pot_hydrangea(R, 'shop_hydrangea', 14.45, D - 2.55, [hydr_p, M['blossom_white'], hydr_p], size=0.95, pot=terracotta)
zf = plastic_crate('crate_green', 15.0, D - 2.95, 16.0, D - 2.25, 0.12, 0.55, crate_g)
for i in range(3):
    G.cabbage(f'crate_green_cab_{i}', 15.2 + i * 0.3, D - 2.6, zf, s=0.75)
zf = plastic_crate('crate_yellow', 16.05, D - 2.95, 17.0, D - 2.25, 0.12, 0.55, crate_y)
G.heap('crate_yellow_tom', 'tomato', 16.12, D - 2.9, 16.93, D - 2.3, zf, rows=2, s=0.9)
R.block('store-crates', 14.0, D - 3.0, 17.0, D - 2.0)
# right of the door: stacked yellow crates of carrots and greens
zf = plastic_crate('crate_carrot_lo', 20.15, D - 2.95, 21.15, D - 2.25, 0.12, 0.5, crate_y)
zf = plastic_crate('crate_carrot_hi', 20.15, D - 2.95, 21.15, D - 2.25, zf + 0.12, 0.5, crate_y)
for i in range(6):
    G.carrot(f'carrot_{i}', 20.3 + (i % 3) * 0.28, D - 2.75 + (i // 3) * 0.25, zf + 0.05 * (i // 3), s=0.8, rot=1.2 + 0.2 * i)
for i in range(4):
    G.broccoli(f'greens_{i}', 20.3 + i * 0.25, D - 2.4, zf + 0.05, s=0.8)
# bicycles (cols 20..23)
tp.bicycle(R, 'bike_a', 22.2, D - 2.45, bike_g, black, metal, basket=metal, s=1.05)
tp.bicycle(R, 'bike_b', 23.6, D - 2.7, bike_b, black, metal, basket=metal, s=1.05)
R.block('parked-bikes', 20.0, D - 3.0, C, D - 2.0)

# curve mirror on an orange pole (mirror spot at col 22)
MX, MY = C - 0.4, D - 3.8
cyl('mirror_base', MX, MY, 0.1, 0.25, 0.18, curb, verts=14)
cyl('mirror_pole', MX, MY, 0.15, 4.4, 0.07, mirror_orange, verts=12)
rbox('mirror_arm', MX - 0.08, MY - 0.15, 4.25, MX + 0.08, MY + 0.05, 4.4, mirror_orange, r=0.03)
mface = cyl('mirror_face', 0, 0, -0.05, 0.05, 0.62, R.mat('mirror', '#dfe8ea', rough=0.04, metallic=0.95), verts=40)
mface.rotation_euler = (math.pi / 2, 0, -0.35)
mface.location = (MX - 0.1, MY - 0.25, 4.75)
torus('mirror_rim', MX - 0.1, MY - 0.3, 4.75, 0.64, 0.08, mirror_orange, rot=(math.pi / 2, 0, -0.35))
blob('mirror_hood', MX - 0.1, MY - 0.2, 5.3, 0.9, 0.3, 0.2, mirror_orange)

# ================================================================ utility poles + wires
tp.utility_pole(R, 'util_pole_l', 10.65, D - 0.3, 9.4, pole, yellow_band, black, metal, timber_dk, trim)
tp.utility_pole(R, 'util_pole_r', C + 1.3, D - 2.2, 9.4, pole, yellow_band, black, metal, timber_dk, trim, transformer=False)
tp.wires('wire', [-6.0, 10.65, C + 1.3, C + 8], D - 0.3, [8.75, 8.45, 8.15], black, sag=0.5)

R.lights(key=4.3, fill=420, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'town.json')))
R.title, R.desc = src_map['title'], src_map['description']
spots = [{k: v for k, v in sp.items() if k not in ('hit', 'fixture')} for sp in src_map['spots']]
byid = {sp['id']: sp for sp in spots}
byid['vending']['fixture3d'] = (VX, VY - 1.05, 2.0)
R.opening('bath-door', (DX0, BY - 0.1, 0.12), (DX1, BY - 0.1, 3.4))
R.opening('market-door', (DOOR[0], GY - 0.1, 0.12), (DOOR[1], GY - 0.1, 3.05))
R.opening('lanes-door', (C - 0.1, SW + 0.5, 0.12), (C + 0.3, SW + 3.5, 2.4))
for oid, x0, y0, x1, y1 in (('road-west-near', 0, 5, 18, 8), ('road-east-near', 21, 5, C, 8), ('road-west-far', 0, 0, 19, 5),
                            ('road-east-far', 22, 0, C, 5)):
    R.block(oid, x0, y0, x1, y1)
R.wind((-1.0, D + 2.6, 6.0), wide=0.35, fall=0.35, n=7, ink=('#a8c45c', '#c4d470', '#86a84a', '#e0c060'), scale=0.9)
R.camera(target=[[0.1, 0.42], [0.9, 0.42], [0.94, 0.955], [0.06, 0.955]], cy=-90.0, cz=40.0, lens=160, shift=-0.3)
R.finish(spots, spawn=src_map['spawn'], meta={'anchors': {'busSign': R.px((SX, SY - 0.1, 3.6))}})
