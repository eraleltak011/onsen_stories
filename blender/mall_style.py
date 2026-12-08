"""駅前モール 2F 服と雑貨 (mall-style) — clay diorama.

Back: sage pillars frame the atrium — a wooden railing with sage posts looking out over a pergola with
hanging lanterns, cherry trees, tiled roofs, green hills and mountains. Back left: a light-wood staircase
with handrails climbing to the landing (the link stair), ivy spilling from the balcony above. Back right:
a lattice-paned fitting-room door, then the escalator with glass balustrades up to 3F under a balcony
of ivy. Left wall: two big wood-framed windows onto cherry trees, amber lantern sconces, a slatted upper
band; two wooden clothing racks of garments on hangers, a hat stand with a straw hat and a felt hat, an
open wooden cube table of folded knits and a white-blossom urn. Right wall: a pink fluted panel with a
tall gold-framed oval mirror, a white-blossom urn by the escalator, and lit home-goods shelves over a
sage drawer base — vases with branches, mugs, folded towels, woven baskets, a trailing plant.

Run:  blender --background --python blender/mall_style.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import modern  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from modern import Group, bar  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('mall-style', '駅前モール 2F 服と雑貨', '', cols=16, rows=11, wall_h=5.4)
M, P, C, D = R.M, R.P, R.cols, R.rows
mm = modern.mats(R)
GL = mm['glass']
WH = R.wall_h
skies = [R.mat(f'sky_{i}', h, emit=clay.hexrgb(h), emit_strength=1.15) for i, h in
         enumerate(('#fbe8cc', '#e8ecd8', '#cfe2ec', '#b8d6ec'))]
mount = R.mat('mountain', '#8aa8a0', rough=0.9, bump=0.5, scale=6)
ridge = R.mat('ridge', '#6f9a70', rough=0.9, bump=0.6, scale=8)
grove = R.mat('grove', '#5f8f4c', rough=0.9, bump=0.9, scale=12)
grove_lt = R.mat('grove_light', '#8fb85a', rough=0.9, bump=0.9, scale=12)
roof_tile = R.mat('far_roof', '#6e6a72', rough=0.5, coat=0.3, bump=0.5, scale=6)
house = R.mat('far_house', '#e8d8bc', rough=0.8, bump=0.4, scale=5)
mirror = R.mat('mirror', '#e6ece8', rough=0.02, metallic=0.95, bump=0.0)
curtain = R.mat('curtain_pink', '#e2a8a4', rough=0.8, bump=0.3, scale=10, sheen=0.5)
sage = mm['sage_panel']
oak = clay.wood('oak', '#ecc898', '#d6a874', rough=(0.18, 0.34), coat=0.55)
oak_b = clay.wood('oak_b', '#e6bf8c', '#cf9f6a', rough=(0.18, 0.34), coat=0.55)
cloth = [R.mat(f'cloth_{i}', h, rough=0.95, bump=0.6, scale=40, sss=0.2, sheen=0.4) for i, h in
         enumerate(('#efe4d0', '#c4a888', '#5e5a58', '#d8c0a0', '#8a8a90', '#f6eee0', '#a88c74', '#3e3e44'))]
knit = [R.mat(f'knit_{i}', h, rough=0.95, bump=0.9, scale=60, sss=0.2, sheen=0.5) for i, h in
        enumerate(('#efe6d4', '#a8b89a', '#d8c4a8', '#c8d0b8'))]
towel = [R.mat(f'towel_{i}', h, rough=0.95, bump=0.8, scale=60, sss=0.2, sheen=0.5) for i, h in
         enumerate(('#e8b0b0', '#a8b8a0', '#f2e6dc', '#d89c9c'))]
straw = R.mat('straw', '#e8d4a0', rough=0.8, bump=0.9, scale=40)
felt = R.mat('felt', '#3e4046', rough=0.9, bump=0.4, scale=20, sheen=0.4)
ceramic = [R.mat(f'ceramic_{i}', h, rough=0.25, coat=0.7, bump=0.15) for i, h in
           enumerate(('#f2ead8', '#9aae96', '#e8e0d0', '#5a5c5e', '#c8d4c0'))]
wicker = R.mat('wicker', '#d4aa68', rough=0.7, bump=1.0, scale=40)

# ---------------------------------------------------------------- shell
R.floor_planks(mat_a=oak, mat_b=oak_b, strip=0.6, base=oak_b)
ST0, ST1 = 1.0, 3.4                                            # stair opening
AT0, AT1 = 3.95, 9.45                                          # atrium opening
DR0, DR1 = 9.75, 10.85                                         # fitting-room door
ES0, ES1 = 11.1, 13.6                                          # escalator opening
R.back_wall(mat=mm['stone_wall'], beams=False,
            gaps=[(ST0, ST1, 0.0, 4.3), (AT0, AT1, 0.0, 4.5), (ES0, ES1, 0.0, WH - 0.01)])
R.roof()
modern.ceiling_cove(R, mm, -0.3, C + 0.3, 0.0, D, 4.8)

# side walls built by hand: the left one has two window holes onto cherry trees
WIN = ((2.3, 4.5), (6.0, 8.0))                                 # (y0, y1) of the left windows
WZ0, WZ1 = 1.2, 4.0
y = -0.15
for i, (a, b) in enumerate(WIN):
    rbox(f'l_wall_{i}', -0.3, y, 0, 0.0, a, WH, mm['stone_wall'], r=0.04)
    rbox(f'l_wall_{i}_low', -0.3, a, 0, 0.0, b, WZ0, mm['stone_wall'], r=0.04)
    rbox(f'l_wall_{i}_high', -0.3, a, WZ1, 0.0, b, WH, mm['stone_wall'], r=0.04)
    y = b
rbox('l_wall_end', -0.3, y, 0, 0.0, D + 0.3, WH, mm['stone_wall'], r=0.04)
rbox('r_wall', C, -0.15, 0, C + 0.3, D + 0.3, WH, mm['stone_wall'], r=0.04)
for i, (a, b) in enumerate(WIN):
    for (p0, p1, q0, q1) in ((a - 0.12, a + 0.02, WZ0 - 0.12, WZ1 + 0.12), (b - 0.02, b + 0.12, WZ0 - 0.12, WZ1 + 0.12),
                             (a - 0.12, b + 0.12, WZ0 - 0.12, WZ0 + 0.02), (a - 0.12, b + 0.12, WZ1 - 0.02, WZ1 + 0.12)):
        rbox(f'win_{i}_frame_{p0:.2f}_{q0:.2f}', -0.06, p0, q0, 0.08, p1, q1, M['wood_dark'], r=0.02)
    rbox(f'win_{i}_mull', -0.04, (a + b) / 2 - 0.04, WZ0, 0.06, (a + b) / 2 + 0.04, WZ1, M['wood_dark'], r=0.015)
    rbox(f'win_{i}_transom', -0.04, a, WZ1 - 0.9, 0.06, b, WZ1 - 0.82, M['wood_dark'], r=0.015)
    rbox(f'win_{i}_glass', -0.02, a, WZ0, 0.0, b, WZ1, GL, r=0.003)
    rbox(f'win_{i}_sill', -0.02, a - 0.15, WZ0 - 0.16, 0.18, b + 0.15, WZ0 - 0.06, M['wood'], r=0.02)
# outside the left windows: lawn, cherry trees, green trees, a sky panel
rbox('left_out_ground', -6.0, 0.0, -0.4, -0.3, D, 0.0, mm['grass'], r=0.02)
for i, (yy, s, white) in enumerate(((2.6, 1.5, False), (4.4, 1.3, False), (6.4, 1.5, False), (8.0, 1.2, True), (1.0, 1.2, False))):
    modern.cherry_tree(f'left_cherry_{i}', R, -1.6 - 0.4 * (i % 2), yy, 0.0, size=s, white=white)
for i, yy in enumerate((1.5, 3.6, 5.6, 7.4, 9.0)):
    blob(f'left_green_{i}', -3.6, yy, 3.2, 1.6, 1.6, 1.8, grove if i % 2 else grove_lt)
rbox('left_out_sky', -5.0, -0.5, 0.0, -4.9, D, 4.0, skies[2], r=0.02)
clay.point_light('left_out_sun', (-2.5, 5.0, 4.5), 500, color=(1, 0.95, 0.85), radius=3.0)

# sage pilasters, a wooden band and slatted screens along the upper side walls
for x in (AT0 - 0.25, AT1 + 0.25):
    rbox(f'pillar_{x:.1f}', x - 0.3, D - 0.35, 0, x + 0.3, D + 0.3, 4.8, sage, r=0.05)
    rbox(f'pillar_base_{x:.1f}', x - 0.34, D - 0.39, 0, x + 0.34, D + 0.3, 0.5, mm['stone_seam'], r=0.04)
    rbox(f'pillar_cap_{x:.1f}', x - 0.34, D - 0.39, 4.5, x + 0.34, D + 0.3, 4.65, M['wood'], r=0.03)
rbox('atrium_beam', AT0 - 0.3, D - 0.35, 4.5, AT1 + 0.3, D + 0.1, 4.8, M['wood'], r=0.04)
for side, x, sg in (('l', 0.0, 1), ('r', C, -1)):
    for y0 in (0.2, 5.6, 9.2):
        rbox(f'{side}_pilaster_{y0}', x - 0.12 if sg < 0 else x, y0, 0, x + 0.12 if sg > 0 else x, y0 + 0.35, 4.6, sage, r=0.03)
    rbox(f'{side}_band', x - 0.1 if sg < 0 else x, 0.0, 4.15, x + 0.1 if sg > 0 else x, D, 4.25, sage, r=0.02)
    for k in range(int(D / 0.22)):
        yy = 0.12 + k * 0.22
        rbox(f'{side}_slat_{k}', x - 0.08 if sg < 0 else x, yy - 0.04, 4.3, x + 0.08 if sg > 0 else x, yy + 0.04, 4.75,
             M['wood_light'], r=0.015)
for k in range(int(AT0 / 0.22)):                               # slats over the stair head, back wall
    xx = 0.1 + k * 0.22
    if ST0 < xx < ST1:
        rbox(f'back_slat_{k}', xx - 0.04, D - 0.08, 4.35, xx + 0.04, D, 4.75, M['wood_light'], r=0.015)

# ---------------------------------------------------------------- atrium: railing, pergola, the view
RY = D - 0.25
rbox('atrium_floor_edge', AT0, D - 0.4, -0.25, AT1, D + 0.3, 0.06, oak_b, r=0.02)
rbox('atrium_rail_top', AT0, RY - 0.1, 1.25, AT1, RY + 0.1, 1.38, M['wood'], r=0.04)
rbox('atrium_rail_low', AT0, RY - 0.06, 0.12, AT1, RY + 0.06, 0.22, M['wood'], r=0.03)
n = int((AT1 - AT0) / 0.22)
for i in range(n):
    x = AT0 + 0.11 + i * (AT1 - AT0 - 0.22) / (n - 1)
    rbox(f'atrium_baluster_{i}', x - 0.035, RY - 0.035, 0.2, x + 0.035, RY + 0.035, 1.26, M['wood_light'], r=0.012)
for x in (AT0 + 0.1, AT0 + (AT1 - AT0) / 3, AT0 + 2 * (AT1 - AT0) / 3, AT1 - 0.1):
    rbox(f'atrium_post_{x:.1f}', x - 0.1, RY - 0.1, 0.0, x + 0.1, RY + 0.1, 1.45, sage, r=0.03)
# the 1F void below and the pergola beyond
rbox('void_floor', AT0 - 2, D + 0.3, -3.2, AT1 + 2, D + 4.5, -3.0, mm['terrazzo'], r=0.02)
clay.point_light('void_glow', ((AT0 + AT1) / 2, D + 1.5, -1.5), 300, color=(1, 0.85, 0.6), radius=2.0)
PY0, PY1 = D + 2.2, D + 4.2
for i in range(5):
    x = AT0 - 0.6 + i * (AT1 - AT0 + 1.2) / 4
    for yy in (PY0, PY1):
        rbox(f'pergola_post_{i}_{yy:.0f}', x - 0.1, yy - 0.1, -3.0, x + 0.1, yy + 0.1, 3.0, M['wood'], r=0.03)
    rbox(f'pergola_beam_y_{i}', x - 0.08, PY0 - 0.4, 2.9, x + 0.08, PY1 + 0.4, 3.1, M['wood'], r=0.02)
    if i < 4:
        lx = x + (AT1 - AT0 + 1.2) / 8
        cyl(f'pergola_lantern_cord_{i}', lx, PY0, 2.3, 2.9, 0.012, M['wood_dark'], verts=6)
        clay.lantern(f'pergola_lantern_{i}', lx, PY0 + 0.15, 2.05, M['wood_dark'], M['lamp'], energy=30)
for yy in (PY0, PY1):
    rbox(f'pergola_beam_x_{yy:.0f}', AT0 - 1.2, yy - 0.08, 3.1, AT1 + 1.2, yy + 0.08, 3.28, M['wood'], r=0.02)
for k in range(12):
    x = AT0 - 1.0 + k * (AT1 - AT0 + 2.0) / 11
    rbox(f'pergola_rafter_{k}', x - 0.04, PY0 - 0.5, 3.28, x + 0.04, PY1 + 0.5, 3.38, M['wood_light'], r=0.015)
rbox('pergola_rail', AT0 - 1.2, PY1 - 0.05, -0.4, AT1 + 1.2, PY1 + 0.05, -0.3, M['wood'], r=0.02)
rbox('view_ground', AT0 - 8, D + 4.5, -3.2, AT1 + 8, D + 13, -3.0, mm['grass'], r=0.02)
for i, (x, yy, s) in enumerate(((AT0 + 0.2, D + 6.2, 1.7), (AT0 + 1.8, D + 7.0, 1.5), (AT1 - 1.2, D + 6.5, 1.6),
                                (AT1 + 0.6, D + 7.5, 1.4), (AT0 - 1.2, D + 7.6, 1.5))):
    modern.cherry_tree(f'view_cherry_{i}', R, x, yy, -3.0, size=s)
for i, (x, w) in enumerate(((AT0 + 2.9, 2.0), (AT1 - 0.2, 1.6))):     # tiled-roof houses
    yy = D + 8.6
    rbox(f'view_house_{i}', x - w / 2, yy - 0.7, -3.0, x + w / 2, yy + 0.7, -1.0, house, r=0.05)
    for k in range(3):
        rbox(f'view_house_win_{i}_{k}', x - w / 2 + 0.25 + k * (w - 0.5) / 2 - 0.15, yy - 0.72, -2.2, x - w / 2 + 0.25 + k * (w - 0.5) / 2 + 0.15,
             yy - 0.7, -1.6, M['wood_dark'], r=0.02)
    rf = rbox(f'view_house_roof_{i}', x - w / 2 - 0.35, yy - 1.0, -1.05, x + w / 2 + 0.35, yy + 1.0, -0.7, roof_tile, r=0.1)
    rbox(f'view_house_ridge_{i}', x - w / 2 - 0.2, yy - 0.35, -0.75, x + w / 2 + 0.2, yy + 0.35, -0.35, roof_tile, r=0.12)
for i in range(9):
    x = AT0 - 3 + i * 1.6
    blob(f'view_tree_{i}', x, D + 10.0 + 0.4 * (i % 2), -1.4 + 0.3 * (i % 3), 2.0, 1.4, 2.2, grove if i % 2 else grove_lt)
BD = D + 11.5                                                  # stage backdrop
for i, (z0, z1) in enumerate(((-3.2, -0.2), (-0.2, 1.2), (1.2, 2.4), (2.4, 3.4))):
    rbox(f'view_sky_{i}', AT0 - 9, BD, z0, AT1 + 9, BD + 0.1, z1, skies[i], r=0.01)
for i, (x, w, h) in enumerate(((AT0 - 1.0, 6.0, 2.6), (AT0 + 4.0, 7.0, 3.3), (AT1 + 2.0, 6.0, 2.4))):
    blob(f'view_mount_{i}', x, BD - 0.3, -0.8, w, 0.4, h * 2, mount)
for i, (x, w, h) in enumerate(((AT0 + 0.5, 5.0, 1.6), (AT1 - 0.5, 5.5, 1.4))):
    blob(f'view_ridge_{i}', x, BD - 0.8, -1.6, w, 0.4, h * 2, ridge)
clay.point_light('view_sun', ((AT0 + AT1) / 2, D + 6.0, 3.0), 900, color=(1, 0.93, 0.8), radius=4.0)

# ---------------------------------------------------------------- stairs down to 1F (back left) + ivy
# The flight starts inside the room (a hole cut in the floor strip behind the walk area) and drops
# away under the back-wall gap into a lit well, so the top treads read clearly from the camera.
SY0 = D - 0.9
NS, RISE, TREAD = 13, 0.26, 0.36
modern.cut_floor('stairwell', ST0 + 0.02, SY0, ST1 - 0.02, D + 0.1)
for k in range(NS):
    y0 = SY0 + k * TREAD
    z1 = -RISE * (k + 1)
    rbox(f'stair_{k}', ST0 + 0.08, y0, z1 - 0.3, ST1 - 0.08, y0 + TREAD + 0.04, z1, M['wood'], r=0.03)
    rbox(f'stair_nose_{k}', ST0 + 0.08, y0 - 0.01, z1 - 0.04, ST1 - 0.08, y0 + 0.05, z1 + 0.005, M['wood_light'], r=0.01)
WELL_Z = -RISE * NS
rbox('stair_edge_nosing', ST0 + 0.02, SY0 - 0.06, -0.06, ST1 - 0.02, SY0 + 0.02, 0.07, M['wood_light'], r=0.02)
rbox('stair_lower_landing', ST0 - 0.3, SY0 + NS * TREAD, WELL_Z - 0.3, ST1 + 0.3, D + 4.5, WELL_Z, oak_b, r=0.03)
ang = -math.atan2(RISE, TREAD)
L = math.hypot(NS * TREAD, NS * RISE)
for side, x in (('l', ST0), ('r', ST1)):
    sg = 1 if side == 'l' else -1
    rbox(f'well_lining_{side}', x - 0.12 if sg > 0 else x, SY0, WELL_Z - 0.3, x if sg > 0 else x + 0.12, D, 0.0,
         mm['stone_wall'], r=0.02)
    modern.slab(f'stair_rail_{side}', x, SY0 + NS * TREAD / 2, WELL_Z / 2 + 1.0, 0.1, L, 0.09, ang, M['wood'], r=0.04)
    modern.slab(f'stair_skirt_{side}', x, SY0 + NS * TREAD / 2, WELL_Z / 2 + 0.05, 0.08, L, 0.34, ang, M['wood'], r=0.03)
    for k in range(NS):
        yy = SY0 + k * TREAD + TREAD / 2
        zt = -RISE * (k + 1)
        rbox(f'stair_bal_{side}_{k}', x - 0.025, yy - 0.025, zt, x + 0.025, yy + 0.025, zt + 0.97, M['wood_light'], r=0.01)
    rbox(f'stair_newel_{side}', x - 0.09, SY0 - 0.2, 0.0, x + 0.09, SY0 - 0.02, 1.2, M['wood'], r=0.03)
    blob(f'stair_newel_cap_{side}', x, SY0 - 0.11, 1.24, 0.22, 0.22, 0.12, M['wood_light'])
    rbox(f'stairwell_wall_{side}', x - (0.3 if side == 'l' else -0.0), D, WELL_Z - 0.3, x + (0.0 if side == 'l' else 0.3), D + 4.5, WH,
         mm['stone_wall'], r=0.03)
rbox('stairwell_back', ST0 - 0.3, D + 4.5, WELL_Z - 0.3, ST1 + 0.3, D + 4.6, WH, mm['stone_wall'], r=0.03)
rbox('stairwell_lintel', ST0 - 0.3, D, 4.3, ST1 + 0.3, D + 4.5, 4.5, mm['stone_wall'], r=0.03)
for i, yy in enumerate((D + 0.8, D + 2.6)):                    # wall lamps step down with the flight
    rbox(f'stairwell_lamp_{i}', ST0 + 0.02, yy - 0.15, 0.4 - i * 0.9, ST0 + 0.12, yy + 0.15, 0.8 - i * 0.9, mm['shelf_glow'], r=0.04)
clay.point_light('stairwell_glow', ((ST0 + ST1) / 2, D + 2.4, WELL_Z + 1.6), 150, color=(1, 0.8, 0.55), radius=0.8)
modern.ivy('stair_ivy', R, ST0 + 0.6, D - 0.25, 4.35, length=1.3, width=0.7)
rbox('stair_sign', ST1 + 0.05, D - 0.06, 2.2, ST1 + 0.5, D, 2.9, sage, r=0.03)
clay.text('stair_sign_txt', '1F ↓', ST1 + 0.275, D - 0.08, 2.55, 0.22, M['wood_light'])
clay.point_light('stair_light', ((ST0 + ST1) / 2, D + 2.0, 3.6), 150, color=(1, 0.88, 0.7), radius=1.0)
for x in (AT0 - 0.25,):
    clay.lantern('pillar_lantern_l', x, D - 0.36, 2.9, M['wood_dark'], M['lamp'], energy=40)
    R.glow(x, D - 0.7, 2.9)
clay.lantern('pillar_lantern_r', AT1 + 0.25, D - 0.36, 2.9, M['wood_dark'], M['lamp'], energy=40)
R.glow(AT1 + 0.25, D - 0.7, 2.9)

# ---------------------------------------------------------------- fitting-room door (lattice panes) — scale-door
rbox('door_frame', DR0 - 0.12, D - 0.2, 0.0, DR1 + 0.12, D, 3.2, sage, r=0.03)
rbox('door_leaf', DR0, D - 0.26, 0.04, DR1, D - 0.18, 3.0, M['wood'], r=0.03)
rbox('door_paper', DR0 + 0.12, D - 0.28, 1.5, DR1 - 0.12, D - 0.25, 2.85, M['paper_glow'], r=0.01)
for k in range(1, 4):
    xx = DR0 + 0.12 + k * (DR1 - DR0 - 0.24) / 4
    rbox(f'door_bar_v_{k}', xx - 0.02, D - 0.31, 1.5, xx + 0.02, D - 0.27, 2.85, M['wood'], r=0.008)
for k in range(1, 5):
    zz = 1.5 + k * 1.35 / 5
    rbox(f'door_bar_h_{k}', DR0 + 0.12, D - 0.31, zz - 0.02, DR1 - 0.12, D - 0.27, zz + 0.02, M['wood'], r=0.008)
for k in range(2):
    rbox(f'door_kick_{k}', DR0 + 0.12, D - 0.29, 0.2 + k * 0.62, DR1 - 0.12, D - 0.25, 0.72 + k * 0.62, M['wood_light'], r=0.02)
cyl('door_handle', DR1 - 0.18, D - 0.32, 1.1, 1.4, 0.025, mm['gold'], verts=8)
clay.lantern('door_lantern', (DR0 + DR1) / 2, D - 0.2, 3.55, M['wood_dark'], M['lamp'], energy=30)

# ---------------------------------------------------------------- escalator up (back right) + upper balcony
modern.escalator('escalator', R, mm, ES0 + 0.1, ES1 - 0.1, D - 1.9, D + 2.6, 4.0)
rbox('escalator_floor', ES0, D, -0.1, ES1, D + 4.2, 0.0, oak_b, r=0.02)
for side, x in (('l', ES0 - 0.3), ('r', ES1)):
    rbox(f'escalator_shaft_{side}', x, D, 0, x + 0.3, D + 4.2, WH, mm['stone_wall'], r=0.02)
rbox('escalator_shaft_back', ES0 - 0.3, D + 4.1, 0, ES1 + 0.3, D + 4.2, WH, mm['case_back'], r=0.02)
rbox('esc_balcony_slab', ES0 - 0.3, D + 2.6, 3.75, ES1 + 0.3, D + 4.1, 4.06, mm['stone_wall'], r=0.03)
rbox('esc_balcony_rail', ES0 - 0.3, D + 2.55, 4.95, ES1 + 0.3, D + 2.7, 5.05, M['wood'], r=0.03)
for k in range(10):
    xx = ES0 - 0.2 + k * (ES1 - ES0 + 0.4) / 9
    rbox(f'esc_balcony_bal_{k}', xx - 0.03, D + 2.6, 4.06, xx + 0.03, D + 2.66, 4.95, M['wood_light'], r=0.01)
modern.ivy('esc_ivy', R, ES1 - 0.6, D - 0.25, 4.6, length=1.6, width=0.8)
clay.point_light('esc_light', ((ES0 + ES1) / 2, D + 2.0, 4.6), 150, color=(1, 0.88, 0.7), radius=1.0)
R.block('rear-railing-and-stair-base', 0.0, D - 0.95, C, D)
R.block('right-escalator-foot', 11.1, D - 1.9, 13.5, D - 0.9)

# ---------------------------------------------------------------- left: racks with garments, hat stand, knit table


def garment(name, x, y, mat, length=1.05, width=0.56, top=2.12):
    """A garment on a hanger, hanging from a rail along y (faces +-x)."""
    torus(f'{name}_hook', x, y, top + 0.05, 0.05, 0.008, mm['gold'], rot=(math.pi / 2, 0, math.pi / 2), arc=0.6)
    bar(f'{name}_hanger_a', (x, y - 0.0, top), (x, y - width / 2 + 0.03, top - 0.12), 0.015, M['wood_light'], verts=6)
    bar(f'{name}_hanger_b', (x, y, top), (x, y + width / 2 - 0.03, top - 0.12), 0.015, M['wood_light'], verts=6)
    rbox(f'{name}_body', x - 0.035, y - width / 2, top - 0.08 - length, x + 0.035, y + width / 2, top - 0.1, mat, r=0.03)
    blob(f'{name}_shoulder', x, y, top - 0.14, 0.08, width, 0.12, mat)
    for s in (-1, 1):
        rbox(f'{name}_sleeve_{s}', x - 0.03, y + s * (width / 2 - 0.02) - 0.07, top - 0.08 - length * 0.82,
             x + 0.03, y + s * (width / 2 - 0.02) + 0.07, top - 0.14, mat, r=0.03)


def rack(name, x, y0, y1, n, palette, start=0):
    """Wooden clothes rail running along y with n garments."""
    for yy in (y0, y1):
        rbox(f'{name}_upright_{yy:.1f}', x - 0.04, yy - 0.04, 0.12, x + 0.04, yy + 0.04, 2.3, M['wood_light'], r=0.015)
        rbox(f'{name}_foot_{yy:.1f}', x - 0.3, yy - 0.05, 0.04, x + 0.3, yy + 0.05, 0.14, M['wood_light'], r=0.02)
    cyl(f'{name}_rail', 0, 0, -(y1 - y0) / 2 - 0.05, (y1 - y0) / 2 + 0.05, 0.03, M['wood_light'], verts=10,
        rot=(math.pi / 2, 0, 0)).location = (x, (y0 + y1) / 2, 2.2)
    rbox(f'{name}_base', x - 0.28, y0, 0.12, x + 0.28, y1, 0.16, M['wood_light'], r=0.02)
    for i in range(n):
        yy = y0 + 0.2 + i * (y1 - y0 - 0.4) / max(1, n - 1)
        garment(f'{name}_g{i}', x + (0.02 if i % 2 else -0.02), yy, palette[(i + start) % len(palette)],
                length=0.95 + 0.15 * ((i * 5) % 3) / 2, width=0.5)


# Library hanger racks set square to the camera so the garments read face-on (the old rails ran
# along y and showed every garment edge-on).
import kit  # noqa: E402
KS = 1.45                                                     # scene units per metre (rail top ~2.2)
RAIL_Z = 1.5 * KS
for k, (ry, items) in enumerate(((8.7, ('denim-jacket', 'linen-dress', 'crew-shirt')),
                                 (6.3, ('crew-shirt', 'jeans', 'denim-jacket')))):
    kit.put('clothes', 'clothes-rack', (0.98, ry, 0.06), scale=KS, name=f'lib_rack_{k}')
    for i, aid in enumerate(items):
        h = kit.size_m(kit._manifest(kit.MANIFESTS['clothes'])[aid])[2] * KS
        kit.put('clothes', aid, (0.45 + i * 0.52, ry - 0.04 - 0.05 * (i % 2), RAIL_Z - h + 0.02), scale=KS * 0.92,
                name=f'lib_rack_{k}_{aid}_{i}')
kit.put('clothes', 'canvas-sneakers', (0.7, 7.5, 0.06), scale=KS, heading=0.3, name='lib_sneakers_a')
kit.put('clothes', 'canvas-sneakers', (1.3, 7.45, 0.06), scale=KS, heading=-0.2, name='lib_sneakers_b')
kit.put('clothes', 'fitting-bench', (1.0, 5.0, 0.06), scale=KS, name='lib_fitting_bench')
kit.put('clothes', 'canvas-tote', (0.75, 5.0, 0.06 + 0.449 * KS), scale=KS, heading=0.2, name='lib_bench_tote')
kit.put('clothes', 'wool-scarf', (1.3, 4.95, 0.06 + 0.449 * KS), scale=KS * 0.8, heading=1.5, name='lib_bench_scarf')
# a big round woven rug in the open middle of the floor (flat: the walk grid stays as it is)
for k, (r, hexc) in enumerate(((2.3, '#c9a27a'), (2.05, '#9a6a5a'), (1.95, '#d9bf9a'), (1.0, '#8fae9a'), (0.9, '#d9bf9a'))):
    cyl(f'centre_rug_{k}', 8.0, 4.6, 0.06, 0.075 + 0.003 * k, r, R.mat(f'centre_rug_{k}', hexc, rough=0.9, bump=0.7, scale=30), verts=56)
# hat stand: round base, pole, two pegs with a straw hat and a felt hat
HX, HY = 1.45, 4.3
cyl('hat_base', HX, HY, 0.06, 0.12, 0.26, M['wood'], verts=24)
cyl('hat_pole', HX, HY, 0.12, 2.0, 0.03, M['wood'], verts=10)
for i, (dz, mat, band, dx) in enumerate(((1.95, straw, felt, 0.0), (1.45, felt, M['wood_dark'], 0.2))):
    if dx:
        bar(f'hat_peg_{i}', (HX, HY, dz - 0.05), (HX + dx, HY - 0.05, dz - 0.0), 0.02, M['wood'])
    cyl(f'hat_brim_{i}', HX + dx, HY - 0.05, dz, dz + 0.025, 0.32, mat, verts=28)
    cyl(f'hat_crown_{i}', HX + dx, HY - 0.05, dz + 0.02, dz + 0.2, 0.17, mat, verts=24, r_top=0.15)
    blob(f'hat_top_{i}', HX + dx, HY - 0.05, dz + 0.2, 0.3, 0.3, 0.08, mat)
    cyl(f'hat_band_{i}', HX + dx, HY - 0.05, dz + 0.03, dz + 0.08, 0.172, band, verts=24)
# open cube table of folded knits
TX0, TX1, TY0, TY1 = 0.2, 1.85, 1.6, 3.7
rbox('knit_top', TX0, TY0, 0.82, TX1, TY1, 0.9, M['wood_light'], r=0.03)
rbox('knit_bottom', TX0, TY0, 0.06, TX1, TY1, 0.14, M['wood_light'], r=0.03)
rbox('knit_mid', TX0 + 0.04, TY0 + 0.04, 0.44, TX1 - 0.04, TY1 - 0.04, 0.5, M['wood_light'], r=0.02)
for xx in (TX0, TX1 - 0.07):
    rbox(f'knit_side_{xx:.1f}', xx, TY0, 0.06, xx + 0.07, TY1, 0.9, M['wood_light'], r=0.02)
rbox('knit_div', TX0, (TY0 + TY1) / 2 - 0.035, 0.06, TX1, (TY0 + TY1) / 2 + 0.035, 0.9, M['wood_light'], r=0.02)
rbox('knit_back', TX0, TY0, 0.06, TX0 + 0.04, TY1, 0.9, M['wood'], r=0.01)


def folded(name, x, y, z, n, mats, w=0.5, d=0.42, h=0.07):
    for k in range(n):
        rbox(f'{name}_{k}', x - w / 2 + 0.01 * (k % 2), y - d / 2, z + k * h, x + w / 2 - 0.01 * (k % 2), y + d / 2, z + (k + 1) * h - 0.005,
             mats[k % len(mats)], r=0.03)
        blob(f'{name}_fold_{k}', x + w / 2 - 0.02, y, z + k * h + h / 2, 0.05, d * 0.95, h * 0.9, mats[k % len(mats)])


for i, (yy, n) in enumerate(((TY0 + 0.5, 5), (TY1 - 0.5, 4))):
    folded(f'knit_stack_top_{i}', 1.05, yy, 0.9, n, (knit[i], knit[i + 1], knit[i]))
    folded(f'knit_stack_mid_{i}', 1.05, yy, 0.5, 4, (knit[(i + 2) % 4], knit[3]))
    folded(f'knit_stack_low_{i}', 1.05, yy, 0.14, 4, (knit[(i + 1) % 4], knit[0]))
modern.blossom_vase('left_urn', R, 0.65, 0.85, 0.06, size=1.25, white=True)
for y in (5.2, 9.1):
    R.lamp(0.0, y, sgn=1, z=3.2)
R.block('left-clothing-racks-and-display-table', 0.0, 1.3, 1.95, D - 0.9)

# ---------------------------------------------------------------- right: blossom urn, pink panel + oval mirror, home-goods shelves
modern.blossom_vase('right_urn', R, C - 1.0, D - 2.2, 0.06, size=1.35, white=True)
R.block('right-planter', C - 1.9, D - 3.9, C, D - 0.9)
MX = C - 0.12
for k in range(14):                                            # pink fluted panel behind the mirror
    yy = 3.55 + k * 0.2
    cyl(f'pink_flute_{k}', C - 0.08, yy, 0.12, 4.0, 0.1, curtain, verts=12)
rbox('pink_panel_cap', C - 0.25, 3.45, 4.0, C, 6.4, 4.12, M['wood_light'], r=0.02)
rbox('pink_panel_kick', C - 0.25, 3.45, 0.0, C, 6.4, 0.14, M['wood_light'], r=0.02)
with Group('mirror_grp', MX - 0.14, 4.85, 1.95, rot=-math.pi / 2):
    for s in (-1, 1):
        torus(f'mirror_ring_{s}', 0, 0, s * 0.82, 0.6, 0.07, mm['gold'], rot=(math.pi / 2, 0 if s < 0 else math.pi, 0), arc=0.5)
        rbox(f'mirror_side_{s}', s * 0.6 - 0.07, -0.07, -0.82, s * 0.6 + 0.07, 0.07, 0.82, mm['gold'], r=0.05)
    rbox('mirror_glass_mid', -0.56, 0.0, -0.82, 0.56, 0.04, 0.82, mirror, r=0.01)
    for s in (-1, 1):
        o = cyl(f'mirror_glass_end_{s}', 0, 0, -0.02, 0.02, 0.56, mirror, verts=32, rot=(math.pi / 2, 0, 0))
        o.location = (0, 0.02, s * 0.82)
R.glow(MX - 0.6, 4.85, 2.0)
# home-goods shelves: sage drawer base, lit wooden shelves
SY0_, SY1_ = 0.75, 3.55
rbox('goods_base', C - 0.95, SY0_, 0.0, C, SY1_, 0.85, sage, r=0.04)
for k in range(3):
    a, b = SY0_ + 0.05 + k * (SY1_ - SY0_ - 0.1) / 3, SY0_ + 0.05 + (k + 1) * (SY1_ - SY0_ - 0.1) / 3
    rbox(f'goods_drawer_{k}', C - 0.99, a + 0.04, 0.12, C - 0.9, b - 0.04, 0.75, sage, r=0.02)
    rbox(f'goods_pull_{k}', C - 1.03, (a + b) / 2 - 0.12, 0.6, C - 0.98, (a + b) / 2 + 0.12, 0.64, mm['gold'], r=0.01)
for yy in (SY0_, SY1_ - 0.08):
    rbox(f'goods_upright_{yy:.1f}', C - 0.9, yy, 0.85, C, yy + 0.08, 4.0, sage, r=0.02)
rbox('goods_back', C - 0.06, SY0_, 0.85, C, SY1_, 4.0, mm['case_back'], r=0.01)
SHELF_Z = (0.85, 1.55, 2.25, 2.95, 3.65)
for i, z in enumerate(SHELF_Z):
    rbox(f'goods_shelf_{i}', C - 0.9, SY0_ + 0.08, z, C - 0.04, SY1_ - 0.08, z + 0.07, M['wood_light'], r=0.02)
    if i:
        rbox(f'goods_glow_{i}', C - 0.5, SY0_ + 0.1, z - 0.02, C - 0.1, SY1_ - 0.1, z, mm['shelf_glow'], r=0.005)
clay.point_light('goods_light', (C - 1.2, (SY0_ + SY1_) / 2, 3.0), 120, color=(1, 0.86, 0.66), radius=0.6)
# shelf 0 (top of base): woven baskets with handles
for k, yy in enumerate((1.2, 2.1, 3.0)):
    props.basket(f'goods_basket_{k}', C - 0.45, yy, z=0.92, size=0.75, rot=math.pi / 2)
    torus(f'goods_basket_handle_{k}', C - 0.45, yy, 1.18, 0.18, 0.02, wicker, rot=(math.pi / 2, math.pi, math.pi / 2), arc=0.5)
# shelf 1: towels in stacks
for k, yy in enumerate((1.25, 2.0, 2.85)):
    folded(f'goods_towels_{k}', C - 0.45, yy, 1.62, 4, (towel[k % 4], towel[(k + 2) % 4]), w=0.62, d=0.5, h=0.09)
# shelf 2: mugs + more towels
for k, yy in enumerate((1.0, 1.4)):
    cyl(f'goods_mug2_{k}', C - 0.45, yy, 2.32, 2.55, 0.12, ceramic[k % 2 * 2], verts=18)
    torus(f'goods_mug2_h_{k}', C - 0.6, yy, 2.44, 0.06, 0.018, ceramic[k % 2 * 2], rot=(math.pi / 2, 0, math.pi / 2))
folded('goods_towels_hi', C - 0.45, 2.6, 2.32, 4, (towel[1], towel[2]), w=0.62, d=0.6, h=0.08)
# shelf 3: a row of mugs, dark vase
for k in range(5):
    yy = 0.98 + k * 0.33
    cyl(f'goods_mug3_{k}', C - 0.45, yy, 3.02, 3.26, 0.12, ceramic[(k % 3) * 2 % 5], verts=18)
    torus(f'goods_mug3_h_{k}', C - 0.6, yy, 3.14, 0.06, 0.018, ceramic[(k % 3) * 2 % 5], rot=(math.pi / 2, 0, math.pi / 2))
blob('goods_vase_dark', C - 0.45, 3.05, 3.22, 0.34, 0.34, 0.4, ceramic[3])
# shelf 4: vases with branches, a trailing plant
blob('goods_vase_a', C - 0.45, 1.1, 3.9, 0.3, 0.3, 0.36, ceramic[0])
modern.blossom_vase('goods_branch_a', R, C - 0.45, 1.1, 3.85, size=0.45, urn=False, n_branch=5)
blob('goods_vase_b', C - 0.45, 1.75, 3.9, 0.28, 0.28, 0.38, ceramic[1])
modern.blossom_vase('goods_branch_b', R, C - 0.45, 1.75, 3.85, size=0.4, urn=False, n_branch=4)
cyl('goods_plant_pot', C - 0.45, 2.8, 3.72, 3.98, 0.17, ceramic[2], verts=18, r_top=0.2)
modern.ivy('goods_plant', R, C - 0.45, 2.8, 3.95, length=1.2, width=0.5, axis='-x', planter=False)
R.lamp(C, 7.6, sgn=-1, z=3.2)
R.block('right-mirror-and-home-goods-wall', C - 1.0, 0.7, C, 7.1)

R.front_rail((5.0, 10.0), wood=mm['steel'], plaster=mm['cream_panel'], moss=False)
R.lights(key=3.0, fill=340, rim=240)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'mall-style.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 9]), ('mirror', [14, 5]), ('apparel', [2, 5]), ('atrium', [8, 1]), ('stairs-down', [2, 2]),
                ('stairs-up', [12, 3]), ('scale-shelf', [14, 7]), ('scale-door', [10, 1])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[1]['fixture3d'] = (MX - 0.2, 4.85, 2.0)
R.opening('stairs-down', (ST0 + 0.1, D - 0.3, 0), (ST1 - 0.1, D - 0.3, 2.4))
R.opening('stairs-up', (ES0 + 0.2, D - 2.6, 0), (ES1 - 0.2, D, 2.6))
R.hit('mirror', MX - 0.2, 4.1, 0.9, MX, 5.6, 3.0)
R.hit('scale-shelf', C - 0.9, 0.8, 0.85, C, 3.6, 3.7)
R.hit('scale-door', DR0 - 0.1, D - 0.3, 0.0, DR1 + 0.1, D - 0.2, 3.0)
R.wind(((AT0 + AT1) / 2 - 1.5, D + 1.0, 3.2), wide=0.25, fall=0.25, n=9, ink=('#ffc4d0', '#f5a0b4', '#fff0f2'), scale=0.7)
R.camera(target=[[0.238, 0.551], [0.776, 0.551], [0.997, 0.942], [0.013, 0.942]])
XM = (ST0 + ST1) / 2
RIDES = {
    'stairs-down': modern.ride(R, (2, 2), [(XM, SY0 - 0.35, 0.0)] +
                               [(XM, SY0 + TREAD * (k + 0.55), -RISE * (k + 1)) for k in range(9)],
                               clip=(XM, SY0 - 0.02, 0.0)),
    'stairs-up': modern.escalator_up_ride(R, (12, 3), ES0 + 0.1, ES1 - 0.1, D - 1.9, D + 2.6, 4.0),
}
R.finish(spots, spawn=[7, 9], meta={'rides': RIDES})
