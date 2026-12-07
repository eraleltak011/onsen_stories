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
shoji = R.mat('shoji_glow', '#fbe2b4', emit=clay.hexrgb('#ffc47a'), emit_strength=1.45, sss=0.5)
leaf = R.mat('leaf_shadow', '#b07a48', emit=clay.hexrgb('#c8783c'), emit_strength=0.45)
cream = R.mat('fridge_cream', '#efe3c6', rough=0.3, coat=0.7, bump=0.15)
fgreen = R.mat('fridge_green', '#7fa070', rough=0.3, coat=0.6, bump=0.1)
milk = R.mat('milk', '#fbf8f0', rough=0.2, coat=0.8, bump=0.05, sss=0.3)
inner = R.mat('fridge_inner', '#f3ead2', emit=clay.hexrgb('#ffe9bc'), emit_strength=0.45)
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
for i in range(26):                                           # a branch of maple leaves shadowed on the paper
    a = i * 2.1
    x = SX0 + 0.5 + (i * 0.57) % (SX1 - SX0 - 0.8)
    z = 2.3 + 0.9 * math.sin(x * 0.9) + 0.35 * math.sin(a)
    for t in range(3):
        blob(f'leaf_shadow_{i}_{t}', x + 0.12 * math.cos(a + t * 2.1), D - 0.07, z + 0.12 * math.sin(a + t * 2.1),
             0.2, 0.02, 0.09, leaf, rot=(0, a + t * 2.1, 0))
for k in range(5):
    blob(f'branch_shadow_{k}', SX0 + 0.6 + k * 1.2, D - 0.075, 2.5 + 0.9 * math.sin((SX0 + 0.6 + k * 1.2) * 0.9) - 0.15,
         1.3, 0.02, 0.05, leaf, rot=(0, 0.35 * math.cos(k), 0))
# ranma: a carved transom above the shoji
for k, (a, b, c, d) in enumerate(((SX0 - 0.15, SX1 + 0.15, 4.45, 4.58), (SX0 - 0.15, SX0, 3.65, 4.58),
                                   (SX1, SX1 + 0.15, 3.65, 4.58))):
    rbox(f'ranma_frame_{k}', a, D - 0.2, c, b, D - 0.04, d, M['wood_dark'], r=0.03)
rbox('ranma_glow', SX0, D - 0.12, 3.72, SX1, D - 0.08, 4.48, shoji, r=0.01)
for k in range(13):
    x = SX0 + 0.25 + k * (SX1 - SX0 - 0.5) / 12
    blob(f'ranma_wave_{k}', x, D - 0.14, 4.1 + 0.18 * math.sin(k * 1.1), 0.55, 0.05, 0.16, M['wood'], rot=(0, 0.5 * math.cos(k), 0))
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
thermos = R.mat('thermos', '#e9d9b0', rough=0.25, coat=0.8)
cyl('thermos', 3.3, TY + 0.45, 1.25, 1.95, 0.17, thermos, verts=20)
cyl('thermos_band', 3.3, TY + 0.45, 1.45, 1.62, 0.172, M['vermilion'], verts=20)
blob('thermos_top', 3.3, TY + 0.45, 2.0, 0.3, 0.3, 0.14, M['brass'])
for i, h in enumerate(('#7b9a6a', '#b85a3e')):
    cyl(f'tea_caddy_{i}', 0.55 + i * 0.32, TY + 0.6, 0.3, 0.62, 0.12, R.mat(f'caddy_{i}', h, rough=0.3, coat=0.6), verts=16)
rbox('tea_tray', 2.0, TY + 0.15, 1.25, 3.05, TY + 0.7, 1.29, M['wood_dark'], r=0.02)
rbox('scroll_frame', 0.6, D - 0.06, 2.0, 3.6, D - 0.02, 3.2, M['wood_dark'], r=0.02)
rbox('scroll_paper', 0.7, D - 0.08, 2.1, 3.5, D - 0.05, 3.1, M['paper'], r=0.01)
clay.text('scroll_txt', 'ゆっくり', 2.05, D - 0.09, 2.45, 0.32, M['charcoal'])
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
rbox('fridge_shelf', FX0 + 0.42, FY0 - 0.3, 1.72, FX1 - 0.42, FY0 - 0.08, 1.76, M['white'], r=0.01)
coffee = R.mat('coffee_milk', '#b9824e', rough=0.2, coat=0.8, bump=0.05)
for i in range(4):
    cyl(f'milk_{i}', FX0 + 0.6 + i * 0.36, FY0 - 0.2, 1.27, 1.68, 0.12, milk, verts=16, r_top=0.09)
    cyl(f'milk_cap_{i}', FX0 + 0.6 + i * 0.36, FY0 - 0.2, 1.68, 1.72, 0.09, M['vermilion'], verts=12)
for i in range(3):
    cyl(f'milk_top_{i}', FX0 + 0.75 + i * 0.4, FY0 - 0.2, 1.76, 2.12, 0.11, coffee if i != 1 else milk, verts=16, r_top=0.08)
    cyl(f'milk_top_cap_{i}', FX0 + 0.75 + i * 0.4, FY0 - 0.2, 2.12, 2.16, 0.08, M['white'], verts=12)
gp = rbox('fridge_pane', FX0 + 0.35, FY0 - 0.36, 1.2, FX1 - 0.35, FY0 - 0.33, 2.25, clay.glass(), r=0.01)
gp.visible_shadow = False
for k, (a, b, c, d) in enumerate(((FX0 + 0.25, FX0 + 0.4, 1.1, 2.35), (FX1 - 0.4, FX1 - 0.25, 1.1, 2.35),
                                   (FX0 + 0.25, FX1 - 0.25, 2.22, 2.35), (FX0 + 0.25, FX1 - 0.25, 1.1, 1.24))):
    rbox(f'fridge_pane_frame_{k}', a, FY0 - 0.4, c, b, FY0 - 0.05, d, fgreen, r=0.05)
rbox('fridge_handle', FX1 - 0.55, FY0 - 0.5, 1.55, FX1 - 0.47, FY0 - 0.38, 1.95, M['brass'], r=0.03)
rbox('fridge_badge', (FX0 + FX1) / 2 - 0.35, FY0 - 0.07, 0.95, (FX0 + FX1) / 2 + 0.35, FY0 - 0.02, 1.05, M['brass'], r=0.02)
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

# zabuton and a round fan laid on the tatami, a hanging paper lantern
for k, (x, y, rz) in enumerate(((5.6, 4.6, 0.1), (8.6, 4.9, -0.12))):
    zb = rbox(f'zabuton_{k}', -0.5, -0.5, 0.1, 0.5, 0.5, 0.2, cushion if k else R.mat('zabuton_red', '#a8483a', rough=0.95, bump=0.6, scale=40, sheen=0.4), r=0.1)
    zb.location, zb.rotation_euler = (x, y, 0.15), (0, 0, rz)
uchiwa = R.mat('uchiwa', '#f2e6cc', rough=0.8, sss=0.2)
blob('uchiwa_face', 6.4, 3.9, 0.13, 0.55, 0.5, 0.03, uchiwa)
blob('uchiwa_ring', 6.4, 3.9, 0.15, 0.3, 0.27, 0.01, M['indigo'])
rbox('uchiwa_handle', 6.6, 3.45, 0.11, 6.66, 3.75, 0.15, M['wood_light'], r=0.01).rotation_euler = (0, 0, 0.35)
cyl('chochin_cord', C / 2, 5.6, 3.8, 5.0, 0.015, M['charcoal'], verts=6)
blob('chochin', C / 2, 5.6, 3.3, 0.6, 0.6, 0.85, M['lamp'])
for z in (2.9, 3.7):
    cyl(f'chochin_cap_{z}', C / 2, 5.6, z - 0.04, z + 0.04, 0.2, M['wood_dark'], verts=16)
clay.point_light('chochin_light', (C / 2, 5.6, 3.3), 60, color=(1, 0.7, 0.4), radius=0.3)
R.glow(C / 2, 5.6, 3.3)
# more towels and a basket of fans on the towel bench
for t in range(2, 4):
    rbox(f'towel_{t}', C - 0.95, 5.3, 0.52 + t * 0.15, C - 0.15, 6.1, 0.65 + t * 0.15, P['terry'] if t % 2 else cushion, r=0.07)
rbox('fan_basket', C - 0.9, 4.0, 0.52, C - 0.2, 4.7, 0.82, M['rattan'], r=0.08)
for k in range(3):
    blob(f'basket_fan_{k}', C - 0.55 + 0.12 * (k - 1), 4.35, 1.05, 0.04, 0.38, 0.4, (uchiwa, M['pink'], M['celadon'])[k], rot=(0.2 * (k - 1), 0, 0))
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
