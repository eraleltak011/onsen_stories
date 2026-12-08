"""涼み中庭 (courtyard) — clay diorama. A small cooling-off garden off the hallway.

Back: bamboo fence with a decorative gate, a red maple (left), a stone lantern, rocks and shrubs,
a sunset sky and treeline. Right: a roofed veranda with a bench, towels and a wind chime.
Front: stone steps back to the hallway.

Run:  blender --background --python blender/courtyard.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('courtyard', '涼み中庭', '湯上がりの風と、小さな風鈴。紅葉と石灯籠、軒下の腰掛け。', cols=14, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
flag_a = R.mat('flag_a', '#c9a685', rough=0.3, coat=0.6, bump=0.6, scale=4)
flag_b = R.mat('flag_b', '#b48f72', rough=0.3, coat=0.6, bump=0.6, scale=4)
flag_c = R.mat('flag_c', '#d6b997', rough=0.3, coat=0.6, bump=0.6, scale=4)
gravel = R.mat('gravel', '#7c6656', rough=0.9, bump=1.0, scale=40)
rock = R.mat('c_rock', '#9a8f86', rough=0.55, bump=0.8, scale=3)
bamboo = R.mat('bamboo', '#c9a86a', rough=0.5, coat=0.3, bump=0.3)
pine = R.mat('pine', '#4f7a3a', bump=0.6, scale=10, sss=0.1)
pine_b = R.mat('pine_b', '#6a9444', bump=0.6, scale=10, sss=0.1)
trunk = R.mat('trunk', '#7a5238', bump=0.8, scale=8)
sky_lo = R.mat('sky_lo', '#f2a27a', emit=clay.hexrgb('#ff9060'), emit_strength=1.3)
sky_hi = R.mat('sky_hi', '#8f7ab8', emit=clay.hexrgb('#8a70b0'), emit_strength=1.0)
hill = R.mat('hill', '#5d5a82', rough=0.9, bump=0.3)
chime_blue = R.mat('chime_blue', '#5f8fc8', bump=0.1, sss=0.3)

# ---------------------------------------------------------------- ground: big wet flagstones
rbox('ground', -0.1, -0.1, -0.25, C + 0.1, D + 0.6, 0.0, gravel, r=0.03)
for j in range(int(D / 1.05) + 1):
    for i in range(-1, int(C / 1.05) + 1):
        x = i * 1.05 + (0.52 if j % 2 else 0) + clay.RNG.uniform(-0.1, 0.1)
        y = j * 1.05 + clay.RNG.uniform(-0.1, 0.1)
        if 0.2 < x < C - 0.2 and 0.2 < y < D - 0.2:
            w, d = clay.RNG.uniform(0.86, 0.98), clay.RNG.uniform(0.82, 0.96)
            fl = rbox(f'flag_{j}_{i}', -w / 2, -d / 2, -0.05, w / 2, d / 2, 0.05, (flag_a, flag_b, flag_c)[(i * 2 + j) % 3],
                      r=0.14, wobble=0.025)
            fl.location, fl.rotation_euler = (x, y, 0.03), (0, 0, clay.RNG.uniform(-0.18, 0.18))

# ---------------------------------------------------------------- sky, hills, treeline, fence, gate
rbox('sky_low', -12, D + 4.0, -2, C + 12, D + 4.1, 3.2, sky_lo, r=0.02)
rbox('sky_high', -12, D + 4.0, 3.2, C + 12, D + 4.1, 14.0, sky_hi, r=0.02)
sky_mid = R.mat('sky_mid', '#e98a86', emit=clay.hexrgb('#f07a78'), emit_strength=1.1)
cloud = R.mat('cloud', '#ffd2b0', emit=clay.hexrgb('#ffc4a0'), emit_strength=1.2)
rbox('sky_mid', -12, D + 3.95, 3.2, C + 12, D + 4.0, 5.2, sky_mid, r=0.02)
for i, (x, z, w) in enumerate(((-1.5, 5.6, 4.0), (4.5, 6.4, 5.0), (11.5, 5.4, 4.2), (16.5, 6.8, 3.5))):
    for t in range(3):
        blob(f'cloud_{i}_{t}', x + (t - 1) * w * 0.3, D + 3.9, z + 0.15 * (t % 2), w * 0.45, 0.1, 0.55, cloud)
for i, (x, w, h) in enumerate(((2.0, 6, 3.4), (8.5, 7, 4.0), (14.0, 6, 3.2))):
    blob(f'hill_{i}', x, D + 3.6, 1.6, w, 0.6, h, hill)
for i in range(11):
    blob(f'treeline_{i}', -0.5 + i * 1.5, D + 2.2, 2.9 + 0.3 * math.sin(i * 1.3), 1.8, 0.9, 1.2, pine if i % 2 else pine_b)
FY = D + 0.35
GX0, GX1 = 8.3, 10.2                                          # decorative gate, spot [9,0]
for i in range(int((C + 0.6) / 0.22)):
    x = -0.3 + i * 0.22
    if GX0 - 0.1 < x < GX1 + 0.1 or x > 10.6:
        continue
    cyl(f'fence_{i}', x, FY, 0, 2.5 + 0.1 * math.sin(i * 1.9), 0.09, bamboo, verts=10)
for z in (0.9, 1.9):
    rbox(f'fence_rail_{z}', -0.3, FY - 0.14, z, 10.6, FY - 0.08, z + 0.08, trunk, r=0.03)
for x in (GX0, GX1):
    rbox(f'gate_post_{x}', x - 0.14, FY - 0.14, 0, x + 0.14, FY + 0.14, 3.1, M['wood'], r=0.05)
rbox('gate_lintel', GX0 - 0.35, FY - 0.16, 2.95, GX1 + 0.35, FY + 0.16, 3.2, M['wood'], r=0.05)
for k in range(2):
    x0 = GX0 + 0.14 + k * (GX1 - GX0 - 0.28) / 2
    rbox(f'gate_door_{k}', x0 + 0.02, FY - 0.05, 0.1, x0 + (GX1 - GX0 - 0.28) / 2 - 0.02, FY + 0.05, 2.5,
         M['wood_light'], r=0.03)

# maple (back left) over a mossy rock bed
cyl('maple_trunk', 1.6, D - 0.6, 0, 2.6, 0.2, trunk, verts=10, r_top=0.1)
for i, (x1, z1) in enumerate(((0.6, 3.2), (2.9, 3.4), (1.2, 3.6), (3.6, 2.9))):   # limbs
    limb = cyl(f'maple_limb_{i}', 0, 0, 0, math.hypot(x1 - 1.6, z1 - 2.3), 0.07, trunk, verts=8, r_top=0.04)
    limb.location = (1.6, D - 0.6, 2.3)
    limb.rotation_euler = (0, math.atan2(x1 - 1.6, z1 - 2.3), 0)
for i in range(78):
    a, rr = i * 2.39, 0.25 + (i % 7) * 0.2
    blob(f'maple_{i}', 2.0 + 1.9 * rr * math.cos(a), D - 0.6 + 0.7 * math.sin(a * 0.7), 3.1 + 0.75 * math.sin(a * 1.3) + 0.2 * (i % 3),
         0.6, 0.5, 0.42, (M['maple'], M['maple_b'], R.mat('maple_c', '#d8502e', rough=0.6, sss=0.25))[i % 3])
for i in range(9):                                            # fallen leaves on the stones
    blob(f'fallen_leaf_{i}', 1.2 + (i * 1.37) % 5.5, 2.0 + (i * 2.11) % 6.0, 0.13, 0.16, 0.12, 0.02, M['maple'] if i % 2 else M['maple_b'],
         rot=(0, 0, i * 0.8))
for i, (x, y, s) in enumerate(((0.7, D - 1.2, 1.0), (2.2, D - 0.8, 0.9), (0.5, 7.5, 0.9), (0.4, 6.0, 0.8), (3.4, D - 0.5, 0.8))):
    blob(f'bed_rock_{i}', x, y, 0.4 * s, 0.9 * s, 0.75 * s, 0.7 * s, rock)
    blob(f'bed_shrub_{i}', x + 0.4, y + 0.2, 0.45, 0.6, 0.5, 0.5, M['moss'])
R.block('maple-bed', 0.0, D - 1.9, 2.4, D)
R.block('left-garden-rocks', 0.0, 5.2, 0.95, D - 1.9)

# stone lantern + rocks along the fence
LX, LY = 6.6, D - 0.5
cyl('slantern_base', LX, LY, 0.0, 0.3, 0.42, rock, verts=8)
cyl('slantern_pole', LX, LY, 0.3, 1.0, 0.14, rock, verts=8)
rbox('slantern_box', LX - 0.34, LY - 0.34, 1.0, LX + 0.34, LY + 0.34, 1.6, rock, r=0.05)
rbox('slantern_fire', LX - 0.22, LY - 0.36, 1.08, LX + 0.22, LY + 0.2, 1.52, M['lamp'], r=0.03)
cyl('slantern_roof', LX, LY, 1.6, 1.95, 0.6, rock, verts=8, r_top=0.08)
clay.point_light('slantern_light', (LX, LY - 0.8, 1.3), 70, color=(1, 0.66, 0.34), radius=0.3)
R.glow(LX, LY - 0.3, 1.3)
for i, (x, s) in enumerate(((4.9, 1.0), (8.0, 0.9), (11.3, 0.7))):
    blob(f'back_rock_{i}', x, D - 0.4, 0.4 * s, 1.0 * s, 0.75 * s, 0.75 * s, rock)
    blob(f'back_shrub_{i}', x + 0.7, D - 0.2, 0.45, 0.7, 0.5, 0.55, M['moss'])
R.block('back-rocks', 3.9, D - 0.9, 8.8, D)
# tsukubai: a stone basin fed by a bamboo spout, among the back rocks
TX = 4.3
blob('tsukubai', TX, D - 0.55, 0.32, 0.85, 0.85, 0.55, rock)
cyl('tsukubai_water', TX, D - 0.55, 0.52, 0.6, 0.27, M['water'], verts=24)
spout = cyl('kakehi', 0, 0, 0, 0.9, 0.05, bamboo, verts=10)
spout.location, spout.rotation_euler = (TX + 0.15, D - 0.15, 1.0), (math.radians(-60), 0, math.radians(10))
cyl('kakehi_post', TX + 0.2, D - 0.1, 0.0, 1.05, 0.06, bamboo, verts=10)
cyl('hishaku_handle', TX - 0.2, D - 0.55, 0.62, 0.66, 0.02, bamboo, verts=6, rot=(0, math.pi / 2, 0)).location = (TX - 0.05, D - 0.6, 0.64)
cyl('hishaku_cup', TX + 0.25, D - 0.6, 0.6, 0.72, 0.07, bamboo, verts=12)
# ferns and low shrubs tucked along the side walls and the fence foot
fern = R.mat('fern', '#5e8b3e', rough=0.7, sss=0.2, bump=0.5, scale=12)
for i, (x, y) in enumerate(((0.25, 1.2), (0.25, 3.6), (0.3, 4.8), (C - 0.25, 1.0), (C - 0.25, 3.2), (C - 0.3, 5.4))):
    for t in range(5):
        a = t * 1.25
        blob(f'fern_{i}_{t}', x + 0.18 * math.cos(a), y + 0.25 * math.sin(a), 0.3, 0.12, 0.55, 0.18, fern, rot=(0.6 * math.sin(a), 0, a))
    blob(f'fern_rock_{i}', x, y + 0.45, 0.12, 0.35, 0.28, 0.22, rock)
for i in range(10):
    blob(f'fence_moss_{i}', 2.6 + i * 0.85, D + 0.05, 0.15, 0.7, 0.35, 0.3, M['moss'] if i % 2 else fern)
lx2, ly2 = 7.9, D - 1.0
rbox('glantern', lx2 - 0.2, ly2 - 0.2, 0, lx2 + 0.2, ly2 + 0.2, 0.55, M['wood_dark'], r=0.04)
rbox('glantern_glow', lx2 - 0.15, ly2 - 0.22, 0.1, lx2 + 0.15, ly2 + 0.15, 0.48, M['lamp'], r=0.03)
clay.point_light('glantern_light', (lx2, ly2 - 0.5, 0.4), 40, color=(1, 0.66, 0.34), radius=0.2)
R.glow(lx2, ly2, 0.3)

# ---------------------------------------------------------------- veranda with bench + wind chime (back right)
VX0, VY0 = 10.8, D - 2.2
rbox('veranda_back', VX0, D - 0.1, 0, C + 0.3, D + 0.2, 3.6, M['wood'], r=0.04)
for i in range(8):
    x = VX0 + 0.2 + i * 0.42
    rbox(f'veranda_board_{i}', x - 0.18, D - 0.16, 0.2, x + 0.18, D - 0.1, 3.4, M['wood_light'] if i % 2 else M['wood'], r=0.02)
for x in (VX0 + 0.15, C - 0.15):
    rbox(f'veranda_post_{x:.1f}', x - 0.14, VY0 - 0.14, 0, x + 0.14, VY0 + 0.14, 3.6, M['wood'], r=0.05)
rbox('veranda_beam', VX0 - 0.2, VY0 - 0.2, 3.5, C + 0.3, VY0 + 0.12, 3.75, M['wood'], r=0.05)
for i in range(9):
    y = VY0 - 0.3 + i * 0.32
    blob(f'veranda_roof_{i}', (VX0 + C) / 2, y, 3.95 + 0.1 * (i % 2), (C - VX0) / 2 + 0.6, 0.25, 0.14, M['roof'],
         rot=(0.25, 0, 0))
props.bench('veranda_bench', 12.4, D - 0.9, length=2.4)
for t in range(2):
    rbox(f'veranda_towel_{t}', 11.9, D - 1.15, 0.52 + t * 0.14, 12.7, D - 0.65, 0.64 + t * 0.14, P['terry'], r=0.06)
blob('veranda_vase', 13.3, D - 0.9, 0.7, 0.3, 0.3, 0.38, P['pot_clay'])
CH = (C - 0.6, VY0 - 0.05, 2.9)
cyl('chime_string', CH[0], CH[1], CH[2] + 0.1, 3.5, 0.01, M['white'], verts=6)
blob('chime_bell', CH[0], CH[1], CH[2], 0.28, 0.28, 0.32, M['brass'])
rbox('chime_strip', CH[0] - 0.08, CH[1] - 0.01, CH[2] - 0.85, CH[0] + 0.08, CH[1] + 0.01, CH[2] - 0.2, chime_blue, r=0.01)
for k, x in enumerate((VX0 + 0.8, C - 1.4)):
    cyl(f'veranda_chochin_cord_{k}', x, VY0, 3.15, 3.5, 0.01, M['charcoal'], verts=6)
    blob(f'veranda_chochin_{k}', x, VY0, 2.9, 0.36, 0.36, 0.5, M['lamp'])
    clay.point_light(f'veranda_chochin_light_{k}', (x, VY0 - 0.2, 2.85), 25, color=(1, 0.68, 0.38), radius=0.15)
for k in range(2):
    rbox(f'geta_{k}', 11.7 + k * 0.32, D - 1.75, 0.0, 11.95 + k * 0.32, D - 1.25, 0.08, M['wood_light'], r=0.03)
    rbox(f'geta_strap_{k}', 11.76 + k * 0.32, D - 1.62, 0.08, 11.89 + k * 0.32, D - 1.55, 0.13, M['vermilion'], r=0.02)
R.block('recessed-bench', 11.2, D - 1.9, C, D)
R.block('bench-foot', 13.1, VY0 - 0.3, C, VY0 + 0.3)

# ---------------------------------------------------------------- low side walls with lanterns
SIDE_H = 2.6
for side, x0, x1 in (('l', -0.3, 0.0), ('r', C, C + 0.3)):
    rbox(f'{side}_wall', x0, -0.15, 0, x1, D + 0.2, SIDE_H, M['plaster'], r=0.04)
    rbox(f'{side}_cap', x0 - 0.06, -0.2, SIDE_H, x1 + 0.06, D + 0.25, SIDE_H + 0.18, M['wood'], r=0.05)
    for y in (-0.05, D / 2, D + 0.1):
        rbox(f'{side}_post_{y}', x0 - 0.05, y - 0.16, 0, x1 + 0.05, y + 0.16, SIDE_H + 0.5, M['wood'], r=0.05)
R.lamp(0.0, 7.5, z=2.1, sgn=1, energy=80)
R.lamp(C, 6.5, z=2.1, sgn=-1, energy=80)

# ---------------------------------------------------------------- front steps + lights
R.front_rail((6.0, 9.0), step=False)
for k in range(2):
    rbox(f'front_step_{k}', 6.05 + k * 0.1, -0.6 + k * 0.25, -0.1, 8.95 - k * 0.1, -0.3 + k * 0.25, 0.02 + k * 0.02, rock, r=0.05)
clay.sun('key', (math.radians(62), math.radians(-18), math.radians(-35)), 3.2, color=(1, 0.76, 0.6), angle=8)
clay.area_light('fill', (C / 2, 0, 8), (math.radians(25), 0, 0), 12, 260, color=(1, 0.82, 0.74))
clay.area_light('rim', (C / 2, D + 2, 5), (math.radians(-40), 0, 0), 12, 260, color=(1, 0.66, 0.6))

spots = [
    {'id': 'entry', 'label': '中庭の石段', 'at': [7, 10], 'note': '丸い石段を上がると、夕焼けがのぞく小さな庭。'},
    {'id': 'stones', 'label': '紅葉と飛び石', 'at': [3, 4], 'note': '土をこねたような敷石の向こうに、手のひらサイズの紅葉。'},
    {'id': 'lantern', 'label': '石灯籠', 'at': [6, 2], 'note': '丸い窓から橙色の灯り。敷石にもほのかに映っている。'},
    {'id': 'bench', 'label': '木の腰掛け', 'at': [11, 2], 'note': '軒下の木の腰掛け。湯上がりの手ぬぐいが畳んである。'},
    {'id': 'wind-chime', 'label': '軒下の風鈴', 'at': [13, 3], 'note': '青い短冊のついた金色の風鈴。見上げると夕空が広がる。'},
    {'id': 'scale-garden-gate', 'label': '庭の木戸', 'at': [9, 0], 'note': '飾りの木戸。縁側廊下へ戻るときは入口の石段へ。'},
]
R.sway(-0.3, D - 1.6, 2.3, 4.6, D + 0.2, 4.7, amp=3.0)                 # the maple canopy rustles
R.camera()
canopy = R.S((1.9, D - 0.5, 3.0))
R.finish(spots, spawn=[7, 9], meta={
    'anchors': {'prop:chime': R.px(CH)},
    'ambient': {'rocks': [], 'lamps': [R.S(p) + [0.06] for p in R.lamps],
                'wind': {'source': canopy, 'wide': 0.3, 'fall': 0.45, 'n': 14,
                         'ink': ['#e0502c', '#f08a3a', '#c8402a', '#f2b05a'], 'scale': 1.0}},
})
