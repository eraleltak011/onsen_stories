"""スーパー (market) — clay diorama. A small neighborhood grocery on the prefectural road.

Back: a window onto a garden lane under a green-and-cream striped valance, a bread shelf in front.
Left: tiered produce crates. Right: a mint milk cooler and the checkout counter with a brass register.

Run:  blender --background --python blender/market.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import goods  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('market', 'スーパー', 'かごを手に、棚から好きなものをえらぶ。青果、焼きたての丸パン、びんの牛乳、真鍮色のレジ。',
         cols=16, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
mint = R.mat('mint', '#9cc2a4', rough=0.3, coat=0.7, bump=0.15)
inner = R.mat('cool_inner', '#eef6ea', emit=clay.hexrgb('#dff4e6'), emit_strength=0.9)
milk = R.mat('milk', '#fbf8f0', rough=0.2, coat=0.8, bump=0.05, sss=0.3)
green = R.mat('awning_green', '#5f8f55', rough=0.8, bump=0.3, sheen=0.6)
bread = R.mat('bread', '#d9934a', rough=0.5, coat=0.4, bump=0.6, scale=12)
veg = {k: R.mat(f'veg_{k}', h, rough=0.3, coat=0.6, bump=0.3) for k, h in
       (('tomato', '#d8402e'), ('cabbage', '#a8c86a'), ('broccoli', '#4f8a3a'), ('carrot', '#ec8a2e'),
        ('eggplant', '#7a4a7a'), ('onion', '#e8c070'), ('radish', '#f2efe6'))}
sky = R.mat('sky', '#f3dcb0', emit=clay.hexrgb('#ffe0a8'), emit_strength=1.0)
hydr = R.mat('hydrangea', '#8f8fd8', bump=0.5, scale=20)

WX0, WX1, WZ0, WZ1 = 3.0, 11.6, 1.3, 3.6
R.floor_tiles(M['tile_a'], M['tile_b'], size=1.0)
R.back_wall(gaps=[(WX0, WX1, WZ0, WZ1)], z_beam=(4.2,))
R.side_walls()
R.roof()

# ---------------------------------------------------------------- window + garden lane + striped valance
rbox('win_sill', WX0 - 0.1, D - 0.25, WZ0 - 0.12, WX1 + 0.1, D, WZ0, M['wood'], r=0.04)
for k in range(5):
    x = WX0 + k * (WX1 - WX0) / 4
    rbox(f'win_mullion_{k}', x - 0.08, D - 0.22, WZ0, x + 0.08, D, WZ1, M['wood'], r=0.03)
rbox('lane_sky', WX0 - 3, D + 4.0, 0, WX1 + 3, D + 4.1, 4.4, sky, r=0.02)
for i in range(4):
    x = WX0 + 1.0 + i * 2.4
    rbox(f'lane_house_{i}', x - 0.9, D + 3.0, 0, x + 0.9, D + 3.6, 2.6, M['plaster'], r=0.04)
    blob(f'lane_roof_{i}', x, D + 3.3, 2.75, 1.2, 0.6, 0.25, M['roof'])
for i in range(14):
    cyl(f'lane_fence_{i}', WX0 + 0.2 + i * 0.62, D + 1.8, 0, 1.4, 0.07, M['wood_light'], verts=8)
for i in range(6):
    blob(f'lane_hydrangea_{i}', WX0 + 0.6 + i * 1.5, D + 1.0, 0.6, 0.55, 0.45, 0.45, hydr if i % 2 else M['moss'])
cyl('lane_sakura_trunk', WX0 + 0.8, D + 1.4, 0, 2.4, 0.1, M['wood_dark'], verts=8, r_top=0.06)
for i in range(16):
    a = i * 2.39
    blob(f'lane_sakura_{i}', WX0 + 0.8 + 0.8 * math.cos(a) * (0.4 + (i % 4) * 0.2), D + 1.4, 2.6 + 0.4 * math.sin(a),
         0.45, 0.4, 0.38, M['pink'] if i % 3 else M['blossom_white'])
clay.point_light('lane_sun', ((WX0 + WX1) / 2, D + 1.5, 3.5), 700, color=(1, 0.88, 0.65), radius=2.5)
n = 10
for k in range(n):
    x0 = WX0 - 0.3 + k * (WX1 - WX0 + 0.6) / n
    rbox(f'valance_{k}', x0 + 0.02, D - 0.45, 3.35, x0 + (WX1 - WX0 + 0.6) / n - 0.02, D - 0.38, 4.0,
         green if k % 2 == 0 else M['paper'], r=0.05)
rbox('valance_rod', WX0 - 0.4, D - 0.5, 3.98, WX1 + 0.4, D - 0.36, 4.08, M['wood_dark'], r=0.03)

# ---------------------------------------------------------------- bread shelf (back centre): open two-tier rack
BX0, BX1 = 7.2, 11.4
BY0, BY1 = D - 1.0, D - 0.3
for x in (BX0, BX1 - 0.12):
    rbox(f'bread_side_{x}', x, BY0, 0.1, x + 0.12, BY1, 2.0, M['wood'], r=0.03)
rbox('bread_back', BX0, BY1 - 0.06, 0.1, BX1, BY1, 2.0, M['wood_dark'], r=0.02)
rbox('bread_kick', BX0, BY0, 0.1, BX1, BY0 + 0.08, 0.35, M['wood'], r=0.02)
for z in (0.35, 1.05, 1.75):
    rbox(f'bread_board_{z}', BX0 + 0.1, BY0, z, BX1 - 0.1, BY1, z + 0.07, M['wood_light'], r=0.02)
rbox('bread_crest', BX0 - 0.05, BY0 - 0.02, 2.0, BX1 + 0.05, BY1, 2.12, M['wood'], r=0.03)
G = goods.Goods(R)
z = 0.42                                                       # bottom: baskets of buns and a pile of loaves
top = G.basket('bun_basket_a', BX0 + 0.25, BY0 + 0.08, BX0 + 1.55, BY1 - 0.12, z)
for k in range(5):
    G.bun(f'bun_a_{k}', BX0 + 0.45 + (k % 3) * 0.42, BY0 + 0.25 + (k // 3) * 0.28, top - 0.04, s=0.95)
top = G.basket('bun_basket_b', BX0 + 1.7, BY0 + 0.08, BX0 + 3.0, BY1 - 0.12, z)
for k in range(4):
    G.croissant(f'crois_low_{k}', BX0 + 1.95 + (k % 2) * 0.55, BY0 + 0.25 + (k // 2) * 0.25, top - 0.04, s=1.0, rot=0.2 * k)
for k in range(3):
    G.loaf(f'loaf_low_{k}', BX0 + 3.35 + (k % 2) * 0.12, BY0 + 0.35, z + k * 0.2, s=0.9, rot=0.1 * k)
z = 1.12                                                       # middle: loaves and buns
for k in range(4):
    G.loaf(f'loaf_mid_{k}', BX0 + 0.55 + k * 0.62, BY0 + 0.35, z, s=1.0, rot=0.05 * (k - 1.5))
for k in range(2):
    G.bun(f'bun_mid_{k}', BX0 + 3.15 + k * 0.42, BY0 + 0.35, z, s=1.0)
z = 1.82                                                       # top: croissants on a tray, a vase
rbox('bread_tray', BX0 + 0.3, BY0 + 0.1, z, BX0 + 2.4, BY1 - 0.1, z + 0.04, G.c['brass'], r=0.01)
for k in range(4):
    G.croissant(f'crois_top_{k}', BX0 + 0.6 + k * 0.48, BY0 + 0.35, z + 0.04, s=1.05, rot=0.15 * (k - 1.5))
blob('bread_vase', BX1 - 0.8, BY0 + 0.35, z + 0.25, 0.25, 0.25, 0.4, M['celadon'])
for k in range(5):
    blob(f'bread_vase_bloom_{k}', BX1 - 0.8 + 0.12 * math.cos(k * 1.3), BY0 + 0.35, z + 0.6 + 0.06 * (k % 2), 0.14, 0.14, 0.12,
         M['blossom_white'] if k % 2 else M['pink'])
top = G.basket('baguette_basket', BX1 + 0.05, BY0 + 0.05, BX1 + 0.65, BY1 - 0.05, 0.1, h=0.55)  # baguettes standing
for k in range(4):
    G.baguette(f'baguette_{k}', BX1 + 0.2 + (k % 2) * 0.25, BY0 + 0.25 + (k // 2) * 0.2, 0.25, s=1.0, tilt=0.12 + 0.08 * k,
               rot=0.6 * k)
R.block('rear-bread-shelf', BX0 - 0.1, D - 1.2, BX1 + 0.7, D)

# ---------------------------------------------------------------- produce crates (left, tiered), heaped by hand
TIERS = ((0.05, 1.75, 0.6, ('tomato', 'apple', 'sweet_potato')),
         (0.05, 1.4, 1.3, ('carrot', 'eggplant', 'radish')),
         (0.05, 1.05, 2.0, ('cabbage', 'broccoli', 'lettuce')))
STEP = {'tomato': 0.27, 'apple': 0.3, 'sweet_potato': 0.34, 'carrot': 0.26, 'eggplant': 0.34, 'radish': 0.3,
        'cabbage': 0.5, 'broccoli': 0.36, 'lettuce': 0.45, 'onion': 0.27}
Y0, Y1 = 3.3, D - 0.4
for k, (x0, x1, z, kinds) in enumerate(TIERS):
    rbox(f'produce_tier_{k}', x0, Y0 - 0.1, z - 0.55, x1, Y1 + 0.1, z, M['wood'], r=0.05)
    rbox(f'produce_tier_lip_{k}', x1 - 0.06, Y0 - 0.1, z - 0.15, x1 + 0.02, Y1 + 0.1, z + 0.05, M['wood_dark'], r=0.02)
    span = (Y1 - Y0) / 3
    for q, kind in enumerate(kinds):
        a, b = Y0 + q * span + 0.04, Y0 + (q + 1) * span - 0.04
        cx0, cx1 = x1 - 0.9, x1 - 0.04
        floor = G.crate(f'crate_{k}_{q}', cx0, a, cx1, b, z, h=0.3)
        G.heap(f'heap_{k}_{q}', kind, cx0 + 0.08, a + 0.08, cx1 - 0.08, b - 0.08, floor, rows=2, step=STEP[kind])
        rbox(f'price_card_{k}_{q}', cx1 - 0.02, (a + b) / 2 - 0.22, z + 0.05, cx1 + 0.02, (a + b) / 2 + 0.22, z + 0.3, M['paper'], r=0.01)
        rbox(f'price_ink_{k}_{q}', cx1 + 0.015, (a + b) / 2 - 0.14, z + 0.12, cx1 + 0.03, (a + b) / 2 + 0.14, z + 0.18, G.c['ink'], r=0.004)
R.block('left-produce-shelves', 0.0, 3.0, 1.85, D)

# ---------------------------------------------------------------- milk cooler (glass door, lit inside) + checkout (right)
FX0, FX1, FY0 = 12.9, 14.6, D - 1.4
rbox('cooler_back', FX0, D - 0.35, 0.2, FX1, D - 0.2, 3.0, mint, r=0.06)
for x in (FX0, FX1 - 0.15):
    rbox(f'cooler_side_{x}', x, FY0, 0.2, x + 0.15, D - 0.2, 3.0, mint, r=0.06)
rbox('cooler_base', FX0, FY0, 0.2, FX1, D - 0.2, 0.9, mint, r=0.08)
rbox('cooler_top', FX0, FY0, 2.85, FX1, D - 0.2, 3.0, mint, r=0.08)
rbox('cooler_grille', FX0 + 0.25, FY0 - 0.04, 0.35, FX1 - 0.25, FY0, 0.7, M['charcoal'], r=0.02)
rbox('cooler_inside', FX0 + 0.15, D - 0.37, 0.9, FX1 - 0.15, D - 0.33, 2.85, inner, r=0.01)
for j, z in enumerate((2.2, 1.55, 0.9)):
    rbox(f'cooler_shelf_{j}', FX0 + 0.15, FY0 + 0.1, z - 0.04, FX1 - 0.15, D - 0.35, z, M['white'], r=0.01)
    for i in range(3):
        for r_ in range(2):
            G.milk_bottle(f'milk_{j}_{i}_{r_}', FX0 + 0.42 + i * 0.43, FY0 + 0.35 + r_ * 0.38, z, s=1.0)
rbox('cooler_door_frame', FX0 + 0.1, FY0 - 0.08, 0.9, FX1 - 0.1, FY0 + 0.02, 2.85, M['white'], r=0.04)
rbox('cooler_door_glass', FX0 + 0.2, FY0 - 0.07, 1.0, FX1 - 0.2, FY0 - 0.05, 2.75, clay.glass(), r=0.01)
rbox('cooler_handle', FX1 - 0.32, FY0 - 0.16, 1.4, FX1 - 0.24, FY0 - 0.08, 2.2, G.c['brass'], r=0.03)
clay.point_light('cooler_light', ((FX0 + FX1) / 2, FY0 + 0.4, 2.6), 30, color=(0.9, 1.0, 0.95), radius=0.3)
props.plant('cooler_plant', (FX0 + FX1) / 2, D - 0.8, z=3.0, size=0.9)
R.block('milk-fridge-foot', FX0 - 0.1, FY0 - 0.2, C, D)
KX0, KY0, KY1 = 14.2, 3.2, 8.6
rbox('checkout', KX0, KY0, 0.1, C - 0.05, KY1, 1.25, M['wood'], r=0.06)
for k in range(int((KY1 - KY0) / 0.45)):                      # board panelling on the customer side
    rbox(f'checkout_panel_{k}', KX0 - 0.03, KY0 + 0.1 + k * 0.45, 0.2, KX0 + 0.01, KY0 + 0.13 + k * 0.45, 1.15, M['wood_dark'], r=0.005)
rbox('checkout_top', KX0 - 0.1, KY0 - 0.1, 1.25, C, KY1 + 0.1, 1.37, M['wood_light'], r=0.05)
REG = (C - 0.95, 6.0)
G.register('register', REG[0], REG[1], 1.37, s=0.95, face=-1)
for i in range(3):
    G.paper_bag(f'paper_bag_{i}', C - 0.55, 7.3 + i * 0.42, 1.37, s=0.9 + 0.1 * (i % 2), rot=0.1 * i)
cyl('checkout_vase', C - 0.7, 4.0, 1.37, 1.75, 0.15, M['white'], verts=16, r_top=0.11)
for i in range(7):
    a = i * 0.9
    blob(f'checkout_flower_{i}', C - 0.7 + 0.16 * math.cos(a), 4.0 + 0.08 * math.sin(a), 2.0 + 0.1 * (i % 3), 0.14, 0.14, 0.12,
         G.c['label'])
for i in range(4):
    G.apple(f'counter_apple_{i}', KX0 + 0.35, 4.6 + i * 0.3, 1.37, s=0.9)
R.block('right-checkout-counter', KX0 - 0.1, KY0 - 0.1, C, KY1 + 0.1)

R.lamp(0.0, 9.2, sgn=1)
R.lamp(0.0, 2.2, sgn=1)
R.lamp(C, 9.2, sgn=-1)
R.lamp(C, 2.2, sgn=-1)

R.front_rail((5.0, 11.0))
R.lights(key=3.4, fill=300, rim=220)
src = {s['id']: s for s in __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'market.json')))['spots']}
spots = []
for sid, at in (('entry', [7, 9]), ('produce', [2, 4]), ('bread', [9, 2]), ('milk', [13, 3]), ('checkout', [13, 5]),
                ('town-door', [7, 10])):
    sp = {k: v for k, v in src[sid].items() if k != 'hit'}
    sp['at'] = at
    spots.append(sp)
R.opening('town-door', (5.1, -0.3, 0), (10.9, -0.3, 1.3))
R.camera(target=[[0.235, 0.514], [0.806, 0.514], [0.96, 0.924], [0.046, 0.924]])
R.finish(spots, spawn=[7, 9])
