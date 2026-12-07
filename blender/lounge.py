"""休憩所 (lounge) — clay diorama. Tatami room off the hallway.

Back: glowing shoji with leaf shadows, a tea cupboard (left) and a rounded milk fridge (right).
Left: low bench with an indigo cushion. Right: bench with folded towels. Lanterns on both walls.

Run:  blender --background --python blender/lounge.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('lounge', '休憩所', '畳の上を歩いて、湯上がりの茶器や牛乳冷蔵庫、障子越しの光を眺める。', cols=14, rows=10)
M, P, C, D = R.M, R.P, R.cols, R.rows
shoji = R.mat('shoji_glow', '#f8e8c4', emit=clay.hexrgb('#ffd59a'), emit_strength=1.0, sss=0.5)
leaf = R.mat('leaf_shadow', '#d9b47a', emit=clay.hexrgb('#e8a860'), emit_strength=0.5)
cream = R.mat('fridge_cream', '#efe3c6', rough=0.3, coat=0.7, bump=0.15)
fgreen = R.mat('fridge_green', '#7fa070', rough=0.3, coat=0.6, bump=0.1)
milk = R.mat('milk', '#fbf8f0', rough=0.2, coat=0.8, bump=0.05, sss=0.3)
inner = R.mat('fridge_inner', '#fff0c8', emit=clay.hexrgb('#ffe2a0'), emit_strength=1.2)
cushion = R.mat('cushion', '#5d6aa0', rough=0.95, bump=0.6, scale=40, sss=0.2)

# ---------------------------------------------------------------- floor, walls, roof
rbox('floor_base', -0.1, -0.1, -0.25, C + 0.1, D + 0.05, 0.0, M['wood_dark'], r=0.03)
R.tatami(0.9, 0.2, C - 0.9, D - 0.9, n_x=5)
for (x0, x1) in ((0.0, 0.9), (C - 0.9, C)):                  # board edges along the walls
    rbox(f'edge_board_{x0}', x0, 0.0, 0, x1, D, 0.1, M['plank'], r=0.03)
rbox('back_board', 0.0, D - 0.9, 0, C, D, 0.1, M['plank_b'], r=0.03)
rbox('front_board', 0.0, 0.0, 0, C, 0.2, 0.1, M['plank_b'], r=0.03)
R.back_wall()
R.side_walls()
R.roof()

# shoji: four panels with a leaf shadow, between the cupboard and the fridge
SX0, SX1 = 4.2, 10.6
rbox('shoji_lintel', SX0 - 0.15, D - 0.2, 3.45, SX1 + 0.15, D - 0.02, 3.65, M['wood_dark'], r=0.04)
rbox('shoji_track', SX0 - 0.15, D - 0.2, 0.2, SX1 + 0.15, D - 0.02, 0.3, M['wood_dark'], r=0.03)
for x in (SX0 - 0.1, SX1 + 0.1):
    rbox(f'shoji_jamb_{x:.1f}', x - 0.1, D - 0.2, 0.2, x + 0.1, D - 0.02, 3.6, M['wood_dark'], r=0.03)
for k in range(4):
    x0 = SX0 + k * (SX1 - SX0) / 4
    x1 = x0 + (SX1 - SX0) / 4
    rbox(f'shoji_paper_{k}', x0 + 0.08, D - 0.12, 0.9, x1 - 0.08, D - 0.08, 3.45, shoji, r=0.02)
    rbox(f'shoji_kick_{k}', x0 + 0.06, D - 0.16, 0.28, x1 - 0.06, D - 0.1, 0.9, M['wood'], r=0.02)
    for i in range(1, 4):
        xx = x0 + i * (x1 - x0) / 4
        rbox(f'shoji_bar_{k}_{i}', xx - 0.025, D - 0.16, 0.9, xx + 0.025, D - 0.12, 3.45, M['wood_light'], r=0.01)
    for j in range(1, 6):
        z = 0.9 + j * (3.45 - 0.9) / 6
        rbox(f'shoji_rail_{k}_{j}', x0 + 0.08, D - 0.16, z - 0.025, x1 - 0.08, D - 0.12, z + 0.025, M['wood_light'], r=0.01)
    rbox(f'shoji_stile_{k}', x0 - 0.05, D - 0.18, 0.28, x0 + 0.05, D - 0.08, 3.5, M['wood'], r=0.02)
for i in range(9):                                            # soft leaf shadows on the paper
    a = i * 2.1
    blob(f'leaf_shadow_{i}', SX0 + 0.8 + (i * 0.71) % (SX1 - SX0 - 1.2), D - 0.07, 1.8 + 1.2 * abs(math.sin(a)),
         0.5, 0.02, 0.28, leaf, rot=(0, a, 0))
clay.point_light('shoji_sun', ((SX0 + SX1) / 2, D + 1.5, 2.2), 900, color=(1, 0.8, 0.5), radius=2.5)

# ---------------------------------------------------------------- tea cupboard (back left)
TX0, TX1, TY = 0.3, 3.9, D - 0.95
rbox('tea_cab', TX0, TY, 0, TX1, D - 0.15, 1.15, M['wood'], r=0.05)
rbox('tea_top', TX0 - 0.05, TY - 0.05, 1.15, TX1 + 0.05, D - 0.1, 1.25, M['wood_light'], r=0.04)
rbox('tea_slats', TX0 + 0.2, TY - 0.02, 0.2, TX0 + 1.8, TY + 0.02, 0.95, M['wood_dark'], r=0.02)
for i in range(3):
    cyl(f'tea_cup_low_{i}', 2.3 + i * 0.45, TY + 0.35, 0.3, 0.55, 0.14, M['celadon'], verts=20)
blob('teapot', 1.4, TY + 0.4, 1.5, 0.55, 0.5, 0.45, M['celadon'])
blob('teapot_lid', 1.4, TY + 0.4, 1.74, 0.2, 0.2, 0.1, M['celadon'])
cl = clay.torus('teapot_handle', 1.4, TY + 0.4, 1.78, 0.2, 0.025, M['wood_dark'])
for i in range(3):
    cyl(f'tea_cup_{i}', 2.2 + i * 0.45, TY + 0.4, 1.25, 1.5, 0.14, M['celadon'], verts=20)
blob('vase', 0.75, TY + 0.4, 1.6, 0.45, 0.45, 0.65, M['celadon'])
for i in range(8):
    blob(f'blossom_{i}', 0.75 + 0.35 * math.cos(i * 0.9), TY + 0.4 + 0.1 * math.sin(i), 2.25 + 0.3 * abs(math.sin(i * 1.7)),
         0.16, 0.16, 0.14, M['pink'])
R.block('tea-cupboard', 0.0, TY - 0.1, 4.0, D)
TEA = (1.4, TY + 0.4, 1.75)

# ---------------------------------------------------------------- milk fridge (back right)
FX0, FX1, FY0 = 10.9, 13.2, D - 1.6
rbox('fridge_body', FX0, FY0, 0.25, FX1, D - 0.2, 2.6, cream, r=0.3)
for x in (FX0 + 0.25, FX1 - 0.25):
    for y in (FY0 + 0.2, D - 0.4):
        cyl(f'fridge_foot_{x}_{y}', x, y, 0, 0.27, 0.08, M['charcoal'], verts=12)
rbox('fridge_door', FX0 + 0.25, FY0 - 0.05, 1.1, FX1 - 0.25, FY0 + 0.1, 2.35, fgreen, r=0.15)
rbox('fridge_glass', FX0 + 0.4, FY0 - 0.08, 1.25, FX1 - 0.4, FY0 + 0.05, 2.2, inner, r=0.08)
for i in range(4):
    cyl(f'milk_{i}', FX0 + 0.6 + i * 0.36, FY0 - 0.1, 1.3, 1.75, 0.12, milk, verts=16, r_top=0.09)
for i in range(3):
    cyl(f'milk_top_{i}', FX0 + 0.75 + i * 0.4, FY0 - 0.05, 1.85, 2.15, 0.11, milk, verts=16, r_top=0.08)
for i in range(4):
    rbox(f'fridge_vent_{i}', FX0 + 0.5, FY0 - 0.04, 0.45 + i * 0.12, FX1 - 0.5, FY0 + 0.02, 0.5 + i * 0.12, fgreen, r=0.02)
props.plant('fridge_plant', (FX0 + FX1) / 2, D - 0.9, z=2.6, size=0.9)
R.block('milk-fridge', 10.8, FY0 - 0.2, C, D)
R.glow((FX0 + FX1) / 2, FY0 - 0.2, 1.7)

# ---------------------------------------------------------------- benches
props.bench('left_bench', 0.55, 5.6, rot=math.pi / 2, length=2.6)
rbox('cushion', 0.15, 5.9, 0.5, 0.95, 6.9, 0.66, cushion, r=0.12)
blob('kettle', 0.55, 4.7, 0.65, 0.4, 0.35, 0.35, M['white'])
R.block('left-bench', 0.0, 4.2, 1.0, 7.0)
props.bench('towel_bench', C - 0.55, 5.0, rot=math.pi / 2, length=2.6)
for t in range(2):
    rbox(f'towel_{t}', C - 0.95, 5.3, 0.52 + t * 0.15, C - 0.15, 6.1, 0.65 + t * 0.15, P['terry'], r=0.07)
R.block('towel-bench', C - 1.0, 3.6, C, 6.4)

# lanterns on the side walls
R.lamp(0.0, 7.6, sgn=1)
R.lamp(C, 7.0, sgn=-1)

# ---------------------------------------------------------------- front + export
R.front_rail((5.0, 9.0))
R.lights(key=3.2, fill=280, rim=220)
spots = [
    {'id': 'entry', 'label': '休憩所入口', 'at': [7, 9], 'note': '板の敷居から、中央がひらけた畳の部屋へ。'},
    {'id': 'tea', 'label': '茶器の棚', 'at': [2, 2], 'note': '柔らかな青釉の急須と湯のみ。棚の端には小さな花器。'},
    {'id': 'shoji', 'label': '障子の前', 'at': [7, 1], 'note': '障子越しの光が、畳に葉の影を落としている。'},
    {'id': 'milk', 'label': '牛乳冷蔵庫', 'at': [11, 2], 'note': '丸みのある古い冷蔵庫。ガラスの向こうに瓶が並ぶ。'},
    {'id': 'bench', 'label': '藍の座布団', 'at': [1, 3], 'note': '低い木の腰掛けに、藍色の座布団が一枚。'},
    {'id': 'towels', 'label': 'タオルの腰掛け', 'at': [12, 5], 'note': '木目の残る腰掛けに、畳んだ白いタオル。'},
]
R.camera()
R.finish(spots, spawn=[7, 8], meta={'anchors': {'loungeTea': R.px(TEA)}})
