"""バス (bus) — clay diorama. A cut-away country bus, seen from the side, rolling past rice fields.

The near side of the body is removed above the floor. Back: five tall windows full of paddies,
village, wooded hills, blue mountains and summer clouds (a painted-stage landscape behind the bus),
five teal double seats with tufted pads and vent grilles, chrome armrests, a ceiling cove with lamps
and vents, a chrome grab rail with hanging rings. Left: the raised rear with the rear seat, two
small windows and yellow-edged steps with yellow rails. Right: the yellow stop pole with its button,
the green folding glass door with its yellow floor outline, the driver's partition with bent yellow
rails, the driver's window, windscreen and mirror. Below: the cream body with its green band,
wheel arches, wheels with hubcaps, marker lights and the road.

Run:  blender --background --python blender/bus.py -- [--preview]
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

RNG = random.Random(23)
R = Room('bus', 'バス', '', cols=25, rows=9, wall_h=4.2, bg='#9cc4ea')
M, P, C, D = R.M, R.P, R.cols, R.rows
GL = clay.glass()
cream = R.mat('bus_cream', '#ece0c2', rough=0.4, coat=0.7, bump=0.15)
cream_in = R.mat('bus_cream_inside', '#e6d8b8', rough=0.7, bump=0.3, scale=6)
green = R.mat('bus_green', '#5f8a62', rough=0.4, coat=0.7, bump=0.15)
green_dk = R.mat('bus_green_dark', '#4a7050', rough=0.4, coat=0.6, bump=0.15)
teal = R.mat('seat_teal', '#3f7a70', rough=0.85, bump=0.8, scale=40, sheen=0.6)
teal_dk = R.mat('seat_teal_dark', '#326358', rough=0.85, bump=0.8, scale=40, sheen=0.6)
seat_base = R.mat('seat_base', '#d8ccb4', rough=0.5, coat=0.4, bump=0.2)
floor = R.mat('bus_floor', '#4a525e', rough=0.7, bump=1.0, scale=70)
step_mat = R.mat('step_floor', '#525a68', rough=0.7, bump=1.0, scale=70)
yellow = R.mat('pole_yellow', '#eaa830', rough=0.3, coat=0.7)
chrome = R.mat('chrome', '#d8d8d0', rough=0.15, metallic=1.0)
grey = R.mat('trim_grey', '#b8b4aa', rough=0.4, coat=0.4)
lamp = R.mat('ceiling_lamp', '#fff2d0', emit=clay.hexrgb('#ffe6b0'), emit_strength=2.8)
tyre = R.mat('tyre', '#2e2c2c', rough=0.8, bump=0.6, scale=20)
hub = R.mat('hub', '#d8ccb0', rough=0.3, metallic=0.5)
asphalt = R.mat('asphalt', '#5f5c5f', rough=0.85, bump=0.7, scale=30)
paint = R.mat('road_paint', '#f2efe6', rough=0.6, bump=0.3)
red = R.mat('button_red', '#d84a3a', emit=clay.hexrgb('#ff6040'), emit_strength=0.6)
marker = R.mat('marker', '#f0a040', emit=clay.hexrgb('#ff9a30'), emit_strength=1.0)
black = R.mat('black', '#2e2c2c', rough=0.6)
# landscape
paddy = R.mat('paddy', '#9cd058', rough=0.9, bump=1.0, scale=50)
paddy_row = R.mat('paddy_row', '#7fb444', rough=0.9, bump=1.0, scale=50)
paddy_water = R.mat('paddy_water', '#8cb8a8', rough=0.1, coat=0.8)
rice = R.mat('rice', '#8cc448', rough=0.8, bump=1.0, scale=50, sss=0.2)
leaves = R.mat('tree_leaves', '#a8c45c', rough=0.8, bump=0.9, scale=14, sss=0.25)
leaves_dk = R.mat('tree_leaves_dark', '#86a84a', rough=0.8, bump=0.9, scale=14, sss=0.2)
leaves_lt = R.mat('tree_leaves_light', '#c4d470', rough=0.8, bump=0.9, scale=14, sss=0.25)
forest = R.mat('forest', '#4f8040', rough=0.9, bump=1.0, scale=14)
forest_lt = R.mat('forest_light', '#6a9a48', rough=0.9, bump=1.0, scale=14)
bark = R.mat('bark', '#7a5a42', rough=0.8, bump=0.9, scale=10)
house = R.mat('house', '#ece4d4', rough=0.8, bump=0.3)
roof_dk = R.mat('roof_dark', '#5e5a62', rough=0.45, coat=0.4)
embank = R.mat('embankment', '#7aa848', rough=0.9, bump=1.0, scale=30)

FZ = 0.0                                                      # bus floor height
WZ0, WZ1 = 2.6, 6.2                                           # window band (back wall)
TOP = 8.2                                                     # ceiling (top of the cove)
BX0, BX1 = -1.0, 26.0                                         # body ends
WINDOWS = [(1.7, 5.2), (5.6, 9.3), (9.7, 13.25), (13.65, 17.05), (17.45, 20.15)]
DOOR = (20.6, 23.0)

# ================================================================ road + landscape behind
rbox('road', -40, -8.0, -3.6, C + 40, D + 1.2, -3.3, asphalt, r=0.02)
rbox('road_line', -40, -2.6, -3.3, C + 40, -2.42, -3.28, paint, r=0.01)
emb = rbox('embankment', -40, -2.6, -0.12, C + 40, 2.6, 0.12, embank, r=0.05)   # grass bank up to the fields
emb.rotation_euler = (math.atan2(4.5, 2.2), 0, 0)
emb.location = (C / 2, D + 2.1, -1.05)
GZ = 1.2
BK = D + 9.0
rbox('fields', -40, D + 3.2, GZ - 0.3, C + 40, BK, GZ, paddy, r=0.02)
for k in range(11):
    y = D + 3.6 + k * 0.5
    rbox(f'paddy_row_{k}', -40, y, GZ, C + 40, y + 0.08, GZ + 0.09, paddy_row, r=0.02)
for k in range(2):
    rbox(f'paddy_levee_{k}', -40, D + 4.8 + k * 2.2, GZ, C + 40, D + 5.0 + k * 2.2, GZ + 0.14, embank, r=0.04)
for i in range(90):                                           # rice tufts in the near paddy
    blob(f'rice_{i}', RNG.uniform(-6, C + 6), D + RNG.uniform(3.4, 6.0), GZ + 0.12, 0.3, 0.18, 0.25, rice)
for i in range(6):
    rbox(f'paddy_pond_{i}', -4 + i * 6.0, D + 5.15, GZ - 0.01, -1.2 + i * 6.0, D + 6.9, GZ + 0.015, paddy_water, r=0.02)
VY = BK - 1.0                                                 # village + tree line along the far edge
for i in range(26):
    x = -10 + i * 1.8 + RNG.uniform(-0.3, 0.3)
    y = VY + RNG.uniform(-0.2, 0.5)
    blob(f'line_tree_{i}', x, y, GZ + 0.3, 1.1, 0.7, 0.9 + RNG.uniform(0, 0.4), forest_lt if i % 3 else forest)
for i, x in enumerate((-4.5, 1.0, 6.2, 11.8, 16.0, 21.5, 27.5)):
    y = VY - 0.4 + 0.2 * (i % 2)
    rbox(f'house_{i}', x - 0.5, y, GZ, x + 0.5, y + 0.5, GZ + 0.42, house, r=0.02)
    for sgn in (-1, 1):
        rr = rbox(f'house_roof_{i}_{sgn}', -0.32, y - 0.06, -0.03, 0.32, y + 0.56, 0.03, roof_dk, r=0.015)
        rr.rotation_euler = (0, sgn * 0.45, 0)
        rr.location = (x + sgn * 0.27, y + 0.25, GZ + 0.55)
    for k in range(2):
        rbox(f'house_win_{i}_{k}', x - 0.35 + k * 0.45, y - 0.02, GZ + 0.12, x - 0.15 + k * 0.45, y, GZ + 0.28, M['charcoal'], r=0.01)
tp.sky(R, BK, -60, C + 60,
       clouds=((-3.0, 3.45, 0.38), (4.0, 3.7, 0.3), (10.5, 3.5, 0.4), (17.0, 3.75, 0.3), (23.0, 3.45, 0.38), (29, 3.6, 0.3),
               (-2.0, 7.4, 0.8), (26.0, 7.6, 0.8)),
       mountains=((-8, 16, 6.8), (4, 16, 7.0), (14, 14, 7.2), (24, 16, 6.9), (34, 14, 6.6)),
       ridges=((-6, 14, 5.6), (6, 16, 5.9), (17, 14, 5.6), (29, 16, 5.8)),
       rng=RNG, tops=(2.2, 2.9, 3.6, 4.6, 120))
# trees peeking over the roof corners
tp.tree(R, 'tree_l', -1.5, D + 3.0, -3.3, 12.5, 4.0, [leaves, leaves_dk, leaves_lt], bark, lean=0.2, n_clumps=14, rng=RNG)
tp.tree(R, 'tree_r', C + 1.0, D + 3.4, -3.3, 12.5, 4.6, [leaves, leaves_dk, leaves_lt], bark, lean=-0.25, n_clumps=16, rng=RNG)

# ================================================================ body shell: back wall with windows and door
CB = TOP - 1.6                                                # bottom of the ceiling cove = top of the back wall
gaps = [(-0.4, 0.55), (0.65, 1.45)] + WINDOWS + [(23.4, 25.3)]       # rear windows, main windows, driver window
segs, x = [], BX0
for x0, x1 in sorted(gaps + [DOOR]):
    segs.append((x, x0))
    x = x1
segs.append((x, BX1))
for i, (x0, x1) in enumerate(segs):
    rbox(f'pillar_{i}', x0, D, WZ0, x1, D + 0.3, WZ1, cream_in, r=0.03)
rbox('wall_low', BX0, D, FZ - 0.1, DOOR[0], D + 0.3, WZ0, cream_in, r=0.04)
rbox('wall_low_r', DOOR[1], D, FZ - 0.1, BX1, D + 0.3, WZ0, cream_in, r=0.04)
rbox('wall_high', BX0, D, WZ1, DOOR[0], D + 0.3, CB + 0.05, cream_in, r=0.04)
rbox('wall_high_r', DOOR[1], D, WZ1, BX1, D + 0.3, CB + 0.05, cream_in, r=0.04)
for i, (x0, x1) in enumerate(gaps):
    z0, z1 = (3.2, 5.6) if x1 < 1.5 else (WZ0, WZ1)
    if x1 < 1.5:                                              # wall below/above the small rear windows
        rbox(f'win_fill_lo_{i}', x0, D, WZ0, x1, D + 0.3, z0, cream_in, r=0.02)
        rbox(f'win_fill_hi_{i}', x0, D, z1, x1, D + 0.3, WZ1, cream_in, r=0.02)
    for (a0, b0, a1, b1) in ((x0 - 0.12, z0 - 0.12, x1 + 0.12, z0), (x0 - 0.12, z1, x1 + 0.12, z1 + 0.12),
                             (x0 - 0.12, z0, x0, z1), (x1, z0, x1 + 0.12, z1)):
        rbox(f'win_frame_{i}_{a0:.2f}_{b0:.2f}', a0, D - 0.08, b0, a1, D + 0.04, b1, green_dk, r=0.04)
    rbox(f'win_glass_{i}', x0, D + 0.12, z0, x1, D + 0.14, z1, GL, r=0.004)
    if x1 - x0 > 3:
        rbox(f'win_latch_{i}', (x0 + x1) / 2 - 0.25, D - 0.06, z1 - 0.2, (x0 + x1) / 2 + 0.25, D, z1 - 0.08, grey, r=0.02)
rbox('window_sill', BX0 + 0.5, D - 0.22, WZ0 - 0.22, DOOR[0] - 0.1, D, WZ0 - 0.1, cream, r=0.04)
# ceiling cove, steep enough that the level camera sees its underside (like the painting), lamps + vents
CANG = math.atan2(1.6, 0.9)
CC = (D - 0.45, TOP - 0.8)                                    # cove centre (y, z)
U = (math.cos(-CANG), math.sin(-CANG))                        # local +y along the cove (back + down)
NRM = (-math.sin(CANG), -math.cos(CANG))                      # underside normal (front + down)


def on_cove(name, x0, x1, t0, t1, off, thick, mat, r=0.03):
    """Box lying on the cove underside: x range, t range along the slope, offset off along the normal."""
    ob = rbox(name, x0, t0, -thick / 2, x1, t1, thick / 2, mat, r=r)
    t = (t0 + t1) / 2
    ob.location = ((x0 + x1) / 2, CC[0] + U[0] * t + NRM[0] * off, CC[1] + U[1] * t + NRM[1] * off)
    ob.rotation_euler = (-CANG, 0, 0)
    return ob


on_cove('ceiling_cove', BX0 + 0.3, BX1 - 0.3, -0.95, 0.95, 0.0, 0.12, cream_in, r=0.04)
for i, x in enumerate((5.0, 12.5, 19.8)):
    on_cove(f'ceiling_lamp_frame_{i}', x - 1.15, x + 1.15, -0.55, 0.15, 0.07, 0.06, grey)
    on_cove(f'ceiling_lamp_{i}', x - 1.05, x + 1.05, -0.48, 0.08, 0.1, 0.06, lamp)
    R.glow(x, D - 0.8, TOP - 0.9)
for i, x in enumerate((2.4, 22.2)):
    on_cove(f'vent_{i}', x - 0.65, x + 0.65, 0.2, 0.75, 0.07, 0.06, grey)
    for k in range(5):
        on_cove(f'vent_{i}_slat_{k}', x - 0.56, x + 0.56, 0.26 + k * 0.1, 0.3 + k * 0.1, 0.1, 0.04, M['charcoal'], r=0.005)
rbox('cove_lip', BX0 + 0.3, D - 1.15, TOP - 0.12, BX1 - 0.3, D - 0.85, TOP + 0.12, cream, r=0.08)
clay.point_light('cabin_fill', (C / 2, D - 3.0, TOP - 1.5), 700, color=(1, 0.95, 0.85), radius=3.0)
# roof shell
rbox('roof_shell', BX0 - 0.05, D - 1.25, TOP, BX1 + 0.05, D + 0.45, TOP + 0.4, green, r=0.18)
rbox('roof_lip', BX0 - 0.1, D - 1.3, TOP - 0.05, BX1 + 0.1, D - 1.05, TOP + 0.25, cream, r=0.1)
# floor with a chrome edge
rbox('floor', BX0 + 0.4, -0.3, FZ - 0.4, BX1 - 0.4, D, FZ, floor, r=0.03)
for k in range(int((BX1 - BX0) / 0.5)):                       # tread lines
    x = BX0 + 0.6 + k * 0.5
    rbox(f'floor_tread_{k}', x, -0.2, FZ, x + 0.03, D - 0.1, FZ + 0.012, step_mat, r=0.005)
rbox('floor_edge', BX0 + 0.3, -0.42, FZ - 0.5, BX1 - 0.3, -0.18, FZ + 0.08, chrome, r=0.03)
# end walls: rear (left) and front (right), cut-away sections with rounded tops
for side, x0, x1 in (('rear', BX0, BX0 + 0.55), ('front', BX1 - 0.55, BX1)):
    rbox(f'{side}_wall', x0, -0.35, -2.3, x1, D + 0.3, TOP - 0.3, cream, r=0.15)
    tp.rod(f'{side}_wall_top', ((x0 + x1) / 2, -0.35, TOP - 0.4), ((x0 + x1) / 2, D + 0.3, TOP - 0.4), 0.45, cream, verts=16)
    rbox(f'{side}_wall_band', x0 - 0.04, -0.4, -2.3, x1 + 0.04, D + 0.35, -0.7, green, r=0.12)
rbox('windscreen', BX1 - 0.62, 0.6, 2.6, BX1 - 0.58, D - 0.8, 7.0, GL, r=0.02)
rbox('windscreen_frame', BX1 - 0.7, 0.4, 7.0, BX1 - 0.5, D - 0.6, 7.2, green_dk, r=0.04)
blob('headlight', BX1 + 0.05, -0.3, -1.0, 0.25, 0.35, 0.55, marker)
cyl('mirror_arm', BX1 + 0.3, -0.1, 6.2, 7.4, 0.04, M['charcoal'], verts=6)
rbox('mirror', BX1 + 0.15, -0.3, 5.2, BX1 + 0.45, 0.1, 6.4, M['charcoal'], r=0.08)

# ================================================================ chassis below the floor: cream skirt, green band, wheels
rbox('skirt', BX0 + 0.3, -0.45, -2.3, BX1 - 0.3, D, FZ - 0.35, cream, r=0.08)
rbox('green_band', BX0 + 0.25, -0.5, -2.35, BX1 - 0.25, D, -1.35, green, r=0.08)
rbox('green_pinstripe', BX0 + 0.3, -0.52, -1.3, BX1 - 0.3, D, -1.18, green_dk, r=0.03)
for x in (3.4, 20.0):
    cyl(f'wheel_well_{x}', 0, 0, -0.3, 0.3, 1.55, black, verts=40, rot=(math.pi / 2, 0, 0)).location = (x, -0.25, -2.0)
    torus(f'arch_{x}', x, -0.5, -2.0, 1.6, 0.14, green, arc=0.5, rot=(-math.pi / 2, 0, 0))
    t_ = torus(f'tyre_{x}', x, -0.6, -2.05, 0.95, 0.33, tyre, rot=(math.pi / 2, 0, 0))
    cyl(f'tyre_fill_{x}', 0, 0, -0.25, 0.25, 1.0, tyre, verts=40, rot=(math.pi / 2, 0, 0)).location = (x, -0.55, -2.05)
    cyl(f'hub_{x}', 0, 0, -0.05, 0.05, 0.68, hub, verts=32, rot=(math.pi / 2, 0, 0)).location = (x, -0.85, -2.05)
    torus(f'hub_rim_{x}', x, -0.9, -2.05, 0.62, 0.05, hub)
    blob(f'hub_cap_{x}', x, -0.92, -2.05, 0.4, 0.12, 0.4, hub)
    for k in range(6):
        a = k * math.pi / 3
        blob(f'hub_nut_{x}_{k}', x + 0.42 * math.cos(a), -0.92, -2.05 + 0.42 * math.sin(a), 0.1, 0.06, 0.1, grey)
for x in (0.6, 12.0, BX1 - 1.2):
    rbox(f'marker_{x}', x - 0.25, -0.56, -1.0, x + 0.25, -0.48, -0.75, marker, r=0.03)

# ================================================================ seats along the back wall
for i, (x0, x1) in enumerate(WINDOWS):
    a, b = x0 - 0.05, x1 + 0.05
    rbox(f'seat_base_{i}', a + 0.2, D - 1.6, FZ, b - 0.2, D - 0.05, FZ + 1.05, seat_base, r=0.06)
    rbox(f'seat_vent_frame_{i}', (a + b) / 2 - 0.6, D - 1.64, FZ + 0.3, (a + b) / 2 + 0.6, D - 1.58, FZ + 0.75, grey, r=0.02)
    for k in range(4):
        rbox(f'seat_vent_{i}_{k}', (a + b) / 2 - 0.52, D - 1.67, FZ + 0.36 + k * 0.1, (a + b) / 2 + 0.52, D - 1.62, FZ + 0.41 + k * 0.1,
             M['charcoal'], r=0.01)
    half = (b - a - 0.5) / 2
    for k in range(2):                                        # two tufted pads per seat: cushion + backrest
        px0 = a + 0.25 + k * half
        rbox(f'seat_cushion_{i}_{k}', px0 + 0.03, D - 1.75, FZ + 1.02, px0 + half - 0.03, D - 0.3, FZ + 1.45, teal, r=0.16)
        rbox(f'seat_back_{i}_{k}', px0 + 0.03, D - 0.6, FZ + 1.4, px0 + half - 0.03, D - 0.05, WZ0 - 0.05, teal, r=0.18)
        for j in range(3):
            for q in range(2):
                blob(f'seat_tuft_{i}_{k}_{j}_{q}', px0 + half * (0.25 + 0.5 * q), D - 0.62, FZ + 1.75 + j * 0.3, 0.06, 0.04, 0.06, teal_dk)
        rbox(f'seat_seam_{i}_{k}', px0 + 0.1, D - 0.63, FZ + 1.42, px0 + half - 0.1, D - 0.58, FZ + 1.48, teal_dk, r=0.02)
for i, x in enumerate([WINDOWS[0][0] - 0.05] + [(WINDOWS[k][1] + WINDOWS[k + 1][0]) / 2 for k in range(4)] + [WINDOWS[4][1] + 0.05]):
    rbox(f'armrest_{i}', x - 0.14, D - 1.55, FZ + 1.05, x + 0.14, D - 0.1, FZ + 1.75, grey, r=0.12)
    tp.rod(f'armrest_pipe_{i}', (x, D - 1.5, FZ + 1.75), (x, D - 0.2, FZ + 2.3), 0.07, grey, verts=10)
R.block('seat-bank-and-wall', 0.0, D - 3.0, C, D)

# ================================================================ raised rear (left): platform, steps, rear seat, rails
rbox('rear_deck', BX0 + 0.4, D - 4.5, FZ, 1.6, D, FZ + 1.2, step_mat, r=0.04)
for k, (x0, z) in enumerate(((1.6, 0.8), (2.2, 0.4))):
    rbox(f'rear_step_{k}', x0 - 0.02, D - 4.5, FZ, x0 + 0.6, D - 1.5, FZ + z, step_mat, r=0.03)
    rbox(f'rear_step_edge_{k}', x0 - 0.04, D - 4.52, FZ + z - 0.08, x0 + 0.12, D - 1.5, FZ + z + 0.01, yellow, r=0.02)
    rbox(f'rear_step_front_edge_{k}', x0 - 0.04, D - 4.6, FZ + z - 0.08, x0 + 0.6, D - 4.45, FZ + z + 0.01, yellow, r=0.02)
rbox('rear_deck_edge', 1.48, D - 4.6, FZ + 1.12, 1.64, D - 1.5, FZ + 1.21, yellow, r=0.02)
rbox('rear_deck_front_edge', BX0 + 0.4, D - 4.6, FZ + 1.12, 1.64, D - 4.45, FZ + 1.21, yellow, r=0.02)
for k, (y0, z) in enumerate(((D - 5.1, 0.8), (D - 5.7, 0.4))):  # steps descending toward the aisle
    rbox(f'rear_fstep_{k}', BX0 + 0.4, y0, FZ, 1.6, y0 + 0.62, FZ + z, step_mat, r=0.03)
    rbox(f'rear_fstep_edge_{k}', BX0 + 0.4, y0 - 0.04, FZ + z - 0.08, 1.6, y0 + 0.1, FZ + z + 0.01, yellow, r=0.02)
rbox('rear_seat_cushion', BX0 + 0.5, D - 3.4, FZ + 1.2, BX0 + 2.2, D - 0.6, FZ + 1.75, teal, r=0.16)
rbox('rear_seat_back', BX0 + 0.5, D - 3.4, FZ + 1.7, BX0 + 1.0, D - 0.6, 3.4, teal, r=0.16)
rbox('rear_seat_back_side', BX0 + 0.5, D - 0.9, FZ + 1.7, BX0 + 2.2, D - 0.6, 3.0, teal, r=0.14)
for y in (D - 2.6, D - 1.6):
    blob(f'rear_tuft_{y}', BX0 + 1.02, y, 2.6, 0.04, 0.06, 0.06, teal_dk)
# yellow rails: a post at the rear deck edge, a bent rail beside the steps, the front pole
cyl('rear_pole', 1.55, D - 4.4, FZ + 1.2, TOP - 0.8, 0.075, yellow, verts=12)
tp.rod('rear_rail_a', (2.75, D - 4.5, FZ + 0.4), (2.75, D - 4.5, 3.0), 0.065, yellow, verts=10)
tp.rod('rear_rail_b', (2.75, D - 4.5, 3.0), (2.75, D - 3.0, 4.2), 0.065, yellow, verts=10)
tp.rod('rear_rail_c', (2.75, D - 3.0, 4.2), (2.75, D - 1.8, 4.2), 0.065, yellow, verts=10)
blob('rear_rail_joint_a', 2.75, D - 4.5, 3.0, 0.15, 0.15, 0.15, yellow)
blob('rear_rail_joint_b', 2.75, D - 3.0, 4.2, 0.15, 0.15, 0.15, yellow)
tp.rod('rear_front_pole', (0.2, 1.6, FZ + 0.0), (0.2, 1.6, 4.4), 0.075, yellow, verts=12)
tp.rod('rear_front_rail', (0.2, 1.6, 4.4), (0.2, 3.4, 4.9), 0.065, yellow, verts=10)
tp.rod('rear_front_rail_b', (0.2, 3.4, 4.9), (0.2, 3.4, FZ + 1.2), 0.065, yellow, verts=10)
blob('rear_front_rail_joint', 0.2, 3.4, 4.9, 0.15, 0.15, 0.15, yellow)
cyl('rear_front_pole_foot', 0.2, 1.6, FZ, FZ + 0.1, 0.14, grey, verts=12)
R.block('rear-stair-upper', 0.0, D - 4.0, 3.0, D - 3.0)
R.block('rear-stair-middle', 0.0, D - 6.0, 2.0, D - 4.0)
R.block('rear-stair-rail', 0.0, D - 8.0, 1.0, D - 6.0)

# ================================================================ grab rail, hanging rings, stop pole
GRY = D - 2.6
tp.rod('grab_rail', (5.5, GRY, TOP - 1.25), (19.0, GRY, TOP - 1.25), 0.06, chrome, verts=12)
for x in (5.5, 12.2, 19.0):
    tp.rod(f'grab_hanger_{x}', (x, GRY, TOP - 1.25), (x, GRY + 0.6, TOP - 0.3), 0.05, chrome, verts=8)
    blob(f'grab_bracket_{x}', x, GRY + 0.6, TOP - 0.3, 0.2, 0.2, 0.12, chrome)
for i, x in enumerate((7.2, 9.6, 14.6, 17.0)):
    rbox(f'strap_{i}', x - 0.08, GRY - 0.04, TOP - 2.05, x + 0.08, GRY + 0.04, TOP - 1.2, yellow, r=0.03)
    blob(f'strap_clip_{i}', x, GRY, TOP - 1.25, 0.18, 0.14, 0.12, grey)
    torus(f'strap_ring_{i}', x, GRY, TOP - 2.38, 0.3, 0.06, M['white'], rot=(math.pi / 2, 0, 0))
PX, PY = 17.5, D - 3.5
cyl('stop_pole', PX, PY, FZ, TOP - 0.2, 0.085, yellow, verts=14)
cyl('stop_pole_foot', PX, PY, FZ, FZ + 0.1, 0.18, grey, verts=14)
blob('stop_pole_cap', PX, PY, TOP - 0.2, 0.25, 0.25, 0.15, grey)
rbox('stop_button_box', PX - 0.22, PY - 0.25, 3.3, PX + 0.22, PY + 0.05, 3.95, yellow, r=0.06)
rbox('stop_button_plate', PX - 0.16, PY - 0.27, 3.4, PX + 0.16, PY - 0.24, 3.85, M['white'], r=0.03)
blob('stop_button', PX, PY - 0.3, 3.62, 0.18, 0.08, 0.18, red)
R.block('stop-pole-foot', 17.0, D - 4.0, 18.0, D - 3.0)

# ================================================================ door: green folding glass leaves, yellow floor outline
DM = (DOOR[0] + DOOR[1]) / 2
for k, (x0, x1) in enumerate(((DOOR[0], DM), (DM, DOOR[1]))):
    for (a, b, c, d) in ((x0, x0 + 0.2, -0.3, CB), (x1 - 0.2, x1, -0.3, CB), (x0, x1, CB - 0.2, CB), (x0, x1, -0.3, 0.1),
                         (x0, x1, 3.2, 3.32)):
        rbox(f'door_frame_{k}_{a:.2f}_{c:.2f}', a, D + 0.06, c, b, D + 0.24, d, green, r=0.04)
    rbox(f'door_glass_{k}', x0 + 0.15, D + 0.14, 0.1, x1 - 0.15, D + 0.16, CB - 0.2, GL, r=0.004)
    rbox(f'door_handle_{k}', (x0 + x1) / 2 - 0.04 + (0.35 if k == 0 else -0.35), D + 0.02, 2.6, (x0 + x1) / 2 + 0.04 + (0.35 if k == 0 else -0.35),
         D + 0.07, 3.0, grey, r=0.02)
rbox('door_well', DOOR[0] + 0.05, D - 1.2, FZ - 0.35, DOOR[1] - 0.05, D, FZ + 0.005, step_mat, r=0.02)
for (a, b, c, d) in ((DOOR[0] - 0.3, DOOR[0] - 0.18, D - 1.4, D), (DOOR[1] + 0.18, DOOR[1] + 0.3, D - 1.4, D),
                     (DOOR[0] - 0.3, DOOR[1] + 0.3, D - 1.4, D - 1.28)):
    rbox(f'door_line_{a:.2f}_{c:.2f}', a, c, FZ, b, d, FZ + 0.02, yellow, r=0.01)
cyl('door_pole', DOOR[0] - 0.4, D - 1.0, FZ, 3.6, 0.075, yellow, verts=12)
tp.rod('door_pole_bend', (DOOR[0] - 0.4, D - 1.0, 3.6), (DOOR[0] - 0.4, D - 0.2, 4.2), 0.07, yellow, verts=10)
blob('door_pole_joint', DOOR[0] - 0.4, D - 1.0, 3.6, 0.16, 0.16, 0.16, yellow)

# ================================================================ driver partition (right) with bent yellow rails, fare box
rbox('partition', 23.2, D - 6.0, FZ, BX1 - 0.5, D - 3.0, 3.4, cream, r=0.1)
rbox('partition_panel', 23.25, D - 6.06, 0.4, BX1 - 0.6, D - 6.0, 3.0, cream_in, r=0.06)
rbox('driver_seat_back', 24.0, D - 5.6, 3.0, 25.2, D - 3.6, 4.6, teal, r=0.18)
tp.rod('partition_rail_a', (23.0, D - 6.2, FZ), (23.0, D - 6.2, 4.4), 0.07, yellow, verts=12)
tp.rod('partition_rail_b', (23.0, D - 6.2, 4.4), (23.0, D - 3.4, 4.4), 0.065, yellow, verts=10)
tp.rod('partition_rail_c', (23.0, D - 6.2, 4.4), (24.8, D - 6.2, 3.5), 0.065, yellow, verts=10)
blob('partition_rail_joint', 23.0, D - 6.2, 4.4, 0.16, 0.16, 0.16, yellow)
rbox('fare_box', 24.0, 1.1, FZ, 25.3, 2.8, 2.4, cream, r=0.1)
rbox('fare_box_top', 24.1, 1.2, 2.4, 25.2, 2.7, 2.9, grey, r=0.08)
rbox('fare_box_slot', 24.3, 1.05, 1.6, 25.0, 1.1, 1.9, M['charcoal'], r=0.02)
tp.rod('fare_rail', (23.7, 0.9, FZ), (23.7, 0.9, 3.6), 0.065, yellow, verts=10)
R.block('driver-partition-upper', 23.0, D - 6.0, C, D - 3.0)
R.block('driver-partition-footer', 24.0, D - 8.0, C, D - 6.0)

R.lights(key=4.0, fill=420, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'bus.json')))
R.title, R.desc = src_map['title'], src_map['description']
spots = [{k: v for k, v in sp.items() if k not in ('hit', 'fixture')} for sp in src_map['spots']]
byid = {sp['id']: sp for sp in spots}
byid['window']['fixture3d'] = ((WINDOWS[1][0] + WINDOWS[1][1]) / 2, D, (WZ0 + WZ1) / 2)
byid['stop-button']['fixture3d'] = (PX, PY - 0.3, 3.62)
R.opening('alight', (DOOR[0], D, FZ), (DOOR[1], D, CB))
R.hit('window', WINDOWS[1][0], D, WZ0, WINDOWS[1][1], D, WZ1)
R.hit('stop-button', PX - 0.3, PY - 0.35, 3.25, PX + 0.3, PY, 4.0)
R.camera(target=[[0.0731, 0.5777], [0.9269, 0.5777], [0.9666, 0.7456], [0.0334, 0.7456]], cy=-90.0, cz=40.0, lens=160, shift=-0.3)
panes = []
for x0, x1 in (WINDOWS[0], WINDOWS[1], WINDOWS[4]):
    a, b = R.S((x0 + 0.05, D, WZ1 - 0.05)), R.S((x1 - 0.05, D, WZ0 + 0.05))
    panes.append([round(a[0], 3), round(a[1], 3), round(b[0], 3), round(b[1], 3)])
# ambient: the roadside runs past the windows, sun patches cross the floor, the straps swing together
R.passing([(x0 + 0.05, D, WZ0 + 0.05, x1 - 0.05, D, WZ1 - 0.05) for x0, x1 in WINDOWS],
          floor=(2.5, 1.0, FZ, 23.0, D - 3.0, FZ), speed=0.3, direction=-1)
for i, x in enumerate((7.2, 9.6, 14.6, 17.0)):
    R.sway(x - 0.4, GRY - 0.1, TOP - 2.75, x + 0.4, GRY + 0.1, TOP - 1.2, amp=2.2, phase=i * 0.25, hang=True)
R.finish(spots, spawn=src_map['spawn'], extra={'panes': panes})
