"""スーパー (market) — clay diorama. A small neighborhood grocery on the prefectural road.

Back: a wide shop window onto a garden lane (cherry tree, hydrangeas, fence, tiled houses) under a
scalloped green-and-cream valance; a wooden bread hutch in front of it.
Left: tiered, tilted wooden crates heaped with produce. Right: a mint retro milk fridge and the plank
checkout counter with a brass register, paper bags and a vase of yellow flowers.

Run:  blender --background --python blender/market.py -- [--preview]
"""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import goods  # noqa: E402
import market_parts as mp  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from market_parts import Place  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('market', 'スーパー', 'かごを手に、棚から好きなものをえらぶ。青果、焼きたての丸パン、びんの牛乳、真鍮色のレジ。',
         cols=16, rows=11)
M, P, C, D = R.M, R.P, R.cols, R.rows
X = mp.mats(R)
G = goods.Goods(R)
rng = random.Random(4)
KIT_TIERS = {0} if '--kit' in sys.argv else set()   # tiers whose produce comes from the prop library
if KIT_TIERS:
    import kit  # noqa: E402
    KG = kit.KitProduce()
green = R.mat('valance_green', '#5f8a4a', rough=0.8, bump=0.4, scale=16, sheen=0.6)
cream = R.mat('valance_cream', '#f4e6c8', rough=0.8, bump=0.4, scale=16, sheen=0.6)

WX0, WX1, WZ0, WZ1 = 1.6, 13.0, 1.3, 4.15
POSTS = [1.6, 4.45, 7.3, 10.15, 13.0]
R.floor_tiles(M['tile_a'], M['tile_b'], size=1.0)
R.back_wall(gaps=[(WX0, WX1, WZ0, WZ1)], z_beam=(4.2,))
R.side_walls()
R.roof()

# ---------------------------------------------------------------- window, garden lane, valance
mp.window_wall(R, 'win', WX0, WX1, WZ0, WZ1, POSTS, D)
mp.garden_view(R, WX0, WX1, D, sakura_x=WX0 + 1.4)
mp.valance('valance', WX0 - 0.25, WX1 + 0.25, D - 0.36, 4.08, 0.95, 12, green, cream, M['wood_dark'], tab_mat=M['wood'])
# lattice transom high on the left wall
rbox('ranma_frame', 0.0, 1.0, 3.95, 0.12, 6.4, 4.65, M['wood'], r=0.03)
rbox('ranma_back', 0.0, 1.1, 4.02, 0.05, 6.3, 4.58, M['paper_glow'], r=0.01)
for k in range(18):
    rbox(f'ranma_bar_{k}', 0.06, 1.2 + k * 0.29, 4.0, 0.14, 1.26 + k * 0.29, 4.6, M['wood_dark'], r=0.01)

# ---------------------------------------------------------------- bread hutch (back centre)
BX0, BX1 = 7.2, 11.3
BY0, BY1 = D - 1.0, D - 0.3
for (fx, fy) in ((BX0 + 0.15, BY0 + 0.12), (BX1 - 0.15, BY0 + 0.12), (BX0 + 0.15, BY1 - 0.12), (BX1 - 0.15, BY1 - 0.12)):
    cyl(f'hutch_foot_{fx:.1f}_{fy:.1f}', fx, fy, 0.0, 0.14, 0.09, M['wood_dark'], verts=12, r_top=0.07)
rbox('hutch_base', BX0, BY0, 0.12, BX1, BY1, 0.72, M['wood'], r=0.05)
for k in range(13):                                              # tongue-and-groove front
    x = BX0 + 0.15 + k * (BX1 - BX0 - 0.3) / 12
    rbox(f'hutch_groove_{k}', x - 0.012, BY0 - 0.02, 0.2, x + 0.012, BY0 + 0.01, 0.62, M['wood_dark'], r=0.004)
for k, (a, b) in enumerate(((BX0 + 1.2, BX0 + 2.0), (BX1 - 2.0, BX1 - 1.2))):
    rbox(f'hutch_door_{k}', a, BY0 - 0.05, 0.24, b, BY0, 0.6, M['wood_light'], r=0.03)
    blob(f'hutch_knob_{k}', (a + b) / 2, BY0 - 0.07, 0.48, 0.06, 0.05, 0.06, X['brass'])
for x in (BX0, BX1 - 0.12):
    rbox(f'hutch_side_{x:.1f}', x, BY0, 0.7, x + 0.12, BY1, 2.0, M['wood'], r=0.05)
for z in (0.7, 1.36):
    rbox(f'hutch_shelf_{z}', BX0 + 0.05, BY0, z, BX1 - 0.05, BY1, z + 0.07, M['wood_light'], r=0.025)
    rbox(f'hutch_lip_{z}', BX0 + 0.1, BY0 - 0.02, z + 0.04, BX1 - 0.1, BY0 + 0.04, z + 0.12, M['wood'], r=0.02)
    rbox(f'hutch_backrail_{z}', BX0 + 0.1, BY1 - 0.06, z, BX1 - 0.1, BY1, z + 0.22, M['wood_dark'], r=0.02)
rbox('hutch_top', BX0 - 0.08, BY0 - 0.06, 2.0, BX1 + 0.08, BY1 + 0.02, 2.1, M['wood'], r=0.035)
rbox('hutch_crest', BX0 + 0.3, BY1 - 0.08, 2.1, BX1 - 0.3, BY1, 2.28, M['wood_dark'], r=0.03)
z = mp.plate(R, 'plate_buns', BX0 + 1.06, BY0 + 0.38, 0.77, 1.85, 0.55)
for k in range(3):
    G.bun(f'bun_{k}', BX0 + 0.5 + k * 0.56, BY0 + 0.38 + 0.04 * (k % 2), z, s=1.7)
for k in range(2):
    G.croissant(f'croissant_{k}', BX1 - 1.45 + k * 0.72, BY0 + 0.38, 0.77, s=1.8, rot=math.pi / 2 + 0.25 * (k - 0.5))
G.croissant('croissant_back', BX1 - 0.65, BY0 + 0.45, 0.77, s=1.3, rot=math.pi / 2 - 0.2)
z = mp.plate(R, 'plate_boules', BX0 + 1.07, BY0 + 0.38, 1.43, 1.9, 0.6)
for k in range(2):
    mp.boule(G, f'boule_{k}', BX0 + 0.65 + k * 0.85, BY0 + 0.38, z, s=1.6)
for k in range(3):
    mp.shokupan(G, f'shokupan_{k}', BX1 - 1.7 + k * 0.55, BY0 + 0.4, 1.43, s=1.5)
mp.flower_vase(R, 'hutch_vase', BX0 + 1.4, BY0 + 0.4, 2.1, s=1.25, color='white', n_blooms=11)
top = G.basket('baguette_basket', BX1 + 0.08, BY0 + 0.05, BX1 + 0.62, BY1 - 0.05, 0.02, h=0.5)
for k in range(4):
    G.baguette(f'baguette_{k}', BX1 + 0.22 + (k % 2) * 0.24, BY0 + 0.22 + (k // 2) * 0.24, 0.2, s=1.0, tilt=0.12 + 0.06 * k,
               rot=0.6 * k)
R.block('rear-bread-shelf', BX0 - 0.1, D - 1.2, 12.0, D)

# ---------------------------------------------------------------- produce: stepped stand of tilted crates (left wall)
Y0, Y1 = 3.25, D - 0.3
TIERS = [  # (front x, crate depth, z, kinds front->back)
    (1.85, 0.9, 0.42, ('tomato', 'eggplant', 'apple')),
    (1.58, 0.9, 1.02, ('tomato', 'onion', 'sweet_potato')),
    (1.31, 0.9, 1.62, ('carrot', 'radish', 'broccoli')),
    (1.04, 0.9, 2.22, ('tomato', 'cabbage', 'lettuce')),
]
KIND = {  # scale, step x, step y, layers
    'tomato': (1.3, 0.36, 0.36, 3), 'apple': (1.25, 0.38, 0.38, 3), 'eggplant': (1.25, 0.36, 0.25, 2),
    'onion': (1.3, 0.34, 0.34, 3), 'sweet_potato': (1.25, 0.34, 0.26, 3),
    'carrot': (1.15, 0.62, 0.15, 2), 'radish': (1.5, 0.38, 0.38, 2), 'broccoli': (1.5, 0.4, 0.4, 2),
    'cabbage': (1.05, 0.62, 0.6, 2), 'lettuce': (1.6, 0.6, 0.55, 2),
}
TILT = 0.32
rbox('produce_backboard', 0.0, Y0 - 0.15, 0.0, 0.1, Y1 + 0.15, 2.9, M['wood_dark'], r=0.03)
for k, (fx, dep, z, kinds) in enumerate(TIERS):
    for yy in (Y0 - 0.15, Y1 + 0.03):                             # stepped end boards
        rbox(f'produce_end_{k}_{yy:.1f}', 0.05, yy, 0.0 if k == 0 else TIERS[k - 1][2] - 0.1, fx, yy + 0.12, z + 0.12, M['wood'], r=0.04)
    rbox(f'produce_step_{k}', fx - 0.16, Y0 - 0.05, 0.0 if k == 0 else z - 0.6, fx, Y1 + 0.05, z - 0.02, M['wood'], r=0.04)
    rbox(f'produce_rail_{k}', 0.1, Y0 - 0.05, z - 0.2, fx - 0.16, Y1 + 0.05, z - 0.06, M['wood_dark'], r=0.03)
    span = (Y1 - Y0) / 3
    for q, kind in enumerate(kinds):
        a, b = Y0 + q * span + 0.03, Y0 + (q + 1) * span - 0.03
        with Place(f'crate_grp_{k}_{q}', pivot=(fx, (a + b) / 2, z), rot=(0, TILT, 0)):
            x0 = fx - dep
            floor = mp.crate(R, f'crate_{k}_{q}', x0, a, fx, b, z, h=0.36, front_h=0.26)
            s, sx, sy, layers = KIND[kind]
            src_g = KG if k in KIT_TIERS else G
            if sx == sy:
                mp.mound(src_g, f'heap_{k}_{q}', kind, x0 + 0.08, a + 0.09, fx - 0.08, b - 0.09, floor, s=s, step=sx, layers=layers,
                         rng=rng)
            else:                                                # elongated goods: own row spacing
                nx, ny = max(1, int((dep - 0.16) / sx + 0.2)), int((b - a - 0.18) / sy)
                for L in range(layers):
                    for i in range(nx):
                        for r_ in range(ny - L):
                            px = x0 + 0.08 + (i + 0.5) * (dep - 0.16) / nx + rng.uniform(-0.03, 0.03)
                            py = a + 0.09 + (r_ + 0.5 + 0.5 * L) * sy + rng.uniform(-0.02, 0.02)
                            f = getattr(src_g, kind)
                            kw = {'rot': rng.uniform(-0.3, 0.3) + (0 if kind == 'carrot' else rng.uniform(-1, 1))} \
                                if kind in ('carrot', 'eggplant', 'sweet_potato') else {}
                            f(f'heap_{k}_{q}_{L}_{i}_{r_}', px, py, floor + L * 0.12, s=s * rng.uniform(0.92, 1.06), **kw)
            mp.price_tag(R, f'price_{k}_{q}', fx + 0.015, (a + b) / 2, z + 0.02)
R.block('left-produce-shelves', 0.0, 3.0, 1.85, D)

# ---------------------------------------------------------------- milk fridge (back right)
FX0, FX1, FY0 = 12.9, 14.6, D - 1.4
mp.fridge(R, 'fridge', (FX0 + FX1) / 2, (FY0 + D - 0.2) / 2, w=FX1 - FX0, d=D - 0.2 - FY0, h=3.0)
mp.pothos(R, 'fridge_pothos', (FX0 + FX1) / 2 - 0.1, (FY0 + D - 0.2) / 2, 3.0, s=1.7)
R.block('milk-fridge-foot', FX0 - 0.1, FY0 - 0.2, C, D)
# game-scale market props (library market-02: finishes baked in, so no kit.glaze)
import kit  # noqa: E402


# ---------------------------------------------------------------- checkout counter (right)
KX0, KY0, KY1 = 14.2, 3.2, 8.6
for (fx, fy) in ((KX0 + 0.2, KY0 + 0.2), (KX0 + 0.2, KY1 - 0.2), (C - 0.25, KY0 + 0.2)):
    blob(f'counter_foot_{fx:.1f}_{fy:.1f}', fx, fy, 0.08, 0.26, 0.26, 0.2, M['wood_dark'])
rbox('counter_plinth', KX0 + 0.08, KY0 + 0.08, 0.1, C - 0.05, KY1 - 0.08, 0.32, M['wood_dark'], r=0.04)
rbox('counter_body', KX0, KY0, 0.28, C - 0.05, KY1, 1.2, M['wood'], r=0.05)
n_pl = int((KY1 - KY0) / 0.36)
for k in range(n_pl):                                            # vertical planks facing the room
    y = KY0 + 0.05 + k * (KY1 - KY0 - 0.1) / n_pl
    rbox(f'counter_plank_{k}', KX0 - 0.04, y + 0.015, 0.3, KX0 + 0.02, y + (KY1 - KY0 - 0.1) / n_pl - 0.015, 1.14,
         M['wood'] if k % 2 else M['wood_light'], r=0.02, wobble=0.004)
for k in range(5):
    x = KX0 + 0.05 + k * 0.34
    rbox(f'counter_front_plank_{k}', x + 0.015, KY0 - 0.04, 0.3, x + 0.32, KY0 + 0.02, 1.14,
         M['wood_light'] if k % 2 else M['wood'], r=0.02, wobble=0.004)
rbox('counter_rail', KX0 - 0.07, KY0 - 0.07, 0.95, C - 0.05, KY1 + 0.02, 1.02, M['wood_dark'], r=0.02)
rbox('counter_top', KX0 - 0.14, KY0 - 0.14, 1.2, C, KY1 + 0.12, 1.36, M['wood_light'], r=0.05)
mp.register(R, 'register', C - 0.95, 6.5, 1.36, rot=-math.pi / 2, s=0.95)
mp.flower_vase(R, 'counter_vase', KX0 + 0.55, KY0 + 0.45, 1.36, s=1.25, color='yellow', n_blooms=12)
for i in range(3):                                               # folded bags stacked flat by the register
    rbox(f'flat_bag_{i}', KX0 + 0.3, 4.6 + 0.02 * i, 1.36 + i * 0.035, KX0 + 0.85, 5.3 + 0.02 * i, 1.39 + i * 0.035,
         G.c['kraft'] if i % 2 else G.c['kraft_dk'], r=0.01)
# wall shelf of paper bags behind the counter
rbox('bag_shelf', C - 0.5, 6.7, 2.2, C, 8.7, 2.3, M['wood'], r=0.03)
for yy in (6.9, 8.5):
    rbox(f'bag_shelf_bracket_{yy}', C - 0.12, yy - 0.04, 1.85, C, yy + 0.04, 2.2, M['wood_dark'], r=0.02)
for i, (yy, s) in enumerate(((7.05, 1.15), (7.6, 1.3), (8.2, 1.1))):
    G.paper_bag(f'paper_bag_{i}', C - 0.27, yy, 2.3, s=s, rot=math.pi / 2 + 0.1 * (i - 1))
kit.put('market', 'canvas-market-tote', (15.0, 7.85, 1.36), scale=2.4, heading=-0.4, name='counter_tote')
kit.put('market', 'enamel-tray', (14.85, 3.95, 1.36), scale=2.2, heading=0.05, name='counter_tray')
for k, (dx, aid) in enumerate(((-0.22, 'strawberries'), (0.22, 'shiitake'))):
    kit.put('market', aid, (14.85 + dx, 3.95, 1.43), scale=2.6, heading=0.3 * k, name=f'counter_tray_{aid}')
R.block('right-checkout-counter', KX0 - 0.1, KY0 - 0.1, C, KY1 + 0.1)

for k, (wx, y, sg) in enumerate(((0.0, 9.2, 1), (0.0, 2.2, 1), (C, 9.2, -1), (C, 2.2, -1))):
    mp.wall_lantern(R, f'lantern_{k}', wx, y, 3.4, sgn=sg)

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
_vw = (WX1 - WX0 + 0.5) / 12                                    # ambient: the scalloped valance sways
for k in range(12):
    R.sway(WX0 - 0.25 + k * _vw, D - 0.42, 4.08 - 0.95 - 0.15, WX0 - 0.25 + (k + 1) * _vw, D - 0.3, 4.08, amp=2.0, phase=k * 0.4, hang=True)
R.camera(target=[[0.235, 0.514], [0.806, 0.514], [0.96, 0.924], [0.046, 0.924]])
R.finish(spots, spawn=[7, 9])
