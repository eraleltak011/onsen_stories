"""主人公の自宅 (home) — clay diorama. A small tatami room at the end of the back lane.

Back: sage timber framing; glazed casements swung open onto rice fields, farmhouses, mountains and clouds;
a panelled sage wardrobe with a trailing pothos and a wicker basket (left); a low sliding-door cabinet
with a blue vase of white flowers, books and a painted table lamp under a framed landscape (right).
Left: dried persimmons on a string, a lantern, a quilted blue futon. Right: a writing desk with a
notebook and pencil cup, a Windsor chair. Front: the genkan step with zori; the gap leads to the lane.

Run:  blender --background --python blender/home.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import home_parts as hp  # noqa: E402
import market_parts as mp  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from mathutils import Vector  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('home', '主人公の自宅', '裏通りの先の小さな畳部屋。着替えて、机を調べて、ひと休みできる。', cols=16, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
X = hp.mats(R)
bpy = clay.bpy
TB = X['timber']

WX0, WX1, WZ0, WZ1 = 5.4, 9.8, 1.4, 3.6
rbox('floor_base', -0.1, -0.1, -0.25, C + 0.1, D + 0.05, 0.0, M['wood_dark'], r=0.03)
R.tatami(0.6, 0.4, C - 0.6, D - 0.6, n_x=6)
for (x0, x1) in ((0.0, 0.6), (C - 0.6, C)):
    rbox(f'edge_board_{x0}', x0, 0.0, 0, x1, D, 0.1, M['plank'], r=0.03)
rbox('back_board', 0.0, D - 0.6, 0, C, D, 0.1, M['plank_b'], r=0.03)
rbox('front_board', 0.0, 0.0, 0, C, 0.4, 0.1, M['plank_b'], r=0.03)
R.back_wall(gaps=[(WX0, WX1, WZ0, WZ1)], beams=False)
R.side_walls(posts=False)
R.roof()

# ---------------------------------------------------------------- sage timber framing (shinkabe)
for x in (0.12, 5.1, 10.1, C - 0.12):
    rbox(f'back_post_{x:.1f}', x - 0.13, D - 0.14, 0.0, x + 0.13, D + 0.02, R.wall_h, TB, r=0.03)
for z0, z1 in ((0.0, 0.22), (WZ0 - 0.2, WZ0 - 0.06), (4.1, 4.3)):
    rbox(f'back_nuki_{z0:.1f}', -0.1, D - 0.12, z0, C + 0.1, D + 0.01, z1, TB, r=0.03)
for side, xi in (('l', 0.0), ('r', C)):
    for y in (0.0, D / 2, D - 0.12):
        rbox(f'{side}_post_{y:.1f}', xi - 0.14, y - 0.14, 0, xi + 0.14, y + 0.14, R.wall_h, TB, r=0.04)
    for z0, z1 in ((0.0, 0.22), (2.35, 2.5), (4.1, 4.3)):
        rbox(f'{side}_nuki_{z0:.1f}', xi - 0.1, -0.15, z0, xi + 0.1, D + 0.1, z1, TB, r=0.03)
    rbox(f'{side}_beam', xi - 0.16, -0.15, R.wall_h - 0.3, xi + 0.16, D + 0.3, R.wall_h, M['wood'], r=0.05)

# ---------------------------------------------------------------- window: frame, open casements, the fields
rbox('win_sill', WX0 - 0.2, D - 0.3, WZ0 - 0.12, WX1 + 0.2, D + 0.05, WZ0, TB, r=0.04)
rbox('win_head', WX0 - 0.2, D - 0.22, WZ1, WX1 + 0.2, D + 0.05, WZ1 + 0.18, TB, r=0.04)
for x in (WX0 - 0.12, WX1 - 0.04):
    rbox(f'win_jamb_{x:.1f}', x, D - 0.22, WZ0, x + 0.16, D + 0.05, WZ1, TB, r=0.03)
hp.casement(R, 'casement_l', WX0 + 0.05, D - 0.16, WZ0 + 0.02, WZ1 - 0.02, 1.55, -1.05)
hp.casement(R, 'casement_r', WX1 - 0.05, D - 0.16, WZ0 + 0.02, WZ1 - 0.02, 1.55, 1.05)
hp.field_view(R, WX0, WX1, D, WZ0)
ld = bpy.data.lights.new('window_sun', 'SPOT')
ld.energy, ld.color, ld.spot_size, ld.spot_blend, ld.shadow_soft_size = 7000, (1, 0.85, 0.6), math.radians(34), 0.3, 0.05
sun = bpy.data.objects.new('window_sun', ld)
bpy.context.scene.collection.objects.link(sun)
sun.location = (8.6, D + 6.5, 6.8)
sun.rotation_euler = (Vector((6.2, D - 4.6, 0.0)) - Vector(sun.location)).to_track_quat('-Z', 'Y').to_euler()

# ---------------------------------------------------------------- wardrobe (back left) + pothos, basket
AX0, AX1 = 1.4, 4.6
hp.wardrobe(R, 'wardrobe', AX0, D - 1.3, AX1, D - 0.15, h=3.0)
mp.pothos(R, 'wardrobe_pothos', AX0 + 0.8, D - 0.75, 3.0, s=1.7, trail=2.0)
hp.wicker_basket(R, 'wardrobe_basket', AX1 - 0.85, D - 0.72, 3.0)
R.block('wardrobe', AX0 - 0.1, D - 1.5, AX1 + 0.1, D)

hp.persimmons(R, 'kaki', 0.05, 9.4, 3.7, k=7)

# ---------------------------------------------------------------- cabinet + lamp + picture (back right)
KX0, KX1 = 10.4, 13.8
hp.low_cabinet(R, 'cabinet', KX0, D - 1.0, KX1, D - 0.15, h=1.3)
hp.bud_vase(R, 'cabinet_vase', KX0 + 0.55, D - 0.55, 1.3, s=1.2)
for t in range(2):
    rbox(f'cabinet_book_{t}', KX0 + 1.2 + 0.03 * t, D - 0.78, 1.3 + t * 0.12, KX0 + 1.95 - 0.02 * t, D - 0.32, 1.41 + t * 0.12,
         X['book_g'] if t else X['book_c'], r=0.025)
hp.table_lamp(R, 'lamp', KX1 - 0.75, D - 0.55, 1.3, s=1.25)
hp.picture(R, 'picture', 10.7, 13.0, D, 2.65, 3.95)
R.block('cabinet', KX0 - 0.1, D - 1.2, KX1 + 0.1, D)

# ---------------------------------------------------------------- futon (left)
hp.futon(R, 'futon', 0.3, 2.3, 2.0, 6.3)
R.block('futon', 0.0, 2.2, 2.0, 6.4)

# ---------------------------------------------------------------- desk + chair (right)
DX0, DX1, DY0, DY1 = 14.1, 15.85, 3.2, 6.0
hp.writing_desk(R, 'desk', DX0, DY0, DX1, DY1, h=1.17)
nb = rbox('notebook', -0.3, -0.38, 0, 0.3, 0.38, 0.09, X['navy'], r=0.02)
nb.location, nb.rotation_euler = (14.85, 4.3, 1.22), (0, 0, 0.15)
pg = rbox('notebook_pages', -0.28, -0.36, 0, 0.27, 0.35, 0.06, X['book_c'], r=0.01)
pg.location, pg.rotation_euler = (14.86, 4.3, 1.215), (0, 0, 0.15)
rbox('notebook_band', 15.05, 3.92, 1.17, 15.08, 4.7, 1.27, M['vermilion'], r=0.005).rotation_euler = (0, 0, 0.15)
cyl('pencil_cup', DX1 - 0.4, DY1 - 0.55, 1.17, 1.45, 0.13, X['ceramic'], verts=18)
for i, (dx, dy, tilt, mat) in enumerate(((-0.04, 0.0, 0.15, M['vermilion']), (0.03, 0.03, -0.12, M['wood_light']),
                                          (0.0, -0.04, 0.05, X['navy']), (0.04, -0.02, 0.22, M['charcoal']))):
    p = cyl(f'pencil_{i}', 0, 0, -0.22, 0.22, 0.018, mat, verts=6)
    p.location, p.rotation_euler = (DX1 - 0.4 + dx, DY1 - 0.55 + dy, 1.5), (tilt, -tilt * 0.6, 0)
hp.windsor_chair(R, 'chair', 13.3, 4.5, turn=math.pi / 2 + 0.35, s=1.3)
R.block('desk', DX0 - 0.05, DY0, C, DY1)

mp.wall_lantern(R, 'lantern_l', 0.0, 7.2, 3.4, sgn=1)
mp.wall_lantern(R, 'lantern_r', C, 7.4, 3.4, sgn=-1)

# ---------------------------------------------------------------- front genkan + zori
R.front_rail((6.0, 10.0), step=False)
rbox('genkan_stone', 6.1, -0.8, -0.12, 9.9, -0.05, 0.06, X['step'], r=0.1, wobble=0.02)
for i, x in enumerate((6.25, 9.75)):
    blob(f'genkan_rock_{i}', x, -0.45, 0.0, 0.45, 0.7, 0.3, M['stone'])
hp.zori(R, 'zori_l', 7.7, -0.42, 0.06, turn=0.12)
hp.zori(R, 'zori_r', 8.3, -0.42, 0.06, turn=-0.1)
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
R.dust(4.8, D - 5.4, 0.3, 10.2, D - 0.4, 3.4, n=22, scale=0.85)   # motes in the window's sunbeam
R.camera(target=[[0.208, 0.482], [0.795, 0.482], [0.948, 0.801], [0.053, 0.801]])
R.finish(spots, spawn=[7, 8])
