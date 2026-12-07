"""主人公の自宅 (home) — clay diorama. A small tatami room at the end of the back lane.

Back: an open window onto rice fields and hills, a green wardrobe (left), a low cabinet with a
lamp (right) and a landscape picture. Left: a futon. Right: a writing desk and chair.
Front: the genkan with sandals; the gap leads back to the lane.

Run:  blender --background --python blender/home.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('home', '主人公の自宅', '裏通りの先の小さな畳部屋。着替えて、机を調べて、ひと休みできる。', cols=16, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
sage = R.mat('sage', '#7f9a78', rough=0.35, coat=0.6, bump=0.15)
futon = R.mat('futon', '#6f8f8c', rough=0.95, bump=0.6, scale=40, sss=0.2)
sheet = R.mat('sheet', '#ece4d2', rough=0.95, bump=0.5, scale=40, sss=0.2)
sky = R.mat('sky', '#bcd6e6', emit=clay.hexrgb('#cfe4f0'), emit_strength=1.0)
field = R.mat('field', '#c8c15a', rough=0.8, bump=0.6, scale=20)
hill = R.mat('hill', '#6f8a66', rough=0.9, bump=0.3)
roofs = R.mat('village_roof', '#5d5a62', rough=0.6)
persimmon = R.mat('persimmon', '#e8792e', rough=0.3, coat=0.6, bump=0.1)
lampshade = R.mat('lampshade', '#fbe6b8', emit=clay.hexrgb('#ffcf80'), emit_strength=1.8, sss=0.4)

WX0, WX1, WZ0, WZ1 = 5.4, 9.8, 1.4, 3.6
rbox('floor_base', -0.1, -0.1, -0.25, C + 0.1, D + 0.05, 0.0, M['wood_dark'], r=0.03)
R.tatami(0.6, 0.4, C - 0.6, D - 0.6, n_x=6)
for (x0, x1) in ((0.0, 0.6), (C - 0.6, C)):
    rbox(f'edge_board_{x0}', x0, 0.0, 0, x1, D, 0.1, M['plank'], r=0.03)
rbox('back_board', 0.0, D - 0.6, 0, C, D, 0.1, M['plank_b'], r=0.03)
rbox('front_board', 0.0, 0.0, 0, C, 0.4, 0.1, M['plank_b'], r=0.03)
R.back_wall(gaps=[(WX0, WX1, WZ0, WZ1)], z_beam=(4.2,))
R.side_walls()
R.roof()

# ---------------------------------------------------------------- open window onto the fields
rbox('win_sill', WX0 - 0.15, D - 0.25, WZ0 - 0.12, WX1 + 0.15, D + 0.05, WZ0, M['wood'], r=0.04)
rbox('win_head', WX0 - 0.15, D - 0.2, WZ1, WX1 + 0.15, D + 0.05, WZ1 + 0.15, M['wood'], r=0.04)
for side, x0 in (('l', WX0 - 0.95), ('r', WX1 + 0.05)):            # swung-open casements
    rbox(f'casement_{side}', x0, D - 0.75, WZ0 + 0.05, x0 + 0.9, D - 0.65, WZ1 - 0.05, M['wood'], r=0.03)
    for j in range(1, 4):
        z = WZ0 + j * (WZ1 - WZ0) / 4
        rbox(f'casement_{side}_bar_{j}', x0 + 0.05, D - 0.77, z - 0.025, x0 + 0.85, D - 0.63, z + 0.025, M['wood_dark'], r=0.01)
    rbox(f'casement_{side}_glass', x0 + 0.08, D - 0.72, WZ0 + 0.12, x0 + 0.82, D - 0.68, WZ1 - 0.12, M['paper'], r=0.01)
rbox('view_sky', WX0 - 4, D + 6, 0, WX1 + 4, D + 6.1, 8, sky, r=0.02)
for i, (x, w, h) in enumerate(((5.5, 3.5, 2.6), (8.5, 4.0, 3.2), (11.0, 3.0, 2.2))):
    blob(f'view_hill_{i}', x, D + 5.4, 1.9, w, 0.6, h, hill)
rbox('view_field', WX0 - 3, D + 0.5, 0, WX1 + 3, D + 5.5, 1.35, field, r=0.05)
for i in range(5):
    x = WX0 + 0.5 + i * 0.9
    rbox(f'view_house_{i}', x - 0.3, D + 3.5, 1.35, x + 0.3, D + 3.9, 1.75, M['plaster'], r=0.03)
    blob(f'view_roof_{i}', x, D + 3.7, 1.85, 0.42, 0.3, 0.15, roofs)
for i in range(4):
    blob(f'view_tree_{i}', WX0 + 0.3 + i * 1.3, D + 2.2, 1.9, 0.6, 0.5, 0.8, M['moss'])
clay.point_light('view_sun', ((WX0 + WX1) / 2, D + 2.0, 4.0), 700, color=(1, 0.9, 0.75), radius=3.0)

# ---------------------------------------------------------------- wardrobe (back left) + plant, basket
AX0, AX1 = 1.4, 4.6
rbox('wardrobe', AX0, D - 1.3, 0.15, AX1, D - 0.15, 3.0, sage, r=0.08)
rbox('wardrobe_split', (AX0 + AX1) / 2 - 0.03, D - 1.34, 1.1, (AX0 + AX1) / 2 + 0.03, D - 1.28, 2.9, M['wood_dark'], r=0.01)
for k in range(2):
    rbox(f'wardrobe_drawer_{k}', AX0 + 0.1 + k * (AX1 - AX0) / 2, D - 1.35, 0.3, AX0 - 0.05 + (k + 1) * (AX1 - AX0) / 2,
         D - 1.25, 0.95, sage, r=0.05)
    blob(f'wardrobe_knob_{k}', AX0 + (k + 0.5) * (AX1 - AX0) / 2, D - 1.38, 0.62, 0.08, 0.08, 0.08, M['brass'])
for x in ((AX0 + AX1) / 2 - 0.2, (AX0 + AX1) / 2 + 0.2):
    blob(f'wardrobe_handle_{x:.1f}', x, D - 1.38, 2.0, 0.07, 0.07, 0.1, M['brass'])
props.plant('wardrobe_plant', AX0 + 0.8, D - 0.7, z=3.0, size=1.1)
props.basket('wardrobe_basket', AX1 - 0.7, D - 0.7, z=3.0, size=0.8)
R.block('wardrobe', AX0 - 0.1, D - 1.5, AX1 + 0.1, D)

# persimmons hanging on the left wall
for i in range(5):
    blob(f'kaki_{i}', 0.25, 8.6 + 0.12 * (i % 2), 3.1 - i * 0.28, 0.18, 0.18, 0.16, persimmon)
cyl('kaki_string', 0.25, 8.6, 1.9, 3.6, 0.01, M['wood_dark'], verts=6)

# ---------------------------------------------------------------- cabinet + lamp + picture (back right)
KX0, KX1 = 10.4, 13.8
rbox('cabinet', KX0, D - 1.0, 0.15, KX1, D - 0.15, 1.3, M['wood'], r=0.05)
for k in range(2):
    rbox(f'cabinet_door_{k}', KX0 + 0.1 + k * (KX1 - KX0) / 2, D - 1.04, 0.3, KX0 - 0.05 + (k + 1) * (KX1 - KX0) / 2,
         D - 0.96, 1.15, M['wood_light'], r=0.03)
cyl('lamp_base', KX1 - 0.7, D - 0.6, 1.3, 1.8, 0.25, M['celadon'], verts=20, r_top=0.15)
cyl('lamp_shade', KX1 - 0.7, D - 0.6, 1.8, 2.3, 0.4, lampshade, verts=24, r_top=0.25)
clay.point_light('lamp_light', (KX1 - 0.7, D - 1.2, 2.0), 70, color=(1, 0.7, 0.4), radius=0.3)
R.glow(KX1 - 0.7, D - 0.6, 2.0)
blob('cabinet_vase', KX0 + 0.6, D - 0.55, 1.55, 0.25, 0.25, 0.35, M['celadon'])
for i in range(5):
    blob(f'cabinet_flower_{i}', KX0 + 0.6 + 0.18 * math.cos(i * 1.3), D - 0.55, 2.0 + 0.1 * (i % 3), 0.12, 0.12, 0.1, M['blossom_white'])
for t in range(2):
    rbox(f'cabinet_book_{t}', KX0 + 1.2, D - 0.75, 1.3 + t * 0.1, KX0 + 1.9, D - 0.35, 1.4 + t * 0.1, M['moss_cloth'], r=0.02)
rbox('picture_frame', 10.8, D - 0.06, 2.6, 13.2, D, 3.9, M['wood'], r=0.03)
rbox('picture', 11.0, D - 0.08, 2.75, 13.0, D - 0.04, 3.75, field, r=0.01)
blob('picture_hill', 12.0, D - 0.09, 3.5, 0.9, 0.02, 0.3, hill)
R.block('cabinet', KX0 - 0.1, D - 1.2, KX1 + 0.1, D)

# ---------------------------------------------------------------- futon (left)
rbox('futon_base', 0.25, 2.3, 0.12, 2.1, 6.3, 0.35, sheet, r=0.12)
rbox('futon_quilt', 0.2, 2.25, 0.3, 2.15, 5.3, 0.55, futon, r=0.18)
rbox('futon_pillow', 0.45, 5.45, 0.35, 1.9, 6.15, 0.62, sheet, r=0.15)
R.block('futon', 0.0, 2.2, 2.0, 6.4)

# ---------------------------------------------------------------- desk + chair (right)
DX0, DX1, DY0, DY1 = 14.1, 15.85, 3.2, 6.0
rbox('desk_top', DX0, DY0, 1.05, DX1, DY1, 1.17, M['wood'], r=0.04)
for x in (DX0 + 0.12, DX1 - 0.12):
    for y in (DY0 + 0.12, DY1 - 0.12):
        rbox(f'desk_leg_{x:.1f}_{y:.1f}', x - 0.06, y - 0.06, 0.1, x + 0.06, y + 0.06, 1.05, M['wood'], r=0.02)
rbox('desk_book', DX0 + 0.3, DY0 + 1.5, 1.17, DX0 + 1.0, DY0 + 2.1, 1.27, M['indigo'], r=0.02)
cyl('pencil_cup', DX1 - 0.4, DY1 - 0.5, 1.17, 1.45, 0.13, M['white'], verts=16)
for i in range(3):
    cyl(f'pencil_{i}', DX1 - 0.43 + i * 0.04, DY1 - 0.5, 1.4, 1.7, 0.02, M['vermilion'] if i % 2 else M['wood_light'], verts=6)
CHX, CHY = 13.4, 4.5
rbox('chair_seat', CHX - 0.35, CHY - 0.35, 0.6, CHX + 0.35, CHY + 0.35, 0.7, M['wood_light'], r=0.06)
rbox('chair_cushion', CHX - 0.3, CHY - 0.3, 0.7, CHX + 0.3, CHY + 0.3, 0.78, futon, r=0.06)
for dx in (-0.28, 0.28):
    for dy in (-0.28, 0.28):
        cyl(f'chair_leg_{dx}_{dy}', CHX + dx, CHY + dy, 0.1, 0.6, 0.04, M['wood_light'], verts=8)
rbox('chair_back', CHX - 0.38, CHY - 0.3, 0.7, CHX - 0.32, CHY + 0.3, 1.5, M['wood_light'], r=0.04)
R.block('desk', DX0 - 0.05, DY0, C, DY1)

R.lamp(0.0, 7.2, sgn=1)
R.lamp(C, 7.4, sgn=-1)

# ---------------------------------------------------------------- front genkan + sandals
R.front_rail((6.0, 10.0), step=False)
rbox('genkan_stone', 6.1, -0.75, -0.12, 9.9, -0.05, 0.05, M['stone'], r=0.08)
for i, x in enumerate((7.4, 8.4)):
    rbox(f'sandal_{i}', x - 0.25, -0.6, 0.05, x + 0.25, -0.15, 0.12, M['wood_light'], r=0.08)
    rbox(f'sandal_strap_{i}', x - 0.2, -0.35, 0.12, x + 0.2, -0.28, 0.2, M['vermilion'], r=0.03)
R.lights(key=3.4, fill=300, rim=220)

spots = [
    {'id': 'genkan', 'label': '上がり框', 'at': [7, 8], 'note': '小さな玄関の板間。外の路地の音が少し届く。'},
    {'id': 'wardrobe', 'label': '緑の衣装棚', 'at': [3, 2], 'note': '若草色の衣装棚。仕事着と私服がかかっている。'},
    {'id': 'bed', 'label': '青い布団', 'at': [2, 7], 'note': '日に干したばかりの、青い布団。'},
    {'id': 'window', 'label': '田んぼが見える窓', 'at': [7, 1], 'note': '開け放した窓の向こうに、田んぼと山なみ。'},
    {'id': 'cabinet', 'label': 'ランプの載った棚', 'at': [12, 2], 'note': '陶器のランプと小さな花瓶。壁には田んぼの絵。'},
    {'id': 'desk', 'label': '窓際の小机', 'at': [13, 7], 'note': '鉛筆立てと藍色の手帳。'},
    {'id': 'exit', 'label': '裏通りへ出る', 'at': [7, 10], 'room': 'lanes', 'note': 'サンダルをつっかけて、裏通りへ。'},
]
# keep the original notes for spots the game already describes
src = {s['id']: s for s in __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'home.json')))['spots']}
for sp in spots:
    if sp['id'] in src:
        sp.update({k: v for k, v in src[sp['id']].items() if k not in ('at', 'hit')})
R.opening('exit', (6.1, -0.3, 0), (9.9, -0.3, 1.3))
R.hit('wardrobe', AX0, D - 1.3, 0.15, AX1, D - 0.15, 3.0)
R.hit('bed', 0.2, 2.25, 0.1, 2.15, 6.3, 0.65)
R.hit('window', WX0, D - 0.2, WZ0, WX1, D, WZ1)
R.hit('cabinet', KX0, D - 1.0, 0.15, KX1, D - 0.15, 2.4)
R.hit('desk', DX0, DY0, 0.0, DX1, DY1, 1.6)
R.camera(target=[[0.208, 0.482], [0.795, 0.482], [0.948, 0.801], [0.053, 0.801]])
R.finish(spots, spawn=[7, 8])
