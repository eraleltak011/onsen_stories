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

# ---------------------------------------------------------------- bread shelf (back centre)
BX0, BX1 = 7.2, 11.4
rbox('bread_shelf', BX0, D - 1.0, 0.1, BX1, D - 0.3, 1.0, M['wood'], r=0.05)
rbox('bread_shelf_top', BX0, D - 1.0, 1.0, BX1, D - 0.3, 1.1, M['wood_light'], r=0.04)
rbox('bread_shelf_upper', BX0 + 0.2, D - 0.7, 1.1, BX1 - 0.2, D - 0.3, 1.7, M['wood'], r=0.05)
rbox('bread_shelf_upper_top', BX0 + 0.2, D - 0.75, 1.7, BX1 - 0.2, D - 0.25, 1.8, M['wood_light'], r=0.04)
for i in range(7):
    blob(f'bread_low_{i}', BX0 + 0.4 + i * 0.55, D - 0.75, 1.22, 0.42, 0.34, 0.22, bread)
for i in range(6):
    blob(f'bread_high_{i}', BX0 + 0.55 + i * 0.6, D - 0.5, 1.92, 0.4, 0.32, 0.22, bread)
blob('bread_vase', BX0 + 2.1, D - 0.5, 2.15, 0.25, 0.25, 0.32, M['celadon'])
R.block('rear-bread-shelf', BX0 - 0.1, D - 1.2, BX1 + 0.1, D)

# ---------------------------------------------------------------- produce crates (left, tiered)
for k, (x0, x1, z) in enumerate(((0.05, 1.7, 0.6), (0.05, 1.35, 1.3), (0.05, 1.0, 2.0))):
    rbox(f'produce_tier_{k}', x0, 3.2, z - 0.55, x1, D - 0.3, z, M['wood'], r=0.05)
    kinds = list(veg)
    for j in range(7):
        y = 3.5 + j * (D - 3.9) / 7
        kind = kinds[(j + k * 3) % len(kinds)]
        for q in range(3):
            blob(f'veg_{k}_{j}_{q}', x1 - 0.25 - q * 0.3, y + 0.15 * (q % 2), z + 0.15, 0.24, 0.24, 0.2, veg[kind])
R.block('left-produce-shelves', 0.0, 3.0, 1.85, D)

# ---------------------------------------------------------------- milk cooler + checkout (right)
FX0, FX1, FY0 = 12.9, 14.6, D - 1.4
rbox('cooler_body', FX0, FY0, 0.2, FX1, D - 0.2, 3.0, mint, r=0.12)
rbox('cooler_glass', FX0 + 0.15, FY0 - 0.06, 0.9, FX1 - 0.15, FY0 + 0.05, 2.85, inner, r=0.05)
for j, z in enumerate((2.25, 1.65, 1.05)):
    rbox(f'cooler_shelf_{j}', FX0 + 0.15, FY0 - 0.02, z - 0.05, FX1 - 0.15, FY0 + 0.5, z, M['white'], r=0.02)
    for i in range(3):
        cyl(f'cooler_bottle_{j}_{i}', FX0 + 0.4 + i * 0.45, FY0 - 0.12, z, z + 0.45, 0.13, milk, verts=16, r_top=0.09)
props.plant('cooler_plant', (FX0 + FX1) / 2, D - 0.8, z=3.0, size=0.9)
R.block('milk-fridge-foot', FX0 - 0.1, FY0 - 0.2, C, D)
KX0, KY0, KY1 = 14.2, 3.2, 8.6
rbox('checkout', KX0, KY0, 0.1, C - 0.05, KY1, 1.25, M['wood'], r=0.06)
rbox('checkout_top', KX0 - 0.1, KY0 - 0.1, 1.25, C, KY1 + 0.1, 1.37, M['wood_light'], r=0.05)
REG = (C - 0.9, 6.0)
rbox('register_base', REG[0] - 0.45, REG[1] - 0.5, 1.37, REG[0] + 0.45, REG[1] + 0.5, 1.6, M['brass'], r=0.06)
rbox('register_body', REG[0] - 0.35, REG[1] - 0.4, 1.6, REG[0] + 0.4, REG[1] + 0.4, 2.15, M['brass'], r=0.1)
for i in range(3):
    rbox(f'paper_bag_{i}', C - 0.8, 7.2 + i * 0.4, 1.37, C - 0.3, 7.5 + i * 0.4, 1.9, M['card_a'], r=0.02)
blob('checkout_vase', C - 0.7, 4.0, 1.6, 0.25, 0.25, 0.32, M['white'])
for i in range(5):
    blob(f'checkout_flower_{i}', C - 0.7 + 0.15 * math.cos(i * 1.3), 4.0, 2.0 + 0.08 * (i % 3), 0.12, 0.12, 0.1, veg['onion'])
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
