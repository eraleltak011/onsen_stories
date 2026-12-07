"""駅前モール 1F 食品 (mall-food) — clay diorama. Baked sweets and gifts by the station.

Left: a long curved pastry showcase with a cake stand and blossoms, gift shelves behind.
Centre back: an arcade with glass doors and cherry trees outside. Centre: a gift-box island.
Right: an escalator up to 2F and a tall wall case of gift boxes, a pink hydrangea pot.

Run:  blender --background --python blender/mall_food.py -- [--preview]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import modern  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('mall-food', '駅前モール 1F 食品', '', cols=16, rows=11, wall_h=5.4)
M, C, D = R.M, R.cols, R.rows
mm = modern.mats(R)
sky = R.mat('sky', '#f6e2c0', emit=clay.hexrgb('#ffe8c0'), emit_strength=1.2)

AX0, AX1 = 5.2, 8.4                                           # arcade opening in the back wall
modern.floor(R, mm)
R.back_wall(mat=mm['stone_wall'], beams=False, gaps=[(AX0, AX1, 0.0, 3.6), (11.2, 13.6, 0.0, 3.6)])
rbox('escalator_well', 11.2, D + 0.3, 0, 13.6, D + 0.4, 3.6, M['charcoal'], r=0.02)
R.side_walls(mat=mm['stone_wall'], posts=False)
R.roof()
modern.ceiling_cove(R, mm, -0.3, C + 0.3, 0.0, D, 4.6)

# ---------------------------------------------------------------- arcade: glass doors, cherry trees outside
rbox('arcade_floor', AX0, D, -0.1, AX1, D + 3.0, 0.06, mm['terrazzo'], r=0.02)
for side, x in (('l', AX0), ('r', AX1 - 0.3)):
    rbox(f'arcade_wall_{side}', x, D, 0, x + 0.3, D + 3.0, 3.6, mm['stone_wall'], r=0.03)
rbox('arcade_head', AX0, D, 3.6, AX1, D + 3.0, 3.9, mm['stone_wall'], r=0.03)
for k in range(3):
    x0 = AX0 + 0.3 + k * (AX1 - AX0 - 0.6) / 3
    rbox(f'arcade_door_{k}', x0 + 0.04, D + 2.6, 0.06, x0 + (AX1 - AX0 - 0.6) / 3 - 0.04, D + 2.68, 3.0, mm['glass'], r=0.02)
    rbox(f'arcade_door_frame_{k}', x0, D + 2.58, 0.06, x0 + 0.06, D + 2.7, 3.0, mm['steel'], r=0.01)
rbox('arcade_sky', AX0 - 2, D + 5.5, 0, AX1 + 2, D + 5.6, 4.0, sky, r=0.02)
for i in range(3):
    x = AX0 + 0.6 + i * 1.1
    cyl(f'outside_trunk_{i}', x, D + 4.0, 0, 1.6, 0.08, M['wood_dark'], verts=8)
    for k in range(6):
        blob(f'outside_bloom_{i}_{k}', x + 0.3 * ((k % 3) - 1), D + 4.0, 1.8 + 0.25 * (k // 3), 0.45, 0.35, 0.35,
             M['pink'] if k % 2 else M['blossom_white'])
clay.point_light('arcade_sun', ((AX0 + AX1) / 2, D + 3.5, 3.0), 500, color=(1, 0.9, 0.75), radius=2.0)
for x in (AX0 - 0.6, AX1 + 0.4):
    modern.flowers(f'arcade_flowers_{x:.1f}', R, x, D - 0.6, 0.06, size=1.2)

# ---------------------------------------------------------------- left: rear cases + curved pastry showcase
modern.wall_case('left_rear_case', R, mm, 0.0, D - 1.0, 3.8, D - 0.1, h=3.0)
pend = [(1.2, D - 2.0), (2.4, D - 2.0)]
for i, (x, y) in enumerate(pend):
    modern.pendant(f'pendant_{i}', mm, x, y, 3.3, R)
modern.showcase('rear_case', R, mm, 2.4, D - 3.3, 3.9, D - 2.2, h=1.2)
R.block('left-wall-and-rear-cases', 0.0, D - 3.4, 4.0, D)
modern.showcase('pastry_case', R, mm, 0.15, 2.3, 2.7, 6.8, h=1.3)
cyl('cake_stand', 1.0, 6.2, 1.35, 1.75, 0.08, mm['gold'], verts=10)
cyl('cake_plate', 1.0, 6.2, 1.75, 1.8, 0.4, M['white'], verts=24)
cyl('cake', 1.0, 6.2, 1.8, 2.05, 0.32, mm['cake'], verts=24)
modern.flowers('pastry_flowers', R, 0.6, 7.4, 1.35, size=1.0)
R.block('left-curved-pastry-case', 0.0, 2.2, 2.9, 7.0)
modern.flowers('left_pot', R, 4.6, D - 0.5, 0.06, size=1.4)
R.block('left-flower-pot', 4.1, D - 0.95, 5.0, D)

# ---------------------------------------------------------------- centre: gift island
modern.showcase('gift_island', R, mm, 8.2, D - 2.8, 10.8, D - 1.4, h=1.0, goods='box')
for i, x in enumerate((8.7, 9.5, 10.3)):
    modern.gift_stack(f'island_stack_{i}', mm, x, D - 2.1, 1.05, n=2 + i % 2)
modern.wall_case('back_case', R, mm, 8.6, D - 0.9, 11.0, D - 0.1, h=2.6)
R.block('gift-island-and-back-shelves', 8.0, D - 3.0, 11.0, D)

# ---------------------------------------------------------------- right: escalator + wall case + hydrangea
modern.escalator('escalator', R, mm, 11.2, 13.6, D - 4.0, D + 0.1, 3.0)
R.block('escalator-and-rail', 11.1, D - 3.9, 13.7, D)
modern.wall_case('right_case', R, mm, C - 1.0, D - 5.6, C, D - 0.2, h=3.2, shelves=4)
modern.showcase('right_low_case', R, mm, C - 1.8, 5.4, C - 1.0, D - 0.4, h=1.0, goods='box')
for i in range(7):
    blob(f'hydrangea_{i}', C - 0.7 + 0.2 * ((i % 3) - 1), 4.6 + 0.15 * (i // 3), 1.0 + 0.15 * (i % 2), 0.3, 0.3, 0.28,
         M['pink'] if i % 2 else M['blossom_white'])
cyl('hydrangea_pot', C - 0.7, 4.6, 0.06, 0.8, 0.32, M['white'], verts=16, r_top=0.26)
R.block('right-wall-gift-case', C - 1.9, 5.1, C, D)

for y in (8.6, 5.0):
    R.lamp(0.0, y, sgn=1, z=3.6)
for y in (8.6, 3.0):
    R.lamp(C, y, sgn=-1, z=3.6)

R.front_rail((5.0, 10.0), wood=mm['steel'], plaster=mm['stone_wall'], moss=False)
R.lights(key=3.2, fill=340, rim=240)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'mall-food.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 9]), ('samples', [3, 5]), ('gift-box', [9, 3]), ('arcade', [6, 1]), ('stairs-up', [12, 4]),
                ('station-door', [7, 10])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[1]['fixture3d'] = (1.6, 5.0, 1.4)
R.opening('station-door', (5.1, -0.3, 0), (9.9, -0.3, 1.3))
R.opening('stairs-up', (11.3, D - 4.0, 0), (13.5, D - 0.3, 4.4))
R.hit('samples', 0.15, 2.3, 0.0, 2.7, 6.8, 1.4)
R.camera(target=[[0.222, 0.519], [0.793, 0.519], [0.997, 0.931], [0.012, 0.931]])
R.finish(spots, spawn=[7, 9])
