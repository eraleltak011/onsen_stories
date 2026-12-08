"""Pieces for the station-front mall and the station concourse: terrazzo, cream stone walls,
real-glass showcases full of cakes and gift boxes, escalators with glass balustrades, ceiling coves,
brass sconces and pendants, blossom and hydrangea arrangements, hanging ivy, outdoor cherry trees.
Still clay — just a lighter, newer building."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402

RNG = random.Random(11)


class Group:
    """Build a piece around the origin (local coords, facing -y), then place it at (x, y, z) turned by rot.

        with Group('m1', 3.0, 9.0, rot=math.pi / 2):
            rbox('m1_body', -0.5, -0.3, 0, 0.5, 0.3, 2, mat)

    rot=+pi/2 makes the piece face +x (stands on the left wall), -pi/2 faces -x (right wall)."""
    def __init__(self, name, x, y, z=0.0, rot=0.0, scale=1.0):
        self.name, self.loc, self.rot, self.scale = name, (x, y, z), rot, scale

    def __enter__(self):
        self.before = set(clay.bpy.data.objects)
        return self

    def __exit__(self, *a):
        bpy = clay.bpy
        new = [o for o in bpy.data.objects if o not in self.before and o.parent is None]
        e = bpy.data.objects.new(self.name, None)
        bpy.context.scene.collection.objects.link(e)
        e.location, e.rotation_euler, e.scale = self.loc, (0, 0, self.rot), (self.scale,) * 3
        for o in new:
            o.parent = e


def disc(name, x, y, z, radius, mat, depth=0.03, verts=32, facing='-y'):
    """A thin round plate standing upright facing -y (or lying flat with facing='z')."""
    if facing == 'z':
        return cyl(name, x, y, z, z + depth, radius, mat, verts=verts)
    o = cyl(name, 0, 0, -depth / 2, depth / 2, radius, mat, verts=verts, rot=(math.pi / 2, 0, 0))
    o.location = (x, y, z)
    return o


def bar(name, p0, p1, radius, mat, verts=8):
    """A round rod from p0 to p1 (any direction)."""
    from mathutils import Vector
    a, b = Vector(p0), Vector(p1)
    d = b - a
    o = cyl(name, 0, 0, -d.length / 2, d.length / 2, radius, mat, verts=verts)
    o.location = (a + b) / 2
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return o


_MM = {}


def case_glass(name='case_glass_clear', alpha=0.16, tint=(0.9, 0.96, 0.97)):
    """Showcase glass: clear but with enough body and coat to read as a glass hood."""
    if name in clay._mats:
        return clay._mats[name]
    m = clay.bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*tint, 1)
    p.inputs['Roughness'].default_value = 0.03
    p.inputs['Alpha'].default_value = alpha
    p.inputs['Coat Weight'].default_value = 0.6
    p.inputs['Coat Roughness'].default_value = 0.1
    for attr, val in (('surface_render_method', 'BLENDED'), ('blend_method', 'BLEND')):
        try:
            setattr(m, attr, val)
        except Exception:
            pass
    clay._mats[name] = m
    return m


def accent_light(name, loc, energy, color=(1, 0.85, 0.6), radius=0.2):
    """Small point light that casts no shadow (keeps EEVEE's shadow pool for the big lights)."""
    o = clay.point_light(name, loc, energy, color=color, radius=radius)
    try:
        o.data.use_shadow = False
    except Exception:
        pass
    return o


def mats(R):
    """Adds the modern materials to R.M and returns them."""
    m = {
        'terrazzo': R.mat('terrazzo', '#f0e6d6', rough=0.16, coat=0.85, bump=0.45, scale=70),
        'stone_wall': R.mat('stone_wall', '#ede2cf', rough=0.6, bump=0.25, scale=3),
        'stone_seam': R.mat('stone_seam', '#d8c8ae', rough=0.7, bump=0.1),
        'sage_panel': R.mat('sage_panel', '#a3bba2', rough=0.35, coat=0.6, bump=0.15),
        'cream_panel': R.mat('cream_panel', '#f2e8d4', rough=0.35, coat=0.6, bump=0.12),
        'blush_panel': R.mat('blush_panel', '#ecc4c0', rough=0.35, coat=0.6, bump=0.12),
        'dark_cab': R.mat('dark_cabinet', '#4a3e3a', rough=0.3, coat=0.7, bump=0.1),
        'glass': clay.glass(),
        'hood': case_glass(),
        'gold': R.mat('gold_trim', '#d8b468', rough=0.22, metallic=1.0, bump=0.05),
        'steel': R.mat('steel', '#cfcfc8', rough=0.18, metallic=0.9, bump=0.05),
        'cove': R.mat('cove_glow', '#fff2d0', emit=clay.hexrgb('#ffe6b0'), emit_strength=2.4),
        'shelf_glow': R.mat('shelf_glow', '#fff0d0', emit=clay.hexrgb('#ffd8a0'), emit_strength=3.0),
        'case_back': R.mat('case_back', '#f6e4c4', emit=clay.hexrgb('#ffdca8'), emit_strength=0.5, rough=0.6),
        'opal': R.mat('opal_globe', '#fff4dc', emit=clay.hexrgb('#ffdc9c'), emit_strength=2.0, sss=0.4),
        'step': R.mat('escalator_step', '#6a605a', rough=0.4, metallic=0.4, bump=0.3),
        'tread': R.mat('tread_plate', '#9a9894', rough=0.35, metallic=0.6, bump=0.8, scale=60),
        'pink_box': R.mat('pink_box', '#f0b4bc', rough=0.45, coat=0.4, bump=0.15),
        'cream_box': R.mat('cream_box', '#f6ead6', rough=0.45, coat=0.4, bump=0.15),
        'rose_box': R.mat('rose_box', '#e49aa6', rough=0.45, coat=0.4, bump=0.15),
        'ribbon': R.mat('ribbon_gold', '#e0bc6c', rough=0.3, metallic=0.6, bump=0.05, sheen=0.4),
        'cake': R.mat('cake', '#ecc49a', rough=0.5, coat=0.4, bump=0.4, scale=12),
        'sponge': R.mat('sponge', '#f2d08a', rough=0.7, bump=0.5, scale=20),
        'whip': R.mat('whip_cream', '#fbf5ea', rough=0.4, coat=0.5, bump=0.3, scale=12, sss=0.3),
        'berry': R.mat('strawberry', '#d8343c', rough=0.25, coat=0.9, bump=0.3, scale=30),
        'choco': R.mat('choco', '#5e3424', rough=0.3, coat=0.7, bump=0.2),
        'canele': R.mat('canele', '#8a4a26', rough=0.3, coat=0.8, bump=0.3, scale=14),
        'mousse': R.mat('mousse_pink', '#f2a8b4', rough=0.3, coat=0.7, bump=0.1, sss=0.3),
        'bun': R.mat('golden_bake', '#e0a456', rough=0.45, coat=0.5, bump=0.5, scale=16),
        'plate': R.mat('plate', '#fbf8f2', rough=0.2, coat=0.8, bump=0.05),
        'candy': [R.mat(f'candy_{i}', h, rough=0.3, coat=0.6, bump=0.2) for i, h in
                  enumerate(('#f6c0c8', '#f4dca0', '#c8e0b8', '#e8b0d8', '#fff0d8'))],
        'leaf': R.mat('leaf_modern', '#5f8a44', rough=0.35, coat=0.4, bump=0.3, scale=12, sss=0.15),
        'leaf_lt': R.mat('leaf_modern_lt', '#86ac52', rough=0.35, coat=0.4, bump=0.3, scale=12, sss=0.15),
        'branch': R.mat('branch', '#6a4a3a', rough=0.7, bump=0.5),
        'blossom': R.mat('blossom', '#f6b8c8', rough=0.6, bump=0.4, scale=24, sss=0.35),
        'blossom_dp': R.mat('blossom_deep', '#ee98b0', rough=0.6, bump=0.4, scale=24, sss=0.35),
        'blossom_w': R.mat('blossom_white_m', '#fbf2ea', rough=0.6, bump=0.4, scale=24, sss=0.35),
        'hydr_pink': R.mat('hydrangea_pink', '#f0a8c0', bump=0.7, scale=40, sss=0.25),
        'hydr_white': R.mat('hydrangea_white', '#f6f2e4', bump=0.7, scale=40, sss=0.25),
        'hydr_blue': R.mat('hydrangea_blue', '#8fa4e8', bump=0.7, scale=40, sss=0.25),
        'hydr_violet': R.mat('hydrangea_violet', '#b096e0', bump=0.7, scale=40, sss=0.25),
        'urn': R.mat('urn_cream', '#efe4cc', rough=0.3, coat=0.7, bump=0.2),
        'urn_stone': R.mat('urn_stone', '#d8c8b0', rough=0.6, bump=0.5, scale=8),
        'trunk': R.mat('trunk', '#5a4038', rough=0.8, bump=0.8, scale=10),
        'grass': R.mat('grass', '#9cc060', rough=0.9, bump=0.8, scale=30),
        'hedge': R.mat('hedge', '#5f9048', rough=0.85, bump=1.0, scale=14),
        'paving': R.mat('paving', '#ddd0bc', rough=0.7, bump=0.5, scale=8),
    }
    m['choco'] = m['choco']
    _MM.update(m)
    return m


# ---------------------------------------------------------------- shell
def floor(R, mm, seams=False):
    rbox('floor', -0.1, -0.1, -0.25, R.cols + 0.1, R.rows + 0.05, 0.06, mm['terrazzo'], r=0.03)
    if seams:
        for i in range(1, int(R.cols / 2)):
            rbox(f'floor_seam_x_{i}', i * 2 - 0.012, 0.0, 0.055, i * 2 + 0.012, R.rows, 0.062, mm['stone_seam'], r=0.004)


def wall_panels(R, mm, x0=None, x1=None, back=True, sides=True, z0=0.0, z1=None, pw=1.6, ph=1.1, skip=()):
    """Large cream stone panels: thin seams on the back wall face and both side walls."""
    D, C = R.rows, R.cols
    z1 = z1 or R.wall_h - 0.1
    x0, x1 = (0.0 if x0 is None else x0), (C if x1 is None else x1)

    def skipped(x, z):
        return any(a <= x <= b and c <= z <= d for a, b, c, d in skip)
    if back:
        k = 0
        z = z0 + ph
        while z < z1:
            for i in range(int((x1 - x0) / pw) + 1):
                xa, xb = x0 + i * pw, min(x0 + (i + 1) * pw, x1)
                if xb - xa > 0.1 and not skipped((xa + xb) / 2, z):
                    rbox(f'seam_bh_{k}', xa + 0.02, D - 0.015, z - 0.012, xb - 0.02, D + 0.005, z + 0.012, mm['stone_seam'], r=0.004)
                    k += 1
            z += ph
        for i in range(1, int((x1 - x0) / pw) + 1):
            x = x0 + i * pw
            zz = z0
            while zz < z1 - 0.05:
                if not skipped(x, zz + ph / 2):
                    rbox(f'seam_bv_{k}', x - 0.012, D - 0.015, zz + 0.02, x + 0.012, D + 0.005, min(zz + ph, z1) - 0.02,
                         mm['stone_seam'], r=0.004)
                    k += 1
                zz += ph
    if sides:
        for side, x in (('l', 0.0), ('r', C)):
            k = 0
            z = z0 + ph
            while z < z1:
                rbox(f'seam_{side}h_{k}', x - 0.005, 0.0, z - 0.012, x + 0.005, D, z + 0.012, mm['stone_seam'], r=0.004)
                z, k = z + ph, k + 1
            for i in range(1, int(D / pw) + 1):
                rbox(f'seam_{side}v_{i}', x - 0.005, i * pw - 0.012, z0, x + 0.005, i * pw + 0.012, z1, mm['stone_seam'], r=0.004)


def ceiling_cove(R, mm, x0, x1, y0, y1, z):
    """A glowing recessed ceiling rim along the back and sides (no ceiling slab, so it stays a cut-away)."""
    rbox('cove_back', x0, y1 - 0.4, z, x1, y1, z + 0.25, mm['stone_wall'], r=0.05)
    rbox('cove_back_glow', x0 + 0.1, y1 - 0.45, z - 0.06, x1 - 0.1, y1 - 0.35, z, mm['cove'], r=0.02)
    for side, x in (('l', x0), ('r', x1 - 0.4)):
        rbox(f'cove_{side}', x, y0, z, x + 0.4, y1, z + 0.25, mm['stone_wall'], r=0.05)
        rbox(f'cove_{side}_glow', x + 0.05, y0 + 0.2, z - 0.06, x + 0.35, y1 - 0.2, z, mm['cove'], r=0.02)
    clay.point_light('cove_light', ((x0 + x1) / 2, y1 - 1.5, z - 0.4), 500, color=(1, 0.92, 0.75), radius=3.0)


def sconce(name, R, mm, x, y, z, facing='-y', energy=40):
    """Brass wall sconce with a tall glowing glass shade. facing: '-y' (back wall), '+x' (left), '-x' (right)."""
    rot = {'-y': 0.0, '+x': math.pi / 2, '-x': -math.pi / 2}[facing]
    with Group(name, x, y, z, rot=rot):
        rbox(f'{name}_plate', -0.13, -0.04, -0.34, 0.13, 0.0, 0.34, mm['gold'], r=0.02)
        rbox(f'{name}_shade', -0.11, -0.2, -0.28, 0.11, -0.04, 0.28, mm['opal'], r=0.04)
        rbox(f'{name}_cap', -0.13, -0.22, 0.27, 0.13, -0.02, 0.32, mm['gold'], r=0.015)
        rbox(f'{name}_foot', -0.13, -0.22, -0.32, 0.13, -0.02, -0.27, mm['gold'], r=0.015)
        accent_light(f'{name}_light', (0, -0.45, 0), energy, color=(1, 0.8, 0.55), radius=0.2)
    off = {'-y': (0, -0.4), '+x': (0.4, 0), '-x': (-0.4, 0)}[facing]
    R.glow(x + off[0], y + off[1], z)


def pendant(name, mm, x, y, z, R, drop=1.6, energy=60):
    """Brass rod, cap and an opal globe glowing warm."""
    cyl(f'{name}_cord', x, y, z + 0.3, z + drop, 0.015, mm['gold'], verts=6)
    cyl(f'{name}_cap', x, y, z + 0.18, z + 0.32, 0.07, mm['gold'], verts=16, r_top=0.03)
    blob(f'{name}_shade', x, y, z, 0.42, 0.42, 0.4, mm['opal'])
    accent_light(f'{name}_light', (x, y, z - 0.3), energy, color=(1, 0.85, 0.6), radius=0.25)
    R.glow(x, y, z)


# ---------------------------------------------------------------- goods
def gift_box(name, mm, x, y, z, w, d, h, mat=None, bow=True, ribbon=None):
    mat = mat or mm['pink_box']
    rib = ribbon or mm['ribbon']
    rbox(f'{name}', x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + h * 0.82, mat, r=min(0.02, h * 0.15))
    rbox(f'{name}_lid', x - w / 2 - 0.012, y - d / 2 - 0.012, z + h * 0.78, x + w / 2 + 0.012, y + d / 2 + 0.012, z + h, mat,
         r=min(0.02, h * 0.1))
    t = max(0.012, min(w, d) * 0.07)
    rbox(f'{name}_rib_x', x - w / 2 - 0.016, y - t, z, x + w / 2 + 0.016, y + t, z + h + 0.008, rib, r=0.004)
    rbox(f'{name}_rib_y', x - t, y - d / 2 - 0.016, z, x + t, y + d / 2 + 0.016, z + h + 0.008, rib, r=0.004)
    if bow:
        s = min(w, d) * 0.22
        for k in (-1, 1):
            blob(f'{name}_bow_{k}', x + k * s * 0.55, y, z + h + s * 0.3, s, s * 0.6, s * 0.65, rib, rot=(0, k * 0.5, 0))
        blob(f'{name}_knot', x, y, z + h + s * 0.25, s * 0.4, s * 0.4, s * 0.4, rib)


def box_stack(name, mm, x, y, z, n=3, w=0.5, d=0.4, h=0.2, mats=None):
    mats = mats or (mm['pink_box'], mm['cream_box'], mm['rose_box'])
    zz = z
    for k in range(n):
        s = 1 - 0.14 * k
        gift_box(f'{name}_{k}', mm, x, y, zz, w * s, d * s, h, mats[k % len(mats)], bow=(k == n - 1))
        zz += h + 0.01


def gift_stack(name, mm, x, y, z, n=3, w=0.5):
    box_stack(name, mm, x, y, z, n=n, w=w, d=w * 0.8, h=0.2)


def plate(name, mm, x, y, z, w=0.3, d=0.22, round_=False):
    if round_:
        cyl(f'{name}', x, y, z, z + 0.025, w / 2, mm['plate'], verts=20)
    else:
        rbox(f'{name}', x - w / 2, y - d / 2, z, x + w / 2, y + d / 2, z + 0.025, mm['plate'], r=0.012)
    return z + 0.025


def cake(name, mm, kind, x, y, z, s=1.0):
    """Little cakes and pastries, about 0.15-0.25 across at s=1."""
    if kind == 'short':                                  # strawberry shortcake slice-cake (round)
        cyl(f'{name}_sp', x, y, z, z + 0.06 * s, 0.1 * s, mm['sponge'], verts=20)
        cyl(f'{name}_cr', x, y, z + 0.06 * s, z + 0.13 * s, 0.1 * s, mm['whip'], verts=20)
        for i in range(5):
            a = i * 2 * math.pi / 5
            blob(f'{name}_b{i}', x + 0.06 * s * math.cos(a), y + 0.06 * s * math.sin(a), z + 0.15 * s,
                 0.045 * s, 0.045 * s, 0.05 * s, mm['berry'])
        blob(f'{name}_top', x, y, z + 0.15 * s, 0.05 * s, 0.05 * s, 0.04 * s, mm['whip'])
    elif kind == 'canele':
        cyl(f'{name}_c', x, y, z, z + 0.1 * s, 0.055 * s, mm['canele'], verts=10, r_top=0.045 * s)
        blob(f'{name}_t', x, y, z + 0.1 * s, 0.08 * s, 0.08 * s, 0.03 * s, mm['choco'])
    elif kind == 'mousse':
        blob(f'{name}_d', x, y, z + 0.05 * s, 0.17 * s, 0.17 * s, 0.13 * s, mm['mousse'])
        blob(f'{name}_b', x, y, z + 0.11 * s, 0.05 * s, 0.05 * s, 0.05 * s, mm['berry'])
    elif kind == 'choux':
        blob(f'{name}_c', x, y, z + 0.06 * s, 0.16 * s, 0.16 * s, 0.12 * s, mm['bun'])
        blob(f'{name}_s', x, y, z + 0.1 * s, 0.1 * s, 0.1 * s, 0.05 * s, mm['whip'])
    elif kind == 'roll':
        o = cyl(f'{name}_r', 0, 0, -0.09 * s, 0.09 * s, 0.06 * s, mm['sponge'], verts=16, rot=(0, math.pi / 2, 0))
        o.location = (x, y, z + 0.06 * s)
        disc(f'{name}_sw', x - 0.092 * s, y, z + 0.06 * s, 0.035 * s, mm['whip'], depth=0.01).rotation_euler = (0, math.pi / 2, 0)
        blob(f'{name}_t', x, y, z + 0.12 * s, 0.14 * s, 0.07 * s, 0.03 * s, mm['whip'])
    elif kind == 'tart':
        cyl(f'{name}_p', x, y, z, z + 0.04 * s, 0.1 * s, mm['bun'], verts=20)
        cyl(f'{name}_f', x, y, z + 0.035 * s, z + 0.05 * s, 0.085 * s, mm['whip'], verts=20)
        for i in range(6):
            a = i * 2 * math.pi / 6
            blob(f'{name}_b{i}', x + 0.05 * s * math.cos(a), y + 0.05 * s * math.sin(a), z + 0.07 * s,
                 0.045 * s, 0.045 * s, 0.04 * s, mm['berry'])
    elif kind == 'square':                               # layered square cake with a berry
        for k, (m_, h) in enumerate(((mm['sponge'], 0.04), (mm['whip'], 0.025), (mm['sponge'], 0.04), (mm['whip'], 0.03))):
            zz = z + sum(v for _, v in ((mm['sponge'], 0.04), (mm['whip'], 0.025), (mm['sponge'], 0.04))[:k])
            rbox(f'{name}_l{k}', x - 0.08 * s, y - 0.08 * s, zz, x + 0.08 * s, y + 0.08 * s, zz + h * s, m_, r=0.01)
        blob(f'{name}_b', x, y, z + 0.15 * s, 0.06 * s, 0.06 * s, 0.06 * s, mm['berry'])
    elif kind == 'choc':
        rbox(f'{name}_c', x - 0.08 * s, y - 0.06 * s, z, x + 0.08 * s, y + 0.06 * s, z + 0.1 * s, mm['choco'], r=0.02)
        blob(f'{name}_t', x, y, z + 0.11 * s, 0.05 * s, 0.05 * s, 0.03 * s, mm['whip'])
    elif kind == 'bun':
        blob(f'{name}_b', x, y, z + 0.06 * s, 0.2 * s, 0.18 * s, 0.13 * s, mm['bun'])
    elif kind == 'round':                                # whole decorated round cake
        cyl(f'{name}_c', x, y, z, z + 0.16 * s, 0.2 * s, mm['whip'], verts=28)
        torus(f'{name}_piping', x, y, z + 0.16 * s, 0.17 * s, 0.025 * s, mm['whip'], rot=(0, 0, 0))
        for i in range(8):
            a = i * 2 * math.pi / 8
            blob(f'{name}_b{i}', x + 0.15 * s * math.cos(a), y + 0.15 * s * math.sin(a), z + 0.2 * s,
                 0.06 * s, 0.06 * s, 0.065 * s, mm['berry'])
        torus(f'{name}_band', x, y, z + 0.04 * s, 0.2 * s, 0.015 * s, mm['mousse'], rot=(0, 0, 0))


CAKES = ('short', 'canele', 'mousse', 'tart', 'square', 'choux', 'roll', 'choc')


def tray_of(name, mm, x, y, z, kinds, w=0.38, d=0.24, s=0.9):
    zt = plate(f'{name}_tray', mm, x, y, z, w, d)
    n = len(kinds)
    for i, k in enumerate(kinds):
        cake(f'{name}_{i}', mm, k, x - w / 2 + (i + 0.5) * w / n, y, zt, s=s)


def cake_stand(name, mm, x, y, z, h=0.32, r=0.22, kind='round'):
    cyl(f'{name}_foot', x, y, z, z + 0.03, r * 0.55, mm['gold'], verts=20)
    cyl(f'{name}_stem', x, y, z + 0.03, z + h, 0.03, mm['gold'], verts=10)
    blob(f'{name}_knop', x, y, z + h * 0.5, 0.09, 0.09, 0.09, mm['gold'])
    cyl(f'{name}_plate', x, y, z + h, z + h + 0.03, r, mm['gold'], verts=28)
    if kind:
        cake(f'{name}_cake', mm, kind, x, y, z + h + 0.03, s=r / 0.22)


def cloche(name, mm, x, y, z, r=0.22):
    """Glass dome on a dark plate with canelés inside."""
    cyl(f'{name}_plate', x, y, z, z + 0.04, r + 0.04, mm['dark_cab'], verts=28)
    for i, (dx, dy) in enumerate(((-0.07, -0.05), (0.07, -0.05), (0.0, 0.07), (-0.05, 0.02), (0.05, 0.02))):
        cake(f'{name}_c{i}', mm, 'canele', x + dx * r / 0.22, y + dy * r / 0.22, z + 0.04 + (0.1 if i >= 3 else 0), s=1.1)
    blob(f'{name}_dome', x, y, z + 0.04 + r * 0.55, r * 2, r * 2, r * 2.2, mm['glass'])
    blob(f'{name}_knob', x, y, z + 0.04 + r * 1.65, 0.06, 0.06, 0.06, mm['glass'])
    torus(f'{name}_rim', x, y, z + 0.05, r, 0.012, mm['gold'], rot=(0, 0, 0))


def jar(name, mm, x, y, z, r=0.1, h=0.26, candy=0):
    cyl(f'{name}_fill', x, y, z + 0.01, z + h * 0.7, r * 0.9, mm['candy'][candy % len(mm['candy'])], verts=16)
    cyl(f'{name}_glass', x, y, z, z + h, r, mm['glass'], verts=20)
    cyl(f'{name}_lid', x, y, z + h, z + h + 0.04, r * 0.85, mm['gold'], verts=16)
    blob(f'{name}_knob', x, y, z + h + 0.05, 0.05, 0.05, 0.04, mm['gold'])


def assortment(name, mm, x, y, z, w=0.42, d=0.3, tilt=0.5):
    """Open gift tray of little sweets, propped up at an angle."""
    with Group(name, x, y, z):
        o = []
        o.append(rbox(f'{name}_box', -w / 2, -d / 2, 0, w / 2, d / 2, 0.05, mm['cream_box'], r=0.012))
        o.append(rbox(f'{name}_lid', -w / 2 - 0.01, d / 2 - 0.02, 0, w / 2 + 0.01, d / 2 + 0.01, d * 1.2, mm['rose_box'], r=0.012))
        for i in range(4):
            for j in range(2):
                o.append(blob(f'{name}_s{i}{j}', -w / 2 + (i + 0.5) * w / 4, -d / 2 + (j + 0.5) * d / 2, 0.06, 0.07, 0.07, 0.04,
                              (mm['choco'], mm['bun'], mm['mousse'], mm['whip'])[(i + j) % 4]))


# ---------------------------------------------------------------- flowers and plants
def flowers(name, R, x, y, z, pink=True, n=9, size=1.0):
    """Short vase of blossom sprigs (kept for small table arrangements)."""
    mm = _MM
    cyl(f'{name}_vase', x, y, z, z + 0.45 * size, 0.18 * size, mm['urn'], verts=16, r_top=0.12 * size)
    for i in range(n):
        a = i * 2.39
        rr = 0.12 + 0.08 * (i % 3)
        blob(f'{name}_bloom_{i}', x + rr * math.cos(a) * size, y + rr * math.sin(a) * size * 0.6,
             z + (0.6 + 0.25 * (i % 3)) * size, 0.18 * size, 0.18 * size, 0.16 * size,
             mm['blossom'] if (pink and i % 3) else mm['blossom_w'])


def blossom_vase(name, R, x, y, z, size=1.0, white=False, urn=True, n_branch=7, spread=1.0):
    """Ribbed urn with cherry branches: thin dark twigs carrying clusters of small blossoms."""
    mm = _MM
    s = size
    if urn:
        blob(f'{name}_urn', x, y, z + 0.22 * s, 0.42 * s, 0.42 * s, 0.48 * s, mm['urn'])
        cyl(f'{name}_neck', x, y, z + 0.38 * s, z + 0.52 * s, 0.12 * s, mm['urn'], verts=16, r_top=0.15 * s)
        cyl(f'{name}_foot', x, y, z, z + 0.05 * s, 0.13 * s, mm['urn'], verts=16)
        for k in range(10):
            a = k * 2 * math.pi / 10
            blob(f'{name}_rib_{k}', x + 0.2 * s * math.cos(a), y + 0.2 * s * math.sin(a), z + 0.22 * s, 0.04 * s, 0.04 * s,
                 0.36 * s, mm['urn'])
    top = z + 0.5 * s
    cols = (mm['blossom_w'], mm['blossom_w'], mm['blossom']) if white else (mm['blossom'], mm['blossom_dp'], mm['blossom_w'])
    rng = random.Random(hash(name) & 0xffff)
    for b in range(n_branch):
        a = b * 2 * math.pi / n_branch + rng.uniform(-0.3, 0.3)
        lean = rng.uniform(0.25, 0.6) * spread
        L = rng.uniform(0.8, 1.25) * s
        p0 = (x, y, top)
        p1 = (x + math.cos(a) * math.sin(lean) * L, y + math.sin(a) * math.sin(lean) * L * 0.5, top + math.cos(lean) * L)
        bar(f'{name}_tw_{b}', p0, p1, 0.012 * s, mm['branch'], verts=5)
        for k in range(6):
            t = 0.35 + 0.65 * k / 5
            px = p0[0] + (p1[0] - p0[0]) * t + rng.uniform(-0.06, 0.06) * s
            py = p0[1] + (p1[1] - p0[1]) * t + rng.uniform(-0.04, 0.04) * s
            pz = p0[2] + (p1[2] - p0[2]) * t + rng.uniform(-0.04, 0.04) * s
            r = rng.uniform(0.1, 0.16) * s
            blob(f'{name}_bl_{b}_{k}', px, py, pz, r, r * 0.9, r * 0.85, cols[(b + k) % 3])


def hydrangea(name, R, x, y, z, size=1.0, colors=('hydr_pink', 'hydr_white'), urn=True, heads=7):
    """Urn of hydrangea: big leaves and round heads made of many little florets."""
    mm = _MM
    s = size
    if urn:
        cyl(f'{name}_pot', x, y, z, z + 0.55 * s, 0.24 * s, mm['urn'], verts=24, r_top=0.3 * s)
        torus(f'{name}_lip', x, y, z + 0.55 * s, 0.3 * s, 0.03 * s, mm['urn'], rot=(0, 0, 0))
        base = z + 0.55 * s
    else:
        base = z
    rng = random.Random(hash(name) & 0xffff)
    for i in range(9):
        a = i * 2 * math.pi / 9
        blob(f'{name}_leaf_{i}', x + 0.28 * s * math.cos(a), y + 0.22 * s * math.sin(a), base + 0.1 * s, 0.32 * s, 0.18 * s,
             0.08 * s, mm['leaf'] if i % 2 else mm['leaf_lt'], rot=(0.4 * math.sin(a), -0.4 * math.cos(a), a))
    for h in range(heads):
        a = h * 2.4
        rr = (0.0 if h == 0 else 0.2 + 0.06 * (h % 2)) * s
        hx, hy, hz = x + rr * math.cos(a), y + rr * math.sin(a) * 0.7, base + (0.3 + 0.12 * ((h * 5) % 3) / 2) * s
        col = mm[colors[h % len(colors)]]
        blob(f'{name}_head_{h}', hx, hy, hz, 0.3 * s, 0.3 * s, 0.26 * s, col)
        for k in range(7):
            b = k * 2 * math.pi / 7 + rng.uniform(0, 0.5)
            e = rng.uniform(-0.3, 0.9)
            blob(f'{name}_fl_{h}_{k}', hx + 0.13 * s * math.cos(b) * math.cos(e), hy + 0.13 * s * math.sin(b) * math.cos(e),
                 hz + 0.11 * s * math.sin(e), 0.1 * s, 0.1 * s, 0.08 * s, col)


def ivy(name, R, x, y, z, length=1.2, width=0.8, axis='x', planter=True):
    """Trailing ivy spilling down from (x, y, z): strands of small glossy leaves. axis = along which the strands spread."""
    mm = _MM
    rng = random.Random(hash(name) & 0xffff)
    if planter:
        if axis == 'x':
            rbox(f'{name}_box', x - width / 2, y - 0.15, z - 0.05, x + width / 2, y + 0.15, z + 0.2, mm['urn'], r=0.04)
        else:
            rbox(f'{name}_box', x - 0.15, y - width / 2, z - 0.05, x + 0.15, y + width / 2, z + 0.2, mm['urn'], r=0.04)
    for k in range(10):
        blob(f'{name}_top_{k}', x + (rng.uniform(-0.5, 0.5) * width if axis == 'x' else rng.uniform(-0.1, 0.1)),
             y + (rng.uniform(-0.5, 0.5) * width if axis != 'x' else rng.uniform(-0.12, 0.05)), z + 0.25,
             0.22, 0.22, 0.16, mm['leaf'] if k % 2 else mm['leaf_lt'])
    n = max(3, int(width / 0.18))
    for st in range(n):
        t = (st + 0.5) / n - 0.5
        L = length * rng.uniform(0.45, 1.0)
        for k in range(int(L / 0.09)):
            zz = z + 0.1 - k * 0.09
            dx = t * width + 0.03 * math.sin(k * 1.3 + st)
            px, py = (x + dx, y - 0.14) if axis == 'x' else (x + 0.14 * (1 if axis == '+x' else -1), y + dx)
            blob(f'{name}_s{st}_{k}', px, py, zz, 0.1, 0.07, 0.08, mm['leaf'] if (k + st) % 3 else mm['leaf_lt'],
                 rot=(0, 0, rng.uniform(0, 3)))


def potted_plant(name, R, x, y, z=0.0, size=1.0):
    """Round leafy shrub in a cream urn (fiddle-leaf style)."""
    mm = _MM
    s = size
    blob(f'{name}_pot', x, y, z + 0.22 * s, 0.46 * s, 0.46 * s, 0.48 * s, mm['urn_stone'])
    cyl(f'{name}_rim', x, y, z + 0.38 * s, z + 0.44 * s, 0.2 * s, mm['urn_stone'], verts=20)
    rng = random.Random(hash(name) & 0xffff)
    for k in range(22):
        a = rng.uniform(0, 2 * math.pi)
        rr = rng.uniform(0.0, 0.3) * s
        h = rng.uniform(0.55, 1.35) * s
        blob(f'{name}_lf_{k}', x + rr * math.cos(a), y + rr * math.sin(a), z + h, 0.26 * s, 0.14 * s, 0.2 * s,
             mm['leaf'] if k % 2 else mm['leaf_lt'], rot=(rng.uniform(-0.6, 0.6), rng.uniform(-0.6, 0.6), a))
    bar(f'{name}_stem', (x, y, z + 0.4 * s), (x, y, z + 1.0 * s), 0.025 * s, mm['branch'])


def cherry_tree(name, R, x, y, z=0.0, size=1.0, white=False):
    """Outdoor cherry tree: forked trunk and a cloud of pink blossom clumps."""
    mm = _MM
    s = size
    rng = random.Random(hash(name) & 0xffff)
    top = (x + 0.05 * s, y, z + 1.3 * s)
    bar(f'{name}_trunk', (x, y, z), top, 0.09 * s, mm['trunk'])
    for b in range(4):
        a = b * math.pi / 2 + 0.4
        p1 = (top[0] + 0.55 * s * math.cos(a), top[1] + 0.25 * s * math.sin(a), top[2] + 0.5 * s)
        bar(f'{name}_br_{b}', top, p1, 0.05 * s, mm['trunk'])
    cols = (mm['blossom'], mm['blossom_w'], mm['blossom_dp']) if not white else (mm['blossom_w'], mm['blossom'], mm['blossom_w'])
    for k in range(16):
        a = rng.uniform(0, 2 * math.pi)
        rr = rng.uniform(0.1, 0.8) * s
        bx, by, bz = x + rr * math.cos(a), y + rr * math.sin(a) * 0.5, z + (1.6 + rng.uniform(-0.3, 0.55) - rr * 0.3) * s
        r = rng.uniform(0.45, 0.7) * s
        blob(f'{name}_cl_{k}', bx, by, bz, r, r * 0.8, r * 0.75, cols[k % 3])


# ---------------------------------------------------------------- furniture
def fluted(name, mm, x0, y0, x1, y1, z0, z1, mat, faces=('-y',), pitch=0.14):
    """Vertical rounded ribs on the given faces of a box (fluted counter front)."""
    for f in faces:
        if f in ('-y', '+y'):
            yy = y0 - 0.03 if f == '-y' else y1 + 0.03
            n = int((x1 - x0) / pitch)
            for i in range(n):
                xx = x0 + (i + 0.5) * (x1 - x0) / n
                cyl(f'{name}_rib{f}_{i}', xx, yy, z0, z1, pitch * 0.42, mat, verts=10)
        else:
            xx = x1 + 0.03 if f == '+x' else x0 - 0.03
            n = int((y1 - y0) / pitch)
            for i in range(n):
                yy = y0 + (i + 0.5) * (y1 - y0) / n
                cyl(f'{name}_rib{f}_{i}', xx, yy, z0, z1, pitch * 0.42, mat, verts=10)


def showcase(name, R, mm, x0, y0, x1, y1, h=1.1, base=None, goods='cake', fronts=('-y',), rib=None, dark=False):
    """Counter showcase: fluted base, gold trim, a rounded clear-glass hood with a glass shelf, goods inside."""
    bh = h * 0.55
    body = mm['dark_cab'] if dark else (base or mm['cream_panel'])
    rbox(f'{name}_base', x0, y0, 0.06, x1, y1, bh, body, r=0.05)
    if not dark:
        fluted(f'{name}_fl', mm, x0 + 0.05, y0 + 0.05, x1 - 0.05, y1 - 0.05, 0.14, bh - 0.06, rib or mm['sage_panel'], faces=fronts)
    else:
        for i, (a, b) in enumerate(((x0 + 0.1, (x0 + x1) / 2 - 0.05), ((x0 + x1) / 2 + 0.05, x1 - 0.1))):
            rbox(f'{name}_door_{i}', a, y0 - 0.02, 0.18, b, y0 + 0.02, bh - 0.08, mm['dark_cab'], r=0.02)
            for z in (0.18, bh - 0.1):
                rbox(f'{name}_door_line_{i}_{z:.2f}', a, y0 - 0.03, z, b, y0, z + 0.02, mm['gold'], r=0.005)
    rbox(f'{name}_kick', x0 + 0.03, y0 + 0.03, 0.0, x1 - 0.03, y1 - 0.03, 0.12, mm['gold'], r=0.02)
    rbox(f'{name}_trim', x0 - 0.04, y0 - 0.04, bh, x1 + 0.04, y1 + 0.04, bh + 0.06, mm['gold'], r=0.02)
    rbox(f'{name}_deck', x0 + 0.03, y0 + 0.03, bh + 0.06, x1 - 0.03, y1 - 0.03, bh + 0.08, mm['plate'], r=0.01)
    rr = min(0.24, (h - bh) * 0.5)
    rbox(f'{name}_hood', x0 + 0.02, y0 + 0.02, bh + 0.02, x1 - 0.02, y1 - 0.02, h, mm['hood'], r=rr)
    for k, (a0, b0, a1, b1) in enumerate(((x0 + rr, y0 + 0.01, x1 - rr, y0 + 0.04), (x0 + rr, y1 - 0.04, x1 - rr, y1 - 0.01),
                                          (x0 + 0.01, y0 + rr, x0 + 0.04, y1 - rr), (x1 - 0.04, y0 + rr, x1 - 0.01, y1 - rr))):
        rbox(f'{name}_toprim_{k}', a0, b0, h - 0.025, a1, b1, h + 0.005, mm['gold'], r=0.008)
    for k, (cx, cy) in enumerate(((x0 + 0.05, y0 + 0.05), (x1 - 0.05, y0 + 0.05), (x0 + 0.05, y1 - 0.05), (x1 - 0.05, y1 - 0.05))):
        cyl(f'{name}_post_{k}', cx, cy, bh + 0.06, h - 0.12, 0.018, mm['gold'], verts=8)
    zs = bh + 0.32 * (h - bh) + 0.08
    rbox(f'{name}_shelf', x0 + 0.1, y0 + 0.1, zs, x1 - 0.1, y1 - 0.1, zs + 0.015, mm['glass'], r=0.005)
    rbox(f'{name}_shelf_edge', x0 + 0.1, y0 + 0.08, zs - 0.01, x1 - 0.1, y0 + 0.11, zs + 0.02, mm['gold'], r=0.005)
    accent_light(f'{name}_inner', ((x0 + x1) / 2, (y0 + y1) / 2, h - 0.05), 25, color=(1, 0.9, 0.75), radius=0.3)
    along_x = (x1 - x0) >= (y1 - y0)
    for lvl, z in enumerate((bh + 0.08, zs + 0.015)):
        L = (x1 - x0) if along_x else (y1 - y0)
        n = max(1, int((L - 0.2) / 0.42))
        rows = max(1, int(((y1 - y0) if along_x else (x1 - x0)) / 0.45)) if lvl == 0 else 1
        for i in range(n):
            for j in range(rows):
                t = (i + 0.5) / n
                u = (j + 0.5) / rows
                cx = x0 + 0.1 + t * (x1 - x0 - 0.2) if along_x else x0 + 0.1 + u * (x1 - x0 - 0.2)
                cy = y0 + 0.1 + u * (y1 - y0 - 0.2) if along_x else y0 + 0.1 + t * (y1 - y0 - 0.2)
                key = f'{name}_g_{lvl}_{i}_{j}'
                if goods == 'cake':
                    k1, k2 = CAKES[(i + j + lvl * 3) % len(CAKES)], CAKES[(i + 2 * j + lvl + 1) % len(CAKES)]
                    if along_x:
                        tray_of(key, mm, cx, cy, z, (k1, k2), w=0.34, d=0.2, s=0.85)
                    else:
                        zt = plate(f'{key}_tray', mm, cx, cy, z, 0.22, 0.34)
                        cake(f'{key}_a', mm, k1, cx, cy - 0.08, zt, s=0.85)
                        cake(f'{key}_b', mm, k2, cx, cy + 0.08, zt, s=0.85)
                else:
                    gift_box(key, mm, cx, cy, z, 0.28, 0.2, 0.13 if lvl else 0.16,
                             (mm['pink_box'], mm['cream_box'], mm['rose_box'])[(i + j + lvl) % 3], bow=lvl == 1)


def glass_case(name, R, mm, x, y, w, depth, h, rot=0.0, shelves=(1.0, 1.7, 2.4), fill=None, base_h=0.9,
               base_mat=None, top=True, frame=None, panels=True):
    """Tall lit glass wall case, built facing -y around (x, y) = centre of its front edge... rotated by rot.
    fill(i, z, x0, x1, y0, y1) adds goods on shelf i in LOCAL coordinates (called inside the group)."""
    frame = frame or mm['gold']
    with Group(name, x, y, rot=rot):
        x0, x1, y0, y1 = -w / 2, w / 2, 0.0, depth
        rbox(f'{name}_back', x0, y1 - 0.06, base_h, x1, y1, h, mm['case_back'], r=0.02)
        rbox(f'{name}_base', x0, y0, 0.0, x1, y1, base_h, base_mat or mm['sage_panel'], r=0.04)
        if panels:
            n = max(1, round(w / 0.7))
            for i in range(n):
                a, b = x0 + 0.08 + i * (w - 0.16) / n, x0 + 0.08 + (i + 1) * (w - 0.16) / n
                rbox(f'{name}_panel_{i}', a + 0.04, y0 - 0.03, 0.15, b - 0.04, y0 + 0.02, base_h - 0.12, frame, r=0.01)
                rbox(f'{name}_panel_in_{i}', a + 0.07, y0 - 0.04, 0.18, b - 0.07, y0 + 0.0, base_h - 0.15,
                     base_mat or mm['sage_panel'], r=0.01)
        rbox(f'{name}_base_top', x0 - 0.03, y0 - 0.06, base_h, x1 + 0.03, y1, base_h + 0.05, mm['cream_panel'], r=0.02)
        for xx in (x0, x1 - 0.05):
            rbox(f'{name}_side_{xx:.2f}', xx + 0.015, y0 + 0.05, base_h, xx + 0.035, y1 - 0.06, h, mm['hood'], r=0.004)
            rbox(f'{name}_post_{xx:.2f}', xx, y0, base_h, xx + 0.05, y0 + 0.05, h, frame, r=0.012)
            rbox(f'{name}_post_b_{xx:.2f}', xx, y1 - 0.06, base_h, xx + 0.05, y1, h, frame, r=0.012)
        rbox(f'{name}_head', x0, y0, h - 0.08, x1, y1, h, frame, r=0.015)
        rbox(f'{name}_front', x0 + 0.05, y0 + 0.01, base_h + 0.05, x1 - 0.05, y0 + 0.03, h - 0.08, mm['hood'], r=0.004)
        nm = max(1, round(w / 1.2))
        for i in range(1, nm):
            xx = x0 + i * w / nm
            rbox(f'{name}_mullion_{i}', xx - 0.02, y0, base_h, xx + 0.02, y0 + 0.05, h, frame, r=0.008)
        for i, z in enumerate(shelves):
            rbox(f'{name}_shelf_{i}', x0 + 0.05, y0 + 0.06, z - 0.02, x1 - 0.05, y1 - 0.06, z, mm['glass'], r=0.004)
            rbox(f'{name}_shelf_edge_{i}', x0 + 0.05, y0 + 0.05, z - 0.025, x1 - 0.05, y0 + 0.08, z + 0.005, frame, r=0.004)
            rbox(f'{name}_strip_{i}', x0 + 0.1, y1 - 0.2, z + 0.62, x1 - 0.1, y1 - 0.12, z + 0.64, mm['shelf_glow'], r=0.005) \
                if i < len(shelves) - 1 or h - z > 0.7 else None
        rbox(f'{name}_toplight', x0 + 0.1, y0 + 0.1, h - 0.12, x1 - 0.1, y1 - 0.1, h - 0.09, mm['shelf_glow'], r=0.01)
        if top:
            rbox(f'{name}_crown', x0 - 0.05, y0 - 0.05, h, x1 + 0.05, y1, h + 0.08, mm['cream_panel'], r=0.02)
        accent_light(f'{name}_light', (0, depth * 0.4, h - 0.3), 45 * w, color=(1, 0.88, 0.7), radius=0.4)
        zs = [base_h + 0.05] + list(shelves)
        if fill:
            for i, z in enumerate(zs):
                fill(i, z, x0 + 0.1, x1 - 0.1, y0 + 0.1, y1 - 0.1)


def wall_case(name, R, mm, x0, y0, x1, y1, h=2.6, shelves=3, goods='box'):
    """Compat: a lit glass case filling the rect against the nearest wall, stocked with boxes."""
    long_x = (x1 - x0) >= (y1 - y0)
    zs = tuple(0.95 + k * (h - 1.2) / shelves for k in range(1, shelves + 1))

    def fill(i, z, a0, a1, b0, b1):
        n = max(1, int((a1 - a0) / 0.42))
        for k in range(n):
            cx = a0 + (k + 0.5) * (a1 - a0) / n
            gift_box(f'{name}_g_{i}_{k}', mm, cx, (b0 + b1) / 2, z, 0.3, 0.24, 0.18,
                     (mm['pink_box'], mm['cream_box'], mm['rose_box'])[(i + k) % 3])
    if long_x:
        glass_case(name, R, mm, (x0 + x1) / 2, y0, x1 - x0, y1 - y0, h, shelves=zs, fill=fill)
    elif x1 > R.cols / 2:
        glass_case(name, R, mm, x0, (y0 + y1) / 2, y1 - y0, x1 - x0, h, rot=-math.pi / 2, shelves=zs, fill=fill)
    else:
        glass_case(name, R, mm, x1, (y0 + y1) / 2, y1 - y0, x1 - x0, h, rot=math.pi / 2, shelves=zs, fill=fill)


def slab(name, cx, cy, cz, w, L, t, ang, mat, r=0.02):
    """A box w (x) by L (along the slope) by t (thick), centred at (cx, cy, cz), tilted up toward +y by ang."""
    o = rbox(name, -w / 2, -L / 2, -t / 2, w / 2, L / 2, t / 2, mat, r=r)
    o.location = (cx, cy, cz)
    o.rotation_euler = (ang, 0, 0)
    return o


def escalator(name, R, mm, x0, x1, y0, y1, z1, up_dir=1, steps=18):
    """Escalator rising from y0 (front, floor) to y1 (back, height z1). Clear glass balustrades with
    black handrails, dark steps with yellow nosing, a tread plate at the foot. A negative z1 builds a
    down escalator dropping into a well (cut the floor over it with cut_floor)."""
    flat = 0.6
    run = y1 - y0 - flat
    ang = math.atan2(z1, run)
    L = math.hypot(run, z1)
    cy = y0 + flat + run / 2
    wx0, wx1 = x0 + 0.22, x1 - 0.22
    yel = R.mat('step_nosing', '#e8c050', rough=0.4, coat=0.4)
    slab(f'{name}_truss', (x0 + x1) / 2, cy, z1 / 2 - 0.25, wx1 - wx0, L, 0.4, ang, mm['steel'])
    for k in range(steps):
        t = k / steps
        ya = y0 + flat + t * run
        za = t * z1
        top = za + z1 / steps                                  # tread height (z1 < 0: a down escalator)
        rbox(f'{name}_step_{k}', wx0 + 0.02, ya, top - abs(z1 / steps) - 0.05, wx1 - 0.02, ya + run / steps + 0.01, top + 0.02,
             mm['step'], r=0.01)
        rbox(f'{name}_nose_{k}', wx0 + 0.02, ya - 0.005, za + z1 / steps, wx1 - 0.02, ya + 0.03, za + z1 / steps + 0.025, yel, r=0.005)
    rbox(f'{name}_flat', wx0, y0, 0.0, wx1, y0 + flat, 0.08, mm['step'], r=0.01)
    rbox(f'{name}_comb', wx0 - 0.1, y0 - 0.9, 0.0, wx1 + 0.1, y0 + 0.02, 0.075, mm['tread'], r=0.01)
    rbox(f'{name}_comb_line', wx0, y0 - 0.02, 0.07, wx1, y0 + 0.04, 0.09, yel, r=0.005)
    for side, xs in (('l', x0), ('r', x1 - 0.22)):
        gx = xs + 0.11
        slab(f'{name}_deck_{side}', gx, cy, z1 / 2 + 0.02, 0.22, L, 0.3, ang, mm['steel'], r=0.04)
        rbox(f'{name}_deck_foot_{side}', xs, y0 - 0.1, 0.0, xs + 0.22, y0 + flat + 0.1, 0.3, mm['steel'], r=0.05)
        slab(f'{name}_glass_{side}', gx, cy, z1 / 2 + 0.75, 0.03, L, 0.9, ang, mm['glass'], r=0.005)
        rbox(f'{name}_glass_foot_{side}', gx - 0.015, y0 - 0.2, 0.3, gx + 0.015, y0 + flat + 0.15, 1.2, mm['glass'], r=0.12)
        slab(f'{name}_rail_{side}', gx, cy, z1 / 2 + 1.22, 0.12, L, 0.08, ang, R.M['charcoal'], r=0.035)
        rbox(f'{name}_rail_flat_{side}', gx - 0.06, y0 - 0.15, 1.18, gx + 0.06, y0 + flat + 0.05, 1.26, R.M['charcoal'], r=0.035)
        torus(f'{name}_newel_{side}', gx, y0 - 0.15, 0.95, 0.27, 0.045, R.M['charcoal'], rot=(0, -math.pi / 2, 0), arc=0.5)
        rbox(f'{name}_newel_case_{side}', gx - 0.09, y0 - 0.35, 0.0, gx + 0.09, y0 + 0.05, 0.7, mm['steel'], r=0.08)
        slab(f'{name}_glow_{side}', gx + (0.1 if side == 'l' else -0.1), cy, z1 / 2 + 0.2, 0.05, L, 0.03, ang, mm['shelf_glow'], r=0.01)
    rbox(f'{name}_landing', x0, y1, z1 - 0.2, x1, y1 + 1.2, z1 + 0.06, mm['stone_wall'], r=0.03)
    rbox(f'{name}_landing_comb', wx0, y1, z1 + 0.02, wx1, y1 + 0.6, z1 + 0.07, mm['tread'], r=0.01)
    # the game slides tread lines and handrail glints along the steps (src/ambient.js belts)
    if hasattr(R, 'belt') and z1 > 0:            # a down escalator's steps hide behind the well edge
        z_lo, z_hi = z1 / steps + 0.03, z1 + z1 / steps + 0.03
        R.belt([(wx0 + 0.04, y0 + flat, z_lo), (wx1 - 0.04, y0 + flat, z_lo), (wx1 - 0.04, y1, z_hi), (wx0 + 0.04, y1, z_hi)],
               rails=[[(x0 + 0.11, y0 + flat, 1.27), (x0 + 0.11, y1, z1 + 1.27)],
                      [(x1 - 0.11, y0 + flat, 1.27), (x1 - 0.11, y1, z1 + 1.27)]],
               steps=12, speed=0.6, direction=1)


def ride(R, spot_cell, pts, clip=None, kind='stairs'):
    """Ride path for the game's escalator/stair animation (src/rides.js).

    pts: world points the hero's feet follow, after walking from the centre of `spot_cell`.
    Each exported point is [plate x, plate y, depth] where depth matches the game's row/(rows-1) scale.
    clip: a world point on the floor edge the hero sinks behind (stairs going down): the hero is only
    drawn above that point's screen y."""
    c, r = spot_cell
    start = (c + 0.5, R.rows - r - 0.5, 0.0)
    path = []
    for p in [start] + list(pts):
        x, y = R.px(p)
        path.append([round(x, 1), round(y, 1), round((R.rows - p[1] - 0.5) / max(1, R.rows - 1), 3)])
    out = {'kind': kind, 'path': path}
    if clip is not None:                           # sink behind the edge once past it (by world depth)
        out['clip'] = round(R.px(clip)[1], 1)
        out['clipFrom'] = next((i for i, p in enumerate([start] + list(pts)) if p[1] > clip[1]), len(path) - 1)
    return out


def escalator_up_ride(R, spot_cell, x0, x1, y0, y1, z1, flat=0.6):
    """Path along a modern.escalator(...) built with the same numbers (z1 < 0: down into a well)."""
    xm = (x0 + x1) / 2
    run = y1 - y0 - flat
    pts = [(xm, y0 - 0.2, 0.0), (xm, y0 + flat, 0.08)]
    pts += [(xm, y0 + flat + run * t, z1 * t + 0.08) for t in (0.25, 0.5, 0.75, 1.0)]
    return ride(R, spot_cell, pts, clip=(xm, y0 + flat, 0.0) if z1 < 0 else None, kind='escalator')


def cut_floor(name, x0, y0, x1, y1, z0=-6.0, z1=0.4, prefixes=('floor_base', 'plank_', 'tile_', 'floor_')):
    """Open a hole in the room floor (stairwells): boolean-difference a hidden box out of every floor
    piece that overlaps it. Call after the floor is built."""
    import bpy
    from mathutils import Vector
    cutter = rbox(f'{name}_cutter', x0, y0, z0, x1, y1, z1, None, r=0.0)
    cutter.hide_render = True
    cutter.display_type = 'WIRE'
    bpy.context.view_layer.update()                # fresh objects have no world matrix / bounds yet
    for o in list(bpy.context.scene.objects):
        if o is cutter or o.type != 'MESH' or not o.name.startswith(prefixes):
            continue
        bb = [o.matrix_world @ v.co for v in o.data.vertices]
        if (min(v.x for v in bb) < x1 and max(v.x for v in bb) > x0 and
                min(v.y for v in bb) < y1 and max(v.y for v in bb) > y0):
            mod = o.modifiers.new(f'{name}_hole', 'BOOLEAN')
            mod.operation, mod.object, mod.solver = 'DIFFERENCE', cutter, 'EXACT'
    return cutter
