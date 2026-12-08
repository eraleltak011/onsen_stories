"""駅 (station) — clay diorama. A small station concourse on a spring evening.

Back: green ticket gates in front of a platform railing, a departures board hanging over them,
cherry trees and roofs beyond. Left: a bento kiosk with a little tiled roof, noren and lanterns.
Right: the escalator to the station-front mall, then a tall window over the bus road with a long
bench and a hydrangea pot. A yellow tactile path runs from the bus door to the gates.

Run:  blender --background --python blender/station.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import modern  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('station', '駅', '', cols=21, rows=15, wall_h=5.6)
M, P, C, D = R.M, R.P, R.cols, R.rows
mm = modern.mats(R)
sky = R.mat('sky', '#f6dcc0', emit=clay.hexrgb('#ffe2c0'), emit_strength=1.2)
gate = R.mat('gate_green', '#8fc0a8', rough=0.3, coat=0.7, bump=0.1)
tactile = R.mat('tactile', '#f0c040', rough=0.5, bump=0.8, scale=60)
board = R.mat('board', '#2e2a2a', rough=0.4, bump=0.1)
dots = R.mat('board_dots', '#ffb040', emit=clay.hexrgb('#ffa030'), emit_strength=3.0)
noren = R.mat('noren', '#7fa08a', rough=0.9, bump=0.4, scale=20, sheen=0.5)
lantern = R.mat('lantern', '#fff0d0', emit=clay.hexrgb('#ffe0a0'), emit_strength=2.4, sss=0.4)
view = R.mat('view', '#c8e0d0', emit=clay.hexrgb('#e0f0e0'), emit_strength=1.0)
hydr = R.mat('hydrangea', '#8f8fd8', bump=0.5, scale=20)
bento = R.mat('bento', '#c8783a', rough=0.5, coat=0.4, bump=0.3)

R.floor_tiles(mm['terrazzo'], mm['stone_wall'], size=1.5)
PX0, PX1 = 5.6, 13.4                                          # platform opening in the back wall
R.back_wall(mat=mm['stone_wall'], beams=False, gaps=[(PX0, PX1, 0.0, 3.4), (14.0, 16.0, 0.0, 3.4)])
R.side_walls(mat=mm['stone_wall'], posts=False)
R.roof()
modern.ceiling_cove(R, mm, -0.3, C + 0.3, 0.0, D, 5.0)
for x in (PX0, PX1):
    rbox(f'gate_pillar_{x}', x - 0.35, D - 0.35, 0, x + 0.35, D + 0.3, 5.0, mm['stone_wall'], r=0.05)
    rbox(f'gate_pillar_skirt_{x}', x - 0.38, D - 0.38, 0, x + 0.38, D + 0.33, 1.1, mm['sage_panel'], r=0.05)

# ---------------------------------------------------------------- platform beyond the gates
rbox('platform', PX0 - 2, D, -0.1, PX1 + 2, D + 3.2, 0.06, mm['terrazzo'], r=0.02)
rbox('platform_edge', PX0 - 2, D + 3.0, 0.0, PX1 + 2, D + 3.25, 0.08, tactile, r=0.01)
rbox('platform_rail', PX0 - 2, D + 3.3, 0.06, PX1 + 2, D + 3.4, 1.2, M['wood'], r=0.03)
for i in range(18):
    cyl(f'platform_baluster_{i}', PX0 - 1.6 + i * 0.6, D + 3.35, 0.06, 1.2, 0.04, M['wood'], verts=6)
rbox('platform_roof', PX0 - 2, D + 0.5, 3.0, PX1 + 2, D + 3.2, 3.15, M['roof'], r=0.05)
for x in (PX0 + 0.8, (PX0 + PX1) / 2, PX1 - 0.8):
    cyl(f'platform_post_{x}', x, D + 2.6, 0.06, 3.0, 0.08, M['wood'], verts=8)
rbox('far_sky', PX0 - 6, D + 9.0, -1.0, PX1 + 6, D + 9.1, 3.2, sky, r=0.02)
for i in range(6):
    x = PX0 - 0.8 + i * 1.8
    cyl(f'far_trunk_{i}', x, D + 6.5, -0.5, 0.9, 0.09, M['wood_dark'], verts=8)
    for k in range(6):
        blob(f'far_bloom_{i}_{k}', x + 0.35 * ((k % 3) - 1), D + 6.5, 1.1 + 0.3 * (k // 3), 0.55, 0.4, 0.4,
             M['pink'] if k % 2 else M['blossom_white'])
for i in range(3):
    x = PX0 + 1 + i * 2.6
    rbox(f'far_house_{i}', x - 0.9, D + 7.5, -0.5, x + 0.9, D + 8.2, 1.0, M['plaster'], r=0.04)
    rbox(f'far_house_roof_{i}', x - 1.1, D + 7.4, 1.0, x + 1.1, D + 8.3, 1.4, M['roof'], r=0.08)
clay.point_light('platform_sun', ((PX0 + PX1) / 2, D + 4.0, 4.0), 800, color=(1, 0.88, 0.7), radius=3.0)

# ---------------------------------------------------------------- ticket gates + departures board
for i, x in enumerate((7.4, 8.8, 10.2, 11.6)):
    rbox(f'gate_{i}', x - 0.2, D - 1.0, 0.06, x + 0.2, D - 0.1, 1.2, gate, r=0.12)
    rbox(f'gate_top_{i}', x - 0.22, D - 1.0, 1.15, x + 0.22, D - 0.1, 1.25, M['white'], r=0.04)
    blob(f'gate_reader_{i}', x, D - 0.8, 1.28, 0.25, 0.25, 0.06, dots)
for i, x in enumerate((8.1, 9.5, 10.9)):
    rbox(f'gate_flap_{i}', x - 0.5, D - 0.6, 0.6, x + 0.5, D - 0.5, 0.95, gate, r=0.05)
R.block('ticket-gate-line', 6.2, D - 1.0, 12.8, D)
BX = 9.5
for x in (BX - 1.2, BX + 1.2):
    cyl(f'board_hanger_{x}', x, D - 1.6, 3.9, 5.2, 0.03, M['charcoal'], verts=6)
rbox('departures_board', BX - 1.8, D - 1.75, 3.0, BX + 1.8, D - 1.45, 3.9, board, r=0.06)
for row in range(2):
    for i in range(12):
        x = BX - 1.55 + i * 0.28
        if i in (4, 8):
            continue
        rbox(f'board_dot_{row}_{i}', x - 0.08, D - 1.78, 3.25 + row * 0.35, x + 0.08, D - 1.74, 3.4 + row * 0.35, dots, r=0.01)
clay.point_light('board_glow', (BX, D - 2.2, 3.3), 60, color=(1, 0.7, 0.35), radius=0.5)

# tactile path from the bus door to the gates
for k in range(int(D) - 1):
    rbox(f'tactile_{k}', 9.2, k + 0.05, 0.06, 9.8, k + 0.95, 0.09, tactile, r=0.02)
rbox('tactile_cross', 7.2, D - 1.6, 0.06, 11.8, D - 1.1, 0.09, tactile, r=0.02)

# ---------------------------------------------------------------- bento kiosk (left)
KX1, KY0 = 4.0, D - 6.0
rbox('kiosk_counter', 0.0, KY0, 0.06, KX1, KY0 + 1.2, 1.2, mm['sage_panel'], r=0.06)
rbox('kiosk_counter_top', -0.05, KY0 - 0.1, 1.2, KX1 + 0.1, KY0 + 1.25, 1.32, M['wood_light'], r=0.04)
for i in range(4):
    for j in range(2):
        x, y = 0.6 + i * 0.9, KY0 + 0.3 + j * 0.55
        rbox(f'bento_{i}_{j}', x - 0.32, y - 0.2, 1.32, x + 0.32, y + 0.2, 1.5, bento, r=0.04)
        rbox(f'bento_lid_{i}_{j}', x - 0.3, y - 0.18, 1.5, x + 0.3, y + 0.18, 1.54, M['white'], r=0.02)
for y in (KY0 + 0.1, D - 0.4):
    cyl(f'kiosk_post_{y}', KX1 + 0.6 if y < D - 1 else KX1 + 0.6, y, 0.06, 3.6, 0.1, M['wood'], verts=10)
rbox('kiosk_side', KX1 + 0.5, KY0 + 1.3, 0.06, KX1 + 0.7, D, 2.6, M['wood'], r=0.03)
rbox('kiosk_roof', -0.2, KY0 - 0.5, 3.6, KX1 + 1.0, D, 3.75, M['roof'], r=0.06).rotation_euler = (-0.12, 0, 0)
rbox('kiosk_beam', -0.1, KY0 - 0.2, 3.3, KX1 + 0.8, KY0 + 0.05, 3.55, M['wood'], r=0.03)
for i in range(6):
    x0 = 0.1 + i * (KX1 + 0.4) / 6
    rbox(f'kiosk_noren_{i}', x0 + 0.03, KY0 - 0.15, 2.6, x0 + (KX1 + 0.4) / 6 - 0.03, KY0 - 0.1, 3.3,
         noren if i % 2 == 0 else M['paper'], r=0.03)
for x in (1.2, 3.2):
    blob(f'kiosk_lantern_{x}', x, KY0 + 0.3, 2.9, 0.4, 0.4, 0.32, lantern)
clay.point_light('kiosk_light', (2.0, KY0 + 0.5, 2.6), 120, color=(1, 0.8, 0.55), radius=0.6)
for k in range(3):
    rbox(f'kiosk_shelf_{k}', 0.1, D - 1.0, 0.9 + k * 0.7, KX1, D - 0.3, 0.96 + k * 0.7, M['wood_light'], r=0.02)
    for i in range(5):
        rbox(f'kiosk_stock_{k}_{i}', 0.3 + i * 0.75, D - 0.85, 0.96 + k * 0.7, 0.8 + i * 0.75, D - 0.45, 1.2 + k * 0.7,
             bento if (i + k) % 2 else M['card_a'], r=0.03)
modern.flowers('kiosk_flowers', R, KX1 - 0.3, KY0 + 0.7, 1.32, size=0.9)
props.plant('kiosk_plant', 0.8, D - 6.6, size=1.2)
R.block('bento-counter', 0.0, D - 4.0, 5.0, D)
R.block('bento-counter-front', 0.0, D - 6.0, 4.0, D - 4.0)
R.block('bento-planter', 0.0, D - 7.0, 2.0, D - 6.0)

# ---------------------------------------------------------------- escalator to the mall (back right)
modern.escalator('escalator', R, mm, 14.1, 15.9, D - 1.0, D + 2.2, 2.6)
rbox('escalator_well', 14.0, D + 2.6, 0, 16.0, D + 2.7, 3.4, M['charcoal'], r=0.02)
R.block('escalator-foot', 14.0, D - 1.0, 16.0, D)

# ---------------------------------------------------------------- tall window, bench, planters (right)
WY0, WY1 = D - 9.5, D - 0.5
rbox('window_frame', C - 0.14, WY0, 0.8, C - 0.02, WY1, 4.6, M['wood'], r=0.03)
rbox('window_view', C - 0.1, WY0 + 0.15, 0.95, C - 0.06, WY1 - 0.15, 4.45, view, r=0.01)
for k in range(1, 5):
    rbox(f'window_mullion_{k}', C - 0.16, WY0 + k * (WY1 - WY0) / 5 - 0.05, 0.8, C - 0.04,
         WY0 + k * (WY1 - WY0) / 5 + 0.05, 4.6, M['wood'], r=0.02)
rbox('window_transom', C - 0.16, WY0, 3.3, C - 0.04, WY1, 3.4, M['wood'], r=0.02)
for i in range(4):
    blob(f'window_tree_{i}', C - 0.08, WY0 + 1.0 + i * 2.2, 1.8, 0.02, 0.9, 0.7, M['pink'] if i % 2 else M['moss'])
clay.point_light('window_sun', (C - 1.6, (WY0 + WY1) / 2, 3.0), 500, color=(1, 0.9, 0.75), radius=2.5)
rbox('sage_dado', C - 0.08, 0.0, 0.0, C, D, 0.8, mm['sage_panel'], r=0.02)
BXR = C - 1.3
rbox('bench_seat', BXR - 0.5, D - 6.8, 0.75, BXR + 0.5, D - 3.4, 0.9, M['wood_light'], r=0.04)
rbox('bench_back', BXR + 0.4, D - 6.8, 0.9, BXR + 0.52, D - 3.4, 1.6, M['wood_light'], r=0.03)
for y in (D - 6.5, D - 3.7):
    rbox(f'bench_leg_{y}', BXR - 0.4, y - 0.08, 0.06, BXR + 0.4, y + 0.08, 0.75, M['charcoal'], r=0.02)
for i in range(9):
    blob(f'hydrangea_{i}', C - 0.9 + 0.25 * ((i % 3) - 1), D - 7.5 + 0.2 * (i // 3), 1.0 + 0.12 * (i % 2), 0.35, 0.35, 0.3,
         hydr if i % 2 else M['blossom_white'])
cyl('hydrangea_pot', C - 0.9, D - 7.4, 0.06, 0.85, 0.42, M['white'], verts=16, r_top=0.34)
props.plant('corner_plant', 20.3, D - 0.9, size=1.3)
# ticket machines under a route map on the back wall
screen = R.mat('ticket_screen', '#bfe0f0', emit=clay.hexrgb('#a8d8f0'), emit_strength=1.6)
for k in range(3):
    x0 = 16.4 + k * 1.15
    rbox(f'ticket_machine_{k}', x0, D - 0.75, 0.06, x0 + 1.0, D - 0.08, 1.9, mm['steel'], r=0.06)
    rbox(f'ticket_machine_face_{k}', x0 + 0.08, D - 0.79, 0.95, x0 + 0.92, D - 0.74, 1.75, gate, r=0.03)
    rbox(f'ticket_screen_{k}', x0 + 0.2, D - 0.82, 1.15, x0 + 0.8, D - 0.78, 1.6, screen, r=0.02)
    rbox(f'ticket_slot_{k}', x0 + 0.3, D - 0.8, 0.7, x0 + 0.7, D - 0.74, 0.78, M['charcoal'], r=0.01)
    rbox(f'ticket_tray_{k}', x0 + 0.25, D - 0.85, 0.35, x0 + 0.75, D - 0.74, 0.45, M['charcoal'], r=0.02)
rbox('route_map_frame', 16.3, D - 0.1, 2.3, 19.9, D - 0.04, 3.9, M['wood'], r=0.03)
rbox('route_map', 16.4, D - 0.12, 2.4, 19.8, D - 0.09, 3.8, R.mat('route_paper', '#f6f0e2', emit=clay.hexrgb('#fff4e0'), emit_strength=0.5), r=0.01)
for k, (z, mat) in enumerate(((3.4, M['vermilion']), (3.0, gate), (2.7, R.mat('line_blue', '#4f7aa8')))):
    rbox(f'route_line_{k}', 16.6, D - 0.16, z - 0.03, 19.6, D - 0.11, z + 0.09, mat, r=0.015)
    for i in range(6):
        cyl(f'route_stop_{k}_{i}', 0, 0, 0, 0.04, 0.09, M['white'], verts=12,
            rot=(math.pi / 2, 0, 0)).location = (16.8 + i * 0.55, D - 0.15, z + 0.03)
clay.text('route_title', '路線図', 18.1, D - 0.14, 3.62, 0.16, M['wood_dark'])
R.block('window-bench', 16.0, D - 5.0, C, D)
R.block('window-bench-front', 18.0, D - 7.0, C, D - 5.0)
R.block('window-planter', 19.0, D - 8.0, C, D - 7.0)

# ---------------------------------------------------------------- front: only the centre of the near floor is open
R.front_rail((7.0, 14.0), wood=mm['steel'], plaster=mm['stone_wall'], moss=False)
R.block('front-wall-left', 0.0, 0.0, 7.0, 6.0)
R.block('front-wall-right', 14.0, 0.0, C, 6.0)
for x0, x1 in ((0.0, 7.0), (14.0, C)):
    rbox(f'front_planter_{x0}', x0 + 0.2, 5.3, 0.06, x1 - 0.2, 5.9, 0.7, mm['sage_panel'], r=0.06)
    for i in range(int((x1 - x0) / 0.8)):
        blob(f'front_planter_{x0}_{i}', x0 + 0.6 + i * 0.8, 5.6, 0.85, 0.55, 0.4, 0.35, M['moss'])

# station clock hanging over the gates
cyl('clock_rod', BX + 3.2, D - 1.2, 4.2, 5.0, 0.02, M['charcoal'], verts=6)
cyl('clock_face', 0, 0, 0, 0.08, 0.42, M['white'], verts=32, rot=(math.pi / 2, 0, 0)).location = (BX + 3.2, D - 1.16, 3.8)
torus_ = clay.torus if hasattr(clay, 'torus') else None
if torus_:
    torus_('clock_rim', BX + 3.2, D - 1.22, 3.8, 0.43, 0.05, mm['gold'])
for k, (ln, ang) in enumerate(((0.25, 0.5), (0.36, 2.3))):
    hand = rbox(f'clock_hand_{k}', -0.015, -0.01, 0.0, 0.015, 0.01, ln, M['charcoal'], r=0.004)
    hand.location, hand.rotation_euler = (BX + 3.2, D - 1.25, 3.8), (0, ang, 0)

# closed-off front corners: low things only
for k, (x, col) in enumerate(((1.2, M['vermilion']), (1.9, R.mat('case_blue', '#4f7aa8', rough=0.35, coat=0.5)), (2.5, M['wood_light']))):
    rbox(f'suitcase_{k}', x - 0.28, 3.6, 0.1, x + 0.28, 3.95, 0.95 - 0.12 * k, col, r=0.07)
    rbox(f'suitcase_handle_{k}', x - 0.12, 3.74, 0.95 - 0.12 * k, x + 0.12, 3.8, 1.02 - 0.12 * k, M['charcoal'], r=0.02)
    for wx in (-0.2, 0.2):
        cyl(f'suitcase_wheel_{k}_{wx}', x + wx, 3.8, 0.06, 0.1, 0.05, M['charcoal'], verts=8)
cyl('umbrella_stand', 4.0, 3.9, 0.06, 0.7, 0.28, mm['steel'], verts=16)
for k in range(5):
    a = k * 1.25
    u = cyl(f'umbrella_{k}', 0, 0, 0, 1.0, 0.04, (M['vermilion'], gate, M['white'], M['wood_light'], M['charcoal'])[k], verts=8)
    u.location, u.rotation_euler = (4.0 + 0.1 * math.cos(a), 3.9 + 0.1 * math.sin(a), 0.2), (0.15 * math.sin(a), 0.15 * math.cos(a), 0)
rbox('pamphlet_rack', 5.0, 3.6, 0.06, 6.4, 4.0, 0.95, M['wood'], r=0.04)
for k in range(6):
    pm = rbox(f'pamphlet_{k}', -0.18, -0.01, 0.0, 0.18, 0.01, 0.45, (M['pink'], gate, M['card_a'], M['vermilion'], M['white'], hydr)[k], r=0.01)
    pm.location, pm.rotation_euler = (5.25 + (k % 3) * 0.45, 3.65 + 0.12 * (k // 3), 0.5 + 0.2 * (k // 3)), (math.radians(-18), 0, 0)
props.bench('front_bench', 17.5, 3.0, length=3.2)
cyl('front_bin', 15.0, 3.9, 0.06, 0.75, 0.25, mm['steel'], verts=14)
props.plant('front_plant_l', 6.5, 4.6, size=0.9)
props.plant('front_plant_r', 14.5, 4.6, size=0.9)

R.lamp(0.0, 7.5, sgn=1, z=3.8)
R.lights(key=3.2, fill=380, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'station.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid in ('entry', 'bus-door', 'departures', 'bento', 'window-bench', 'ticket-gates', 'mall-door'):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    spots.append(sp)
spots[2]['fixture3d'] = (BX, D - 1.8, 3.45)
R.opening('bus-door', (7.1, -0.3, 0), (13.9, -0.3, 1.3))
R.opening('mall-door', (14.1, D - 1.0, 0), (15.9, D + 2.2, 2.6))
R.hit('departures', BX - 1.8, D - 1.75, 3.0, BX + 1.8, D - 1.45, 3.9)
R.hit('bento', 0.0, KY0, 0.0, KX1, KY0 + 1.2, 1.6)
R.hit('window-bench', BXR - 0.5, D - 6.8, 0.0, BXR + 0.5, D - 3.4, 1.6)
R.hit('ticket-gates', 6.9, D - 1.0, 0.0, 12.0, D - 0.1, 1.3)
R.openings_world.pop('entry', None)              # arrival point only; the front gap is not a door here
R.wind((PX0 + 1.0, D + 3.0, 2.6), wide=0.32, fall=0.22, n=10, ink=('#ffc4d0', '#f5a0b4', '#fff0f2'), scale=0.8)
R.camera(target=[[0.1, 0.57], [0.9, 0.57], [0.945, 0.965], [0.055, 0.965]])
R.finish(spots, spawn=[9, 11], meta={'rides': {'mall-door': modern.escalator_up_ride(R, (14, 2), 14.1, 15.9, D - 1.0, D + 2.2, 2.6)}})
