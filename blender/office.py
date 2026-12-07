"""古いビル (office) — clay diorama. The ground floor of an old building on the back lane.

Back: a green steel door with wired frosted glass and rust, a riveted board of blank name plates, a steel
filing cabinet with boxes, a panelled desk with a letter tray, pen cup, papers and a red rotary phone,
a side cabinet with a tired potted plant, a yellow memo. Overhead: exposed joists and a fluorescent tube.
Left: a stair with a plaster stringer, green balusters and rail, an umbrella stand and a bench.
Right: a window with a half-drawn blind onto fields, sun slanting across the floor, a steamer trunk.

Run:  blender --background --python blender/office.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import market_parts as mp  # noqa: E402
import office_parts as op  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from mathutils import Vector  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('office', '古いビル', '', cols=16, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
X = op.mats(R)
bpy = clay.bpy
wall = R.mat('office_wall', '#d8d4b2', rough=0.95, bump=0.7, scale=3.5)
stain = R.mat('office_stain', '#cbc5a2', rough=0.95, bump=0.7, scale=3.5)
tile_a = R.mat('office_tile_a', '#c9cfb0', rough=0.3, coat=0.6, bump=0.3)
tile_b = R.mat('office_tile_b', '#bac3a2', rough=0.3, coat=0.6, bump=0.3)
grout = R.mat('office_grout', '#9a9a80', bump=0.1)

R.floor_tiles(tile_a, tile_b, size=1.0, grout=grout)
R.back_wall(mat=wall, beams=False)
R.side_walls(mat=wall)
R.roof()

# right wall: cut a window opening (rebuild the wall around it)
WY0, WY1, WZ0, WZ1 = 6.0, 9.3, 1.75, 3.9
bpy.data.objects.remove(bpy.data.objects['r_wall'], do_unlink=True)
for k, (a, b, c, d) in enumerate(((-0.15, WY0, 0, R.wall_h), (WY1, D + 0.3, 0, R.wall_h), (WY0, WY1, 0, WZ0), (WY0, WY1, WZ1, R.wall_h))):
    rbox(f'r_wall_{k}', C, a, c, C + 0.3, b, d, wall, r=0.04)
rbox('rwin_sill', C - 0.22, WY0 - 0.15, WZ0 - 0.1, C + 0.1, WY1 + 0.15, WZ0 + 0.02, M['wood'], r=0.03)
rbox('rwin_head', C - 0.14, WY0 - 0.12, WZ1 - 0.02, C + 0.05, WY1 + 0.12, WZ1 + 0.12, M['wood'], r=0.03)
for yy in (WY0 - 0.12, WY1, (WY0 + WY1) / 2 - 0.06):
    rbox(f'rwin_jamb_{yy:.1f}', C - 0.14, yy, WZ0, C + 0.05, yy + 0.12, WZ1, M['wood'], r=0.03)
rbox('rwin_rail', C - 0.12, WY0, (WZ0 + WZ1) / 2 - 0.04, C + 0.02, WY1, (WZ0 + WZ1) / 2 + 0.04, M['wood'], r=0.02)
g = rbox('rwin_glass', C + 0.0, WY0, WZ0, C + 0.02, WY1, WZ1, clay.glass(), r=0.005)
g.visible_shadow = False
op.blind(R, 'blind', C - 0.16, WY0 + 0.05, WY1 - 0.05, WZ0 + 0.9, WZ1 - 0.02, slats=12, sgn=-1)
# the fields outside the window
rbox('view_ground', C + 0.3, WY0 - 2, -0.3, C + 3.5, D + 6, 0.0, X['field'], r=0.02)
rbox('view_sky', C + 2.6, WY0 - 2, 0.0, C + 2.8, D + 6, 2.8, X['sky'], r=0.02)
for i in range(5):
    blob(f'view_hill_{i}', C + 2.4, WY0 + i * 2.3, 0.4, 0.5, 3.4, 1.6 + 0.5 * (i % 2), X['hill'])
for i in range(6):
    blob(f'view_tree_{i}', C + 1.2 + 0.3 * (i % 2), WY0 + 2.6 + i * 1.3, 0.6 + 0.2 * (i % 3), 0.7, 0.8, 1.1, X['tree'])
rbox('view_house', C + 1.5, 12.0, 0.0, C + 2.1, 13.6, 0.9, R.mat('view_house', '#efe0c0', rough=0.9), r=0.03)
for s in (-1, 1):
    rf = rbox(f'view_roof_{s}', -0.4, -0.95, -0.05, 0.4, 0.95, 0.05, R.mat('view_roof', '#5e6470', rough=0.5), r=0.03)
    rf.location, rf.rotation_euler = (C + 1.8 + s * 0.22, 12.8, 1.08), (0, -s * 0.6, 0)
clay.area_light('view_day', (C + 1.5, 11.0, 5.0), (0, 0, 0), 5, 900, color=(1, 0.93, 0.8))
# late sun slanting in through the blind onto the floor
ld = bpy.data.lights.new('window_sun', 'SPOT')
ld.energy, ld.color, ld.spot_size, ld.spot_blend, ld.shadow_soft_size = 9000, (1, 0.8, 0.5), math.radians(50), 0.25, 0.05
sun = bpy.data.objects.new('window_sun', ld)
bpy.context.scene.collection.objects.link(sun)
sun.location = (C + 4.5, 7.2, 5.6)
sun.rotation_euler = (Vector((11.5, 6.0, 0.0)) - Vector(sun.location)).to_track_quat('-Z', 'Y').to_euler()

# skirting, stains, joists and the fluorescent tube
rbox('back_skirting', -0.3, D - 0.08, 0, C + 0.3, D, 0.25, X['skirting'], r=0.03)
for side, x0 in (('l', 0.0), ('r', C - 0.06)):
    rbox(f'{side}_skirting', x0, -0.1, 0, x0 + 0.06, D, 0.25, X['skirting'], r=0.02)
for i, (x, z, w, h) in enumerate(((1.4, 0.7, 1.0, 0.5), (9.6, 0.6, 1.2, 0.5), (5.9, 0.5, 0.8, 0.4))):
    for t in range(3):
        blob(f'stain_{i}_{t}', x + (t - 1) * w * 0.3, D - 0.005, z + 0.1 * (t % 2), w * 0.5, 0.02, h * (0.6 + 0.2 * t), stain)
rbox('ceiling_strip', -0.1, D - 1.7, 4.95, C + 0.1, D, 5.05, wall, r=0.02)
rbox('ceiling_beam', -0.1, D - 1.75, 4.6, C + 0.1, D - 1.5, 4.95, M['wood'], r=0.04)
for k in range(7):
    x = 0.6 + k * (C - 1.2) / 6
    rbox(f'joist_{k}', x - 0.14, D - 1.5, 4.68, x + 0.14, D, 4.95, M['wood'], r=0.04)
op.fluorescent(R, 'tube', 5.8, 9.6, D - 1.62, 4.15, hang=0.42)
R.glow(7.7, D - 1.62, 4.1)

# ---------------------------------------------------------------- back door + name plates + memo
DX0, DX1 = 6.7, 8.9
op.steel_door(R, 'door', DX0, DX1, D, h=3.2)
op.name_board(R, 'plates', 2.5, 5.7, D, 2.35, 3.95, k=3)
rbox('memo', 11.3, D - 0.03, 2.75, 11.8, D, 3.22, X['memo'], r=0.01).rotation_euler = (0, 0.06, 0)
blob('memo_pin', 11.55, D - 0.04, 3.15, 0.05, 0.02, 0.05, X['red'])

# ---------------------------------------------------------------- filing cabinet + boxes
FX0, FX1 = 2.4, 4.3
op.filing_cabinet(R, 'filing', FX0, D - 0.95, FX1, D - 0.15, h=1.7)
op.card_box(R, 'box_a', FX0 + 0.08, D - 0.85, FX0 + 1.0, D - 0.25, 1.7, 0.42)
op.card_box(R, 'box_b', FX0 + 1.12, D - 0.78, FX1 - 0.12, D - 0.32, 1.7, 0.26, mat=X['redbox'], lid=X['redbox'])
R.block('filing-cabinet-front-foot', FX0 - 0.1, D - 1.1, FX1 + 0.1, D)

# ---------------------------------------------------------------- desk + red phone + side cabinet with plant
KX0, KX1 = 10.1, 13.7
for x in (KX0 + 0.2, KX1 - 0.2):
    for y in (D - 1.05, D - 0.35):
        blob(f'desk_foot_{x:.1f}_{y:.1f}', x, y, 0.09, 0.22, 0.22, 0.2, M['wood_dark'])
rbox('desk', KX0, D - 1.2, 0.16, KX1, D - 0.2, 1.25, M['wood'], r=0.05)
rbox('desk_plinth', KX0 + 0.03, D - 1.23, 0.16, KX1 - 0.03, D - 0.2, 0.3, M['wood_dark'], r=0.03)
for k, (a, b) in enumerate(((KX0 + 0.15, (KX0 + KX1) / 2 - 0.05), ((KX0 + KX1) / 2 + 0.05, KX1 - 0.15))):
    rbox(f'desk_panel_{k}', a, D - 1.24, 0.38, b, D - 1.2, 1.15, M['wood_dark'], r=0.03)
    rbox(f'desk_panel_in_{k}', a + 0.1, D - 1.27, 0.48, b - 0.1, D - 1.23, 1.05, M['wood'], r=0.03)
rbox('desk_top', KX0 - 0.1, D - 1.32, 1.25, KX1 + 0.1, D - 0.12, 1.35, M['wood_light'], r=0.04)
for t in range(4):
    blob(f'desk_wear_{t}', KX0 + 0.5 + t * 0.9, D - 1.25, 0.6 + 0.15 * (t % 2), 0.4, 0.01, 0.18, X['rust_lt'])
PH = (12.6, D - 0.75)
op.rotary_phone(R, 'phone', PH[0], PH[1], 1.35, s=1.05, turn=-0.15)
op.letter_tray(R, 'tray', KX0 + 0.55, D - 0.55, 1.35)
op.pen_cup(R, 'pencup', KX0 + 1.3, D - 0.45, 1.35)
op.papers(R, 'papers', KX0 + 1.55, D - 0.95, 1.35, k=4)
rbox('side_cab', 13.85, D - 0.95, 0.0, 14.75, D - 0.2, 1.2, M['wood'], r=0.04)
rbox('side_cab_top', 13.8, D - 1.0, 1.2, 14.8, D - 0.15, 1.28, M['wood_light'], r=0.03)
rbox('side_cab_drawer', 13.95, D - 0.99, 0.75, 14.65, D - 0.95, 1.1, M['wood_dark'], r=0.02)
blob('side_cab_knob', 14.3, D - 1.02, 0.93, 0.06, 0.05, 0.06, M['brass'])
op.droop_plant(R, 'plant', 14.3, D - 0.58, 1.28, s=1.3)
R.block('writing-desk-foot', KX0 - 0.1, D - 1.4, KX1 + 0.1, D)

# ---------------------------------------------------------------- steamer trunk under the window
op.trunk(R, 'trunk', C - 1.55, 6.95, C - 0.12, 9.35, h=1.1)
R.block('wooden-trunk-foot', C - 1.7, 6.9, C, D)

# ---------------------------------------------------------------- stairs (left), umbrella stand, bench
RISE, RUN, SY0, N = 0.42, 0.62, 3.8, 9
for k in range(N):
    z = RISE * (k + 1)
    y0 = SY0 + k * RUN
    rbox(f'stair_{k}', 0.0, y0, 0, 1.6, y0 + RUN + 0.02, z - 0.06, wall, r=0.03)
    rbox(f'stair_tread_{k}', 0.02, y0 - 0.04, z - 0.08, 1.6, y0 + RUN + 0.02, z + 0.02, X['tread'], r=0.03, wobble=0.004)
    rbox(f'stringer_{k}', 1.6, y0, 0, 1.8, y0 + RUN + 0.02, z + 0.18, wall, r=0.03)
    for t in range(2):                                              # balusters
        yb = y0 + 0.15 + t * 0.31
        cyl(f'baluster_{k}_{t}', 1.7, yb, z + 0.18, z + 0.18 + 1.0 + (yb - y0) * RISE / RUN, 0.025, X['steel'], verts=8)
L = math.hypot(RUN * N, RISE * N)
ang = math.atan2(RISE, RUN)
rail = rbox('handrail', 1.63, -L / 2, -0.05, 1.77, L / 2, 0.05, X['steel'], r=0.04)
rail.location, rail.rotation_euler = (1.7, SY0 + RUN * N / 2, RISE * N / 2 + 1.25), (ang, 0, 0)
cap = rbox('stringer_cap', 1.58, -L / 2, -0.06, 1.82, L / 2, 0.06, wall, r=0.04)
cap.location, cap.rotation_euler = (1.7, SY0 + RUN * N / 2, RISE * N / 2 + 0.12), (ang, 0, 0)
rbox('newel', 1.58, SY0 - 0.12, 0, 1.82, SY0 + 0.12, 1.55, X['steel'], r=0.05)
blob('newel_cap', 1.7, SY0, 1.6, 0.2, 0.2, 0.14, X['steel'])
op.umbrella_stand(R, 'umbrella_stand', 1.45, 3.25)
props.bench('stair_bench', 3.3, 3.9, length=1.2)
R.block('stair-and-umbrella-stand', 0.0, 2.9, 1.9, D - 0.2)

rbox('ranma_frame', 0.0, 0.6, 3.95, 0.12, 3.5, 4.65, M['wood'], r=0.03)
rbox('ranma_back', 0.0, 0.7, 4.02, 0.05, 3.4, 4.58, M['paper_glow'], r=0.01)
for k in range(9):
    rbox(f'ranma_bar_{k}', 0.06, 0.8 + k * 0.3, 4.0, 0.14, 0.86 + k * 0.3, 4.6, M['wood_dark'], r=0.01)
mp.wall_lantern(R, 'lantern_0', 0.0, 2.2, 3.4, sgn=1)

R.front_rail((5.0, 11.0))
rbox('threshold', 5.1, -0.55, -0.05, 10.9, -0.1, 0.06, X['steel'], r=0.02)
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
