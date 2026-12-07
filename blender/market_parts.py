"""Clay pieces for the スーパー (market) and shared shop dressing: a placement group with full rotation,
heaped produce in tilted crates, bakery loaves, a retro glass-door milk fridge, a vintage brass
cash register, wall lanterns, a scalloped two-tone valance, and the garden-lane view seen through
the back window. Reuse/office/home scripts import a few of these too.

Everything is built in world units (1 = one map cell). Pieces that need turning are built around the
origin inside `Place(...)` and then moved/turned as a whole.
"""
import math
import random

from mathutils import Matrix, Vector

import clay
from clay import blob, cyl, rbox, torus

RNG = random.Random(11)


def j(a):
    return RNG.uniform(-a, a)


class Place:
    """Build inside the block (around `pivot`), then the new objects are parented to an empty that sits at
    `at` (default: pivot), turned by rot=(rx, ry, rz) and scaled by `scale`."""
    def __init__(self, name, pivot=(0, 0, 0), rot=(0, 0, 0), at=None, scale=1.0):
        self.name, self.pivot, self.rot, self.at, self.scale = name, Vector(pivot), rot, at, scale

    def __enter__(self):
        self.before = set(clay.bpy.data.objects)
        return self

    def __exit__(self, *a):
        bpy = clay.bpy
        new = [o for o in bpy.data.objects if o not in self.before and o.parent is None]
        e = bpy.data.objects.new(self.name, None)
        bpy.context.scene.collection.objects.link(e)
        e.location = self.at if self.at is not None else self.pivot
        e.rotation_euler = self.rot
        e.scale = (self.scale,) * 3
        for o in new:
            o.location = Vector(o.location) - self.pivot
            o.parent = e


_MATS = {}


def mats(R):
    """Market/shop materials (made once per scene)."""
    if _MATS.get('_scene') is R:
        return _MATS
    _MATS.clear()
    _MATS['_scene'] = R
    m = R.mat
    _MATS.update({
        'mint': m('fridge_mint', '#a9c9a6', rough=0.28, coat=0.8, bump=0.25, scale=9),
        'mint_dk': m('fridge_mint_dk', '#87ad88', rough=0.3, coat=0.7, bump=0.2, scale=9),
        'chrome': m('chrome', '#d8d4cc', rough=0.12, metallic=1.0, bump=0.05),
        'cool': m('cool_inner', '#f2f8ee', emit=clay.hexrgb('#e8f8ea'), emit_strength=1.1),
        'shelf_glass': m('shelf_white', '#f4f6f0', rough=0.15, coat=0.9, bump=0.05),
        'milk': m('milk_glass', '#fbf9f2', rough=0.12, coat=1.0, bump=0.05, sss=0.4),
        'milk_cap': m('milk_cap', '#c8763a', rough=0.35, coat=0.6),
        'milk_label': m('milk_label', '#f2e2b8', rough=0.5),
        'olive': m('register_olive', '#8e9a4e', rough=0.3, coat=0.8, bump=0.2, scale=10),
        'olive_dk': m('register_olive_dk', '#6e7a3a', rough=0.35, coat=0.6, bump=0.2, scale=10),
        'brass': m('reg_brass', '#d8ac46', rough=0.25, metallic=1.0, bump=0.15, scale=14),
        'keycap': m('reg_keycap', '#f2ead6', rough=0.3, coat=0.7),
        'ink': m('reg_ink', '#3a3030', rough=0.5),
        'pot': m('speckle_pot', '#efe6d4', rough=0.35, coat=0.6, bump=0.5, scale=30),
        'leaf': m('pothos_leaf', '#5f9a3e', rough=0.3, coat=0.5, bump=0.3, scale=10, sss=0.15),
        'leaf_lt': m('pothos_leaf_lt', '#86b250', rough=0.3, coat=0.5, bump=0.3, scale=10, sss=0.15),
        'stalk': m('flower_stalk', '#5a8a3a', rough=0.5),
        'yellow': m('flower_yellow', '#f2c032', rough=0.5, bump=0.5, scale=30, sss=0.2),
        'white_fl': m('flower_white', '#f8f2e4', rough=0.5, bump=0.4, scale=30, sss=0.3),
        'lantern_frame': m('lantern_frame', '#6e3a22', rough=0.45, coat=0.4, bump=0.3, scale=8),
        'crate': clay.wood('crate_wood', '#c88850', '#a0622e', rough=(0.3, 0.5), coat=0.3),
        'crate_dk': clay.wood('crate_wood_dk', '#a86a3a', '#7e4a26', rough=(0.3, 0.5), coat=0.3),
        'price': m('price_card', '#fbf3dc', rough=0.6),
        'price_red': m('price_red', '#c8402e', rough=0.6),
        # garden view
        'grass': m('lane_grass', '#8fae58', rough=0.9, bump=0.8, scale=8),
        'path': m('lane_path', '#d8c49a', rough=0.9, bump=0.6, scale=10),
        'hedge': m('lane_hedge', '#6f9a44', rough=0.6, bump=1.0, scale=14, sss=0.1),
        'hedge_dk': m('lane_hedge_dk', '#557f38', rough=0.6, bump=1.0, scale=14, sss=0.1),
        'pine': m('lane_pine', '#5e8a3e', rough=0.6, bump=1.0, scale=18),
        'hydr_b': m('hydr_blue', '#8f9ce0', rough=0.6, bump=1.2, scale=40, sss=0.2),
        'hydr_p': m('hydr_purple', '#b098d8', rough=0.6, bump=1.2, scale=40, sss=0.2),
        'sakura': m('lane_sakura', '#f4a8c0', rough=0.6, bump=1.2, scale=30, sss=0.3),
        'sakura_lt': m('lane_sakura_lt', '#f8d0dc', rough=0.6, bump=1.2, scale=30, sss=0.3),
        'bark': m('lane_bark', '#6a4a36', rough=0.7, bump=0.8, scale=10),
        'fence': clay.wood('lane_fence', '#c8925a', '#a06a3a', rough=(0.4, 0.6), coat=0.2),
        'stonewall': m('lane_stone', '#a8a49c', rough=0.7, bump=0.8, scale=6),
        'house': m('lane_house', '#f0dcb4', rough=0.9, bump=0.4, scale=5),
        'house_wood': clay.wood('lane_house_wood', '#9a5a32', '#6e3a20', rough=(0.4, 0.6), coat=0.2),
        'roof_far': m('lane_roof', '#6a6a78', rough=0.5, coat=0.3, bump=0.4, scale=6),
        'sky': m('lane_sky', '#cfe0e8', emit=clay.hexrgb('#f6ead2'), emit_strength=0.9),
        'hill': m('lane_hill', '#9ab872', rough=0.9, bump=0.5, scale=4),
    })
    return _MATS


# ---------------------------------------------------------------- shell dressing
def wall_lantern(R, prefix, wall_x, y, z=3.4, sgn=1, energy=90):
    """Square wooden wall lantern with four glowing paper panes; registers its light like R.lamp."""
    M, X = R.M, mats(R)
    fr = X['lantern_frame']
    x0, x1 = sorted((wall_x, wall_x + 0.06 * sgn))
    rbox(f'{prefix}_plate', x0, y - 0.22, z - 0.5, x1, y + 0.22, z + 0.42, M['wood_dark'], r=0.02)
    a, b = sorted((wall_x + 0.05 * sgn, wall_x + 0.5 * sgn))
    cx = (a + b) / 2
    rbox(f'{prefix}_glow', a + 0.04, y - 0.2, z - 0.3, b - 0.04, y + 0.2, z + 0.3, M['lamp'], r=0.03)
    for (px, py) in ((a, y - 0.24), (b - 0.06, y - 0.24), (a, y + 0.18), (b - 0.06, y + 0.18)):
        rbox(f'{prefix}_post_{px:.2f}_{py:.2f}', px, py, z - 0.36, px + 0.06, py + 0.06, z + 0.36, fr, r=0.015)
    rbox(f'{prefix}_cap', a - 0.04, y - 0.29, z + 0.33, b + 0.04, y + 0.29, z + 0.43, fr, r=0.03)
    rbox(f'{prefix}_base', a - 0.02, y - 0.27, z - 0.42, b + 0.02, y + 0.27, z - 0.33, fr, r=0.03)
    for zz in (z - 0.05, z + 0.12):                              # thin muntins across the face
        rbox(f'{prefix}_bar_{zz:.2f}', (b if sgn > 0 else a) - 0.015, y - 0.21, zz, (b if sgn > 0 else a) + 0.015, y + 0.21,
             zz + 0.02, fr, r=0.005)
    rbox(f'{prefix}_vbar', (b if sgn > 0 else a) - 0.015, y - 0.01, z - 0.3, (b if sgn > 0 else a) + 0.015, y + 0.01, z + 0.3,
         fr, r=0.005)
    clay.point_light(f'{prefix}_light', (cx + 0.45 * sgn, y, z), energy, color=(1, 0.66, 0.34), radius=0.4)
    R.glow(wall_x + 0.4 * sgn, y, z)


def valance(prefix, x0, x1, y, top, drop, n, green, cream, rod_mat, tab_mat=None):
    """Scalloped shop valance: panels with round bottoms, alternating green and cream, on a wooden rod."""
    w = (x1 - x0) / n
    for k in range(n):
        a, b = x0 + k * w + 0.005, x0 + (k + 1) * w - 0.005
        mat = green if k % 2 == 0 else cream
        r = (b - a) / 2
        dy = 0.02 * (k % 2)
        rbox(f'{prefix}_{k}', a, y - 0.04 - dy, top - drop + r * 0.6, b, y + 0.04 - dy, top, mat, r=0.03)
        c = cyl(f'{prefix}_{k}_round', (a + b) / 2, y - dy, -0.04, 0.04, r, mat, verts=24)
        c.rotation_euler = (math.pi / 2, 0, 0)
        c.location.z = top - drop + r * 0.6
        c.scale = (1, 0.6, 1)              # flattened arc (local y is up after the turn)
        rbox(f'{prefix}_{k}_tab', (a + b) / 2 - 0.08, y - 0.07, top - 0.05, (a + b) / 2 + 0.08, y + 0.07, top + 0.2,
             tab_mat or cream, r=0.03)
    rod = cyl(f'{prefix}_rod', (x0 + x1) / 2, y, -(x1 - x0) / 2 - 0.25, (x1 - x0) / 2 + 0.25, 0.06, rod_mat, verts=16,
              rot=(0, math.pi / 2, 0))
    rod.location.z = top + 0.12


# ---------------------------------------------------------------- garden lane seen through the back window
def garden_view(R, x0, x1, D, sakura_x=None, seed=5):
    """Clay garden lane behind the back wall: lawn, hydrangeas, a board fence and stone wall, rounded pines,
    tiled houses and a lit backdrop. Depths are tuned for the level camera looking down through a window
    whose sill is ~1.3 high."""
    X, M = mats(R), R.M
    rng = random.Random(seed)
    W0, W1 = x0 - 2, x1 + 2
    rbox('lane_ground', W0, D + 0.3, -0.3, W1, D + 9, 0.0, X['grass'], r=0.02)
    rbox('lane_path', W0, D + 2.9, 0.0, W1, D + 3.9, 0.03, X['path'], r=0.02)
    # backdrop (kept below the roof line as the level camera sees it): sky, soft hills
    rbox('lane_sky', W0, D + 8.6, 0, W1, D + 8.8, 2.5, X['sky'], r=0.02)
    for i in range(6):
        x = W0 + 0.5 + i * (W1 - W0 - 1) / 5
        blob(f'lane_hill_{i}', x, D + 8.3, 0.3, 5.5, 0.6, 2.4 + rng.uniform(0, 0.8), X['hill'])
    # houses with tiled roofs, between rounded pines
    for i, (hx, hw) in enumerate(((x0 + 2.4, 2.4), (x0 + 6.4, 2.2), (x0 + 10.0, 2.6))):
        hy = D + 5.0 + (i % 2) * 0.5
        rbox(f'lane_house_{i}', hx - hw / 2, hy - 0.7, 0, hx + hw / 2, hy + 0.7, 1.45, X['house'], r=0.05)
        for k in range(4):
            px = hx - hw / 2 + 0.04 + k * (hw - 0.14) / 3
            rbox(f'lane_house_{i}_post_{k}', px, hy - 0.74, 0, px + 0.1, hy - 0.68, 1.45, X['house_wood'], r=0.02)
        rbox(f'lane_house_{i}_beam', hx - hw / 2, hy - 0.75, 1.3, hx + hw / 2, hy - 0.68, 1.42, X['house_wood'], r=0.02)
        rbox(f'lane_house_{i}_win', hx - 0.45, hy - 0.75, 0.6, hx + 0.45, hy - 0.7, 1.1, X['house_wood'], r=0.02)
        for s in (-1, 1):
            rf = rbox(f'lane_house_{i}_roof_{s}', -hw / 2 - 0.3, -0.5, -0.06, hw / 2 + 0.3, 0.5, 0.06, X['roof_far'], r=0.04)
            rf.location = (hx, hy + s * 0.42, 1.68)
            rf.rotation_euler = (s * 0.5, 0, 0)
        ridge = cyl(f'lane_house_{i}_ridge', hx, hy, -hw / 2 - 0.3, hw / 2 + 0.3, 0.08, X['roof_far'], verts=10,
                    rot=(0, math.pi / 2, 0))
        ridge.location.z = 1.92
    for i in range(6):
        tx = x0 + 0.4 + i * (x1 - x0) / 5 + rng.uniform(-0.3, 0.3)
        if i in (1, 3):
            tx += 0.6
        ty = D + 5.9 + rng.uniform(0, 0.6)
        h = rng.uniform(1.6, 2.1)
        cyl(f'lane_tree_{i}_trunk', tx, ty, 0, h, 0.08, X['bark'], verts=8, r_top=0.05)
        for k in range(4):
            blob(f'lane_tree_{i}_pad_{k}', tx + (k - 1.5) * 0.32, ty, h - 0.5 + 0.28 * (k % 2) + (0.3 if k == 1 else 0),
                 0.75, 0.6, 0.38, X['pine'] if k % 2 else X['hedge'])
    # stone wall + board fence
    for i in range(int((W1 - W0) / 0.5)):
        sx = W0 + i * 0.5
        for k in range(2):
            blob(f'lane_stone_{i}_{k}', sx + 0.25 * k, D + 2.75, 0.22 + k * 0.38, 0.52, 0.36, 0.4, X['stonewall'])
    for i in range(int((W1 - W0) / 0.3)):
        fx = W0 + i * 0.3
        if (i // 8) % 3 == 1:
            continue                                               # gaps where the stone wall shows
        rbox(f'lane_fence_{i}', fx, D + 2.55, 0.0, fx + 0.23, D + 2.65, 1.35 + 0.05 * (i % 2), X['fence'], r=0.03)
    for zz in (0.55, 1.1):
        rbox(f'lane_fence_rail_{zz}', W0, D + 2.65, zz, W1, D + 2.74, zz + 0.09, X['fence'], r=0.02)
    # hydrangea and shrubs close to the window
    for i in range(int((x1 - x0) / 0.9) + 2):
        hx = x0 - 0.5 + i * 0.9 + rng.uniform(-0.2, 0.2)
        hy = D + 1.2 + rng.uniform(0, 0.4)
        blob(f'lane_shrub_{i}', hx, hy, 0.75, 1.1, 0.8, 1.2, X['hedge'] if i % 2 else X['hedge_dk'])
        if i % 3 != 2:
            for k in range(4):
                blob(f'lane_hydr_{i}_{k}', hx + (k - 1.5) * 0.22 + rng.uniform(-0.05, 0.05), hy - 0.3,
                     1.2 + rng.uniform(0, 0.25), 0.34, 0.3, 0.3, X['hydr_b'] if (i + k) % 3 else X['hydr_p'])
    # cherry tree at the left of the view
    sx = sakura_x if sakura_x is not None else x0 + 0.6
    sy = D + 1.9
    cyl('lane_sakura_trunk', sx, sy, 0, 2.2, 0.13, X['bark'], verts=10, r_top=0.08)
    for k, (dx, dz, l) in enumerate(((0.6, 2.1, 0.9), (-0.4, 2.3, 0.7), (0.2, 2.5, 0.6))):
        br = cyl(f'lane_sakura_branch_{k}', 0, 0, 0, l, 0.05, X['bark'], verts=6, r_top=0.025)
        br.location = (sx + dx * 0.4, sy, dz)
        br.rotation_euler = (0, math.atan2(dx, 0.6), 0)
    for i in range(34):
        a = i * 2.39
        rr = 0.3 + 0.9 * ((i * 0.618) % 1)
        blob(f'lane_sakura_{i}', sx + rr * math.cos(a), sy + 0.3 * math.sin(a * 1.7), 2.2 + 0.5 * math.sin(a) * (1 - rr / 1.4),
             0.5, 0.42, 0.4, X['sakura'] if i % 3 else X['sakura_lt'])
    # daylight on the lane (the back wall shades it from the key sun)
    clay.area_light('lane_daylight', ((x0 + x1) / 2, D + 4.0, 7.0), (math.radians(-20), 0, 0), x1 - x0 + 6, 900,
                    color=(1, 0.93, 0.8))
    clay.point_light('lane_glow', ((x0 + x1) / 2, D + 1.0, 2.5), 250, color=(1, 0.9, 0.7), radius=2.0)


def window_wall(R, prefix, x0, x1, z0, z1, posts, D):
    """Big shop window in the back wall: heavy posts, sill and lintel, plaster panels framed below."""
    M = R.M
    rbox(f'{prefix}_sill', x0 - 0.15, D - 0.3, z0 - 0.14, x1 + 0.15, D + 0.05, z0, M['wood'], r=0.04)
    rbox(f'{prefix}_lintel', x0 - 0.15, D - 0.22, z1 - 0.05, x1 + 0.15, D + 0.05, z1 + 0.15, M['wood'], r=0.04)
    for k, x in enumerate(posts):
        rbox(f'{prefix}_post_{k}', x - 0.13, D - 0.24, 0.0, x + 0.13, D + 0.02, z1, M['wood'], r=0.04)
    rbox(f'{prefix}_rail_low', x0 - 0.15, D - 0.16, 0.0, x1 + 0.15, D + 0.02, 0.22, M['wood_dark'], r=0.03)
    for k in range(len(posts) - 1):                                 # framed plaster panels under the sill
        a, b = posts[k] + 0.13, posts[k + 1] - 0.13
        rbox(f'{prefix}_panel_{k}', a + 0.12, D - 0.06, 0.34, b - 0.12, D + 0.02, z0 - 0.26, M['plaster'], r=0.03)
        for (p, q, r_, s) in ((a + 0.04, a + 0.12, 0.3, z0 - 0.22), (b - 0.12, b - 0.04, 0.3, z0 - 0.22),
                              (a + 0.04, b - 0.04, 0.26, 0.34), (a + 0.04, b - 0.04, z0 - 0.26, z0 - 0.18)):
            rbox(f'{prefix}_panel_{k}_fr_{p:.2f}_{r_:.2f}', p, D - 0.1, r_, q, D - 0.02, s, M['wood_light'], r=0.015)


# ---------------------------------------------------------------- produce
def crate(R, n, x0, y0, x1, y1, z, h=0.34, front_h=None):
    """Thick-walled wooden crate (front = low +x side). Returns the inner floor height."""
    X = mats(R)
    t = 0.07
    fh = front_h or h * 0.75
    rbox(f'{n}_floor', x0, y0, z, x1, y1, z + 0.06, X['crate_dk'], r=0.015)
    rbox(f'{n}_back', x0, y0, z, x0 + t, y1, z + h, X['crate'], r=0.025)
    rbox(f'{n}_front', x1 - t, y0, z, x1, y1, z + fh, X['crate'], r=0.025)
    rbox(f'{n}_front_lip', x1 - t - 0.01, y0 + 0.02, z + fh - 0.06, x1 + 0.015, y1 - 0.02, z + fh, X['crate_dk'], r=0.02)
    for yy in (y0, y1 - t):
        rbox(f'{n}_end_{yy:.2f}', x0, yy, z, x1, yy + t, z + h, X['crate'], r=0.025)
    return z + 0.06


def mound(G, n, kind, x0, y0, x1, y1, z, s=1.0, step=0.3, layers=3, rng=None, **kw):
    """Hand-heaped pile: a full grid layer, then smaller layers stacked toward the middle."""
    rng = rng or RNG
    f = getattr(G, kind)
    for L in range(layers):
        inset = L * step * 0.5
        w, d = (x1 - x0) - 2 * inset, (y1 - y0) - 2 * inset
        nx, ny = int(w / step + 0.2), int(d / step + 0.2)
        if nx < 1 or ny < 1:
            break
        for i in range(nx):
            for k in range(ny):
                x = x0 + inset + (i + 0.5) * w / nx + rng.uniform(-0.03, 0.03)
                y = y0 + inset + (k + 0.5) * d / ny + rng.uniform(-0.03, 0.03)
                extra = dict(kw)
                if kind in ('carrot', 'sweet_potato', 'eggplant'):
                    extra['rot'] = kw.get('rot', 0) + rng.uniform(-0.35, 0.35)
                f(f'{n}_{L}_{i}_{k}', x, y, z + L * step * 0.55, s=s * rng.uniform(0.9, 1.08), **extra)


def price_tag(R, n, x, y, z, sgn=1):
    """Little white price card with a red stripe, standing on a crate front (faces +x when sgn=1)."""
    X = mats(R)
    a, b = sorted((x, x + 0.025 * sgn))
    rbox(f'{n}', a, y - 0.17, z, b, y + 0.17, z + 0.2, X['price'], r=0.01)
    c, d = sorted((x + 0.02 * sgn, x + 0.035 * sgn))
    rbox(f'{n}_ink', c, y - 0.12, z + 0.11, d, y + 0.12, z + 0.15, X['price_red'], r=0.004)
    rbox(f'{n}_ink2', c, y - 0.08, z + 0.04, d, y + 0.08, z + 0.07, R.M['charcoal'], r=0.004)


# ---------------------------------------------------------------- bakery
def boule(G, n, x, y, z, s=1.0):
    c = G.c
    blob(n, x, y, z + 0.15 * s, 0.56 * s, 0.52 * s, 0.36 * s, c['crust'])
    blob(f'{n}_top', x, y, z + 0.24 * s, 0.4 * s, 0.38 * s, 0.17 * s, c['crust_dk'])
    for k in range(3):                                              # curved scores
        blob(f'{n}_score_{k}', x + (k - 1) * 0.11 * s, y - 0.02 * s, z + 0.32 * s, 0.035 * s, 0.32 * s, 0.03 * s,
             c['crumb'], rot=(0, (k - 1) * 0.2, 0.25))


def shokupan(G, n, x, y, z, s=1.0):
    """Square sandwich loaf with a domed golden top, standing on end, faces -y."""
    c = G.c
    rbox(n, x - 0.17 * s, y - 0.2 * s, z, x + 0.17 * s, y + 0.2 * s, z + 0.32 * s, c['crumb'], r=0.05 * s)
    rbox(f'{n}_crust', x - 0.18 * s, y - 0.19 * s, z, x + 0.18 * s, y + 0.21 * s, z + 0.33 * s, c['crust'], r=0.06 * s)
    rbox(f'{n}_face', x - 0.15 * s, y - 0.205 * s, z + 0.02 * s, x + 0.15 * s, y - 0.18 * s, z + 0.3 * s, c['crumb'], r=0.03 * s)
    blob(f'{n}_dome', x, y + 0.01 * s, z + 0.33 * s, 0.37 * s, 0.42 * s, 0.2 * s, c['crust_dk'])


def plate(R, n, x, y, z, w, d, mat=None):
    rbox(n, x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + 0.03, mat or R.M['white'], r=0.012)
    return z + 0.03


# ---------------------------------------------------------------- dairy
def milk_bottle(R, n, x, y, z, s=1.0):
    X = mats(R)
    cyl(n, x, y, z, z + 0.36 * s, 0.11 * s, X['milk'], verts=18)
    cyl(f'{n}_shoulder', x, y, z + 0.36 * s, z + 0.47 * s, 0.11 * s, X['milk'], verts=18, r_top=0.06 * s)
    cyl(f'{n}_neck', x, y, z + 0.47 * s, z + 0.53 * s, 0.06 * s, X['milk'], verts=16)
    cyl(f'{n}_cap', x, y, z + 0.52 * s, z + 0.58 * s, 0.068 * s, X['milk_cap'], verts=16)
    cyl(f'{n}_label', x, y, z + 0.12 * s, z + 0.25 * s, 0.113 * s, X['milk_label'], verts=18)


def fridge(R, n, x, y, w=1.7, d=1.1, h=3.0, bottles=3, shelves=(0.98, 1.86), z0=0.0):
    """Rounded retro refrigerator with a framed glass door, lit inside, milk bottles on two shelves.
    (x, y) = centre of its footprint; front faces -y."""
    X, M = mats(R), R.M
    a, b = x - w / 2, x + w / 2
    f, k = y - d / 2, y + d / 2
    t = 0.14
    for (fx, fy) in ((a + 0.15, f + 0.15), (b - 0.15, f + 0.15), (a + 0.15, k - 0.15), (b - 0.15, k - 0.15)):
        cyl(f'{n}_foot_{fx:.2f}_{fy:.2f}', fx, fy, z0, z0 + 0.16, 0.08, X['mint_dk'], verts=12, r_top=0.06)
    zb = z0 + 0.16
    rbox(f'{n}_back', a, k - t, zb, b, k, h, X['mint'], r=0.12)
    for xx in (a, b - t):
        rbox(f'{n}_side_{xx:.2f}', xx, f, zb, xx + t, k, h - 0.1, X['mint'], r=0.12)
    rbox(f'{n}_top', a, f, h - 0.32, b, k, h, X['mint'], r=0.2)
    rbox(f'{n}_bottom', a, f, zb, b, k, zb + 0.72, X['mint'], r=0.14)
    rbox(f'{n}_drawer', a + 0.25, f - 0.03, zb + 0.14, b - 0.25, f + 0.1, zb + 0.6, X['mint_dk'], r=0.06)
    rbox(f'{n}_drawer_pull', x - 0.25, f - 0.07, zb + 0.44, x + 0.25, f - 0.01, zb + 0.5, X['chrome'], r=0.02)
    # interior
    zi0, zi1 = zb + 0.72, h - 0.32
    rbox(f'{n}_inner_back', a + t, k - t - 0.03, zi0, b - t, k - t, zi1, X['cool'], r=0.01)
    for xx in (a + t, b - t - 0.02):
        rbox(f'{n}_inner_side_{xx:.2f}', xx, f + 0.12, zi0, xx + 0.02, k - t, zi1, X['shelf_glass'], r=0.005)
    span = (w - 2 * t - 0.2) / bottles
    for si, sz in enumerate(shelves):
        rbox(f'{n}_shelf_{si}', a + t, f + 0.14, sz - 0.04, b - t, k - t, sz, X['shelf_glass'], r=0.01)
        for i in range(bottles):
            for r_ in range(2):
                milk_bottle(R, f'{n}_milk_{si}_{i}_{r_}', a + t + 0.1 + (i + 0.5) * span + 0.04 * r_, f + 0.42 + r_ * 0.34, sz,
                            s=1.25)
    clay.point_light(f'{n}_inner_light', (x, f + 0.5, zi1 - 0.15), 35, color=(0.92, 1.0, 0.95), radius=0.3)
    # door: a frame around clear glass
    fy0, fy1 = f - 0.1, f + 0.02
    for (p, q, r_, s_) in ((a + 0.02, a + 0.2, zi0, zi1 + 0.08), (b - 0.2, b - 0.02, zi0, zi1 + 0.08),
                           (a + 0.02, b - 0.02, zi1 - 0.08, zi1 + 0.08), (a + 0.02, b - 0.02, zi0 - 0.02, zi0 + 0.12)):
        rbox(f'{n}_door_{p:.2f}_{r_:.2f}', p, fy0, r_, q, fy1, s_, X['mint'], r=0.05)
    rbox(f'{n}_glass', a + 0.18, f - 0.06, zi0 + 0.1, b - 0.18, f - 0.05, zi1 - 0.06, clay.glass(), r=0.005)
    rbox(f'{n}_gasket', a + 0.17, f - 0.045, zi0 + 0.09, b - 0.17, f - 0.035, zi0 + 0.12, X['mint_dk'], r=0.005)
    rbox(f'{n}_handle', a + 0.06, fy0 - 0.1, zi0 + 0.45, a + 0.13, fy0 - 0.02, zi0 + 1.15, X['chrome'], r=0.03)
    for zz in (zi0 + 0.5, zi0 + 1.1):
        rbox(f'{n}_handle_mount_{zz:.2f}', a + 0.07, fy0 - 0.05, zz - 0.04, a + 0.12, fy0 + 0.01, zz + 0.04, X['chrome'], r=0.01)
    return h


# ---------------------------------------------------------------- counter goods
def register(R, n, x, y, z, rot=0.0, s=1.0):
    """Vintage brass-and-olive cash register; built facing -y then turned by rot about z."""
    X = mats(R)
    ol, od, br, kc = X['olive'], X['olive_dk'], X['brass'], X['keycap']
    with Place(n, (0, 0, 0), (0, 0, rot), at=(x, y, z), scale=s):
        for (fx, fy) in ((-0.42, -0.32), (0.42, -0.32), (-0.42, 0.32), (0.42, 0.32)):
            blob(f'{n}_foot_{fx}_{fy}', fx, fy, 0.03, 0.12, 0.12, 0.08, br)
        rbox(f'{n}_drawer', -0.52, -0.42, 0.04, 0.52, 0.42, 0.32, ol, r=0.05)
        rbox(f'{n}_drawer_band', -0.54, -0.44, 0.29, 0.54, 0.44, 0.35, br, r=0.025)
        rbox(f'{n}_drawer_base', -0.54, -0.44, 0.04, 0.54, 0.44, 0.08, br, r=0.02)
        rbox(f'{n}_drawer_face', -0.4, -0.45, 0.12, 0.4, -0.42, 0.27, od, r=0.02)
        for (p, q, r_, s_) in ((-0.42, 0.42, 0.11, 0.13), (-0.42, 0.42, 0.26, 0.28), (-0.42, -0.4, 0.11, 0.28), (0.4, 0.42, 0.11, 0.28)):
            rbox(f'{n}_drawer_frame_{p}_{r_}', p, -0.47, r_, q, -0.44, s_, br, r=0.008)
        blob(f'{n}_drawer_knob', 0, -0.48, 0.195, 0.08, 0.06, 0.08, br)
        # sloped key bed
        Rx = Matrix.Rotation(0.42, 3, 'X')
        base = Vector((0, -0.12, 0.5))
        bed = rbox(f'{n}_keybed', -0.48, -0.3, -0.13, 0.48, 0.3, 0.13, ol, r=0.06)
        bed.location, bed.rotation_euler = base, (0.42, 0, 0)
        for row in range(3):
            for col in range(7):
                p = base + Rx @ Vector((-0.36 + col * 0.12, -0.2 + row * 0.15, 0.13))
                up = Rx @ Vector((0, 0, 1))
                st = cyl(f'{n}_key_{row}_{col}_stem', 0, 0, 0, 0.06, 0.015, br, verts=6)
                st.location, st.rotation_euler = p + up * 0.03, (0.42, 0, 0)
                ring = torus(f'{n}_key_{row}_{col}_ring', 0, 0, 0, 0.042, 0.012, br, rot=(0.42, 0, 0))
                ring.location = p + up * 0.07
                cap = cyl(f'{n}_key_{row}_{col}', 0, 0, 0, 0.025, 0.038, kc, verts=12)
                cap.location, cap.rotation_euler = p + up * 0.075, (0.42, 0, 0)
        # upper cabinet + display
        rbox(f'{n}_cabinet', -0.46, 0.08, 0.32, 0.46, 0.42, 1.0, ol, r=0.07)
        for (p, q, r_, s_) in ((-0.48, 0.48, 0.96, 1.02), (-0.48, -0.42, 0.34, 1.0), (0.42, 0.48, 0.34, 1.0)):
            rbox(f'{n}_cab_trim_{p}_{r_}', p, 0.06, r_, q, 0.1, s_, br, r=0.012)
        for sx in (-1, 1):                                          # embossed side panels
            rbox(f'{n}_side_panel_{sx}', sx * 0.465 - 0.01, 0.14, 0.45, sx * 0.465 + 0.01, 0.38, 0.88, br, r=0.01)
        rbox(f'{n}_display_box', -0.34, 0.1, 1.0, 0.34, 0.36, 1.26, ol, r=0.06)
        rbox(f'{n}_display_frame', -0.3, 0.07, 1.05, 0.3, 0.11, 1.22, br, r=0.02)
        rbox(f'{n}_display', -0.25, 0.06, 1.08, 0.25, 0.08, 1.19, kc, r=0.015)
        for i in range(4):
            rbox(f'{n}_digit_{i}', -0.19 + i * 0.11, 0.05, 1.1, -0.12 + i * 0.11, 0.06, 1.17, X['ink'], r=0.005)
        rbox(f'{n}_crest', -0.28, 0.14, 1.26, 0.28, 0.32, 1.36, br, r=0.04)
        for sx in (-1, 1):
            blob(f'{n}_scroll_{sx}', sx * 0.22, 0.22, 1.38, 0.16, 0.12, 0.12, br)
        blob(f'{n}_finial', 0, 0.22, 1.42, 0.14, 0.1, 0.12, br)
        crank = cyl(f'{n}_crank', 0, 0, 0, 0.22, 0.025, br, verts=8, rot=(0, math.pi / 2, 0))
        crank.location = (0.58, 0.1, 0.62)
        blob(f'{n}_crank_knob', 0.7, 0.1, 0.62, 0.09, 0.09, 0.09, br)
        cyl(f'{n}_crank_hub', 0, 0, 0, 0.05, 0.06, br, verts=12, rot=(0, math.pi / 2, 0)).location = (0.5, 0.1, 0.62)


def flower_vase(R, n, x, y, z, s=1.0, color='yellow', n_blooms=9):
    """Speckled cream vase with a bunch of little round flowers on thin stalks."""
    X = mats(R)
    blob(f'{n}_body', x, y, z + 0.17 * s, 0.34 * s, 0.34 * s, 0.36 * s, X['pot'])
    cyl(f'{n}_neck', x, y, z + 0.3 * s, z + 0.4 * s, 0.08 * s, X['pot'], verts=14, r_top=0.1 * s)
    fl = X['yellow'] if color == 'yellow' else X['white_fl']
    for i in range(n_blooms):
        a = i * 2.39
        rr = (0.06 + 0.07 * (i % 3)) * s
        h = (0.55 + 0.12 * ((i * 7) % 3)) * s
        bx, by = x + rr * math.cos(a), y + rr * math.sin(a) * 0.7
        st = cyl(f'{n}_stalk_{i}', 0, 0, 0, h, 0.008 * s, X['stalk'], verts=5)
        st.location = ((x + bx) / 2, (y + by) / 2, z + 0.35 * s + h / 2 - 0.05 * s)
        st.rotation_euler = (math.atan2(-(by - y), h) * 0.9, math.atan2(bx - x, h) * 0.9, 0)
        blob(f'{n}_bloom_{i}', bx, by, z + 0.32 * s + h, 0.12 * s, 0.12 * s, 0.1 * s, fl)
        blob(f'{n}_eye_{i}', bx, by - 0.04 * s, z + 0.33 * s + h, 0.04 * s, 0.03 * s, 0.04 * s, X['milk_cap'])
        if i % 3 == 0:
            blob(f'{n}_leaflet_{i}', (x + bx) / 2, (y + by) / 2, z + 0.4 * s + h * 0.4, 0.1 * s, 0.04 * s, 0.05 * s, X['leaf'],
                 rot=(0, 0.4, a))


def pothos(R, n, x, y, z, s=1.0, trail=1.0):
    """Speckled pot with trailing heart-leaf vines spilling over the rim."""
    X = mats(R)
    blob(f'{n}_pot', x, y, z + 0.2 * s, 0.5 * s, 0.5 * s, 0.42 * s, X['pot'])
    cyl(f'{n}_rim', x, y, z + 0.32 * s, z + 0.4 * s, 0.22 * s, X['pot'], verts=20)
    cyl(f'{n}_soil', x, y, z + 0.39 * s, z + 0.41 * s, 0.19 * s, R.M['wood_dark'], verts=16)
    for i in range(14):                                             # crown of leaves
        a = i * 2.39
        rr = (0.05 + 0.2 * ((i * 0.618) % 1)) * s
        blob(f'{n}_crown_{i}', x + rr * math.cos(a), y + rr * math.sin(a), z + (0.5 + 0.12 * ((i * 3) % 4) / 3) * s,
             0.2 * s, 0.13 * s, 0.05 * s, X['leaf'] if i % 2 else X['leaf_lt'], rot=(0.4 * math.sin(a), 0.4 * math.cos(a), a))
    for v in range(5):                                              # vines hanging over the rim
        a = v * 1.3 + 0.4
        L = int((5 + v % 3) * trail)
        for k in range(L):
            out = 0.24 + 0.05 * min(k, 2)
            px = x + out * math.cos(a) * s
            py = y + out * math.sin(a) * s
            pz = z + (0.38 - 0.13 * k) * s
            blob(f'{n}_vine_{v}_{k}', px + 0.03 * math.sin(k * 2.1) * s, py, pz, 0.15 * s, 0.1 * s, 0.04 * s,
                 X['leaf'] if (k + v) % 2 else X['leaf_lt'], rot=(1.2 * math.sin(a), -1.2 * math.cos(a), a + 0.5 * math.sin(k)))


def plank_counter(R, n, x0, y0, x1, y1, h=1.2, top_t=0.16, feet=True, room_side='-x'):
    """Shop counter of vertical planks on bun feet with an overhanging top; planks on the room-facing side
    (room_side '-x' = faces the room from the right wall, '+x' from the left wall) and on the front (-y)."""
    M = R.M
    if feet:
        for (fx, fy) in ((x0 + 0.2, y0 + 0.2), (x0 + 0.2, y1 - 0.2), (x1 - 0.2, y0 + 0.2), (x1 - 0.2, y1 - 0.2)):
            blob(f'{n}_foot_{fx:.1f}_{fy:.1f}', fx, fy, 0.08, 0.26, 0.26, 0.2, M['wood_dark'])
    rbox(f'{n}_plinth', x0 + 0.08, y0 + 0.08, 0.1, x1 - 0.08, y1 - 0.08, 0.32, M['wood_dark'], r=0.04)
    rbox(f'{n}_body', x0, y0, 0.28, x1, y1, h, M['wood'], r=0.05)
    n_pl = max(2, int((y1 - y0) / 0.36))
    sx = x0 if room_side == '-x' else x1
    for k in range(n_pl):
        y = y0 + 0.05 + k * (y1 - y0 - 0.1) / n_pl
        rbox(f'{n}_plank_{k}', sx - 0.04, y + 0.015, 0.3, sx + 0.04, y + (y1 - y0 - 0.1) / n_pl - 0.015, h - 0.06,
             M['wood'] if k % 2 else M['wood_light'], r=0.02, wobble=0.004)
    n_f = max(2, int((x1 - x0) / 0.34))
    for k in range(n_f):
        x = x0 + 0.05 + k * (x1 - x0 - 0.1) / n_f
        rbox(f'{n}_front_plank_{k}', x + 0.015, y0 - 0.04, 0.3, x + (x1 - x0 - 0.1) / n_f - 0.015, y0 + 0.02, h - 0.06,
             M['wood_light'] if k % 2 else M['wood'], r=0.02, wobble=0.004)
    rbox(f'{n}_top', x0 - 0.14, y0 - 0.14, h, x1 + 0.02, y1 + 0.12, h + top_t, M['wood_light'], r=0.05)
    return h + top_t


def wall_patches(R, mat, patches):
    """Worn plaster patches: (wall, u, z, w, h) where wall is 'l' (x=0, u=y), 'r' (x=cols, u=y) or 'b' (y=rows, u=x)."""
    for i, (wall, u, z, w, h) in enumerate(patches):
        for k in range(3):
            du, dz = (k - 1) * w * 0.3, ((k * 7) % 3 - 1) * h * 0.15
            sw, sh = w * (0.6 + 0.2 * (k % 2)), h * (0.7 + 0.15 * k)
            if wall == 'l':
                blob(f'patch_{i}_{k}', 0.0, u + du, z + dz, 0.04, sw, sh, mat)
            elif wall == 'r':
                blob(f'patch_{i}_{k}', R.cols, u + du, z + dz, 0.04, sw, sh, mat)
            else:
                blob(f'patch_{i}_{k}', u + du, R.rows - 0.01, z + dz, sw, 0.04, sh, mat)
