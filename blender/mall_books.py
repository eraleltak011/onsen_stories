"""駅前モール 3F 本とカフェ (mall-books) — clay diorama.

Left: long low bookshelves along the wall with cherry branches. Back: a wall of books under a
sunset-mountain mural, the new-book island, the escalator down to 2F. Right: the coffee counter
with an espresso machine and pendant lamps, a window over the city, a table with two chairs and a
hydrangea planter.

Run:  blender --background --python blender/mall_books.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import modern  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('mall-books', '駅前モール 3F 本とカフェ', '', cols=21, rows=15, wall_h=5.6)
M, P, C, D = R.M, R.P, R.cols, R.rows
mm = modern.mats(R)
plum = R.mat('plum', '#7a3a48', rough=0.6, bump=0.2)
mural_sky = R.mat('mural_sky', '#e8a070', emit=clay.hexrgb('#f0a060'), emit_strength=0.4)
mural_hill = R.mat('mural_hill', '#8a4a5a', rough=0.7)
sun = R.mat('mural_sun', '#ffc060', emit=clay.hexrgb('#ffb040'), emit_strength=1.0)
city = R.mat('city', '#bcd2e4', emit=clay.hexrgb('#d0e4f4'), emit_strength=1.0)
tower = R.mat('tower', '#8fa8c0', rough=0.5)
hydr = R.mat('hydrangea', '#8f8fd8', bump=0.5, scale=20)
covers = [R.mat(f'cover_{i}', h, rough=0.5, bump=0.2) for i, h in
          enumerate(('#c8504a', '#4f7aa8', '#e8b84a', '#6a9a5a', '#8a5a8a', '#d98a48', '#efe0c8'))]

R.floor_tiles(mm['terrazzo'], mm['stone_wall'], size=1.5)
R.back_wall(mat=mm['stone_wall'], beams=False, gaps=[(13.2, 15.8, 0.0, 3.6)])
R.side_walls(mat=mm['stone_wall'], posts=False)
R.roof()
modern.ceiling_cove(R, mm, -0.3, C + 0.3, 0.0, D, 5.0)


def shelf_run(name, x0, y0, x1, y1, h, rows=3):
    """Bookcase whose books face the room (-y for back-wall runs, +x for left-wall runs)."""
    rbox(f'{name}_case', x0, y0, 0.06, x1, y1, h, M['wood'], r=0.04)
    along_x = (x1 - x0) >= (y1 - y0)
    for k in range(rows):
        z = 0.2 + k * (h - 0.3) / rows
        n = int(((x1 - x0) if along_x else (y1 - y0)) / 0.16)
        for i in range(n):
            t0 = i / n
            if along_x:
                a, b = x0 + 0.05 + t0 * (x1 - x0 - 0.1), y0 - 0.06
                rbox(f'{name}_b_{k}_{i}', a, b, z, a + 0.12, b + 0.1, z + (h - 0.3) / rows * (0.7 + 0.2 * ((i * 7) % 3) / 2),
                     covers[(i * 3 + k) % len(covers)], r=0.01)
            else:
                a, b = x1 - 0.04, y0 + 0.05 + t0 * (y1 - y0 - 0.1)
                rbox(f'{name}_b_{k}_{i}', a, b, z, a + 0.1, b + 0.12, z + (h - 0.3) / rows * (0.7 + 0.2 * ((i * 7) % 3) / 2),
                     covers[(i * 3 + k) % len(covers)], r=0.01)


# ---------------------------------------------------------------- back wall: bookcases + mural
shelf_run('back_books', 6.2, D - 0.7, 12.6, D - 0.1, 2.0)
rbox('mural_frame', 6.6, D - 0.08, 2.4, 12.2, D, 4.4, M['wood'], r=0.03)
rbox('mural', 6.75, D - 0.1, 2.55, 12.05, D - 0.06, 4.25, mural_sky, r=0.01)
for i, (x, w, h) in enumerate(((8.0, 2.6, 0.7), (10.5, 3.0, 0.9))):
    blob(f'mural_hill_{i}', x, D - 0.11, 2.6 + h / 2, w, 0.02, h, mural_hill)
cyl('mural_sun', 10.0, D - 0.12, 3.6, 3.6, 0.35, sun, verts=24, rot=(math.pi / 2, 0, 0)).location = (10.0, D - 0.12, 3.6)
for x in (5.8, 12.9):
    rbox(f'back_pillar_{x}', x - 0.3, D - 0.4, 0, x + 0.3, D, 5.0, mm['stone_wall'], r=0.05)
shelf_run('back_side_books', 4.2, D - 0.6, 5.5, D - 0.1, 2.6)

# ---------------------------------------------------------------- left: long low shelves + blossoms + panels
shelf_run('left_books', 0.0, 4.0, 1.0, D - 0.2, 1.5, rows=2)
for i, y in enumerate((D - 1.5, 8.0)):
    rbox(f'left_panel_{i}', 0.02, y - 1.1, 2.4, 0.08, y + 1.1, 4.0, plum, r=0.02)
    blob(f'left_panel_moon_{i}', 0.09, y + 0.5, 3.5, 0.02, 0.35, 0.35, sun)
modern.flowers('left_blossom', R, 0.6, 5.2, 1.5, size=1.6)
props.plant('left_ivy', 0.5, 6.8, z=1.5, size=0.9)
cyl('left_lamp', 0.6, 10.8, 1.5, 1.9, 0.28, mm['cove'], verts=16)
R.block('long-bookshelves-back', 0.0, D - 2.0, 4.0, D)
R.block('long-bookshelves-middle', 0.0, D - 4.0, 1.05, D - 2.0)
R.block('long-bookshelves-front', 0.0, 4.0, 1.05, D - 4.0)

# ---------------------------------------------------------------- new-book island
IX0, IX1, IY0, IY1 = 4.3, 7.9, D - 2.9, D - 1.3
rbox('island_base', IX0, IY0, 0.06, IX1, IY1, 0.9, mm['sage_panel'], r=0.08)
rbox('island_glow', IX0 + 0.05, IY0 - 0.02, 0.1, IX1 - 0.05, IY0 + 0.02, 0.2, mm['cove'], r=0.02)
rbox('island_top', IX0 - 0.05, IY0 - 0.05, 0.9, IX1 + 0.05, IY1 + 0.05, 1.0, M['wood_light'], r=0.04)
for i in range(4):
    x = IX0 + 0.5 + i * 0.8
    rbox(f'island_book_{i}', x - 0.25, IY0 + 0.4, 1.0, x + 0.25, IY0 + 0.75, 1.5, covers[i + 1], r=0.02).rotation_euler = (-0.35, 0, 0)
modern.flowers('island_blossom', R, IX1 - 0.4, IY1 - 0.3, 1.0, size=1.2)
R.block('new-book-island', IX0 - 0.2, IY0 - 0.1, IX1 + 0.1, D)
BOOK = (IX0 + 1.4, IY0 + 0.5, 1.3)

# ---------------------------------------------------------------- escalator down to 2F
# The steps drop through a hole in the floor and on under the back-wall gap into a lit well.
EZ = -2.6
modern.cut_floor('escalator_well', 13.45, D - 1.6, 15.35, D + 0.1)
modern.escalator('escalator', R, mm, 13.2, 15.6, D - 2.2, D + 2.4, EZ)
for side, x0, x1 in (('l', 12.9, 13.2), ('r', 15.6, 15.9)):
    rbox(f'escalator_well_lining_{side}', x0 + (0.18 if side == 'l' else 0), D - 1.6, EZ - 0.4,
         x1 - (0.18 if side == 'r' else 0), D, 0.0, mm['stone_wall'], r=0.02)
    rbox(f'escalator_well_wall_{side}', x0, D, EZ - 0.4, x1, D + 3.8, 3.6, mm['stone_wall'], r=0.02)
rbox('escalator_well_back', 12.9, D + 3.7, EZ - 0.4, 15.9, D + 3.8, 3.6, mm['stone_wall'], r=0.02)
rbox('escalator_well_floor', 12.9, D + 2.4, EZ - 0.3, 15.9, D + 3.8, EZ, mm['terrazzo'], r=0.02)
rbox('escalator_well_lintel', 12.9, D, 3.4, 15.9, D + 3.8, 3.6, mm['stone_wall'], r=0.02)
clay.point_light('escalator_well_glow', (14.4, D + 2.6, EZ + 1.4), 110, color=(1, 0.82, 0.6), radius=0.8)
rbox('escalator_sign', 15.65, D - 0.06, 2.3, 16.3, D, 2.95, mm['sage'] if 'sage' in mm else M['wood_dark'], r=0.03)
clay.text('escalator_sign_txt', '2F', 15.975, D - 0.08, 2.62, 0.24, M['wood_light'])
R.block('escalator-foot', 13.1, D - 1.9, 15.8, D)

# ---------------------------------------------------------------- café counter (back right) + window + table
KX0, KY0 = 16.2, D - 2.6
rbox('cafe_counter', KX0, KY0, 0.06, C, KY0 + 0.8, 1.2, mm['sage_panel'], r=0.06)
rbox('cafe_counter_top', KX0 - 0.05, KY0 - 0.05, 1.2, C, KY0 + 0.85, 1.3, M['wood_light'], r=0.04)
rbox('cafe_back', KX0, D - 0.7, 0.06, C, D - 0.1, 1.3, M['wood'], r=0.04)
rbox('cafe_wall', KX0 - 0.2, D - 0.08, 1.3, C, D, 4.2, plum, r=0.02)
rbox('espresso', 18.6, D - 0.65, 1.3, 19.6, D - 0.15, 2.1, mm['steel'], r=0.08)
for i in range(4):
    cyl(f'cafe_cup_{i}', 17.0 + i * 0.35, KY0 + 0.4, 1.3, 1.48, 0.12, M['white'], verts=14)
rbox('coffee_sign', 17.0, D - 0.11, 2.6, 18.4, D - 0.06, 3.8, M['card_a'], r=0.02)
for i, x in enumerate((17.4, 19.2)):
    modern.pendant(f'cafe_pendant_{i}', mm, x, KY0 + 0.4, 3.0, R)
R.block('cafe-counter', KX0 - 0.1, KY0 - 0.1, C, D)
rbox('city_window_frame', C - 0.12, 3.2, 1.1, C - 0.02, 12.0, 4.4, M['wood'], r=0.03)
rbox('city_view', C - 0.1, 3.35, 1.25, C - 0.06, 11.85, 4.25, city, r=0.01)
for i in range(7):
    z = 1.3 + 0.35 * (i % 3) + 0.4
    rbox(f'city_tower_{i}', C - 0.11, 3.8 + i * 1.15, 1.25, C - 0.09, 4.4 + i * 1.15, z, tower, r=0.01)
for k in range(1, 4):
    rbox(f'city_mullion_{k}', C - 0.14, 3.2 + k * 2.2, 1.1, C - 0.04, 3.3 + k * 2.2, 4.4, M['wood'], r=0.02)
clay.point_light('city_light', (C - 1.5, 7.5, 3.0), 400, color=(0.95, 0.95, 1.0), radius=2.0)
TX, TY = 19.3, 10.4
cyl('table_top', TX, TY, 0.9, 0.98, 0.55, M['wood_light'], verts=24)
cyl('table_leg', TX, TY, 0.06, 0.9, 0.06, M['charcoal'], verts=8)
cyl('table_lamp', TX, TY, 0.98, 1.2, 0.12, mm['cove'], verts=12)
for i, (dx, dy) in enumerate(((-0.9, 0.0), (0.7, -0.8))):
    x, y = TX + dx, TY + dy
    rbox(f'chair_seat_{i}', x - 0.3, y - 0.3, 0.55, x + 0.3, y + 0.3, 0.65, mm['sage_panel'], r=0.06)
    rbox(f'chair_back_{i}', x - 0.3, y + 0.22, 0.65, x + 0.3, y + 0.3, 1.3, M['wood'], r=0.04)
    for ex in (-0.22, 0.22):
        for ey in (-0.22, 0.22):
            cyl(f'chair_leg_{i}_{ex}_{ey}', x + ex, y + ey, 0.06, 0.55, 0.035, M['wood'], verts=6)
R.block('window-chairs', 17.9, 9.0, C, 12.0)
for i in range(9):
    blob(f'hydrangea_{i}', C - 1.0 + 0.25 * ((i % 3) - 1), 7.4 + 0.25 * (i // 3), 1.0 + 0.12 * (i % 2), 0.35, 0.35, 0.3,
         hydr if i % 2 else M['blossom_white'])
cyl('hydrangea_pot', C - 1.0, 7.6, 0.06, 0.85, 0.42, M['white'], verts=16, r_top=0.34)
R.block('hydrangea-planter', 18.9, 6.0, C, 9.0)

# ---------------------------------------------------------------- front: only the centre of the near floor is open
R.front_rail((7.0, 14.0), wood=mm['steel'], plaster=mm['stone_wall'], moss=False)
R.block('front-wall-left', 0.0, 0.0, 7.0, 6.0)
R.block('front-wall-right', 14.0, 0.0, C, 6.0)
for x0, x1 in ((0.0, 7.0), (14.0, C)):                         # low planters mark the closed-off front corners
    rbox(f'front_planter_{x0}', x0 + 0.2, 5.3, 0.06, x1 - 0.2, 5.9, 0.7, mm['sage_panel'], r=0.06)
    for i in range(int((x1 - x0) / 0.8)):
        blob(f'front_planter_{x0}_{i}', x0 + 0.6 + i * 0.8, 5.6, 0.85, 0.55, 0.4, 0.35, M['moss'])

for y in (12.5, 8.0):
    R.lamp(0.0, y, sgn=1, z=3.8)
R.lights(key=3.2, fill=380, rim=260)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'mall-books.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [14, 4]), ('stairs-down', [14, 2]), ('book', [6, 4]), ('cafe', [16, 3]), ('window-seat', [17, 6]),
                ('shelves', [4, 5])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[2]['fixture3d'] = BOOK
R.opening('stairs-down', (13.3, D - 2.2, 0), (15.5, D, 2.2))
R.hit('book', IX0, IY0, 0.0, IX1, IY1, 1.5)
R.hit('cafe', KX0, KY0, 0.0, C, D, 2.2)
R.hit('window-seat', 17.9, 9.0, 0.0, C, 12.0, 1.4)
R.hit('shelves', 0.0, 4.0, 0.0, 1.0, D - 0.2, 1.5)
R.openings_world.pop('entry', None)              # arrival point only; the front gap is not a door here
R.camera(target=[[0.1, 0.553], [0.9, 0.553], [0.945, 0.965], [0.055, 0.965]])
R.finish(spots, spawn=[14, 4], meta={'rides': {'stairs-down': modern.escalator_up_ride(R, (14, 2), 13.2, 15.6, D - 2.2, D + 2.4, EZ)}})
