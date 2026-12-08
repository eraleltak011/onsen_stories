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

# ---------------------------------------------------------------- dressing: the clutter of a lived-in old office
cork = R.mat('office_cork', '#b98d5e', rough=0.9, bump=1.0, scale=40)
lampshade = R.mat('office_lampshade', '#3f6b4f', rough=0.25, coat=0.7)
enamel_red = R.mat('office_enamel_red', '#b8372c', rough=0.3, coat=0.6)
coir = R.mat('office_coir', '#a77d4c', rough=0.95, bump=1.2, scale=60)
runner = R.mat('office_runner', '#8e4a3a', rough=0.85, bump=0.5, scale=30, sheen=0.4)
runner_edge = R.mat('office_runner_edge', '#d9b27a', rough=0.85, sheen=0.3)
ledger = [R.mat(f'office_ledger_{i}', h, rough=0.5, coat=0.3) for i, h in enumerate(('#2f4b6e', '#7a2f2a', '#3d5c3a', '#c9a45c'))]
# wall mailboxes for the upstairs tenants, between the filing cabinet and the door
for i in range(4):
    for j in range(2):
        x0 = 4.6 + i * 0.47
        z0 = 0.95 + j * 0.42
        rbox(f'mailbox_{i}_{j}', x0, D - 0.3, z0, x0 + 0.44, D - 0.02, z0 + 0.39, X['steel'], r=0.02)
        rbox(f'mailbox_flap_{i}_{j}', x0 + 0.06, D - 0.32, z0 + 0.24, x0 + 0.38, D - 0.29, z0 + 0.31, X['steel_dk'], r=0.01)
        rbox(f'mailbox_tag_{i}_{j}', x0 + 0.12, D - 0.32, z0 + 0.06, x0 + 0.32, D - 0.3, z0 + 0.16, X['card'], r=0.005)
rbox('mailbox_top', 4.55, D - 0.34, 1.79, 6.5, D - 0.02, 1.85, X['steel_dk'], r=0.02)
for k in range(3):                                                # envelopes sticking out
    rbox(f'mail_env_{k}', 4.72 + k * 0.47, D - 0.36, 1.19 + 0.42 * (k % 2), 4.98 + k * 0.47, D - 0.3, 1.27 + 0.42 * (k % 2),
         X['envelope'], r=0.005).rotation_euler = (0, 0.15 * (k - 1), 0)
# wall clock over the door, a calendar, a light switch, conduit
clock = cyl('clock_body', 0, 0, -0.06, 0.06, 0.34, M['wood_dark'], verts=40, rot=(math.pi / 2, 0, 0))
clock.location = (7.8, D - 0.08, 3.62)
face = cyl('clock_face', 0, 0, -0.01, 0.01, 0.28, M['white'], verts=40, rot=(math.pi / 2, 0, 0))
face.location = (7.8, D - 0.15, 3.62)
for k in range(12):
    a = k * math.pi / 6
    blob(f'clock_tick_{k}', 7.8 + 0.23 * math.cos(a), D - 0.165, 3.62 + 0.23 * math.sin(a), 0.03, 0.01, 0.03, M['charcoal'])
for nm, ang, ln in (('h', 1.9, 0.14), ('m', 0.35, 0.21)):
    hand = rbox(f'clock_hand_{nm}', -0.012, -0.005, 0, 0.012, 0.005, ln, M['charcoal'], r=0.004)
    hand.location, hand.rotation_euler = (7.8, D - 0.17, 3.62), (0, ang, 0)
rbox('calendar', 12.1, D - 0.03, 2.2, 12.85, D, 3.25, X['paper'], r=0.008).rotation_euler = (0, -0.03, 0)
rbox('calendar_head', 12.1, D - 0.04, 2.95, 12.85, D - 0.02, 3.25, enamel_red, r=0.006)
for r_ in range(4):
    for c_ in range(5):
        rbox(f'calendar_day_{r_}_{c_}', 12.17 + c_ * 0.13, D - 0.045, 2.3 + r_ * 0.15, 12.25 + c_ * 0.13, D - 0.035, 2.38 + r_ * 0.15,
             M['charcoal'] if (r_ + c_) % 7 else enamel_red, r=0.003)
rbox('switch_plate', 9.15, D - 0.04, 1.3, 9.32, D, 1.55, M['white'], r=0.01)
rbox('switch_toggle', 9.21, D - 0.07, 1.4, 9.26, D - 0.04, 1.47, M['charcoal'], r=0.005)
cyl('conduit_v', 9.24, D - 0.05, 1.55, 4.45, 0.025, X['steel'], verts=8)
c = cyl('conduit_h', 0, 0, -3.6, 3.6, 0.025, X['steel'], verts=8, rot=(0, math.pi / 2, 0))
c.location = (5.65, D - 0.05, 4.45)
# fire extinguisher on its bracket by the door
cyl('extinguisher', 9.65, D - 0.2, 0.18, 0.86, 0.11, enamel_red, verts=20)
blob('extinguisher_top', 9.65, D - 0.2, 0.88, 0.2, 0.2, 0.1, enamel_red)
rbox('extinguisher_valve', 9.61, D - 0.24, 0.9, 9.69, D - 0.16, 1.02, X['chrome'], r=0.015)
rbox('extinguisher_label', 9.56, D - 0.315, 0.38, 9.74, D - 0.3, 0.62, M['white'], r=0.005)
rbox('extinguisher_sign', 9.45, D - 0.03, 1.15, 9.85, D, 1.33, enamel_red, r=0.01)
clay.text('extinguisher_sign_txt', '消火器', 9.65, D - 0.04, 1.2, 0.09, M['white'])
# desk: banker's lamp, ledgers, stamp, abacus, tea
cyl('desklamp_base', KX1 - 0.55, D - 0.45, 1.35, 1.42, 0.13, M['brass'], verts=20)
cyl('desklamp_stem', KX1 - 0.55, D - 0.45, 1.42, 1.78, 0.022, M['brass'], verts=10)
shade = cyl('desklamp_shade', 0, 0, -0.26, 0.26, 0.11, lampshade, verts=24, rot=(0, math.pi / 2, 0))
shade.location = (KX1 - 0.55, D - 0.55, 1.83)
cyl('desklamp_bulb', KX1 - 0.55, D - 0.58, 1.74, 1.77, 0.07, M['lamp'], verts=12)
clay.point_light('desklamp_light', (KX1 - 0.55, D - 0.62, 1.68), 25, color=(1, 0.8, 0.5), radius=0.08)
for k in range(4):
    rbox(f'ledger_{k}', KX0 + 2.15, D - 0.75 + 0.01 * k, 1.35 + k * 0.07, KX0 + 2.6, D - 0.35, 1.415 + k * 0.07, ledger[k],
         r=0.01).rotation_euler = (0, 0, 0.05 * (k - 1.5))
cyl('stamp_handle', KX0 + 0.95, D - 1.0, 1.35, 1.5, 0.035, M['wood_light'], verts=12)
blob('stamp_knob', KX0 + 0.95, D - 1.0, 1.52, 0.08, 0.08, 0.06, M['wood_light'])
cyl('inkpad', KX0 + 0.62, D - 1.0, 1.35, 1.38, 0.09, enamel_red, verts=16)
rbox('abacus_frame', KX0 + 2.75, D - 1.1, 1.35, KX0 + 3.35, D - 0.85, 1.39, M['wood_dark'], r=0.01)
for k in range(9):
    for b in range(3):
        blob(f'abacus_bead_{k}_{b}', KX0 + 2.8 + k * 0.06, D - 1.05 + b * 0.07, 1.4, 0.045, 0.04, 0.035, M['wood_dark'])
cyl('teacup', KX0 + 0.35, D - 0.95, 1.35, 1.45, 0.05, M['celadon'], verts=16, r_top=0.06)
# right wall: cork notice board and coat hooks with a hat and a coat
rbox('notice_board', C - 0.06, 1.5, 1.6, C, 4.6, 3.0, M['wood'], r=0.02)
rbox('notice_cork', C - 0.08, 1.6, 1.7, C - 0.05, 4.5, 2.9, cork, r=0.01)
for k, (y, z, w, h) in enumerate(((1.8, 2.3, 0.6, 0.45), (2.55, 2.45, 0.5, 0.35), (3.25, 2.2, 0.55, 0.55), (2.0, 1.85, 0.7, 0.3),
                                  (3.9, 1.95, 0.4, 0.6), (3.0, 1.8, 0.45, 0.28))):
    rbox(f'notice_{k}', C - 0.1, y, z, C - 0.08, y + w, z + h, X['paper'] if k % 3 else X['memo'], r=0.005).rotation_euler = (0.04 * (k - 2), 0, 0)
    blob(f'notice_pin_{k}', C - 0.11, y + w / 2, z + h - 0.06, 0.04, 0.03, 0.04, (enamel_red, X['navy'], M['brass'])[k % 3])
rbox('coat_rail', C - 0.08, 4.95, 2.55, C, 6.0, 2.65, M['wood_dark'], r=0.02)
for k, y in enumerate((5.15, 5.5, 5.85)):
    cyl(f'coat_hook_{k}', C - 0.15, y, 2.5, 2.62, 0.02, M['brass'], verts=8)
blob('hat_crown', C - 0.28, 5.15, 2.62, 0.36, 0.36, 0.22, X['beige'])
cyl('hat_brim', C - 0.28, 5.15, 2.52, 2.55, 0.28, X['beige'], verts=24)
cyl('hat_band', C - 0.28, 5.15, 2.55, 2.6, 0.185, X['navy'], verts=24)
coat = blob('coat', C - 0.22, 5.65, 1.85, 0.3, 0.62, 1.4, X['navy'])
blob('coat_collar', C - 0.2, 5.65, 2.48, 0.32, 0.5, 0.18, X['navy'])
# left wall: a framed map of the district
rbox('map_frame', 0.0, 0.6, 1.7, 0.08, 2.5, 3.0, M['wood_dark'], r=0.02)
rbox('map_paper', 0.08, 0.7, 1.8, 0.1, 2.4, 2.9, X['paper'], r=0.005)
for k, (y0, y1, z) in enumerate(((0.8, 2.3, 2.3), (1.1, 1.3, 1.85), (0.9, 2.2, 2.65), (1.7, 1.85, 1.9))):
    rbox(f'map_line_{k}', 0.1, y0, z, 0.115, y1, z + (0.03 if k % 2 == 0 else 0.9), (X['navy'], enamel_red, M['green'], X['navy'])[k], r=0.005)
blob('map_river', 0.11, 1.9, 2.5, 0.01, 0.35, 0.9, R.mat('office_map_river', '#7fa8b8', rough=0.5))
# floor: a coir mat inside the front gap and a worn runner to the back door
rbox('entry_mat', 6.0, 0.25, 0.0, 10.0, 1.45, 0.085, coir, r=0.03)
rbox('runner_edge', 7.05, 1.8, 0.0, 8.55, D - 1.05, 0.072, runner_edge, r=0.02)
rbox('runner', 7.15, 1.9, 0.0, 8.45, D - 1.15, 0.08, runner, r=0.02)
for x in (7.35, 8.25):                                           # woven border lines
    rbox(f'runner_line_{x}', x - 0.025, 2.05, 0.08, x + 0.025, D - 1.3, 0.086, runner_edge, r=0.01)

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
R.dust(10.0, 5.0, 0.6, 15.6, 9.8, 3.9, n=44)                           # dust drifting in the window light
R.camera(target=[[0.219, 0.539], [0.811, 0.539], [0.994, 0.965], [0.015, 0.965]])
R.finish(spots, spawn=[7, 9])
