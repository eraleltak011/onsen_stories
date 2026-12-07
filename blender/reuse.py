"""リユース店 (reuse) — clay diorama. A secondhand shop on the back lane.

Back: a window under a green-and-cream valance, a painted sideboard with a wooden radio, a
dish-and-sweater shelf with a fan and a racket, a crate. Left: record boxes, cameras and books.
Right: a glass cabinet, a floor lamp and the counter with a brass register.

Run:  blender --background --python blender/reuse.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('reuse', '路地のリユース店', '', cols=16, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
green = R.mat('awning_green', '#5f8f55', rough=0.8, bump=0.3, sheen=0.6)
sage = R.mat('sage', '#8aa07e', rough=0.35, coat=0.6, bump=0.15)
paint = R.mat('sideboard', '#d9cfa8', rough=0.4, coat=0.5, bump=0.2)
grille = R.mat('grille', '#c9a060', rough=0.6, bump=0.8, scale=30)
glass = R.mat('cab_glass', '#dfeeee', rough=0.05, coat=1.0, bump=0.0)
sky = R.mat('sky', '#f3dcb0', emit=clay.hexrgb('#ffe0a8'), emit_strength=1.0)
plaster_b = R.mat('plaster_blue', '#a9c4c8', rough=0.95, bump=0.5, scale=3.5)
knits = [R.mat(f'knit_{i}', h, rough=0.95, bump=0.7, scale=40, sss=0.2) for i, h in
         enumerate(('#c86a4a', '#e8c070', '#7f9a6a', '#5d6fa8', '#d9cfc0'))]
covers = [R.mat(f'cover_{i}', h, rough=0.5, bump=0.2) for i, h in
          enumerate(('#c8504a', '#4f7aa8', '#e8b84a', '#6a9a5a', '#8a5a8a', '#d98a48'))]
lampshade = R.mat('lampshade', '#fbe6b8', emit=clay.hexrgb('#ffcf80'), emit_strength=1.8, sss=0.4)

WX0, WX1, WZ0, WZ1 = 2.4, 13.0, 1.5, 3.6
R.floor_tiles(M['tile_a'], M['card_a'], size=1.3)
R.back_wall(gaps=[(WX0, WX1, WZ0, WZ1)], z_beam=(4.2,))
R.side_walls()
R.roof()
for i, (x, y, z) in enumerate(((0.02, 7.5, 3.6), (0.02, 3.0, 1.2), (C - 0.02, 8.0, 3.8), (C - 0.02, 2.5, 2.2))):
    blob(f'wall_patch_{i}', x, y, z, 0.05, 0.9, 0.5, plaster_b)        # worn blue plaster patches

# ---------------------------------------------------------------- window + lane + valance
rbox('lane_sky', WX0 - 3, D + 4.0, 0, WX1 + 3, D + 4.1, 4.4, sky, r=0.02)
for i in range(4):
    x = WX0 + 1.2 + i * 2.8
    rbox(f'lane_house_{i}', x - 1.0, D + 3.0, 0, x + 1.0, D + 3.6, 2.7, M['plaster'], r=0.04)
    blob(f'lane_roof_{i}', x, D + 3.3, 2.85, 1.3, 0.6, 0.25, M['roof'])
for i in range(16):
    cyl(f'lane_fence_{i}', WX0 + 0.2 + i * 0.66, D + 1.8, 0, 1.5, 0.07, M['wood_light'], verts=8)
for i in range(7):
    blob(f'lane_shrub_{i}', WX0 + 0.6 + i * 1.6, D + 1.0, 0.6, 0.6, 0.45, 0.5, M['moss'])
cyl('lane_sakura_trunk', WX0 + 1.0, D + 1.4, 0, 2.4, 0.1, M['wood_dark'], verts=8, r_top=0.06)
for i in range(16):
    a = i * 2.39
    blob(f'lane_sakura_{i}', WX0 + 1.0 + 0.8 * math.cos(a) * (0.4 + (i % 4) * 0.2), D + 1.4, 2.6 + 0.4 * math.sin(a),
         0.45, 0.4, 0.38, M['pink'] if i % 3 else M['blossom_white'])
clay.point_light('lane_sun', ((WX0 + WX1) / 2, D + 1.5, 3.5), 700, color=(1, 0.88, 0.65), radius=2.5)
for k in range(5):
    x = WX0 + k * (WX1 - WX0) / 4
    rbox(f'win_mullion_{k}', x - 0.08, D - 0.22, WZ0, x + 0.08, D, WZ1, M['wood'], r=0.03)
rbox('win_sill', WX0 - 0.1, D - 0.25, WZ0 - 0.12, WX1 + 0.1, D, WZ0, M['wood'], r=0.04)
n = 12
for k in range(n):
    x0 = WX0 - 0.3 + k * (WX1 - WX0 + 0.6) / n
    rbox(f'valance_{k}', x0 + 0.02, D - 0.45, 3.4, x0 + (WX1 - WX0 + 0.6) / n - 0.02, D - 0.38, 4.0,
         green if k % 2 == 0 else M['paper'], r=0.05)

# ---------------------------------------------------------------- sideboard + radio (back left)
SX0, SX1 = 2.6, 6.2
rbox('sideboard', SX0, D - 1.0, 0.2, SX1, D - 0.2, 1.2, paint, r=0.06)
for k in range(3):
    x0 = SX0 + 0.12 + k * (SX1 - SX0 - 0.24) / 3
    rbox(f'sideboard_door_{k}', x0 + 0.05, D - 1.04, 0.35, x0 + (SX1 - SX0 - 0.24) / 3 - 0.05, D - 0.96, 1.05, paint, r=0.04)
    blob(f'sideboard_flower_{k}', x0 + (SX1 - SX0 - 0.24) / 6, D - 1.06, 0.7, 0.25, 0.02, 0.18, M['vermilion'])
for x in (SX0 + 0.15, SX1 - 0.15):
    cyl(f'sideboard_foot_{x}', x, D - 0.6, 0, 0.2, 0.08, M['wood_dark'], verts=10)
RX = 4.3
rbox('radio_case', RX - 0.85, D - 0.85, 1.2, RX + 0.85, D - 0.3, 2.15, M['wood'], r=0.25)
rbox('radio_grille', RX - 0.6, D - 0.88, 1.45, RX + 0.6, D - 0.8, 2.0, grille, r=0.2)
for x in (RX - 0.45, RX + 0.45):
    cyl(f'radio_knob_{x}', x, D - 0.9, 1.3, 1.36, 0.07, M['brass'], verts=12, rot=(math.pi / 2, 0, 0)).location = (x, D - 0.88, 1.3)
rbox('radio_dial', RX - 0.3, D - 0.9, 1.25, RX + 0.3, D - 0.86, 1.38, M['paper_glow'], r=0.02)
blob('sideboard_vase', SX0 + 0.5, D - 0.5, 1.45, 0.22, 0.22, 0.3, M['white'])
for t in range(3):
    rbox(f'sideboard_book_{t}', SX1 - 0.9, D - 0.8, 1.2 + t * 0.12, SX1 - 0.2, D - 0.35, 1.31 + t * 0.12, covers[t], r=0.02)
R.block('rear-display-foot', 0.0, D - 0.95, C, D)

# ---------------------------------------------------------------- dish + knit shelf, fan, racket, crate (back right)
HX0, HX1 = 7.4, 10.4
for z in (0.15, 1.0, 1.85, 2.7):
    rbox(f'hutch_board_{z}', HX0, D - 0.8, z, HX1, D - 0.2, z + 0.08, M['wood'], r=0.03)
for x in (HX0, HX1):
    rbox(f'hutch_side_{x}', x - 0.06, D - 0.8, 0, x + 0.06, D - 0.2, 2.78, M['wood_dark'], r=0.03)
for i in range(3):
    cyl(f'plate_{i}', HX0 + 0.5 + i * 1.0, D - 0.3, 2.2, 2.25, 0.38, M['white'], verts=24,
        rot=(math.pi / 2 - 0.2, 0, 0)).location = (HX0 + 0.5 + i * 1.0, D - 0.35, 2.25)
for i in range(4):
    cyl(f'cup_{i}', HX0 + 0.4 + i * 0.7, D - 0.5, 1.93, 2.13, 0.13, M['celadon'] if i % 2 else M['white'], verts=16)
for i in range(3):
    for t in range(3):
        rbox(f'knit_{i}_{t}', HX0 + 0.15 + i * 0.95, D - 0.75, 0.23 + t * 0.2, HX0 + 0.95 + i * 0.95, D - 0.25,
             0.42 + t * 0.2, knits[(i + t) % len(knits)], r=0.07)
        rbox(f'knit_hi_{i}_{t}', HX0 + 0.15 + i * 0.95, D - 0.75, 1.08 + t * 0.2 if t < 2 else 1.08, HX0 + 0.95 + i * 0.95,
             D - 0.25, 1.27 + t * 0.2 if t < 2 else 1.27, knits[(i + t + 2) % len(knits)], r=0.07)
cyl('fan_stem', 11.0, D - 0.5, 1.2, 2.3, 0.04, M['white'], verts=8)
cyl('fan_base', 11.0, D - 0.5, 1.15, 1.25, 0.25, M['celadon'], verts=16)
torus('fan_cage', 11.0, D - 0.6, 2.6, 0.38, 0.03, M['celadon'])
blob('fan_hub', 11.0, D - 0.65, 2.6, 0.12, 0.08, 0.12, M['celadon'])
rbox('fan_shelf', 10.5, D - 0.9, 0.0, 11.5, D - 0.2, 1.15, M['wood'], r=0.04)
torus('racket_head', 12.1, D - 0.4, 1.9, 0.35, 0.04, M['wood_light'], rot=(math.pi / 2, 0, 0.2))
cyl('racket_handle', 12.1, D - 0.4, 0.1, 1.55, 0.04, M['wood_light'], verts=8)
rbox('crate', 12.4, D - 1.1, 0, 13.4, D - 0.3, 0.6, M['wood_light'], r=0.04)

# ---------------------------------------------------------------- left: record boxes, shelves with cameras + books
for k, (y0, y1, z) in enumerate(((3.2, 5.4, 0.9), (5.7, 7.9, 1.3))):
    rbox(f'record_box_{k}', 0.1, y0, 0, 1.8, y1, z, M['wood'], r=0.05)
    for i in range(7):
        rbox(f'record_{k}_{i}', 0.3 + i * 0.2, y0 + 0.2, z - 0.1, 0.42 + i * 0.2, y1 - 0.2, z + 0.45,
             covers[(i + k) % len(covers)], r=0.02).rotation_euler = (0, -0.25, 0)
rbox('cassette_box', 0.1, 2.0, 0, 1.4, 3.0, 0.6, M['wood'], r=0.04)
for z in (1.8, 2.6, 3.4):
    rbox(f'wall_shelf_{z}', 0.0, 6.2, z, 0.7, D - 0.3, z + 0.08, M['wood'], r=0.03)
for i in range(6):
    rbox(f'book_{i}', 0.1, 6.5 + i * 0.4, 1.88, 0.6, 6.82 + i * 0.4, 2.5, covers[i % len(covers)], r=0.02)
for i in range(3):
    rbox(f'camera_{i}', 0.15, 6.7 + i * 0.9, 2.68, 0.6, 7.3 + i * 0.9, 3.0, M['charcoal'], r=0.05)
    cyl(f'camera_lens_{i}', 0.65, 7.0 + i * 0.9, 2.84, 2.84, 0.1, M['charcoal'], verts=12)
props.plant('left_plant', 0.4, 9.6, z=3.48, size=0.9)
R.block('left-record-boxes', 0.0, 2.0, 1.9, D - 1.0)

# ---------------------------------------------------------------- right: glass cabinet, lamp, counter
GX0, GY0 = C - 1.2, D - 1.9
rbox('cabinet', GX0, GY0, 0, C - 0.05, D - 0.3, 3.4, sage, r=0.06)
rbox('cabinet_glass', GX0 - 0.04, GY0 + 0.1, 0.9, GX0 + 0.02, D - 0.4, 3.2, glass, r=0.02)
for z in (1.6, 2.4):
    rbox(f'cabinet_shelf_{z}', GX0, GY0 + 0.1, z, C - 0.1, D - 0.4, z + 0.05, M['white'], r=0.01)
    for i in range(2):
        blob(f'cabinet_jug_{z}_{i}', GX0 + 0.5, GY0 + 0.4 + i * 0.7, z + 0.25, 0.2, 0.2, 0.25, M['white'])
props.plant('cabinet_plant', GX0 + 0.6, D - 1.0, z=3.4, size=0.9)
KX0, KY0, KY1 = C - 1.5, 3.6, 7.6
rbox('counter', KX0, KY0, 0.15, C - 0.05, KY1, 1.25, M['wood'], r=0.06)
rbox('counter_top', KX0 - 0.1, KY0 - 0.1, 1.25, C, KY1 + 0.1, 1.37, M['wood_light'], r=0.05)
REG = (C - 0.75, 5.2)
rbox('register_base', REG[0] - 0.45, REG[1] - 0.5, 1.37, REG[0] + 0.45, REG[1] + 0.5, 1.6, M['brass'], r=0.06)
rbox('register_body', REG[0] - 0.35, REG[1] - 0.4, 1.6, REG[0] + 0.4, REG[1] + 0.4, 2.15, M['brass'], r=0.1)
blob('bell', KX0 + 0.2, 6.6, 1.47, 0.18, 0.18, 0.14, M['brass'])
cyl('lamp_pole', C - 0.6, 7.2, 1.37, 2.6, 0.04, M['wood_dark'], verts=8)
cyl('lamp_shade', C - 0.6, 7.2, 2.6, 3.1, 0.45, lampshade, verts=24, r_top=0.25)
clay.point_light('lamp_light', (C - 1.0, 7.2, 2.7), 70, color=(1, 0.7, 0.4), radius=0.3)
R.glow(C - 0.6, 7.2, 2.8)
blob('counter_vase', C - 0.6, 4.1, 1.6, 0.22, 0.22, 0.3, M['white'])
R.block('counter-back-and-glass-cabinet', KX0 - 0.1, KY0 - 0.1, C, D)

R.lamp(0.0, 9.2, sgn=1)
R.lamp(0.0, 3.0, sgn=1)
R.lamp(C, 9.0, sgn=-1)
R.lamp(C, 2.4, sgn=-1)

R.front_rail((5.0, 11.0))
R.lights(key=3.4, fill=300, rim=220)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'reuse.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 9]), ('radio', [4, 2]), ('shelves', [9, 1]), ('records', [2, 5]), ('counter', [13, 4]),
                ('lanes-door', [7, 10])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[1]['fixture3d'] = (RX, D - 0.9, 1.7)
R.opening('lanes-door', (5.1, -0.3, 0), (10.9, -0.3, 1.3))
R.hit('radio', RX - 0.85, D - 0.9, 1.2, RX + 0.85, D - 0.3, 2.15)
R.camera(target=[[0.211, 0.565], [0.792, 0.565], [0.985, 0.955], [0.018, 0.955]])
R.finish(spots, spawn=[7, 9])
