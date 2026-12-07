"""裏通り (lanes) — clay diorama. The back lane of shop fronts behind the station road.

Left: the pink lamp-exhibit hall (old pachinko parlour) with an arch of bulbs and glass doors.
Centre: the second-hand shop with a yellow scalloped awning, crates and a radio in the window.
Right: the three-storey old building with a grey steel door, meter boxes, a raised flower bed,
a bicycle and a traffic cone. Utility poles and fields beyond, the road edge at the front.

Run:  blender --background --python blender/lanes.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('lanes', '裏通り', '', cols=24, rows=10, wall_h=4.0)
M, P, C, D = R.M, R.P, R.cols, R.rows
asphalt = R.mat('asphalt', '#6a6668', rough=0.85, bump=0.6, scale=30)
paint = R.mat('road_paint', '#f2efe6', rough=0.6, bump=0.3)
walk = R.mat('sidewalk', '#d8ccbc', rough=0.7, bump=0.4, scale=10)
curb = R.mat('curb', '#bcb4a6', rough=0.7, bump=0.4)
sky_lo = R.mat('sky_lo', '#f4e0c0', emit=clay.hexrgb('#ffe8c8'), emit_strength=1.3)
sky_hi = R.mat('sky_hi', '#a8c8e8', emit=clay.hexrgb('#a0c4ec'), emit_strength=1.1)
hill = R.mat('hill', '#6f9068', rough=0.9, bump=0.5, scale=8)
field = R.mat('field', '#9cc060', rough=0.9, bump=0.9, scale=40)
pink = R.mat('parlour_pink', '#d89a9a', rough=0.5, coat=0.4, bump=0.3)
pink_dk = R.mat('parlour_pink_dark', '#b87078', rough=0.5, coat=0.4, bump=0.3)
bulb = R.mat('bulb', '#ffe0a0', emit=clay.hexrgb('#ffc060'), emit_strength=3.0)
glass = R.mat('shop_glass', '#e8ece0', emit=clay.hexrgb('#ffe8c0'), emit_strength=0.9)
board = R.mat('shop_board', '#ddd0b8', rough=0.7, bump=0.3, scale=6)
awning = R.mat('awning_yellow', '#c8c060', rough=0.8, bump=0.3, sheen=0.4)
concrete = R.mat('concrete', '#d8cfc0', rough=0.8, bump=0.6, scale=8)
steel = R.mat('steel_grey', '#8a8c90', rough=0.4, metallic=0.4)
orange = R.mat('cone_orange', '#e86a30', rough=0.4, coat=0.5)
crate_y = R.mat('crate_yellow', '#e8c040', rough=0.6)
crate_b = R.mat('crate_blue', '#5a9ab8', rough=0.6)
crate_g = R.mat('crate_green', '#7aa858', rough=0.6)
hydr = R.mat('hydrangea', '#a890d8', bump=0.5, scale=20)
bike = R.mat('bike_frame', '#9cc0a0', rough=0.3, metallic=0.4)
leaves = R.mat('tree_leaves', '#9ab858', rough=0.8, bump=0.8, scale=12, sss=0.2)

# ---------------------------------------------------------------- ground: sidewalk, curb, road at the front
rbox('base', -4, -2.5, -1.2, C + 4, D + 0.6, -0.15, M['stone'], r=0.08)
rbox('sidewalk', -4, 0.0, -0.2, C + 4, D + 0.6, 0.12, walk, r=0.03)
for i in range(int(C / 3) + 1):
    rbox(f'walk_seam_{i}', i * 3 - 0.02, 0.0, 0.12, i * 3 + 0.02, D, 0.13, curb, r=0.005)
rbox('walk_seam_long', -4, 4.5, 0.12, C + 4, 4.54, 0.13, curb, r=0.005)
rbox('curb', -4, -0.3, -0.2, C + 4, 0.0, 0.18, curb, r=0.04)
rbox('road', -4, -2.5, -0.2, C + 4, -0.3, 0.0, asphalt, r=0.03)
rbox('road_line', -4, -1.0, 0.0, C + 4, -0.88, 0.02, paint, r=0.01)
for x in (5.5, 17.5):
    rbox(f'curb_mark_{x}', x, -0.32, 0.1, x + 0.4, -0.25, 0.18, crate_y, r=0.02)
rbox('drain', 11.0, -0.32, 0.02, 12.0, 0.1, 0.19, M['charcoal'], r=0.02)

# ---------------------------------------------------------------- backdrop
rbox('sky_low', -30, D + 14.0, -2, C + 30, D + 14.1, 5.0, sky_lo, r=0.02)
rbox('sky_high', -30, D + 14.0, 5.0, C + 30, D + 14.1, 40.0, sky_hi, r=0.02)
for i, (x, w, h) in enumerate(((-2, 8, 2.0), (C + 2, 10, 2.6))):
    blob(f'hill_{i}', x, D + 12.0, 0.2, w, 2.0, h * 2, hill)
rbox('fields', -20, D + 0.6, -0.25, C + 20, D + 11.5, 0.05, field, r=0.02)
cyl('tree_trunk', -0.2, D + 1.0, 0, 5.0, 0.25, M['wood_dark'], verts=10)
for k in range(7):
    a = k * 0.9
    blob(f'tree_{k}', -0.2 + 1.2 * math.cos(a), D + 1.0 + 0.5 * math.sin(a), 6.0 + 0.6 * math.sin(a * 2), 2.2, 1.8, 1.6, leaves)
for i, x in enumerate((7.6, C - 0.8)):
    cyl(f'util_pole_{i}', x, D + 0.3, 0.12, 9.0, 0.15, M['stone'], verts=10)
    rbox(f'util_arm_{i}', x - 0.8, D + 0.25, 8.3, x + 0.8, D + 0.35, 8.45, M['wood_dark'], r=0.02)
    cyl(f'util_transformer_{i}', x + 0.35, D + 0.3, 6.6, 7.4, 0.22, M['stone'], verts=12)
for k in range(3):
    rbox(f'wire_{k}', -4, D + 0.28, 8.2 - k * 0.3, C + 4, D + 0.32, 8.23 - k * 0.3, M['charcoal'], r=0.01)
rbox('side_fence', C + 0.3, D - 3.5, 0.12, C + 0.4, D + 0.4, 1.3, M['wood'], r=0.02)

# ---------------------------------------------------------------- lamp-exhibit hall (cols 0..7)
H0, H1 = 0.3, 7.4
rbox('hall_body', H0, D, 0.12, H1, D + 4.0, 4.2, pink, r=0.06)
rbox('hall_tile_skirt', H0 - 0.03, D - 0.05, 0.12, H1 + 0.03, D + 0.1, 0.9, pink_dk, r=0.03)
rbox('hall_sign_band', H0 - 0.1, D - 0.3, 3.2, H1 + 0.1, D + 0.1, 3.9, pink_dk, r=0.06)
for i in range(14):
    blob(f'hall_band_bulb_{i}', H0 + 0.3 + i * 0.5, D - 0.32, 3.55, 0.14, 0.14, 0.14, bulb)
for i in range(13):                                           # arch of bulbs above the sign band
    a = math.pi * i / 12
    x, z = (H0 + H1) / 2 + 3.0 * math.cos(a), 4.2 + 1.2 * math.sin(a)
    blob(f'hall_arch_bulb_{i}', x, D - 0.05, z, 0.16, 0.16, 0.16, bulb)
blob('hall_arch', (H0 + H1) / 2, D + 0.1, 4.2, 6.6, 0.3, 2.6, pink)
rbox('hall_roof', H0 - 0.4, D + 0.3, 4.6, H1 + 0.4, D + 4.0, 5.0, M['roof'], r=0.12)
for k in range(4):                                            # glass doors (pachinko-door at col 4)
    x0 = 2.2 + k * 0.95
    rbox(f'hall_door_{k}', x0, D - 0.04, 0.12, x0 + 0.9, D + 0.02, 2.8, glass, r=0.02)
    rbox(f'hall_door_frame_{k}', x0 - 0.04, D - 0.08, 0.12, x0 + 0.02, D + 0.04, 2.8, M['stone'], r=0.01)
for i in range(3):
    cyl(f'hall_dial_{i}', 2.7 + i * 1.3, D + 0.3, 1.6, 1.62, 0.3, bulb, verts=16, rot=(math.pi / 2, 0, 0)).location = (2.7 + i * 1.3, D + 0.3, 1.9)
for x in (1.5, 6.4):
    rbox(f'hall_lamp_{x}', x - 0.2, D - 0.2, 2.2, x + 0.2, D - 0.02, 2.65, M['lamp'], r=0.04)
    R.glow(x, D - 0.3, 2.4)
clay.point_light('hall_inside', (4.0, D + 1.0, 2.0), 200, color=(1, 0.8, 0.6), radius=1.0)
cyl('hall_pot', 1.5, D - 0.5, 0.12, 0.7, 0.32, M['clay'] if 'clay' in M else M['wood'], verts=14, r_top=0.26)
for i in range(6):
    blob(f'hall_hydrangea_{i}', 1.5 + 0.22 * math.cos(i * 1.1), D - 0.5 + 0.1 * math.sin(i), 0.95 + 0.12 * (i % 2), 0.32, 0.32, 0.28,
         hydr if i % 2 else M['pink'])
R.block('pachinko-hydrangea', 1.0, D - 1.0, 2.0, D)

# ---------------------------------------------------------------- second-hand shop (cols 8..15)
S0, S1 = 7.8, 15.4
rbox('shop_body', S0, D, 0.12, S1, D + 4.0, 4.0, board, r=0.06)
for k in range(int((S1 - S0) / 0.4)):
    rbox(f'shop_batten_{k}', S0 + 0.1 + k * 0.4, D - 0.03, 3.0, S0 + 0.14 + k * 0.4, D + 0.02, 4.0, M['wood'], r=0.01)
rbox('shop_gable_l', S0 - 0.3, D - 0.2, 4.0, (S0 + S1) / 2 + 0.2, D + 4.0, 4.25, M['roof'], r=0.08).rotation_euler = (0, -0.22, 0)
rbox('shop_gable_r', (S0 + S1) / 2 - 0.2, D - 0.2, 4.0, S1 + 0.3, D + 4.0, 4.25, M['roof'], r=0.08).rotation_euler = (0, 0.22, 0)
for k in range(10):
    x0 = S0 + 0.4 + k * (S1 - S0 - 0.8) / 10
    rbox(f'awning_{k}', x0, D - 0.95, 2.75, x0 + (S1 - S0 - 0.8) / 10 - 0.02, D - 0.05, 2.95, awning, r=0.04).rotation_euler = (0.3, 0, 0)
    blob(f'awning_scallop_{k}', x0 + (S1 - S0 - 0.8) / 20, D - 0.98, 2.62, 0.34, 0.06, 0.16, awning)
for k, x0 in enumerate((8.3, 11.2, 13.1)):
    w = 2.5 if k == 0 else 1.8
    rbox(f'shop_window_{k}', x0, D - 0.04, 0.4, x0 + w, D + 0.02, 2.6, glass, r=0.03)
    for z in (0.9, 1.6):
        rbox(f'shop_shelf_{k}_{z}', x0 + 0.1, D + 0.05, z - 0.05, x0 + w - 0.1, D + 0.35, z, M['wood'], r=0.01)
rbox('shop_radio', 8.7, D + 0.1, 0.9, 9.5, D + 0.4, 1.35, M['wood'], r=0.06)
blob('shop_lamp_shade', 10.2, D + 0.2, 2.0, 0.4, 0.4, 0.3, bulb)
for z in (1.6,):
    for i in range(4):
        rbox(f'shop_jar_{i}', 8.6 + i * 0.5, D + 0.12, z, 8.9 + i * 0.5, D + 0.3, z + 0.35, M['card_a'], r=0.06)
torus('shop_fan', 14.0, D + 0.1, 1.2, 0.3, 0.03, M['stone'], rot=(math.pi / 2, 0, 0))
for i, (x, mat) in enumerate(((8.6, crate_y), (9.6, crate_b), (13.9, crate_g))):
    rbox(f'shop_crate_{i}', x - 0.4, D - 0.75, 0.12, x + 0.4, D - 0.15, 0.6, mat, r=0.04)
    for k in range(4):
        rbox(f'shop_crate_book_{i}_{k}', x - 0.3 + k * 0.15, D - 0.6, 0.6, x - 0.2 + k * 0.15, D - 0.3, 0.9, M['card_b'], r=0.01)
cyl('shop_pot', 7.9, D - 0.5, 0.12, 0.7, 0.3, M['wood'], verts=14, r_top=0.25)
for i in range(6):
    blob(f'shop_flowers_{i}', 7.9 + 0.2 * math.cos(i * 1.1), D - 0.5, 0.95 + 0.1 * (i % 2), 0.3, 0.3, 0.26,
         M['pink'] if i % 2 else M['blossom_white'])
R.block('reuse-planter-and-crates', 7.6, D - 0.9, 11.0, D)
R.block('reuse-green-crate', 13.4, D - 0.9, 14.6, D)
clay.point_light('shop_inside', (11.5, D + 1.0, 2.0), 150, color=(1, 0.85, 0.6), radius=1.0)
# bicycle + cone (cols 15..17)
BX, BY = 16.4, D - 1.0
for dx in (-0.55, 0.55):
    torus(f'bike_wheel_{dx}', BX + dx, BY, 0.55, 0.38, 0.035, M['charcoal'], rot=(math.pi / 2, 0, 0))
rbox('bike_frame', BX - 0.55, BY - 0.03, 0.55, BX + 0.55, BY + 0.03, 0.62, bike, r=0.02).rotation_euler = (0, -0.25, 0)
cyl('bike_seat_post', BX - 0.2, BY, 0.55, 1.05, 0.03, bike, verts=6)
rbox('bike_seat', BX - 0.35, BY - 0.08, 1.05, BX - 0.05, BY + 0.08, 1.12, M['charcoal'], r=0.03)
cyl('bike_bar_post', BX + 0.45, BY, 0.6, 1.15, 0.03, bike, verts=6)
rbox('bike_bar', BX + 0.4, BY - 0.3, 1.12, BX + 0.5, BY + 0.3, 1.18, M['charcoal'], r=0.02)
rbox('bike_basket', BX + 0.5, BY - 0.2, 0.8, BX + 0.9, BY + 0.2, 1.1, M['wood_light'], r=0.04)
cyl('cone', 17.6, D - 1.3, 0.12, 1.0, 0.3, orange, verts=16, r_top=0.04)
rbox('cone_base', 17.3, D - 1.6, 0.12, 17.9, D - 1.0, 0.2, orange, r=0.03)
cyl('cone_stripe', 17.6, D - 1.3, 0.5, 0.62, 0.21, M['white'], verts=16, r_top=0.18)
R.block('bicycle-and-cone', 15.0, D - 2.0, 18.0, D)

# ---------------------------------------------------------------- old three-storey building (cols 16..23)
O0, O1 = 15.6, C - 1.0
rbox('bldg_body', O0, D, 0.12, O1, D + 4.0, 9.2, concrete, r=0.06)
for z in (3.4, 6.4):
    rbox(f'bldg_ledge_{z}', O0 - 0.15, D - 0.2, z, O1 + 0.15, D + 0.1, z + 0.25, concrete, r=0.04)
for z in (4.0, 7.0):
    for k in range(3):
        x0 = O0 + 0.6 + k * 2.0
        rbox(f'bldg_window_{z}_{k}', x0, D - 0.06, z, x0 + 1.7, D + 0.02, z + 1.6, glass, r=0.03)
        for j in range(6):
            rbox(f'bldg_blind_{z}_{k}_{j}', x0 + 0.05, D - 0.08, z + 0.7 + j * 0.14, x0 + 1.65, D - 0.05, z + 0.76 + j * 0.14,
                 M['paper'], r=0.01)
rbox('bldg_parapet', O0 - 0.1, D - 0.1, 9.2, O1 + 0.1, D + 4.0, 9.5, concrete, r=0.04)
DX = 18.5                                                     # office-door at col 18
rbox('bldg_door_frame', DX - 0.65, D - 0.1, 0.12, DX + 0.65, D + 0.02, 2.8, concrete, r=0.03)
rbox('bldg_door', DX - 0.55, D - 0.12, 0.12, DX + 0.55, D - 0.04, 2.7, steel, r=0.03)
rbox('bldg_door_window', DX - 0.15, D - 0.14, 1.8, DX + 0.15, D - 0.1, 2.4, glass, r=0.02)
blob('bldg_door_knob', DX + 0.4, D - 0.16, 1.3, 0.06, 0.06, 0.06, M['brass'])
rbox('bldg_canopy', DX - 0.9, D - 0.6, 2.9, DX + 0.9, D, 3.05, concrete, r=0.03)
rbox('bldg_lamp', DX - 0.2, D - 0.5, 2.75, DX + 0.2, D - 0.3, 2.9, M['lamp'], r=0.03)
R.glow(DX, D - 0.5, 2.8)
for k in range(2):
    for j in range(2):
        rbox(f'meter_{k}_{j}', 19.6 + k * 0.45, D - 0.14, 1.9 + j * 0.5, 20.0 + k * 0.45, D - 0.02, 2.3 + j * 0.5, M['wood'], r=0.03)
rbox('vent_panel', 21.0, D - 0.06, 2.0, 22.0, D, 3.0, concrete, r=0.03)
for j in range(6):
    rbox(f'vent_slat_{j}', 21.1, D - 0.1, 2.1 + j * 0.14, 21.9, D - 0.05, 2.16 + j * 0.14, M['stone'], r=0.01)
rbox('raised_bed', 19.2, D - 0.95, 0.12, C - 0.1, D - 0.1, 0.7, concrete, r=0.05)
for i in range(9):
    blob(f'bed_flower_{i}', 19.5 + i * 0.5, D - 0.55, 0.9 + 0.08 * (i % 2), 0.38, 0.32, 0.3,
         hydr if i % 3 == 0 else (M['pink'] if i % 3 == 1 else M['moss']))
props.plant('bed_shrub', C - 0.7, D - 0.5, z=0.7, size=1.4)
cyl('lane_pole', C - 0.5, D - 0.4, 0.12, 9.0, 0.15, M['stone'], verts=10)
rbox('pole_band', C - 0.68, D - 0.58, 1.6, C - 0.32, D - 0.22, 2.2, crate_y, r=0.02)
R.block('office-raised-bed-and-pole', 19.0, D - 1.0, C, D)

# home-lane sign by the front edge (spot home-lane at [21, 9])
HX = 21.5
for dx in (-0.55, 0.55):
    cyl(f'home_sign_post_{dx}', HX + dx, 0.4, 0.12, 1.6, 0.05, M['wood_dark'], verts=8)
rbox('home_sign', HX - 0.9, 0.35, 1.3, HX + 0.9, 0.45, 2.0, R.mat('sign_green', '#63775a', rough=0.6), r=0.05)
rbox('home_sign_text', HX - 0.55, 0.32, 1.55, HX + 0.55, 0.35, 1.75, M['paper'], r=0.02)

R.lights(key=4.2, fill=420, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'lanes.json')))
R.title, R.desc = src_map['title'], src_map['description']
spots = [{k: v for k, v in sp.items() if k not in ('hit', 'fixture')} for sp in src_map['spots']]
R.opening('pachinko-door', (2.2, D - 0.1, 0.12), (6.0, D - 0.1, 2.8))
R.opening('reuse-door', (11.2, D - 0.1, 0.12), (13.0, D - 0.1, 2.6))
R.opening('office-door', (DX - 0.6, D - 0.1, 0.12), (DX + 0.6, D - 0.1, 2.7))
R.opening('road-door', (-0.3, 0.3, 0.12), (0.2, 2.5, 2.2))
R.opening('river-path', (C - 0.2, 3.5, 0.12), (C + 0.3, 6.5, 2.2))
R.opening('home-lane', (HX - 0.9, 0.3, 0.12), (HX + 0.9, 0.3, 2.0))
R.camera(target=[[0.08, 0.625], [0.92, 0.625], [0.94, 0.88], [0.06, 0.88]], cy=-90.0, cz=40.0, lens=160, shift=-0.3)
R.finish(spots, spawn=src_map['spawn'])
