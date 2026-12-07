"""バス (bus) — clay diorama. A cut-away country bus, seen from the side, rolling past rice fields.

The near side of the body is removed above the floor. Back: a long teal bench seat under five big
windows looking out on paddies and hills, ceiling lamps, a grab bar with hanging straps. Left: the
raised rear with yellow-edged steps. Right: the yellow stop pole with its button, the folding door
and the driver's partition. Below: the cream-and-green body, wheels and the road.

Run:  blender --background --python blender/bus.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('bus', 'バス', '', cols=25, rows=9, wall_h=4.2)
M, P, C, D = R.M, R.P, R.cols, R.rows
cream = R.mat('bus_cream', '#ece0c4', rough=0.4, coat=0.7, bump=0.15)
green = R.mat('bus_green', '#5f8a68', rough=0.4, coat=0.7, bump=0.15)
teal = R.mat('seat_teal', '#3f7a72', rough=0.8, bump=0.6, scale=30, sheen=0.5)
floor = R.mat('bus_floor', '#4e5660', rough=0.7, bump=0.7, scale=40)
yellow = R.mat('pole_yellow', '#e8a830', rough=0.3, coat=0.7)
chrome = R.mat('chrome', '#d8d8d0', rough=0.15, metallic=1.0)
lamp = R.mat('ceiling_lamp', '#fff2d0', emit=clay.hexrgb('#ffe6b0'), emit_strength=2.6)
glass = R.mat('door_glass', '#d8ece0', rough=0.05, coat=1.0)
tyre = R.mat('tyre', '#2e2c2c', rough=0.8, bump=0.5)
hub = R.mat('hub', '#d8ccb0', rough=0.3, metallic=0.5)
asphalt = R.mat('asphalt', '#6a6668', rough=0.85, bump=0.6, scale=30)
paint = R.mat('road_paint', '#f2efe6', rough=0.6, bump=0.3)
red = R.mat('button_red', '#d84a3a', emit=clay.hexrgb('#ff6040'), emit_strength=0.6)
sky_lo = R.mat('sky_lo', '#e8f0f4', emit=clay.hexrgb('#f0f4f8'), emit_strength=1.3)
sky_hi = R.mat('sky_hi', '#8cb8e8', emit=clay.hexrgb('#88b8ec'), emit_strength=1.1)
hill = R.mat('hill', '#4f8a50', rough=0.9, bump=0.6, scale=8)
hill_far = R.mat('hill_far', '#7fa8a0', rough=0.9, bump=0.4, scale=6)
field = R.mat('field', '#a8d060', rough=0.9, bump=0.9, scale=40)
leaves = R.mat('tree_leaves', '#a8c060', rough=0.8, bump=0.8, scale=12, sss=0.2)
house = R.mat('house', '#ece4d4', rough=0.8, bump=0.3)

FZ = 0.0                                                      # bus floor height
TOP = 4.2                                                     # ceiling height
WZ0, WZ1 = 2.0, 3.6                                           # window band

# ---------------------------------------------------------------- road + landscape
rbox('road', -30, -6.0, -1.9, C + 30, D + 3.0, -1.6, asphalt, r=0.02)
rbox('road_line', -30, -3.4, -1.6, C + 30, -3.25, -1.58, paint, r=0.01)
rbox('fields', -40, D + 3.0, -1.9, C + 40, D + 40.0, -1.5, field, r=0.02)
for k in range(24):
    rbox(f'paddy_row_{k}', -40, D + 4.0 + k * 1.4, -1.5, C + 40, D + 4.12 + k * 1.4, -1.4, hill, r=0.02)
for i, x in enumerate((-4, 2, 8, 13, 18, 24, 30)):
    y = D + 36.0
    rbox(f'house_{i}', x - 1.2, y, -1.5, x + 1.2, y + 1.2, 0.2, house, r=0.04)
    rbox(f'house_roof_{i}', x - 1.4, y - 0.1, 0.2, x + 1.4, y + 1.3, 0.7, M['roof'], r=0.1)
    blob(f'house_tree_{i}', x + 2.0, y + 0.5, -0.2, 1.2, 0.9, 1.6, hill)
for i, (x, w, h, mat, y) in enumerate(((-10, 18, 6, hill, 44), (12, 22, 8, hill, 46), (34, 18, 6.5, hill, 44),
                                       (0, 24, 11, hill_far, 54), (24, 26, 12, hill_far, 56))):
    blob(f'hill_{i}', x, D + y, -1.5, w, 4.0, h, mat)
rbox('sky_low', -120, D + 70.0, -2, C + 120, D + 70.1, 14.0, sky_lo, r=0.02)
rbox('sky_high', -120, D + 70.0, 14.0, C + 120, D + 70.1, 300.0, sky_hi, r=0.02)
for x in (-1.0, C + 1.5):                                     # trees peeking over the roof corners
    cyl(f'roadside_trunk_{x}', x, D + 2.5, -1.6, 4.0, 0.3, M['wood_dark'], verts=10)
    for k in range(8):
        a = k * 0.8
        blob(f'roadside_leaf_{x}_{k}', x + 1.6 * math.cos(a), D + 2.5 + 0.6 * math.sin(a), 5.6 + 0.8 * math.sin(a * 1.7),
             1.7, 1.3, 1.2, leaves)

# ---------------------------------------------------------------- body shell (back side, roof, ends) + chassis
WINDOWS = [(3.6, 6.6), (7.0, 10.0), (10.4, 13.4), (13.8, 16.8), (17.2, 19.6)]
DOOR = (20.0, 22.0)
# back side wall with window openings and the door
segments, x = [], -0.3
for x0, x1 in WINDOWS + [DOOR]:
    segments.append((x, x0))
    x = x1
segments.append((x, C + 0.3))
rbox('wall_low', -0.3, D, FZ - 1.2, DOOR[0], D + 0.3, WZ0, cream, r=0.04)
rbox('wall_low_r', DOOR[1], D, FZ - 1.2, C + 0.3, D + 0.3, WZ0, cream, r=0.04)
rbox('wall_high', -0.3, D, WZ1, C + 0.3, D + 0.3, TOP, cream, r=0.04)
for i, (x0, x1) in enumerate(segments):
    rbox(f'pillar_{i}', x0, D, WZ0, x1, D + 0.3, WZ1, cream, r=0.03)
for i, (x0, x1) in enumerate(WINDOWS):
    for (a0, b0, a1, b1) in ((x0, WZ0 - 0.08, x1, WZ0), (x0, WZ1, x1, WZ1 + 0.08), (x0 - 0.08, WZ0, x0, WZ1), (x1, WZ0, x1 + 0.08, WZ1)):
        rbox(f'win_frame_{i}_{a0:.2f}_{b0:.2f}', a0, D - 0.06, b0, a1, D + 0.02, b1, green, r=0.02)
# folding door: glass panels with green frames
for k in range(2):
    x0 = DOOR[0] + k * (DOOR[1] - DOOR[0]) / 2
    x1 = x0 + (DOOR[1] - DOOR[0]) / 2
    rbox(f'door_frame_{k}', x0, D + 0.05, FZ, x1, D + 0.2, TOP - 0.3, green, r=0.03)
    rbox(f'door_glass_{k}', x0 + 0.12, D + 0.02, FZ + 0.3, x1 - 0.12, D + 0.04, TOP - 0.5, glass, r=0.02)
rbox('door_threshold', DOOR[0] - 0.2, D - 0.5, FZ, DOOR[1] + 0.2, D, FZ + 0.04, yellow, r=0.01)
# floor, roof lip, ceiling lamps
rbox('floor', -0.3, -0.3, FZ - 0.4, C + 0.3, D, FZ, floor, r=0.03)
rbox('floor_edge', -0.3, -0.45, FZ - 0.4, C + 0.3, -0.15, FZ + 0.08, chrome, r=0.03)
rbox('ceiling', -0.3, D - 0.5, TOP, C + 0.3, D + 0.3, TOP + 0.15, cream, r=0.04)
rbox('roof_shell', -0.5, D - 0.6, TOP + 0.15, C + 0.5, D + 0.5, TOP + 0.45, green, r=0.15)
for i, x in enumerate((5.0, 12.0, 18.5)):
    rbox(f'ceiling_lamp_{i}', x - 0.9, D - 0.45, TOP - 0.12, x + 0.9, D - 0.2, TOP, lamp, r=0.03)
    R.glow(x, D - 0.4, TOP - 0.2)
for i, x in enumerate((3.2, 21.0)):
    rbox(f'vent_{i}', x - 0.5, D - 0.4, TOP - 0.5, x + 0.5, D - 0.05, TOP - 0.2, M['stone'], r=0.03)
clay.point_light('cabin_fill', (C / 2, D - 3.0, TOP - 0.5), 500, color=(1, 0.95, 0.85), radius=3.0)
# end walls (rear left, driver right)
rbox('rear_wall', -0.5, -0.3, FZ - 1.2, -0.2, D + 0.3, TOP + 0.3, cream, r=0.08)
rbox('rear_window', -0.52, 2.0, WZ0, -0.48, D - 1.5, WZ1, glass, r=0.02)
rbox('front_wall', C + 0.2, -0.3, FZ - 1.2, C + 0.5, D + 0.3, TOP + 0.3, cream, r=0.08)
rbox('windscreen', C + 0.18, 1.0, 1.4, C + 0.22, D - 1.0, TOP - 0.2, glass, r=0.03)
# chassis below the floor: cream skirt, green band, wheels
rbox('skirt', -0.5, -0.5, -1.25, C + 0.5, 0.2, FZ - 0.4, cream, r=0.06)
rbox('green_band', -0.52, -0.55, -1.0, C + 0.52, 0.0, -0.6, green, r=0.04)
for x in (4.4, 20.4):
    cyl(f'wheel_{x}', x, -0.55, -0.02, 0.02, 0.95, tyre, verts=32, rot=(math.pi / 2, 0, 0)).location = (x, -0.6, -1.0)
    cyl(f'hub_{x}', x, -0.7, -0.02, 0.02, 0.5, hub, verts=24, rot=(math.pi / 2, 0, 0)).location = (x, -0.72, -1.0)
    torus(f'arch_{x}', x, -0.56, -1.0, 1.1, 0.12, green, arc=0.5, rot=(math.pi / 2, 0, 0))
for x in (1.0, 14.0, C - 0.8):
    rbox(f'marker_{x}', x - 0.2, -0.6, -0.75, x + 0.2, -0.52, -0.6, R.mat('marker', '#f0a040', emit=clay.hexrgb('#ff9a30'), emit_strength=1.0), r=0.02)

# ---------------------------------------------------------------- bench seat along the back
SX0, SX1 = 3.5, 19.7
for i, (x0, x1) in enumerate(WINDOWS):
    a, b = max(SX0, x0 - 0.2), min(SX1, x1 + 0.2)
    rbox(f'seat_base_{i}', a, D - 2.6, FZ, b, D - 0.3, FZ + 0.9, M['wood_dark'], r=0.05)
    for k in range(3):
        g = rbox(f'seat_vent_{i}_{k}', (a + b) / 2 - 0.5, D - 2.64, FZ + 0.25 + k * 0.14, (a + b) / 2 + 0.5, D - 2.58, FZ + 0.31 + k * 0.14,
                 M['stone'], r=0.01)
    rbox(f'seat_cushion_{i}', a + 0.05, D - 2.7, FZ + 0.9, b - 0.05, D - 0.3, FZ + 1.25, teal, r=0.12)
    rbox(f'seat_back_{i}', a + 0.05, D - 0.75, FZ + 1.25, b - 0.05, D - 0.25, WZ0 + 0.1, teal, r=0.12)
    for k in range(1, 2):
        rbox(f'seat_seam_{i}_{k}', (a + b) / 2 - 0.03, D - 2.72, FZ + 0.95, (a + b) / 2 + 0.03, D - 0.3, WZ0, M['charcoal'], r=0.01)
for x in (SX0, 10.2, 13.6, SX1):
    rbox(f'armrest_{x}', x - 0.1, D - 2.6, FZ + 1.25, x + 0.1, D - 0.3, FZ + 1.55, chrome, r=0.05)
R.block('seat-bank-and-wall', 0.0, D - 3.0, C, D)

# ---------------------------------------------------------------- raised rear (left) with steps and rails
rbox('rear_deck', -0.2, D - 6.0, FZ, 3.0, D, FZ + 1.0, floor, r=0.04)
for k in range(2):
    y0 = D - 6.0 + 0.0
    rbox(f'rear_step_{k}', 2.0 + k * 0.6, D - 6.0, FZ, 3.0, D - 3.0, FZ + 0.33 * (k + 1), floor, r=0.03)
    rbox(f'rear_step_edge_{k}', 2.0 + k * 0.6, D - 6.0, FZ + 0.33 * (k + 1) - 0.06, 2.1 + k * 0.6, D - 3.0, FZ + 0.33 * (k + 1), yellow, r=0.02)
rbox('rear_seat', -0.2, D - 5.6, FZ + 1.0, 1.4, D - 3.2, FZ + 1.8, teal, r=0.12)
rbox('rear_seat_back', -0.2, D - 5.6, FZ + 1.8, 0.3, D - 3.2, WZ1, teal, r=0.1)
for y in (D - 6.0, D - 3.0):
    cyl(f'rear_rail_post_{y}', 2.9, y, FZ + 1.0, FZ + 2.6, 0.06, yellow, verts=10)
rbox('rear_rail', 2.84, D - 6.0, FZ + 2.55, 2.96, D - 3.0, FZ + 2.66, yellow, r=0.04)
cyl('rear_post_front', 1.0, 1.4, FZ, TOP, 0.06, yellow, verts=10)
R.block('rear-stair-upper', 0.0, D - 4.0, 3.0, D - 3.0)
R.block('rear-stair-middle', 0.0, D - 6.0, 2.0, D - 4.0)
R.block('rear-stair-rail', 0.0, D - 8.0, 1.0, D - 6.0)

# ---------------------------------------------------------------- grab bar, straps, stop pole
rbox('grab_bar', 5.0, D - 2.9, TOP - 0.45, 18.5, D - 2.8, TOP - 0.38, chrome, r=0.03)
for x in (5.0, 18.5):
    cyl(f'grab_hanger_{x}', x, D - 2.85, TOP - 0.42, TOP, 0.04, chrome, verts=8)
for i, x in enumerate((9.0, 10.6, 12.2, 14.8)):
    rbox(f'strap_{i}', x - 0.04, D - 2.88, TOP - 1.0, x + 0.04, D - 2.82, TOP - 0.42, yellow, r=0.02)
    torus(f'strap_ring_{i}', x, D - 2.85, TOP - 1.15, 0.18, 0.035, M['white'], rot=(math.pi / 2, 0, 0))
PX, PY = 17.5, D - 3.5
cyl('stop_pole', PX, PY, FZ, TOP, 0.07, yellow, verts=12)
rbox('stop_button_box', PX - 0.18, PY - 0.2, 2.25, PX + 0.18, PY - 0.05, 2.7, yellow, r=0.05)
blob('stop_button', PX, PY - 0.22, 2.48, 0.16, 0.08, 0.16, red)
R.block('stop-pole-foot', 17.0, D - 4.0, 18.0, D - 3.0)

# ---------------------------------------------------------------- driver partition + door rails (right)
rbox('partition', 23.0, D - 6.0, FZ, 23.15, D - 3.0, 2.6, cream, r=0.04)
rbox('partition_box', 23.2, D - 6.0, FZ, C + 0.2, D - 3.0, 1.6, cream, r=0.06)
rbox('fare_box', 23.4, 1.2, FZ, 24.4, 2.6, 1.5, cream, r=0.06)
for y in (D - 6.0, D - 3.0):
    cyl(f'door_rail_post_{y}', 22.6, y, FZ, 2.4, 0.06, yellow, verts=10)
rbox('door_rail', 22.54, D - 6.0, 2.35, 22.66, D - 3.0, 2.46, yellow, r=0.04)
R.block('driver-partition-upper', 23.0, D - 6.0, C, D - 3.0)
R.block('driver-partition-footer', 24.0, D - 8.0, C, D - 6.0)

R.lights(key=4.0, fill=420, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'bus.json')))
R.title, R.desc = src_map['title'], src_map['description']
spots = [{k: v for k, v in sp.items() if k not in ('hit', 'fixture')} for sp in src_map['spots']]
byid = {sp['id']: sp for sp in spots}
byid['window']['fixture3d'] = ((WINDOWS[1][0] + WINDOWS[1][1]) / 2, D, (WZ0 + WZ1) / 2)
byid['stop-button']['fixture3d'] = (PX, PY - 0.25, 2.48)
R.opening('alight', (DOOR[0], D, FZ), (DOOR[1], D, TOP - 0.3))
R.hit('window', WINDOWS[1][0], D, WZ0, WINDOWS[1][1], D, WZ1)
R.hit('stop-button', PX - 0.25, PY - 0.3, 2.2, PX + 0.25, PY, 2.75)
R.camera(target=src_map['projection'], cy=-90.0, cz=40.0, lens=160, shift=-0.3)
panes = []
for x0, x1 in (WINDOWS[0], WINDOWS[1], WINDOWS[4]):
    a, b = R.S((x0 + 0.05, D, WZ1 - 0.05)), R.S((x1 - 0.05, D, WZ0 + 0.05))
    panes.append([round(a[0], 3), round(a[1], 3), round(b[0], 3), round(b[1], 3)])
R.finish(spots, spawn=src_map['spawn'], extra={'panes': panes})
