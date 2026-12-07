"""町 (town) — clay diorama. The street in front of the bathhouse, on a late summer afternoon.

Back left: the bathhouse front with a tiled roof, indigo noren and lanterns, a vending machine and a
flower planter. Back centre: the bus stop bench and sign, a gap onto rice fields and hills.
Back right: the little grocery with a green awning, vegetable crates and two bicycles, a curve
mirror on an orange pole. Front: the road with white lines and a crosswalk on the right.

Run:  blender --background --python blender/town.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('town', '町', '', cols=24, rows=15, wall_h=4.0)
M, P, C, D = R.M, R.P, R.cols, R.rows
asphalt = R.mat('asphalt', '#6a6668', rough=0.85, bump=0.6, scale=30)
paint = R.mat('road_paint', '#f2efe6', rough=0.6, bump=0.3)
walk = R.mat('sidewalk', '#d8d0c0', rough=0.7, bump=0.4, scale=10)
curb = R.mat('curb', '#bcb4a6', rough=0.7, bump=0.4)
sky_lo = R.mat('sky_lo', '#f4e0c0', emit=clay.hexrgb('#ffe8c8'), emit_strength=1.3)
sky_hi = R.mat('sky_hi', '#a8c8e8', emit=clay.hexrgb('#a0c4ec'), emit_strength=1.1)
hill = R.mat('hill', '#6f9068', rough=0.9, bump=0.5, scale=8)
field = R.mat('field', '#9cc060', rough=0.9, bump=0.9, scale=40)
indigo = R.mat('noren_indigo', '#3e4a7a', rough=0.9, bump=0.4, scale=20, sheen=0.5)
board = R.mat('shop_board', '#ece6d8', rough=0.7, bump=0.3, scale=6)
awning = R.mat('awning', '#9ab888', rough=0.8, bump=0.3, sheen=0.4)
glass = R.mat('shop_glass', '#e8f0e8', emit=clay.hexrgb('#fff4d8'), emit_strength=0.8)
vend = R.mat('vend_white', '#f0f0f0', rough=0.3, coat=0.8, bump=0.1)
vend_glow = R.mat('vend_glow', '#e8f4ff', emit=clay.hexrgb('#e8f4ff'), emit_strength=1.6)
blue = R.mat('vend_blue', '#4a78c0', rough=0.3, coat=0.7)
orange = R.mat('pole_orange', '#e08a3a', rough=0.4, coat=0.5)
red = R.mat('sign_red', '#c8503e', rough=0.3, coat=0.7)
crate = R.mat('crate', '#7aa858', rough=0.6, bump=0.2)
veg = [R.mat(f'veg_{i}', h, rough=0.4, coat=0.5, bump=0.3) for i, h in
       enumerate(('#d84a3a', '#f0a030', '#78b048', '#e8e0a0', '#a85ab0'))]
leaves = R.mat('tree_leaves', '#8ab050', rough=0.8, bump=0.8, scale=12, sss=0.2)
bike = R.mat('bike_frame', '#9cc0a0', rough=0.3, metallic=0.4)

# ---------------------------------------------------------------- ground: road, curb, sidewalk
SW = 8.0                                                      # sidewalk starts at y = SW (rows 0..6)
rbox('base', -4.0, -0.6, -1.2, C + 4.0, D + 0.4, -0.15, M['earth'] if 'earth' in M else M['stone'], r=0.08)
rbox('road', -4.0, -0.6, -0.2, C + 4.0, SW, 0.0, asphalt, r=0.03)
rbox('curb', -4.0, SW, -0.2, C + 4.0, SW + 0.25, 0.2, curb, r=0.04)
rbox('sidewalk', -4.0, SW + 0.25, -0.2, C + 4.0, D + 0.4, 0.15, walk, r=0.03)
for i in range(int(C / 2) + 1):
    rbox(f'sidewalk_seam_{i}', i * 2 - 0.02, SW + 0.25, 0.15, i * 2 + 0.02, D, 0.16, curb, r=0.005)
rbox('sidewalk_seam_long', -4.0, SW + 2.6, 0.15, C + 4.0, SW + 2.64, 0.16, curb, r=0.005)
for i in range(6):                                            # yellow curb markers + drain
    x = 2 + i * 4.2
    rbox(f'curb_mark_{i}', x, SW - 0.02, 0.12, x + 0.4, SW + 0.05, 0.2, R.mat('curb_mark', '#e8c040'), r=0.02)
rbox('drain', 11.2, SW - 0.02, 0.02, 12.4, SW + 0.3, 0.21, M['charcoal'], r=0.02)
rbox('edge_line', -4.0, SW - 0.6, 0.0, C + 4.0, SW - 0.48, 0.02, paint, r=0.01)
for i in range(5):
    x = 0.4 + i * 4.0
    if x > 16:
        continue
    rbox(f'centre_dash_{i}', x, 3.6, 0.0, x + 2.6, 3.75, 0.02, paint, r=0.01)
for i in range(5):                                            # crosswalk (cols 19..21)
    y = 0.4 + i * 1.5
    rbox(f'zebra_{i}', 18.9, y, 0.0, 21.9, y + 0.75, 0.025, paint, r=0.02)
cyl('manhole', 4.0, 2.0, 0.0, 0.03, 0.55, M['charcoal'], verts=28)

# ---------------------------------------------------------------- backdrop: sky, hills, fields
rbox('sky_low', -30, D + 14.0, -2, C + 30, D + 14.1, 4.0, sky_lo, r=0.02)
rbox('sky_high', -30, D + 14.0, 4.0, C + 30, D + 14.1, 40.0, sky_hi, r=0.02)
for i, (x, w, h) in enumerate(((6, 10, 2.6), (14, 12, 3.6), (24, 9, 2.4))):
    blob(f'hill_{i}', x, D + 12.0, 0.2, w, 2.0, h * 2, hill)
rbox('fields', -20, D + 0.4, -0.25, C + 20, D + 11.5, 0.05, field, r=0.02)
for k in range(10):
    rbox(f'field_row_{k}', -20, D + 1.2 + k * 1.0, 0.05, C + 20, D + 1.3 + k * 1.0, 0.16, hill, r=0.02)
rbox('far_house', 13.0, D + 9.0, 0.0, 15.0, D + 10.0, 1.1, M['plaster'], r=0.04)
rbox('far_house_roof', 12.8, D + 8.9, 1.1, 15.2, D + 10.1, 1.5, M['roof'], r=0.06)
for x, y, s in ((-0.6, D + 1.5, 2.4), (C + 0.4, D + 1.5, 2.6)):   # big trees framing the top corners
    cyl(f'tree_trunk_{x}', x, y, 0, 4.0, 0.25, M['wood_dark'], verts=10)
    for k in range(7):
        a = k * 0.9
        blob(f'tree_{x}_{k}', x + 1.3 * math.cos(a), y + 0.6 * math.sin(a), 5.0 + 0.6 * math.sin(a * 2), s, s * 0.8, s * 0.7, leaves)
for i, x in enumerate((10.4, C - 0.4)):                       # utility poles + wires
    cyl(f'util_pole_{i}', x, D - 0.3, 0.15, 8.0, 0.14, M['stone'], verts=10)
    rbox(f'util_arm_{i}', x - 0.8, D - 0.35, 7.3, x + 0.8, D - 0.25, 7.45, M['wood_dark'], r=0.02)
for k in range(3):
    rbox(f'wire_{k}', -2, D - 0.32, 7.2 - k * 0.25, C + 2, D - 0.28, 7.23 - k * 0.25, M['charcoal'], r=0.01)

# ---------------------------------------------------------------- bathhouse front (cols 0..9)
BX0, BX1, BY = 0.2, 9.8, D - 1.6
rbox('bath_body', BX0, BY, 0.15, BX1, D + 3.0, 3.6, M['plaster'], r=0.06)
rbox('bath_skirt', BX0 - 0.05, BY - 0.05, 0.15, BX1 + 0.05, D + 3.0, 0.9, M['wood'], r=0.04)
for x in (BX0, 4.6, 7.6, BX1 - 0.25):
    rbox(f'bath_post_{x}', x, BY - 0.1, 0.15, x + 0.25, BY + 0.2, 3.6, M['wood'], r=0.04)
rbox('bath_beam', BX0 - 0.1, BY - 0.15, 3.3, BX1 + 0.1, BY + 0.2, 3.65, M['wood'], r=0.04)
rbox('bath_roof_slab', BX0 - 0.7, BY - 1.0, 3.6, BX1 + 0.7, D + 3.2, 4.2, M['roof'], r=0.12).rotation_euler = (-0.18, 0, 0)
rbox('bath_ridge', BX0 - 0.5, D + 1.0, 4.4, BX1 + 0.5, D + 1.6, 4.75, M['roof'], r=0.15)
rbox('chimney', 3.2, D + 1.4, 4.0, 3.9, D + 2.1, 5.6, R.mat('brick', '#b85a44', rough=0.8, bump=0.6, scale=10), r=0.05)
# doorway with noren and steps (bath-door at col 6)
rbox('bath_door_dark', 4.9, BY - 0.02, 0.9, 7.3, BY + 0.05, 3.2, M['wood_dark'], r=0.03)
rbox('bath_door_lit', 5.3, BY - 0.04, 0.9, 6.9, BY + 0.03, 2.4, M['lamp'], r=0.03)
for k in range(3):
    rbox(f'noren_{k}', 4.85 + k * 0.82, BY - 0.12, 2.4, 5.6 + k * 0.82, BY - 0.07, 3.3, indigo, r=0.03)
torus('noren_mark', 6.1, BY - 0.13, 2.95, 0.14, 0.025, M['white'], rot=(math.pi / 2, 0, 0))
for k in range(3):
    rbox(f'bath_step_{k}', 4.6, BY - 0.35 - k * 0.3, 0.15, 7.6, BY - k * 0.3, 0.75 - k * 0.2, M['wood_light'], r=0.04)
for x in (3.8, 8.4):
    rbox(f'bath_lantern_{x}', x - 0.25, BY - 0.22, 2.4, x + 0.25, BY - 0.02, 2.95, M['wood_dark'], r=0.05)
    rbox(f'bath_lantern_glow_{x}', x - 0.2, BY - 0.25, 2.45, x + 0.2, BY - 0.1, 2.9, M['lamp'], r=0.04)
    R.glow(x, BY - 0.3, 2.7)
rbox('bath_counter', 7.9, BY - 0.9, 0.15, 9.4, BY - 0.1, 1.2, M['wood'], r=0.05)
cyl('bath_vase', 8.6, BY - 0.5, 1.2, 1.55, 0.14, M['white'], verts=14)
for i in range(5):
    blob(f'bath_vase_bloom_{i}', 8.6 + 0.15 * math.cos(i * 1.3), BY - 0.5, 1.75 + 0.1 * (i % 2), 0.2, 0.2, 0.18, M['pink'])
R.block('bathhouse-wall', 0.0, D - 2.0, 10.0, D)
# vending machine + planter (left)
VX = 1.9
rbox('vend_body', VX - 0.75, BY - 1.05, 0.15, VX + 0.75, BY - 0.15, 2.7, vend, r=0.08)
rbox('vend_window', VX - 0.6, BY - 1.08, 1.4, VX + 0.6, BY - 1.0, 2.5, vend_glow, r=0.03)
for row in range(3):
    for i in range(6):
        cyl(f'vend_can_{row}_{i}', VX - 0.48 + i * 0.19, BY - 1.1, 1.5 + row * 0.33, 1.72 + row * 0.33, 0.06,
            veg[(i + row) % len(veg)], verts=8)
rbox('vend_base', VX - 0.75, BY - 1.07, 0.15, VX + 0.75, BY - 0.9, 0.7, blue, r=0.04)
rbox('vend_slot', VX - 0.4, BY - 1.1, 0.35, VX + 0.4, BY - 1.0, 0.55, M['charcoal'], r=0.02)
clay.point_light('vend_light', (VX, BY - 1.8, 1.8), 40, color=(0.85, 0.95, 1.0), radius=0.4)
R.block('vending-footprint', 0.0, D - 3.0, 4.0, D - 2.0)
rbox('planter_box', 0.2, D - 4.8, 0.15, 1.9, D - 3.3, 0.8, M['stone'], r=0.06)
for i in range(6):
    blob(f'planter_flower_{i}', 0.5 + (i % 3) * 0.5, D - 4.4 + (i // 3) * 0.6, 1.0, 0.4, 0.35, 0.3,
         R.mat('marigold', '#f0c040', bump=0.5) if i % 2 else M['moss'])
R.block('planter', 0.0, D - 5.0, 2.0, D - 3.0)
cyl('pot_hydrangea', 3.4, BY - 0.6, 0.15, 0.8, 0.3, M['white'], verts=14)
for i in range(5):
    blob(f'pot_hydrangea_{i}', 3.4 + 0.2 * math.cos(i * 1.3), BY - 0.6, 1.0 + 0.1 * (i % 2), 0.3, 0.3, 0.25,
         R.mat('hydr', '#a890d8', bump=0.5))

# ---------------------------------------------------------------- bus stop (cols 11..13) + field gap
rbox('bus_bench_seat', 11.3, D - 0.75, 0.6, 13.7, D - 0.25, 0.75, M['wood_light'], r=0.04)
rbox('bus_bench_back', 11.3, D - 0.3, 0.75, 13.7, D - 0.18, 1.3, M['wood_light'], r=0.03)
for x in (11.5, 13.5):
    rbox(f'bus_bench_leg_{x}', x - 0.06, D - 0.7, 0.15, x + 0.06, D - 0.25, 0.6, M['charcoal'], r=0.02)
R.block('bus-bench', 11.0, D - 1.0, 14.0, D)
SX, SY = 13.9, D - 1.3
cyl('bus_sign_pole', SX, SY, 0.15, 3.0, 0.05, M['stone'], verts=8)
cyl('bus_sign_base', SX, SY, 0.15, 0.3, 0.3, M['stone'], verts=14)
s = cyl('bus_sign', SX, SY, 0, 0.06, 0.36, red, verts=24, rot=(math.pi / 2, 0, 0))
s.location = (SX, SY - 0.06, 3.0)
rbox('bus_sign_plate', SX - 0.22, SY - 0.12, 2.86, SX + 0.22, SY - 0.08, 3.12, M['paper'], r=0.02)
rbox('timetable', SX - 0.3, SY - 0.08, 1.4, SX + 0.3, SY - 0.03, 2.3, M['paper'], r=0.02)
for i in range(8):
    cyl(f'field_fence_{i}', 10.2 + i * 0.5, D + 0.25, 0.15, 1.0, 0.04, M['wood'], verts=6)
rbox('field_fence_rail', 10.1, D + 0.2, 0.8, 14.0, D + 0.3, 0.88, M['wood'], r=0.02)

# ---------------------------------------------------------------- grocery (cols 14..23)
GX0, GX1, GY = 14.2, C - 0.2, D - 1.7
rbox('shop_body', GX0, GY, 0.15, GX1, D + 3.0, 4.2, board, r=0.06)
for k in range(int((GX1 - GX0) / 0.35)):
    rbox(f'shop_batten_{k}', GX0 + 0.1 + k * 0.35, GY - 0.03, 2.9, GX0 + 0.14 + k * 0.35, GY + 0.02, 4.2, M['stone'], r=0.01)
rbox('shop_gable', GX0 - 0.3, GY - 0.3, 4.2, GX1 + 0.3, D + 3.2, 4.5, M['wood_light'], r=0.05)
rbox('shop_roof', GX0 - 0.4, GY - 0.4, 4.5, GX1 + 0.4, D + 3.3, 4.8, awning, r=0.08).rotation_euler = (-0.08, 0, 0)
for k in range(10):                                            # awning: sloped strips
    x0 = GX0 + 0.5 + k * (GX1 - GX0 - 1.0) / 10
    rbox(f'awning_{k}', x0, GY - 1.0, 2.75, x0 + (GX1 - GX0 - 1.0) / 10 - 0.03, GY - 0.05, 2.95, awning, r=0.04).rotation_euler = (0.3, 0, 0)
for k, x0 in enumerate((15.3, 17.4, 19.6, 21.4)):
    w = 1.9 if k in (1, 2) else 1.6
    rbox(f'shop_window_{k}', x0, GY - 0.04, 0.6, x0 + w, GY + 0.02, 2.6, glass, r=0.03)
    for z in (1.2, 1.8):
        for i in range(4):
            rbox(f'shop_stock_{k}_{z}_{i}', x0 + 0.15 + i * w / 4.3, GY + 0.05, z, x0 + 0.15 + i * w / 4.3 + 0.3, GY + 0.25, z + 0.28,
                 veg[(i + k) % len(veg)], r=0.03)
for x in (17.35, 18.95, 20.95):
    rbox(f'door_frame_{x}', x - 0.04, GY - 0.08, 0.15, x + 0.04, GY + 0.04, 2.7, M['stone'], r=0.01)
rbox('shop_door_handle', 18.4, GY - 0.12, 1.2, 19.5, GY - 0.08, 1.3, M['stone'], r=0.02)
for x in (16.0, 21.8):
    rbox(f'shop_lamp_{x}', x - 0.2, GY - 0.2, 2.4, x + 0.2, GY - 0.02, 2.75, M['lamp'], r=0.04)
    R.glow(x, GY - 0.3, 2.6)
clay.point_light('shop_inside', (18.5, GY + 0.8, 1.8), 120, color=(1, 0.92, 0.75), radius=1.0)
R.block('shop-front-wall', 14.0, D - 2.0, C, D)
# crates of vegetables (cols 14..16)
for i, x in enumerate((14.6, 15.6, 16.6)):
    rbox(f'crate_{i}', x - 0.45, D - 2.9, 0.15, x + 0.45, D - 2.1, 0.65, crate, r=0.04)
    for k in range(4):
        blob(f'crate_veg_{i}_{k}', x - 0.25 + 0.17 * k, D - 2.5, 0.75, 0.22, 0.22, 0.18, veg[(i * 2 + k) % len(veg)])
    rbox(f'crate_top_{i}', x - 0.4, D - 2.75, 0.85, x + 0.4, D - 2.25, 1.2, crate, r=0.04)
for k in range(5):
    blob(f'crate_top_veg_{k}', 15.0 + 0.4 * k, D - 2.5, 1.3, 0.25, 0.25, 0.2, veg[k % len(veg)])
R.block('store-crates', 14.0, D - 3.0, 17.0, D - 2.0)
# bicycles (cols 20..23)


def bicycle(name, x, y):
    for dx in (-0.55, 0.55):
        torus(f'{name}_wheel_{dx}', x + dx, y, 0.55, 0.38, 0.035, M['charcoal'], rot=(math.pi / 2, 0, 0))
    rbox(f'{name}_frame', x - 0.55, y - 0.03, 0.55, x + 0.55, y + 0.03, 0.62, bike, r=0.02).rotation_euler = (0, -0.25, 0)
    cyl(f'{name}_seat_post', x - 0.2, y, 0.55, 1.05, 0.03, bike, verts=6)
    rbox(f'{name}_seat', x - 0.35, y - 0.08, 1.05, x - 0.05, y + 0.08, 1.12, M['charcoal'], r=0.03)
    cyl(f'{name}_bar_post', x + 0.45, y, 0.6, 1.15, 0.03, bike, verts=6)
    rbox(f'{name}_bar', x + 0.4, y - 0.3, 1.12, x + 0.5, y + 0.3, 1.18, M['charcoal'], r=0.02)
    rbox(f'{name}_basket', x + 0.5, y - 0.2, 0.8, x + 0.9, y + 0.2, 1.1, M['wood_light'], r=0.04)


bicycle('bike_a', 21.0, D - 2.4)
bicycle('bike_b', 22.6, D - 2.6)
R.block('parked-bikes', 20.0, D - 3.0, C, D - 2.0)
# curve mirror on an orange pole (mirror spot at col 22)
MX, MY = C - 0.5, D - 4.0
cyl('mirror_pole', MX, MY, 0.15, 3.6, 0.06, orange, verts=10)
for z in (0.6, 1.2, 1.8):
    cyl(f'mirror_pole_band_{z}', MX, MY, z, z + 0.2, 0.065, M['charcoal'], verts=10)
m = cyl('mirror_face', MX, MY, 0, 0.08, 0.5, R.mat('mirror', '#dde6e8', rough=0.05, metallic=0.9), verts=28,
        rot=(math.pi / 2, 0, -0.5))
m.location = (MX - 0.1, MY - 0.1, 3.75)
torus('mirror_rim', MX - 0.1, MY - 0.14, 3.75, 0.5, 0.06, orange, rot=(math.pi / 2, 0, -0.5))

R.lights(key=4.2, fill=420, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'town.json')))
R.title, R.desc = src_map['title'], src_map['description']
spots = [{k: v for k, v in sp.items() if k not in ('hit', 'fixture')} for sp in src_map['spots']]
byid = {sp['id']: sp for sp in spots}
byid['vending']['fixture3d'] = (VX, BY - 1.1, 1.9)
R.opening('bath-door', (4.9, BY - 0.1, 0.15), (7.3, BY - 0.1, 3.2))
R.opening('market-door', (17.4, GY - 0.1, 0.15), (20.9, GY - 0.1, 2.7))
R.opening('lanes-door', (C - 0.1, SW + 0.5, 0.15), (C + 0.3, SW + 3.5, 2.4))
for oid, x0, y0, x1, y1 in (('road-west-near', 0, 5, 18, 8), ('road-east-near', 21, 5, C, 8), ('road-west-far', 0, 0, 19, 5),
                            ('road-east-far', 22, 0, C, 5)):
    R.block(oid, x0, y0, x1, y1)
R.camera(target=[[0.1, 0.42], [0.9, 0.42], [0.94, 0.955], [0.06, 0.955]], cy=-90.0, cz=40.0, lens=160, shift=-0.3)
R.finish(spots, spawn=src_map['spawn'], meta={'anchors': {'busSign': R.px((SX, SY - 0.1, 3.0))}})
