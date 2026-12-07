"""駅前モール 2F 服と雑貨 (mall-style) — clay diorama.

Back: an atrium railing looking out over cherry trees, stairs down to 1F (left), a fitting-room door
and an escalator up to 3F (right). Left: clothing racks, a hat stand, folded knits. Right: a tall
gold-framed mirror and shelves of cups, towels and baskets. Wooden floor, sage pillars.

Run:  blender --background --python blender/mall_style.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import modern  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('mall-style', '駅前モール 2F 服と雑貨', '', cols=16, rows=11, wall_h=5.4)
M, P, C, D = R.M, R.P, R.cols, R.rows
mm = modern.mats(R)
sky = R.mat('sky', '#f6e2c0', emit=clay.hexrgb('#ffe8c0'), emit_strength=1.2)
mirror = R.mat('mirror', '#dde6e4', rough=0.02, metallic=0.9, bump=0.0)
cloth = [R.mat(f'cloth_{i}', h, rough=0.95, bump=0.6, scale=40, sss=0.2) for i, h in
         enumerate(('#ece0c8', '#b89878', '#6a6058', '#d8b890', '#8a8f9a', '#f2e8d8'))]
curtain = R.mat('curtain', '#e8a8a8', rough=0.9, bump=0.5, scale=20, sheen=0.6)

R.floor_planks(mat_a=M['wood_light'], mat_b=M['plank'], strip=0.7)
R.back_wall(mat=mm['stone_wall'], beams=False, gaps=[(3.6, 10.8, 0.0, 4.2), (11.0, 13.6, 0.0, 3.6)])
R.side_walls(mat=mm['stone_wall'], posts=False)
R.roof()
modern.ceiling_cove(R, mm, -0.3, C + 0.3, 0.0, D, 4.8)
for x in (3.6, 10.8):
    rbox(f'pillar_{x}', x - 0.3, D - 0.3, 0, x + 0.3, D + 0.3, 4.8, mm['sage_panel'], r=0.06)

# ---------------------------------------------------------------- atrium railing + view across
rbox('atrium_floor_edge', 3.9, D - 0.1, -0.2, 10.5, D + 0.1, 0.1, mm['stone_wall'], r=0.02)
rbox('atrium_rail_top', 3.9, D - 0.3, 1.25, 10.5, D - 0.1, 1.38, M['wood'], r=0.04)
for i in range(15):
    x = 4.0 + i * 0.44
    cyl(f'atrium_baluster_{i}', x, D - 0.2, 0.1, 1.25, 0.04, M['wood'], verts=8)
rbox('void_far_floor', 3.0, D + 4.0, -2.0, 11.4, D + 6.0, -1.8, mm['terrazzo'], r=0.02)
rbox('void_sky', 0.0, D + 7.0, -2.0, C, D + 7.1, 3.2, sky, r=0.02)
for i in range(5):
    x = 4.4 + i * 1.5
    cyl(f'void_trunk_{i}', x, D + 5.5, -1.8, 0.8, 0.09, M['wood_dark'], verts=8)
    for k in range(6):
        blob(f'void_bloom_{i}_{k}', x + 0.35 * ((k % 3) - 1), D + 5.5, 1.0 + 0.3 * (k // 3), 0.5, 0.4, 0.38,
             M['pink'] if k % 2 else M['blossom_white'])
rbox('void_roofline', 3.0, D + 6.2, 2.0, 11.4, D + 6.6, 2.3, M['roof'], r=0.05)
for i in range(4):
    modern.pendant(f'atrium_pendant_{i}', mm, 5.0 + i * 1.5, D + 1.2, 3.2, R)
clay.point_light('atrium_sun', (7.2, D + 3.0, 4.0), 700, color=(1, 0.9, 0.75), radius=3.0)

# stairs down to 1F (back left, going down out of view behind the wall)
for k in range(7):
    rbox(f'stair_down_{k}', 1.2, D - 0.1 + k * 0.35, -0.3 * (k + 1), 3.2, D + 0.25 + k * 0.35, -0.3 * k + 0.06,
         M['wood_light'], r=0.02)
rbox('stair_rail_l', 1.1, D - 1.0, 0.06, 1.2, D, 1.2, M['wood'], r=0.03)
rbox('stair_rail_r', 3.2, D - 1.0, 0.06, 3.3, D, 1.2, M['wood'], r=0.03)
rbox('stair_opening', 1.2, D, 0, 3.2, D + 0.3, 0.06, M['charcoal'], r=0.01)

# fitting room door (scale-door) between the railing and the escalator
rbox('fitting_frame', 9.5 - 0.1, D - 0.45, 0.06, 10.6 + 0.1, D - 0.3, 3.0, M['wood'], r=0.03)
rbox('fitting_curtain', 9.5, D - 0.5, 0.2, 10.6, D - 0.42, 2.9, curtain, r=0.04)

# escalator up (back right)
modern.escalator('escalator', R, mm, 11.2, 13.4, D - 2.6, D + 0.1, 2.6)
rbox('escalator_well', 11.0, D + 0.3, 0, 13.6, D + 0.4, 3.6, M['charcoal'], r=0.02)
R.block('rear-railing-and-stair-base', 0.0, D - 0.95, C, D)
R.block('right-escalator-foot', 11.1, D - 1.9, 13.5, D - 0.9)

# ---------------------------------------------------------------- left: racks, hats, knits
for k, y in enumerate((8.6, 6.0)):
    for x in (0.25, 1.75):
        cyl(f'rack_post_{k}_{x}', x, y, 0.06, 2.3, 0.04, M['wood'], verts=8)
    rbox(f'rack_bar_{k}', 0.2, y - 1.1, 2.2, 0.3, y + 1.1, 2.28, M['wood'], r=0.02)
    for i in range(8):
        yy = y - 0.95 + i * 0.27
        rbox(f'garment_{k}_{i}', 0.0, yy - 0.12, 0.9, 0.55, yy + 0.12, 2.15, cloth[(i + k) % len(cloth)], r=0.08)
for k, y in enumerate((8.6, 6.0)):
    for side in (-1.1, 1.1):
        cyl(f'rack_leg_{k}_{side}', 0.25, y + side, 0.06, 2.3, 0.04, M['wood'], verts=8)
cyl('hat_stand', 1.5, 4.6, 0.06, 1.8, 0.04, M['wood'], verts=8)
cyl('hat_stand_base', 1.5, 4.6, 0.06, 0.12, 0.3, M['wood'], verts=16)
for i, (z, mat) in enumerate(((1.85, cloth[3]), (1.4, cloth[2]))):
    cyl(f'hat_brim_{i}', 1.5, 4.6, z, z + 0.04, 0.38, mat, verts=20)
    blob(f'hat_crown_{i}', 1.5, 4.6, z + 0.15, 0.4, 0.4, 0.25, mat)
rbox('knit_table', 0.2, 2.4, 0.06, 1.8, 4.0, 0.9, M['wood_light'], r=0.04)
for i in range(3):
    for t in range(3):
        rbox(f'knit_{i}_{t}', 0.3 + i * 0.5, 2.6, 0.9 + t * 0.14, 0.75 + i * 0.5, 3.8, 1.03 + t * 0.14, cloth[(i * 2 + t) % len(cloth)], r=0.06)
modern.flowers('left_vase', R, 0.6, 1.7, 0.06, pink=False, size=1.3)
R.block('left-clothing-racks-and-display-table', 0.0, 1.3, 1.95, D - 0.9)

# ---------------------------------------------------------------- right: planter, mirror, home-goods shelves
props.plant('right_planter', C - 0.8, D - 1.6, size=1.4)
R.block('right-planter', C - 1.9, D - 3.9, C, D - 0.9)
MX = C - 0.15
rbox('mirror_frame', MX - 0.15, 4.0, 0.2, MX, 5.6, 3.4, mm['gold'], r=0.3)
rbox('mirror_glass', MX - 0.2, 4.12, 0.32, MX - 0.12, 5.48, 3.28, mirror, r=0.25)
for z in (0.9, 1.6, 2.3, 3.0):
    rbox(f'goods_shelf_{z}', C - 0.9, 0.8, z, C, 3.6, z + 0.06, M['wood_light'], r=0.02)
for i in range(4):
    cyl(f'goods_cup_{i}', C - 0.5, 1.1 + i * 0.6, 3.06, 3.3, 0.14, M['white'], verts=14)
    rbox(f'goods_towel_{i}', C - 0.8, 0.95 + i * 0.65, 2.36, C - 0.15, 1.45 + i * 0.65, 2.6, cloth[i % len(cloth)], r=0.05)
    props.basket(f'goods_basket_{i}', C - 0.5, 1.2 + i * 0.65, z=0.96, size=0.55)
R.block('right-mirror-and-home-goods-wall', C - 1.0, 0.7, C, 7.1)

for y in (8.8, 3.0):
    R.lamp(0.0, y, sgn=1, z=3.8)
R.lamp(C, 7.6, sgn=-1, z=3.8)

R.front_rail((5.0, 10.0), wood=mm['steel'], plaster=mm['stone_wall'], moss=False)
R.lights(key=3.2, fill=340, rim=240)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'mall-style.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 9]), ('mirror', [14, 5]), ('apparel', [2, 5]), ('atrium', [8, 1]), ('stairs-down', [2, 2]),
                ('stairs-up', [12, 3]), ('scale-shelf', [14, 7]), ('scale-door', [10, 1])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[1]['fixture3d'] = (MX - 0.2, 4.8, 2.0)
R.opening('stairs-down', (1.2, D - 0.3, 0), (3.2, D - 0.3, 2.0))
R.opening('stairs-up', (11.3, D - 2.6, 0), (13.3, D, 2.6))
R.hit('mirror', MX - 0.2, 4.0, 0.2, MX, 5.6, 3.4)
R.hit('scale-shelf', C - 0.9, 0.8, 0.9, C, 3.6, 3.1)
R.hit('scale-door', 9.4, D - 0.5, 0.0, 10.7, D - 0.3, 3.0)
R.camera(target=[[0.238, 0.551], [0.776, 0.551], [0.997, 0.942], [0.013, 0.942]])
R.finish(spots, spawn=[7, 9])
