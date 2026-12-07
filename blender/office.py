"""古いビル (office) — clay diorama. The ground floor of an old building on the back lane.

Back: a green steel door with frosted glass, a board of blank name plates, a filing cabinet, and a
desk with a red rotary phone. Left: stairs going up with a rail, an umbrella stand and a bench.
Right: a window with blinds, a plant and an old trunk. A fluorescent tube overhead.

Run:  blender --background --python blender/office.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('office', '古いビル', '', cols=16, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
wall = R.mat('office_wall', '#d8d2b0', rough=0.95, bump=0.6, scale=3.5)
tile_a = R.mat('office_tile_a', '#c9cfb0', rough=0.3, coat=0.6, bump=0.3)
tile_b = R.mat('office_tile_b', '#b3bc98', rough=0.3, coat=0.6, bump=0.3)
steel = R.mat('steel_green', '#7f9a88', rough=0.45, coat=0.4, bump=0.3)
frost = R.mat('frost', '#e8ecde', emit=clay.hexrgb('#f4f0d8'), emit_strength=0.5, bump=0.8, scale=12)
cab = R.mat('cabinet_grey', '#a8a890', rough=0.4, metallic=0.3, bump=0.3)
red = R.mat('phone_red', '#c8402e', rough=0.2, coat=0.9, bump=0.05)
tube = R.mat('tube', '#fffbe8', emit=clay.hexrgb('#fff6d8'), emit_strength=3.0)
blind = R.mat('blind', '#e8d8b0', rough=0.6, bump=0.2)
view = R.mat('view', '#cfe0c8', emit=clay.hexrgb('#e8f0d0'), emit_strength=1.0)
leaf = R.mat('leaf_big', '#7a9a4a', bump=0.4, sss=0.2)

R.floor_tiles(tile_a, tile_b, size=1.0)
R.back_wall(mat=wall, beams=False)
R.side_walls(mat=wall)
R.roof()
rbox('back_skirting', -0.3, D - 0.08, 0, C + 0.3, D, 0.25, M['charcoal'], r=0.03)
rbox('tube_fixture', 5.6, D - 1.2, 4.3, 9.6, D - 0.9, 4.45, M['white'], r=0.05)
cyl('tube', 5.8, D - 1.05, 4.2, 4.2, 0.07, tube, verts=12, rot=(0, math.pi / 2, 0)).scale = (1, 1, 1)
rbox('tube_glow', 5.8, D - 1.12, 4.15, 9.4, D - 0.98, 4.27, tube, r=0.05)
clay.point_light('tube_light', (7.6, D - 2.0, 4.0), 260, color=(1, 0.96, 0.85), radius=1.5)

# ---------------------------------------------------------------- back door + name plates
DX0, DX1 = 6.7, 8.9
rbox('door_frame', DX0 - 0.15, D - 0.18, 0, DX1 + 0.15, D, 3.35, steel, r=0.04)
rbox('door', DX0, D - 0.24, 0.05, DX1, D - 0.12, 3.2, steel, r=0.04)
rbox('door_window', DX0 + 0.5, D - 0.27, 2.1, DX1 - 0.5, D - 0.2, 2.9, frost, r=0.03)
blob('door_knob', DX1 - 0.25, D - 0.3, 1.55, 0.09, 0.09, 0.09, M['brass'])
for i, (x, y, z) in enumerate(((DX0 + 0.3, D - 0.25, 0.6), (DX1 - 0.4, D - 0.25, 1.1), (DX0 + 0.8, D - 0.25, 2.0))):
    blob(f'door_rust_{i}', x, y, z, 0.18, 0.02, 0.12, M['wood'])
rbox('plate_board', 2.6, D - 0.08, 2.4, 5.6, D, 3.9, M['wood'], r=0.04)
for k in range(3):
    rbox(f'name_plate_{k}', 2.8, D - 0.12, 2.55 + k * 0.45, 5.4, D - 0.06, 2.85 + k * 0.45, M['card_a'], r=0.04)
rbox('memo', 11.2, D - 0.04, 2.8, 11.7, D, 3.25, M['card_b'], r=0.01)

# ---------------------------------------------------------------- filing cabinet + boxes
FX0, FX1 = 2.4, 4.3
rbox('filing', FX0, D - 0.95, 0, FX1, D - 0.15, 1.7, cab, r=0.05)
for k in range(2):
    rbox(f'filing_drawer_{k}', FX0 + 0.1, D - 0.99, 0.15 + k * 0.8, FX1 - 0.1, D - 0.92, 0.85 + k * 0.8, cab, r=0.04)
    rbox(f'filing_handle_{k}', (FX0 + FX1) / 2 - 0.25, D - 1.04, 0.6 + k * 0.8, (FX0 + FX1) / 2 + 0.25, D - 0.98, 0.68 + k * 0.8,
         M['brass'], r=0.02)
rbox('box_a', FX0 + 0.05, D - 0.85, 1.7, FX0 + 0.95, D - 0.25, 2.1, M['card_a'], r=0.03)
rbox('box_b', FX0 + 1.05, D - 0.8, 1.7, FX1 - 0.1, D - 0.3, 1.95, M['wood_light'], r=0.03)
R.block('filing-cabinet-front-foot', FX0 - 0.1, D - 1.1, FX1 + 0.1, D)

# ---------------------------------------------------------------- desk + red phone (back right)
KX0, KX1 = 10.1, 13.7
rbox('desk', KX0, D - 1.2, 0.15, KX1, D - 0.2, 1.25, M['wood'], r=0.06)
rbox('desk_top', KX0 - 0.08, D - 1.28, 1.25, KX1 + 0.08, D - 0.15, 1.35, M['wood_light'], r=0.04)
for x in (KX0 + 0.15, KX1 - 0.15):
    cyl(f'desk_foot_{x}', x, D - 0.7, 0, 0.15, 0.08, M['wood_dark'], verts=10)
PH = (12.6, D - 0.75)
rbox('phone_body', PH[0] - 0.4, PH[1] - 0.3, 1.35, PH[0] + 0.4, PH[1] + 0.3, 1.75, red, r=0.14)
cyl('phone_dial', PH[0], PH[1] - 0.32, 1.5, 1.5, 0.2, M['white'], verts=20, rot=(math.pi / 2 - 0.4, 0, 0)).location = (PH[0], PH[1] - 0.28, 1.55)
rbox('phone_handset', PH[0] - 0.5, PH[1] - 0.1, 1.75, PH[0] + 0.5, PH[1] + 0.12, 1.9, red, r=0.08)
for i in range(3):
    rbox(f'papers_{i}', KX0 + 0.5 + i * 0.08, D - 0.95 + i * 0.05, 1.35 + i * 0.01, KX0 + 1.4 + i * 0.08, D - 0.45 + i * 0.05,
         1.37 + i * 0.01, M['white'], r=0.005).rotation_euler = (0, 0, 0.1 * i)
rbox('file_box', KX0 + 0.2, D - 0.7, 1.35, KX0 + 0.8, D - 0.25, 1.95, M['card_a'], r=0.03)
cyl('pen_cup', KX0 + 1.8, D - 0.55, 1.35, 1.6, 0.11, M['white'], verts=14)
R.block('writing-desk-foot', KX0 - 0.1, D - 1.4, KX1 + 0.1, D)

# ---------------------------------------------------------------- trunk, plant, window with blinds (right)
rbox('trunk', C - 1.6, 7.0, 0, C - 0.1, 9.4, 1.0, M['wood'], r=0.12)
rbox('trunk_lid', C - 1.65, 6.95, 1.0, C - 0.05, 9.45, 1.15, M['wood_light'], r=0.08)
for y in (7.4, 9.0):
    rbox(f'trunk_band_{y}', C - 1.67, y - 0.05, 0, C - 0.03, y + 0.05, 1.17, M['brass'], r=0.02)
rbox('plant_table', C - 1.4, D - 1.1, 0, C - 0.4, D - 0.3, 1.1, M['wood'], r=0.04)
blob('plant_pot', C - 0.9, D - 0.7, 1.35, 0.3, 0.3, 0.3, M['white'])
for i in range(7):
    a = i * 0.9
    blob(f'plant_leaf_{i}', C - 0.9 + 0.4 * math.cos(a), D - 0.7 + 0.3 * math.sin(a), 1.9 + 0.2 * (i % 2), 0.4, 0.16, 0.12, leaf,
         rot=(0.4, 0.6 * math.sin(a), a))
R.block('wooden-trunk-foot', C - 1.7, 6.9, C, D)
# window on the right wall
rbox('win_frame', C - 0.12, 3.4, 1.6, C - 0.02, 6.2, 3.7, M['wood'], r=0.03)
rbox('win_view', C - 0.1, 3.55, 1.75, C - 0.06, 6.05, 3.55, view, r=0.01)
for k in range(9):
    rbox(f'blind_{k}', C - 0.2, 3.5, 2.6 + k * 0.11, C - 0.12, 6.1, 2.66 + k * 0.11, blind, r=0.01)
clay.point_light('win_sun', (C - 1.2, 4.8, 2.6), 200, color=(1, 0.88, 0.6), radius=1.0)

# ---------------------------------------------------------------- stairs (left), umbrella stand, bench
for k in range(9):
    z = 0.42 * (k + 1)
    y0 = 3.8 + k * 0.62
    rbox(f'stair_{k}', 0.0, y0, 0, 1.6, y0 + 0.64, z, wall if k % 2 else M['plaster'], r=0.03)
    rbox(f'stair_nose_{k}', 0.0, y0 - 0.02, z - 0.06, 1.6, y0 + 0.1, z + 0.02, M['wood'], r=0.02)
for k in range(10):
    y = 3.9 + k * 0.62
    cyl(f'rail_post_{k}', 1.62, y, 0.42 * (k + 1), 0.42 * (k + 1) + 1.0, 0.03, steel, verts=8)
for k in range(9):                                            # handrail, one sloped piece per tread
    y = 3.9 + k * 0.62
    rbox(f'rail_{k}', 1.58, y, 0.42 * (k + 1) + 0.95, 1.66, y + 0.66, 0.42 * (k + 1) + 1.05, steel, r=0.02)
cyl('umbrella_stand', 2.4, 3.2, 0, 0.75, 0.22, M['stone'], verts=16)
for i, (dx, mat) in enumerate(((-0.05, M['indigo']), (0.08, M['white']))):
    cyl(f'umbrella_{i}', 2.4 + dx, 3.2, 0.5, 1.6, 0.06, mat, verts=8)
props.bench('stair_bench', 3.3, 3.9, length=1.2)
R.block('stair-and-umbrella-stand', 0.0, 2.9, 1.9, D - 0.2)

R.lamp(0.0, 2.2, sgn=1)

R.front_rail((5.0, 11.0))
rbox('threshold', 5.1, -0.55, -0.05, 10.9, -0.1, 0.06, steel, r=0.02)
R.lights(key=3.0, fill=280, rim=200)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'office.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 9]), ('phone', [13, 3]), ('directory', [3, 2]), ('desk', [10, 3]), ('back-door', [7, 2]),
                ('lanes-door', [7, 10])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[1]['fixture3d'] = (PH[0], PH[1] - 0.3, 1.7)
R.opening('lanes-door', (5.1, -0.3, 0), (10.9, -0.3, 1.3))
R.hit('phone', PH[0] - 0.55, PH[1] - 0.35, 1.35, PH[0] + 0.55, PH[1] + 0.3, 1.95)
R.camera(target=[[0.219, 0.539], [0.811, 0.539], [0.994, 0.965], [0.015, 0.965]])
R.finish(spots, spawn=[7, 9])
