"""リユース店 (reuse) — clay diorama. A secondhand shop on the back lane.

Back: a wide window onto the garden lane under a scalloped green-and-cream valance; a flower-painted
sideboard with a tube radio, a lace doily and a vase; an open hutch of patterned plates, bowls, cups and a
teapot over folded knits, a green fan, a wooden racket, a crate. Left: a bookcase with books and film
cameras, LP bins with painted sleeves, a box of cassettes. Right: a glazed sage cabinet of jugs, a fringed
lamp and the plank counter with a brass register, a bell and yellow flowers.

Run:  blender --background --python blender/reuse.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import market_parts as mp  # noqa: E402
import reuse_parts as rp  # noqa: E402
from clay import rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('reuse', '路地のリユース店', '', cols=16, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
X = rp.mats(R)
import kit  # noqa: E402
kit.preload('records', 'bin_full', 'genre_tabs', 'display_now_playing', 'speaker_pair')
green = R.mat('valance_green', '#5f8a4a', rough=0.8, bump=0.4, scale=16, sheen=0.6)
cream = R.mat('valance_cream', '#f4e6c8', rough=0.8, bump=0.4, scale=16, sheen=0.6)
plaster_b = R.mat('plaster_blue', '#b2c6bc', rough=0.95, bump=0.8, scale=3.5)
stone_a = R.mat('floor_stone_a', '#ecd0a4', rough=0.55, coat=0.3, bump=0.4, scale=4)
stone_b = R.mat('floor_stone_b', '#e2c294', rough=0.55, coat=0.3, bump=0.4, scale=4)

WX0, WX1, WZ0, WZ1 = 2.0, 13.8, 1.5, 4.15
POSTS = [2.0, 4.95, 7.9, 10.85, 13.8]
R.floor_tiles(stone_a, stone_b, size=1.3)
R.back_wall(gaps=[(WX0, WX1, WZ0, WZ1)], z_beam=(4.2,))
R.side_walls()
R.roof()
mp.wall_patches(R, plaster_b, [('l', 4.6, 2.2, 1.0, 0.7), ('l', 1.4, 1.0, 0.8, 0.5), ('l', 8.8, 0.7, 0.9, 0.5),
                               ('r', 9.2, 3.6, 1.2, 0.8), ('r', 3.0, 2.6, 0.9, 0.6), ('r', 1.2, 4.0, 0.8, 0.4),
                               ('b', 1.0, 3.0, 0.9, 0.6), ('b', 15.0, 4.4, 0.8, 0.4)])

# ---------------------------------------------------------------- window, lane, valance, transom
mp.window_wall(R, 'win', WX0, WX1, WZ0, WZ1, POSTS, D)
mp.garden_view(R, WX0, WX1, D, sakura_x=WX0 + 1.2, seed=8)
mp.valance('valance', WX0 - 0.25, WX1 + 0.25, D - 0.36, 4.08, 0.95, 12, green, cream, M['wood_dark'], tab_mat=M['wood'])
rbox('ranma_frame', 0.0, 1.0, 3.95, 0.12, 6.0, 4.65, M['wood'], r=0.03)
rbox('ranma_back', 0.0, 1.1, 4.02, 0.05, 5.9, 4.58, M['paper_glow'], r=0.01)
for k in range(16):
    rbox(f'ranma_bar_{k}', 0.06, 1.2 + k * 0.29, 4.0, 0.14, 1.26 + k * 0.29, 4.6, M['wood_dark'], r=0.01)

# ---------------------------------------------------------------- sideboard + radio (back left)
SX0, SX1 = 2.6, 6.2
top = rp.painted_sideboard(R, 'sideboard', SX0, D - 1.0, SX1, D - 0.2, h=1.2)
RX = 4.3
rp.radio(R, 'radio', RX, D - 0.57, top, s=1.0)
rp.doily(R, 'doily', SX0 + 0.5, D - 0.55, top, r=0.34)
mp.flower_vase(R, 'side_vase', SX0 + 0.5, D - 0.55, top + 0.015, s=1.05, color='white', n_blooms=10)
rp.book_stack(R, 'side_books', SX1 - 0.5, D - 0.6, top, k=4, w=0.6, d=0.42, rot=0.1)
R.block('rear-display-foot', 0.0, D - 0.95, C, D)

# ---------------------------------------------------------------- hutch of dishes and knits, fan, racket, crate
HX0, HX1, HX2 = 7.3, 10.3, 11.25
HY0, HY1 = D - 0.85, D - 0.2
for (fx, fy) in ((HX0 + 0.1, HY0 + 0.1), (HX2 - 0.1, HY0 + 0.1)):
    blob_ = rp.blob(f'hutch_foot_{fx:.1f}', fx, fy, 0.05, 0.16, 0.16, 0.12, M['wood_dark'])
rbox('hutch_back', HX0, HY1 - 0.06, 0.1, HX1, HY1, 2.75, M['wood_dark'], r=0.02)
rbox('hutch_back_r', HX1, HY1 - 0.06, 0.1, HX2, HY1, 1.55, M['wood_dark'], r=0.02)
for x in (HX0, HX1 - 0.05):
    rbox(f'hutch_side_{x:.1f}', x - 0.05, HY0, 0.1, x + 0.1, HY1, 2.8, M['wood'], r=0.03)
rbox('hutch_side_r', HX2 - 0.1, HY0, 0.1, HX2, HY1, 1.6, M['wood'], r=0.03)
for z in (0.12, 1.0, 1.85):
    rbox(f'hutch_board_{z}', HX0, HY0, z, HX1, HY1, z + 0.07, M['wood'], r=0.025)
    rbox(f'hutch_lip_{z}', HX0, HY0 - 0.02, z + 0.04, HX1, HY0 + 0.03, z + 0.12, M['wood_dark'], r=0.015)
rbox('hutch_top', HX0 - 0.1, HY0 - 0.06, 2.75, HX1 + 0.05, HY1 + 0.02, 2.86, M['wood'], r=0.03)
for z in (0.12, 0.85, 1.55):
    rbox(f'hutch_r_board_{z}', HX1, HY0, z, HX2, HY1, z + 0.07, M['wood'], r=0.025)
for i, mo in enumerate(('blue', 'red', 'blue')):                # top tier: painted plates on stands
    rp.plate_on_stand(R, f'plate_{i}', HX0 + 0.55 + i * 0.95, HY1 - 0.22, 1.92, r=0.34, motif=mo)
rp.bowl_stack(R, 'bowls', HX0 + 0.45, HY0 + 0.33, 1.07, k=3, s=1.1)
for i in range(2):
    rp.cup(R, f'cup_{i}', HX0 + 1.0 + i * 0.32, HY0 + 0.3, 1.07, s=1.2)
rp.teapot(R, 'teapot', HX0 + 1.95, HY0 + 0.33, 1.07, s=1.25)
rp.cup(R, 'cup_2', HX0 + 2.6, HY0 + 0.3, 1.07, s=1.2)
for i in range(3):                                               # bottom tier: folded knits
    rp.sweater_stack(R, f'knit_{i}', HX0 + 0.12 + i * 0.97, HY0 + 0.08, HX0 + 0.95 + i * 0.97, HY1 - 0.1, 0.19, k=4, seed=i)
rp.book_stack(R, 'hutch_books', HX0 + 0.7, HY0 + 0.35, 2.86, k=4, w=0.65, d=0.42, rot=-0.08)
rp.bowl_stack(R, 'bowls_r', HX1 + 0.45, HY0 + 0.33, 0.92, k=2, s=0.9)
for i in range(2):
    rp.cup(R, f'cup_r_{i}', HX1 + 0.3 + i * 0.35, HY0 + 0.3, 0.19, s=1.1, mat=M['celadon'] if i else None)
rp.fan(R, 'fan', HX1 + 0.48, HY0 + 0.32, 1.62, s=1.35, turn=0.3)
rp.racket(R, 'racket', 11.75, D - 0.4, 0.0, lean=0.15, turn=0.1)
# used-record crates from the prop library (1.6 scene units per metre ~ the shop's furniture scale)
for k, x in enumerate((12.15, 13.02)):
    kit.put('records', 'bin_full', (x, D - 0.6, 0.0), scale=1.9, name=f'record_bin_{k}')
kit.put('records', 'genre_tabs', (12.6, D - 0.66, 0.69), scale=1.7, name='record_tabs')
kit.put('records', 'display_now_playing', (12.6, D - 0.32, 0.69), scale=1.8, heading=0.1, name='record_now_playing')

# ---------------------------------------------------------------- left: bookcase with cameras, LP bins, cassettes
BY0, BY1 = 6.3, D - 0.6
shelves = rp.bookcase(R, 'bookcase', BY0, BY1, depth=0.85, h=3.6)
for k, z in enumerate(shelves[:3]):
    rp.books_row(R, f'books_{k}', BY0 + 0.15, BY1 - 0.4, z, depth=0.66, lean_end=(k != 1))
for i, (yy, kind) in enumerate(((BY0 + 0.6, 'slr'), (BY0 + 1.45, 'slr'), (BY0 + 2.3, 'tlr'))):
    rp.camera(R, f'camera_{i}', 0.42, yy, shelves[3], kind=kind)
rp.books_row(R, 'books_top', BY0 + 1.7, BY1 - 0.15, shelves[4], depth=0.6, hmin=0.3, hmax=0.42, lean_end=False)
rp.blob('top_pot', 0.45, BY0 + 0.55, shelves[4] + 0.15, 0.42, 0.42, 0.3, X['china'])
rp.blob('top_pot_lid', 0.45, BY0 + 0.55, shelves[4] + 0.3, 0.26, 0.26, 0.08, X['china'])
rp.cyl('top_tin', 0.45, BY0 + 1.25, shelves[4], shelves[4] + 0.26, 0.15, M['brass'], verts=18)
mp.pothos(R, 'shelf_pothos', 0.42, BY0 + 0.45, 3.66, s=1.25, trail=1.6)
rp.lp_bin(R, 'lp_front', 0.2, 3.3, 1.9, 5.6, h=0.8, cols=2)
rbox('lp_riser', 0.85, 5.75, 0.0, 1.9, 8.1, 0.35, M['wood_dark'], r=0.03)
with mp.Place('lp_back_grp', pivot=(0, 0, 0), at=(0, 0, 0.35)):
    rp.lp_bin(R, 'lp_back', 0.85, 5.75, 1.9, 8.1, h=0.8, cols=1)
rp.cassette_box(R, 'cassettes', 0.15, 2.1, 1.55, 3.1, h=0.5)
R.block('left-record-boxes', 0.0, 2.0, 1.9, D - 1.0)

# ---------------------------------------------------------------- right: glass cabinet, lamp, counter
rp.glass_cabinet(R, 'cabinet', 14.1, D - 1.45, C - 0.1, D - 0.12, h=3.5)
mp.pothos(R, 'cabinet_pothos', 14.75, D - 0.8, 3.54, s=1.3)
rbox('cabinet_box', 15.2, D - 1.0, 3.54, 15.75, D - 0.5, 3.76, M['wood_light'], r=0.02)
KX0, KY0, KY1 = 14.5, 3.6, 7.6
top = mp.plank_counter(R, 'counter', KX0, KY0, C - 0.05, KY1, h=1.22)
mp.register(R, 'register', C - 0.72, 5.35, top, rot=-math.pi / 2, s=0.82)
rp.bell(R, 'bell', KX0 + 0.3, 6.6, top, s=1.2)
mp.flower_vase(R, 'counter_vase', KX0 + 0.5, KY0 + 0.4, top, s=1.15, color='yellow', n_blooms=11)
rp.floor_lamp(R, 'lamp', C - 0.45, KY1 - 0.4, top, h=1.75)
R.block('counter-back-and-glass-cabinet', KX0 - 0.1, KY0 - 0.1, C, D)

for k, (wx, y, z, sg) in enumerate(((0.0, 9.6, 4.1, 1), (0.0, 3.0, 3.2, 1), (C, 9.0, 3.8, -1), (C, 2.4, 3.2, -1))):
    mp.wall_lantern(R, f'lantern_{k}', wx, y, z, sgn=sg)

R.front_rail((5.0, 11.0))
R.lights(key=3.4, fill=300, rim=220)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'reuse.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 9]), ('radio', [4, 2]), ('shelves', [9, 1]), ('records', [2, 5]), ('counter', [13, 4]),
                ('lanes-door', [7, 10])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[1]['fixture3d'] = (RX, D - 0.9, 1.7)
R.opening('lanes-door', (5.1, -0.3, 0), (10.9, -0.3, 1.3))
R.hit('radio', RX - 0.85, D - 0.9, 1.2, RX + 0.85, D - 0.3, 2.15)
R.dust(4.0, 4.0, 0.8, 12.0, 9.0, 3.6, n=18, scale=0.8)
R.camera(target=[[0.211, 0.565], [0.792, 0.565], [0.985, 0.955], [0.018, 0.955]])
R.finish(spots, spawn=[7, 9])
