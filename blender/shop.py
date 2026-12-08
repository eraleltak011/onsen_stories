"""売店 (shop) — clay diorama. A small checkered-floor shop off the hallway.

Back: a wide window onto the garden (sakura, stone lantern, pine) under a short indigo noren,
and a counter with candy jars and a brass register. Left: wall shelves with candy jars and
towels. Right: a mint-green milk cooler and a towel ledge. Lanterns on both walls.

Run:  blender --background --python blender/shop.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('shop', '売店', '市松模様の床の小さな売店。駄菓子の瓶、真鍮のレジ、牛乳冷蔵庫、庭の見える窓。', cols=14, rows=10)
M, P, C, D = R.M, R.P, R.cols, R.rows
mint = R.mat('mint', '#9cc2a4', rough=0.3, coat=0.7, bump=0.15)
inner = R.mat('cool_inner', '#cfe6da', emit=clay.hexrgb('#bfe6d2'), emit_strength=0.35)
milk = R.mat('milk', '#fbf8f0', rough=0.2, coat=0.8, bump=0.05, sss=0.3)
coffee = R.mat('coffee_milk', '#b9824e', rough=0.2, coat=0.8, bump=0.05)
glass = R.mat('jar_glass', '#e8f0ee', rough=0.05, coat=1.0, bump=0.0)
yellow = R.mat('towel_yellow', '#efc443', rough=0.95, bump=0.6, scale=60, sss=0.2)
navy = R.mat('towel_navy', '#4b558f', rough=0.95, bump=0.6, scale=60, sss=0.2)
sky = R.mat('garden_sky', '#f6dca0', emit=clay.hexrgb('#ffd890'), emit_strength=1.0)
pine = R.mat('pine', '#5f8a45', bump=0.6, scale=10, sss=0.1)
trunk = R.mat('trunk', '#7a5238', bump=0.8, scale=8)
candy = [R.mat(f'candy_{i}', h, rough=0.25, coat=0.8, bump=0.2) for i, h in
         enumerate(('#b38be0', '#f3c74a', '#f29bb0', '#9ed36a', '#8fb8f0', '#f09a3e'))]

WX0, WX1, WZ0, WZ1 = 2.2, 9.4, 1.3, 3.5
R.floor_tiles(M['tile_a'], M['tile_b'], size=1.0)
R.back_wall(gaps=[(WX0, WX1, WZ0, WZ1)], z_beam=(3.9,))
R.side_walls()
R.roof()


def jar(name, x, y, z, k, h=0.42, r=0.17):
    cyl(f'{name}_glass', x, y, z, z + h, r, glass, verts=20)
    cyl(f'{name}_candy', x, y, z + 0.02, z + h * 0.7, r * 0.85, candy[k % len(candy)], verts=20)
    cyl(f'{name}_lid', x, y, z + h, z + h + 0.08, r * 0.9, M['brass'], verts=20)
    blob(f'{name}_knob', x, y, z + h + 0.12, 0.08, 0.08, 0.07, M['brass'])


# ---------------------------------------------------------------- back window onto the garden + noren
rbox('window_sill', WX0 - 0.1, D - 0.25, WZ0 - 0.12, WX1 + 0.1, D, WZ0, M['wood'], r=0.04)
rbox('window_head', WX0 - 0.1, D - 0.25, WZ1, WX1 + 0.1, D, WZ1 + 0.14, M['wood'], r=0.04)
for k in range(4):
    x = WX0 + k * (WX1 - WX0) / 3
    rbox(f'window_mullion_{k}', x - 0.07, D - 0.22, WZ0, x + 0.07, D, WZ1, M['wood'], r=0.03)
# the garden scene sits behind the open window
rbox('garden_backdrop', WX0 - 1, D + 2.6, 0, WX1 + 1, D + 2.7, 5, sky, r=0.02)
for i in range(16):
    cyl(f'fence_{i}', WX0 + 0.3 + i * 0.47, D + 2.3, 0.0, 2.4 + 0.1 * math.sin(i * 1.7), 0.08, M['wood_light'], verts=10)
for i in range(24):
    a = i * 2.39
    blob(f'sakura_{i}', WX0 + 1.3 + 0.9 * (0.3 + (i % 5) * 0.16) * math.cos(a), D + 1.2 + 0.4 * math.sin(a),
         3.0 + 0.5 * math.sin(a * 1.3), 0.55, 0.45, 0.42, M['pink'] if i % 3 else M['blossom_white'])
cyl('sakura_trunk', WX0 + 1.3, D + 1.2, 0.3, 2.9, 0.1, trunk, verts=8, r_top=0.06)
cyl('lantern_base', 5.0, D + 1.2, 0.3, 0.6, 0.3, M['stone'], verts=8)
cyl('lantern_pole', 5.0, D + 1.2, 0.6, 1.6, 0.1, M['stone'], verts=8)
rbox('lantern_box', 4.75, D + 0.95, 1.6, 5.25, D + 1.45, 2.05, M['stone'], r=0.05)
rbox('lantern_fire', 4.85, D + 0.92, 1.68, 5.15, D + 1.3, 1.98, M['lamp'], r=0.03)
cyl('lantern_roof', 5.0, D + 1.2, 2.05, 2.3, 0.45, M['stone'], verts=8, r_top=0.06)
cyl('pine_trunk', 7.3, D + 1.4, 0.3, 2.6, 0.14, trunk, verts=8, r_top=0.09)
for i, (dx, dz) in enumerate(((-0.8, 2.5), (0.6, 2.9), (0.0, 3.3), (1.2, 2.3))):
    blob(f'pine_pad_{i}', 7.3 + dx, D + 1.4, dz, 0.75, 0.45, 0.3, pine)
for i in range(6):
    blob(f'garden_rock_{i}', WX0 + 0.5 + i * 1.3, D + 0.8, 0.5, 0.5, 0.4, 0.35, M['stone'])
    blob(f'garden_shrub_{i}', WX0 + 1.0 + i * 1.3, D + 1.0, 0.6, 0.5, 0.4, 0.4, M['moss'])
clay.point_light('garden_sun', (6, D + 1.0, 3.2), 900, color=(1, 0.85, 0.6), radius=2.0)
# short indigo noren across the top of the window
rbox('noren_rod', WX0 - 0.3, D - 0.4, 3.95, WX1 + 0.3, D - 0.3, 4.05, M['wood_dark'], r=0.03)
for k in range(7):
    x0 = WX0 - 0.2 + k * (WX1 - WX0 + 0.4) / 7
    rbox(f'noren_{k}', x0 + 0.04, D - 0.42, 3.15, x0 + (WX1 - WX0 + 0.4) / 7 - 0.04, D - 0.36, 3.95, M['indigo'], r=0.03)

# ---------------------------------------------------------------- counter + register (back)
KX0, KX1, KY0 = 6.2, 11.4, D - 1.5
rbox('counter_body', KX0, KY0, 0.1, KX1, D - 0.4, 1.2, M['wood'], r=0.06)
rbox('counter_top', KX0 - 0.1, KY0 - 0.1, 1.2, KX1 + 0.1, D - 0.3, 1.32, M['wood_light'], r=0.05)
for i in range(9):
    x = KX0 + 0.3 + i * (KX1 - KX0 - 0.6) / 8
    rbox(f'counter_slat_{i}', x - 0.04, KY0 - 0.03, 0.25, x + 0.04, KY0 + 0.02, 1.05, M['wood_dark'], r=0.02)
for i, x in enumerate((7.15, 7.6, 8.05, 8.5)):
    jar(f'counter_jar_{i}', x, KY0 + 0.5, 1.32, i + 2, h=0.48, r=0.19)
rbox('counter_tray', 8.75, KY0 + 0.2, 1.32, 9.2, KY0 + 0.8, 1.38, M['wood_dark'], r=0.02)
for i in range(6):
    blob(f'counter_sweet_{i}', 8.85 + 0.12 * (i % 3), KY0 + 0.35 + 0.25 * (i // 3), 1.43, 0.12, 0.12, 0.08, candy[(i + 3) % len(candy)])
for i in range(4):                                               # ramune bottles at the front edge
    x = 10.55 + i * 0.2
    cyl(f'counter_ramune_{i}', x, KY0 + 0.15, 1.32, 1.72, 0.07, R.mat('ramune', '#8fd0d8', rough=0.05, coat=1.0), verts=12, r_top=0.045)
    blob(f'counter_ramune_ball_{i}', x, KY0 + 0.15, 1.66, 0.05, 0.05, 0.05, M['white'])
cyl('counter_bell_base', 6.95, KY0 + 0.2, 1.32, 1.35, 0.1, M['wood_dark'], verts=16)
blob('counter_bell', 6.95, KY0 + 0.2, 1.42, 0.16, 0.16, 0.12, M['brass'])
blob('counter_vase', 6.6, KY0 + 0.5, 1.55, 0.35, 0.35, 0.45, M['celadon'])
for i in range(6):
    blob(f'counter_flower_{i}', 6.6 + 0.25 * math.cos(i), KY0 + 0.5, 2.05 + 0.15 * (i % 3), 0.14, 0.14, 0.12, M['pink'])
REG = (9.8, KY0 + 0.55)
rbox('register_base', REG[0] - 0.55, REG[1] - 0.4, 1.32, REG[0] + 0.55, REG[1] + 0.35, 1.6, M['brass'], r=0.06)
rbox('register_body', REG[0] - 0.45, REG[1] - 0.2, 1.6, REG[0] + 0.45, REG[1] + 0.35, 2.15, M['brass'], r=0.1)
for i in range(4):
    for j in range(2):
        cyl(f'register_key_{i}_{j}', REG[0] - 0.3 + i * 0.2, REG[1] - 0.25, 1.75 + j * 0.15, 1.8 + j * 0.15, 0.05, M['white'],
            verts=10, rot=(math.pi / 2, 0, 0)).location = (REG[0] - 0.3 + i * 0.2, REG[1] - 0.22, 1.78 + j * 0.15)
rbox('register_drawer', REG[0] - 0.4, REG[1] - 0.45, 1.35, REG[0] + 0.4, REG[1] - 0.38, 1.55, M['wood_light'], r=0.03)
R.block('counter', KX0 - 0.1, KY0 - 0.2, KX1 + 0.1, D)

# ---------------------------------------------------------------- left wall shelves (candy jars, towels)
SH = (0.35, 1.15, 1.95, 2.75)                                  # four shelves, back board, front lips, price cards
rbox('shelf_back', 0.0, 2.6, 0.0, 0.08, 8.6, 3.3, M['wood_dark'], r=0.02)
for k, z in enumerate(SH):
    rbox(f'shelf_{k}', 0.0, 2.6, z - 0.08, 0.95, 8.6, z, M['wood'], r=0.04)
    rbox(f'shelf_lip_{k}', 0.9, 2.6, z - 0.1, 0.98, 8.6, z + 0.07, M['wood_light'], r=0.02)
rbox('shelf_crown', 0.0, 2.5, 3.25, 1.05, 8.7, 3.38, M['wood_dark'], r=0.03)
for y in (2.7, 8.5):
    rbox(f'shelf_side_{y}', 0.0, y - 0.06, 0, 1.0, y + 0.06, 3.3, M['wood_dark'], r=0.03)
for k, z in enumerate(SH[2:]):                                   # rows of candy jars on the upper two shelves
    for i in range(11):
        y = 2.95 + i * 0.52
        jar(f'shelf_jar_{k}_{i}', 0.5, y, z, i + 3 * k, h=0.5, r=0.2)
for i in range(5):                                               # towels on the second shelf
    y = 3.1 + i * 1.08
    for t in range(4):
        rbox(f'shelf_towel_{i}_{t}', 0.12, y - 0.45, SH[1] + t * 0.14, 0.88, y + 0.45, SH[1] + 0.12 + t * 0.14,
             (navy, P['terry'], yellow)[(i + t) % 3], r=0.06)
for i in range(7):                                               # baskets of soaps and rubber ducks on the bottom shelf
    y = 3.0 + i * 0.78
    rbox(f'shelf_basket_{i}', 0.12, y - 0.32, SH[0], 0.86, y + 0.32, SH[0] + 0.32, M['rattan'], r=0.06)
    for t in range(3):
        if i % 2:
            blob(f'shelf_duck_{i}_{t}', 0.35 + 0.18 * t, y - 0.12 + 0.1 * t, SH[0] + 0.4, 0.2, 0.2, 0.18, candy[1])
            blob(f'shelf_duck_head_{i}_{t}', 0.42 + 0.18 * t, y - 0.12 + 0.1 * t, SH[0] + 0.53, 0.12, 0.12, 0.12, candy[1])
        else:
            rbox(f'shelf_soap_{i}_{t}', 0.25 + 0.18 * t, y - 0.2 + 0.12 * t, SH[0] + 0.3, 0.4 + 0.18 * t, y + 0.05 + 0.12 * t, SH[0] + 0.42,
                 candy[(i + t) % len(candy)], r=0.04)
for k, z in enumerate(SH):
    for i in range(4):
        rbox(f'shelf_price_{k}_{i}', 0.98, 3.3 + i * 1.4, z - 0.07, 1.0, 3.6 + i * 1.4, z + 0.06, M['white'], r=0.005)
R.block('candy-shelves', 0.0, 2.5, 1.0, 8.7)

# ---------------------------------------------------------------- milk cooler (back right)
FX0, FX1, FY0 = 12.0, 13.6, D - 1.3
for k, (a, b, c, d) in enumerate(((FX0, FX0 + 0.16, 0.2, 3.0), (FX1 - 0.16, FX1, 0.2, 3.0),
                                   (FX0, FX1, 2.86, 3.0), (FX0, FX1, 0.2, 0.9))):   # an open-fronted shell
    rbox(f'cooler_body_{k}', a, FY0, c, b, D - 0.2, d, mint, r=0.1 if k < 2 else 0.06)
rbox('cooler_body_back', FX0, FY0 + 0.75, 0.2, FX1, D - 0.2, 3.0, mint, r=0.08)
rbox('cooler_well', FX0 + 0.15, FY0 + 0.62, 0.9, FX1 - 0.15, FY0 + 0.68, 2.85, R.mat('cooler_well', '#7f9f90', rough=0.4, coat=0.3), r=0.03)
rbox('cooler_inner_light', FX0 + 0.2, FY0 + 0.68, 0.95, FX1 - 0.2, FY0 + 0.72, 2.8, inner, r=0.02)
X_wire = R.mat('cooler_wire', '#c9d2cc', rough=0.3, metallic=0.6)
gl = rbox('cooler_glass', FX0 + 0.12, FY0 - 0.08, 0.88, FX1 - 0.12, FY0 - 0.05, 2.87, clay.glass(), r=0.01)
gl.visible_shadow = False
rbox('cooler_handle', FX1 - 0.32, FY0 - 0.16, 1.5, FX1 - 0.26, FY0 - 0.08, 2.3, M['white'], r=0.02)
for j, (z, mat) in enumerate(((2.25, milk), (1.65, coffee), (1.05, milk))):
    rbox(f'cooler_shelf_{j}', FX0 + 0.15, FY0, z - 0.05, FX1 - 0.15, FY0 + 0.68, z, X_wire, r=0.02)
    for i in range(3):
        for t in range(2):
            cyl(f'cooler_bottle_{j}_{i}_{t}', FX0 + 0.4 + i * 0.4, FY0 + 0.18 + t * 0.3, z, z + 0.45, 0.12, mat, verts=16, r_top=0.08)
            cyl(f'cooler_cap_{j}_{i}_{t}', FX0 + 0.4 + i * 0.4, FY0 + 0.18 + t * 0.3, z + 0.45, z + 0.5, 0.085,
                M['white'] if mat is coffee else candy[4], verts=12)
clay.point_light('cooler_light', ((FX0 + FX1) / 2, FY0 + 0.3, 2.0), 30, color=(0.85, 1, 0.92), radius=0.2)
rbox('cooler_sign', FX0 + 0.2, FY0 - 0.1, 3.05, FX1 - 0.2, FY0 + 0.1, 3.5, M['white'], r=0.04)
clay.text('cooler_sign_txt', '牛乳', (FX0 + FX1) / 2, FY0 - 0.12, 3.14, 0.26, M['vermilion'])
rbox('cooler_drawer', FX0 + 0.15, FY0 - 0.05, 0.35, FX1 - 0.15, FY0 + 0.05, 0.8, mint, r=0.05)
props.plant('cooler_plant', (FX0 + FX1) / 2, D - 0.75, z=3.0, size=0.9)
R.block('milk-cooler', 11.9, FY0 - 0.2, C, D)
FRIDGE = ((FX0 + FX1) / 2, FY0 - 0.1, 1.7)
R.glow(*FRIDGE)

# ---------------------------------------------------------------- towel ledge (right wall)
rbox('towel_ledge', C - 0.9, 1.6, 0.55, C, 5.8, 0.65, M['wood'], r=0.04)
for y in (1.8, 5.6):
    rbox(f'towel_ledge_leg_{y}', C - 0.8, y - 0.08, 0, C - 0.65, y + 0.08, 0.55, M['wood_dark'], r=0.03)
for i, y in enumerate((2.5, 3.6, 4.8)):
    for t in range(5):
        rbox(f'ledge_towel_{i}_{t}', C - 0.85, y - 0.42, 0.65 + t * 0.15, C - 0.1, y + 0.42, 0.78 + t * 0.15,
             yellow if (i + t) % 2 else P['terry'], r=0.06)
R.block('towel-stand', C - 1.0, 1.4, C, 6.0)

# wooden price tags (木札) hung on the back wall either side of the window
for side, xs in (('l', (0.45, 0.95, 1.45)), ('r', (9.9, 10.4, 10.9))):
    rbox(f'fuda_rail_{side}', xs[0] - 0.3, D - 0.1, 3.55, xs[-1] + 0.3, D - 0.02, 3.63, M['wood_dark'], r=0.02)
    for k, x in enumerate(xs):
        rbox(f'fuda_{side}_{k}', x - 0.2, D - 0.08, 2.3, x + 0.2, D - 0.03, 3.5, M['wood_light'], r=0.02)
        clay.text(f'fuda_txt_{side}_{k}', ('飴', 'ラムネ', '牛乳', '石鹸', '手拭', '珈琲')[k + (3 if side == 'r' else 0)][:1],
                  x, D - 0.09, 2.9, 0.26, M['charcoal'])
        clay.text(f'fuda_price_{side}_{k}', ('10', '80', '90', '60', '200', '100')[k + (3 if side == 'r' else 0)],
                  x, D - 0.09, 2.45, 0.16, M['vermilion'])
for k, x in enumerate((7.5, 10.0)):                              # pendant lamps over the counter
    cyl(f'pendant_cord_{k}', x, KY0 + 0.6, 3.4, 4.9, 0.012, M['charcoal'], verts=6)
    blob(f'pendant_shade_{k}', x, KY0 + 0.6, 3.35, 0.55, 0.55, 0.32, M['celadon'])
    blob(f'pendant_bulb_{k}', x, KY0 + 0.6, 3.2, 0.2, 0.2, 0.16, M['lamp'])
    clay.point_light(f'pendant_light_{k}', (x, KY0 + 0.6, 3.0), 45, color=(1, 0.75, 0.45), radius=0.15)
# a milk poster above the towel ledge, an entry mat
rbox('poster', C - 0.05, 2.0, 1.6, C, 4.4, 3.3, M['paper'], r=0.01)
rbox('poster_band', C - 0.06, 2.0, 2.9, C - 0.04, 4.4, 3.3, M['vermilion'], r=0.005)
blob('poster_bottle', C - 0.07, 3.2, 2.2, 0.02, 0.5, 1.0, milk)
rbox('entry_mat', 5.0, 0.2, 0.0, 8.0, 1.2, 0.085, R.mat('shop_mat', '#6b8a5a', rough=0.9, bump=1.0, scale=50), r=0.03)
R.lamp(0.0, 9.2, sgn=1)
R.lamp(0.0, 2.0, sgn=1)
R.lamp(C, 8.6, sgn=-1)
R.lamp(C, 6.6, sgn=-1)

R.front_rail((4.0, 9.0))
R.lights(key=3.4, fill=300, rim=200)
spots = [
    {'id': 'entry', 'label': '売店入口', 'at': [7, 9], 'note': '小さな木の敷居の先に、明るい市松模様の売店。'},
    {'id': 'candy', 'label': '駄菓子の棚', 'at': [1, 3], 'note': 'ころころした飴が、木の棚のガラス瓶に色別で並んでいる。'},
    {'id': 'counter', 'label': '小さなレジ', 'at': [10, 2], 'note': '丸いボタンのついた真鍮色のレジ。引き出しも取っ手も手のひらサイズ。'},
    {'id': 'milk', 'label': '牛乳冷蔵庫', 'at': [12, 3], 'note': '淡い緑の冷蔵庫。白い牛乳と珈琲色の瓶が冷えている。'},
    {'id': 'towels', 'label': 'タオルの棚', 'at': [12, 6], 'note': '壁際に生成りと黄色のタオル。畳み目にも粘土の質感が残る。'},
    {'id': 'garden', 'label': '庭の見える窓', 'at': [4, 1], 'note': '藍の短いのれんの下から、灯籠と松が見える。'},
]
for k in range(7):                                             # ambient: the noren and the pendants sway
    x0 = WX0 - 0.2 + k * (WX1 - WX0 + 0.4) / 7
    R.sway(x0 + 0.04, D - 0.42, 3.15, x0 + (WX1 - WX0 + 0.4) / 7 - 0.04, D - 0.36, 3.95, amp=2.2, phase=k * 0.45, hang=True)
for k, x in enumerate((7.5, 10.0)):
    R.sway(x - 0.32, KY0 + 0.4, 3.0, x + 0.32, KY0 + 0.8, 4.9, amp=1.6, phase=2.0 + k * 1.9, hang=True)
R.camera()
R.finish(spots, spawn=[7, 8], meta={'anchors': {'prop:fridge': R.px(FRIDGE)}})
