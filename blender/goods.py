"""Shop goods modelled one by one in clay: vegetables and fruit, bread, milk bottles, crates,
a vintage cash register and paper bags. Every function builds one item at (x, y, z) = where it
sits (z = the surface under it); `s` scales it.

    import goods
    G = goods.Goods(R)            # materials, made once per scene
    G.tomato('t1', 2.0, 5.0, 1.2)
"""
import math
import random

from clay import blob, cyl, rbox, torus


class Goods:
    def __init__(self, R, seed=3):
        self.R, self.M = R, R.M
        self.rng = random.Random(seed)
        m = R.mat
        self.c = {
            'tomato': m('g_tomato', '#d83a2a', rough=0.18, coat=0.9, bump=0.15, sss=0.15),
            'apple': m('g_apple', '#c8302e', rough=0.22, coat=0.8, bump=0.2, sss=0.1),
            'calyx': m('g_calyx', '#4f8a32', rough=0.5, bump=0.4),
            'stem': m('g_stem', '#6a5a3a', rough=0.6),
            'cabbage': m('g_cabbage', '#bcd88a', rough=0.45, coat=0.4, bump=0.8, scale=18, sss=0.2),
            'cabbage_out': m('g_cabbage_out', '#8fbc5a', rough=0.45, coat=0.4, bump=0.9, scale=18, sss=0.2),
            'lettuce': m('g_lettuce', '#9cc858', rough=0.5, bump=1.0, scale=22, sss=0.25),
            'broccoli': m('g_broccoli', '#3f7a32', rough=0.7, bump=1.2, scale=40),
            'broccoli_stalk': m('g_broccoli_stalk', '#9cbc6a', rough=0.5, bump=0.3),
            'carrot': m('g_carrot', '#ee8228', rough=0.35, coat=0.5, bump=0.5, scale=20),
            'leafy': m('g_leafy', '#5f9a3a', rough=0.6, bump=0.6, scale=20, sss=0.2),
            'radish': m('g_radish', '#f4f0e4', rough=0.3, coat=0.6, bump=0.2, sss=0.3),
            'onion': m('g_onion', '#d8a650', rough=0.35, coat=0.6, bump=0.4, scale=14),
            'potato': m('g_sweet_potato', '#8a3a5a', rough=0.45, coat=0.4, bump=0.6, scale=12),
            'eggplant': m('g_eggplant', '#3e2448', rough=0.12, coat=1.0, bump=0.1),
            'pumpkin': m('g_pumpkin', '#3e6a3a', rough=0.4, coat=0.5, bump=0.5, scale=10),
            'crust': m('g_crust', '#c8782e', rough=0.4, coat=0.6, bump=0.6, scale=12),
            'crust_dk': m('g_crust_dark', '#9a5426', rough=0.4, coat=0.6, bump=0.6, scale=12),
            'crumb': m('g_crumb', '#f2d49a', rough=0.7, bump=0.5, scale=16),
            'milk': m('g_milk', '#fbf8f2', rough=0.15, coat=0.9, bump=0.05, sss=0.4),
            'cap': m('g_cap', '#4f7ab8', rough=0.4, coat=0.5),
            'label': m('g_label', '#f0c860', rough=0.5),
            'crate': m('g_crate', '#b0804e', rough=0.6, bump=0.6, scale=10),
            'crate_dk': m('g_crate_dark', '#7a5232', rough=0.6, bump=0.6, scale=10),
            'kraft': m('g_kraft', '#c89a68', rough=0.85, bump=0.5, scale=20),
            'kraft_dk': m('g_kraft_dark', '#a87a4c', rough=0.85, bump=0.5, scale=20),
            'reg_body': m('g_register', '#a8c8a8', rough=0.3, coat=0.8, bump=0.1),
            'brass': m('g_brass', '#d4a43c', rough=0.25, metallic=1.0, bump=0.1),
            'key': m('g_key', '#f4efe6', rough=0.3, coat=0.7),
            'ink': m('g_ink', '#3a3436', rough=0.5),
            'wicker': m('g_wicker', '#c8a064', rough=0.8, bump=1.0, scale=40),
        }

    def j(self, a):
        return self.rng.uniform(-a, a)

    # ------------------------------------------------------------ produce
    def tomato(self, n, x, y, z, s=1.0):
        c = self.c
        r = 0.15 * s
        blob(n, x, y, z + r * 0.85, r * 2, r * 2, r * 1.7, c['tomato'], rot=(0, 0, self.j(3)))
        for k in range(5):
            a = k * 2 * math.pi / 5 + self.j(0.3)
            blob(f'{n}_sepal_{k}', x + 0.06 * s * math.cos(a), y + 0.06 * s * math.sin(a), z + r * 1.68, 0.1 * s, 0.035 * s, 0.02 * s,
                 c['calyx'], rot=(0, 0, a))
        cyl(f'{n}_stem', x, y, z + r * 1.65, z + r * 1.95, 0.015 * s, c['calyx'], verts=6)

    def apple(self, n, x, y, z, s=1.0):
        c = self.c
        r = 0.16 * s
        blob(n, x, y, z + r * 0.9, r * 2, r * 2, r * 1.85, c['apple'])
        blob(f'{n}_dimple', x, y, z + r * 1.75, r * 0.6, r * 0.6, r * 0.2, c['stem'])
        cyl(f'{n}_stem', x + 0.01, y, z + r * 1.7, z + r * 2.1, 0.012 * s, c['stem'], verts=6)

    def cabbage(self, n, x, y, z, s=1.0):
        c = self.c
        r = 0.3 * s
        blob(n, x, y, z + r * 0.9, r * 1.8, r * 1.8, r * 1.6, c['cabbage'])
        for k in range(6):
            a = k * 1.05 + self.j(0.2)
            blob(f'{n}_leaf_{k}', x + r * 0.55 * math.cos(a), y + r * 0.55 * math.sin(a), z + r * 0.7, r * 1.25, r * 0.5, r * 1.3,
                 c['cabbage_out'], rot=(0.35, 0, a + math.pi / 2))
        for k in range(3):
            a = k * 2.1
            rbox(f'{n}_vein_{k}', -0.008, -r * 0.6, -0.008, 0.008, r * 0.6, 0.008, c['cabbage'], r=0.004).location = (
                x + r * 0.7 * math.cos(a), y + r * 0.7 * math.sin(a), z + r * 0.9)

    def lettuce(self, n, x, y, z, s=1.0):
        c = self.c
        for k in range(9):
            a = k * 0.7
            rr = 0.08 + 0.025 * k
            blob(f'{n}_{k}', x + rr * math.cos(a) * s, y + rr * math.sin(a) * s, z + (0.22 - 0.012 * k) * s,
                 0.28 * s, 0.1 * s, 0.26 * s, c['lettuce'] if k % 3 else c['cabbage'], rot=(0.5, 0.2 * self.j(1), a))

    def broccoli(self, n, x, y, z, s=1.0):
        c = self.c
        cyl(f'{n}_stalk', x, y, z, z + 0.2 * s, 0.06 * s, c['broccoli_stalk'], verts=10, r_top=0.08 * s)
        for k in range(11):
            a = k * 2.39
            rr = 0.05 + 0.035 * (k % 4)
            blob(f'{n}_floret_{k}', x + rr * math.cos(a) * s, y + rr * math.sin(a) * s, z + (0.3 - 0.03 * (k % 4)) * s,
                 0.14 * s, 0.14 * s, 0.12 * s, c['broccoli'])

    def carrot(self, n, x, y, z, s=1.0, rot=0.0):
        """Lying carrot pointing along `rot` (radians from +x), leafy top at the thick end."""
        c = self.c
        L = 0.5 * s
        ob = cyl(n, 0, 0, -L / 2, L / 2, 0.065 * s, c['carrot'], verts=12, r_top=0.012 * s)
        ob.rotation_euler = (0, math.pi / 2, rot)
        ob.location = (x, y, z + 0.065 * s)
        bx, by = x - math.cos(rot) * L / 2, y - math.sin(rot) * L / 2
        for k in range(4):
            blob(f'{n}_top_{k}', bx - math.cos(rot) * 0.08 * s, by - math.sin(rot) * 0.08 * s + (k - 1.5) * 0.03 * s,
                 z + 0.1 * s + 0.02 * k * s, 0.2 * s, 0.04 * s, 0.03 * s, c['leafy'], rot=(0, -0.4 + 0.2 * k, rot))

    def radish(self, n, x, y, z, s=1.0):
        c = self.c
        blob(n, x, y, z + 0.13 * s, 0.26 * s, 0.26 * s, 0.24 * s, c['radish'])
        cyl(f'{n}_root', x, y, z - 0.02 * s, z + 0.05 * s, 0.03 * s, c['radish'], verts=8, r_top=0.005)
        for k in range(4):
            a = k * 1.57 + 0.3
            blob(f'{n}_leaf_{k}', x + 0.07 * s * math.cos(a), y + 0.07 * s * math.sin(a), z + 0.35 * s, 0.08 * s, 0.05 * s, 0.26 * s,
                 c['leafy'], rot=(0.3 * math.sin(a), 0.3 * math.cos(a), a))

    def onion(self, n, x, y, z, s=1.0):
        c = self.c
        blob(n, x, y, z + 0.12 * s, 0.26 * s, 0.26 * s, 0.24 * s, c['onion'], rot=(0, 0, self.j(3)))
        cyl(f'{n}_tip', x, y, z + 0.22 * s, z + 0.32 * s, 0.035 * s, c['onion'], verts=8, r_top=0.008)

    def sweet_potato(self, n, x, y, z, s=1.0, rot=0.0):
        blob(n, x, y, z + 0.09 * s, 0.46 * s, 0.2 * s, 0.17 * s, self.c['potato'], rot=(0.1, 0.15, rot))

    def eggplant(self, n, x, y, z, s=1.0, rot=0.0):
        c = self.c
        blob(n, x, y, z + 0.1 * s, 0.42 * s, 0.2 * s, 0.2 * s, c['eggplant'], rot=(0, 0.1, rot))
        ex, ey = x - math.cos(rot) * 0.2 * s, y - math.sin(rot) * 0.2 * s
        blob(f'{n}_cap', ex, ey, z + 0.12 * s, 0.1 * s, 0.17 * s, 0.17 * s, c['calyx'], rot=(0, 0, rot))
        cyl(f'{n}_stem', 0, 0, -0.04 * s, 0.04 * s, 0.02 * s, c['calyx'], verts=6).location = (ex - math.cos(rot) * 0.06 * s,
                                                                                          ey - math.sin(rot) * 0.06 * s, z + 0.12 * s)

    def heap(self, n, kind, x0, y0, x1, y1, z, rows=2, s=1.0, step=None, **kw):
        """A mounded heap of one kind filling a rectangle (crate interior)."""
        f = getattr(self, kind)
        step = step or 0.3 * s
        nx = max(1, int((x1 - x0) / step))
        ny = max(1, int((y1 - y0) / step))
        for layer in range(rows):
            for i in range(nx - layer):
                for k in range(ny - layer):
                    x = x0 + (i + 0.5 + layer * 0.5) * (x1 - x0) / nx + self.j(0.03)
                    y = y0 + (k + 0.5 + layer * 0.5) * (y1 - y0) / ny + self.j(0.03)
                    extra = {'rot': self.rng.uniform(0, math.pi)} if kind in ('carrot', 'sweet_potato', 'eggplant') else {}
                    f(f'{n}_{layer}_{i}_{k}', x, y, z + layer * step * 0.55, s * (0.9 + self.j(0.1)), **extra, **kw)

    def crate(self, n, x0, y0, x1, y1, z, h=0.32, mat=None):
        """Slatted open crate; returns the inner floor height."""
        c = self.c
        mat = mat or c['crate']
        rbox(f'{n}_floor', x0, y0, z, x1, y1, z + 0.05, c['crate_dk'], r=0.01)
        for k in range(2):
            zz = z + 0.06 + k * (h - 0.06) / 2
            for (a, b, cc, d) in ((x0, y0, x1, y0 + 0.05), (x0, y1 - 0.05, x1, y1), (x0, y0, x0 + 0.05, y1), (x1 - 0.05, y0, x1, y1)):
                rbox(f'{n}_slat_{k}_{a:.2f}_{b:.2f}', a, b, zz, cc, d, zz + (h - 0.06) / 2 - 0.04, mat, r=0.012)
        for (a, b) in ((x0, y0), (x1 - 0.07, y0), (x0, y1 - 0.07), (x1 - 0.07, y1 - 0.07)):
            rbox(f'{n}_post_{a:.2f}_{b:.2f}', a, b, z, a + 0.07, b + 0.07, z + h, c['crate_dk'], r=0.012)
        return z + 0.05

    # ------------------------------------------------------------ bakery
    def bun(self, n, x, y, z, s=1.0):
        c = self.c
        blob(n, x, y, z + 0.09 * s, 0.34 * s, 0.32 * s, 0.2 * s, c['crust'], rot=(0, 0, self.j(3)))
        blob(f'{n}_shine', x - 0.03 * s, y - 0.03 * s, z + 0.16 * s, 0.18 * s, 0.16 * s, 0.06 * s, c['crust_dk'])
        for k in range(2):
            sc = rbox(f'{n}_score_{k}', -0.1 * s, -0.012 * s, -0.01 * s, 0.1 * s, 0.012 * s, 0.01 * s, c['crumb'], r=0.005)
            sc.location = (x, y, z + 0.185 * s)
            sc.rotation_euler = (0, 0, k * math.pi / 2 + 0.4)

    def loaf(self, n, x, y, z, s=1.0, rot=0.0):
        c = self.c
        ob = rbox(n, -0.28 * s, -0.15 * s, 0, 0.28 * s, 0.15 * s, 0.2 * s, c['crust'], r=0.09 * s)
        ob.location = (x, y, z + 0.1 * s)
        ob.rotation_euler = (0, 0, rot)
        for k in range(3):
            sx = (-0.15 + k * 0.15) * s
            blob(f'{n}_score_{k}', x + sx * math.cos(rot), y + sx * math.sin(rot), z + 0.205 * s, 0.05 * s, 0.24 * s, 0.025 * s,
                      c['crumb'], rot=(0, 0, rot + 0.5))

    def croissant(self, n, x, y, z, s=1.0, rot=0.0):
        c = self.c
        for k in range(7):
            t = (k - 3) / 3
            a = rot + t * 1.1
            r = (0.11 - 0.06 * abs(t)) * s
            blob(f'{n}_{k}', x + 0.2 * s * math.sin(t * 1.1) * math.cos(rot) - 0.08 * s * (1 - math.cos(t * 1.1)) * math.sin(rot),
                 y + 0.2 * s * math.sin(t * 1.1) * math.sin(rot) + 0.08 * s * (1 - math.cos(t * 1.1)) * math.cos(rot),
                 z + r * 0.85, r * 2.2, r * 1.9, r * 1.7, c['crust'] if k % 2 else c['crust_dk'], rot=(0, 0, a))

    def baguette(self, n, x, y, z, s=1.0, tilt=0.25, rot=0.0):
        c = self.c
        ob = cyl(n, 0, 0, -0.45 * s, 0.45 * s, 0.07 * s, c['crust'], verts=14)
        ob.rotation_euler = (tilt, 0, rot)
        ob.location = (x, y, z + 0.4 * s)
        for k in range(3):                                    # diagonal slashes along the top
            t = (k - 1) * 0.25 * s
            blob(f'{n}_slash_{k}', x, y + t * math.sin(tilt), z + 0.4 * s + t * math.cos(tilt), 0.05 * s, 0.03 * s, 0.14 * s,
                 c['crumb'], rot=(tilt, 0.6, rot))

    def basket(self, n, x0, y0, x1, y1, z, h=0.22):
        c = self.c
        rbox(f'{n}_base', x0, y0, z, x1, y1, z + h, c['wicker'], r=min(0.08, (x1 - x0) / 3))
        rbox(f'{n}_rim', x0 - 0.02, y0 - 0.02, z + h - 0.03, x1 + 0.02, y1 + 0.02, z + h + 0.02, c['crate_dk'], r=0.02)
        rbox(f'{n}_cloth', x0 + 0.04, y0 + 0.04, z + h - 0.05, x1 - 0.04, y1 - 0.04, z + h, self.M['paper'], r=0.02)
        return z + h

    # ------------------------------------------------------------ dairy, counter goods
    def milk_bottle(self, n, x, y, z, s=1.0):
        c = self.c
        cyl(n, x, y, z, z + 0.34 * s, 0.1 * s, c['milk'], verts=16)
        cyl(f'{n}_shoulder', x, y, z + 0.34 * s, z + 0.44 * s, 0.1 * s, c['milk'], verts=16, r_top=0.055 * s)
        cyl(f'{n}_cap', x, y, z + 0.44 * s, z + 0.5 * s, 0.058 * s, c['cap'], verts=16)
        cyl(f'{n}_label', x, y, z + 0.12 * s, z + 0.24 * s, 0.103 * s, c['label'], verts=16)

    def paper_bag(self, n, x, y, z, s=1.0, rot=0.0):
        c = self.c
        ob = rbox(n, -0.2 * s, -0.12 * s, 0, 0.2 * s, 0.12 * s, 0.5 * s, c['kraft'], r=0.015)
        ob.location = (x, y, z + 0.25 * s)
        ob.rotation_euler = (0, 0, rot)
        top = rbox(f'{n}_fold', -0.205 * s, -0.125 * s, 0, 0.205 * s, 0.125 * s, 0.08 * s, c['kraft_dk'], r=0.012)
        top.location = (x, y, z + 0.46 * s)
        top.rotation_euler = (0, 0, rot)
        torus(f'{n}_handle', x, y, z + 0.52 * s, 0.08 * s, 0.012 * s, c['kraft_dk'], arc=0.5, rot=(math.pi / 2, 0, rot))

    def register(self, n, x, y, z, s=1.0, face=-1):
        """Vintage cash register facing -y (face=-1) or +x (face=+1: keys toward the room on a right-hand counter)."""
        c = self.c
        objs = []
        objs.append(rbox(f'{n}_drawer', -0.5, -0.38, 0, 0.5, 0.38, 0.28, c['reg_body'], r=0.05))
        objs.append(rbox(f'{n}_drawer_trim', -0.52, -0.4, 0.26, 0.52, 0.4, 0.31, c['brass'], r=0.02))
        objs.append(rbox(f'{n}_drawer_pull', -0.12, -0.42, 0.1, 0.12, -0.38, 0.16, c['brass'], r=0.02))
        body = rbox(f'{n}_keybed', -0.46, -0.34, 0.31, 0.46, 0.2, 0.58, c['reg_body'], r=0.06)
        body.rotation_euler = (-0.35, 0, 0)
        objs.append(body)
        for row in range(3):
            for col in range(6):
                k = cyl(f'{n}_key_{row}_{col}', 0, 0, 0, 0.05, 0.045, c['key'], verts=10)
                k.location = (-0.32 + col * 0.13, -0.26 + row * 0.13, 0.54 + row * 0.05)
                k.rotation_euler = (-0.35, 0, 0)
                objs.append(k)
        objs.append(rbox(f'{n}_top', -0.42, -0.02, 0.55, 0.42, 0.36, 0.95, c['reg_body'], r=0.08))
        objs.append(rbox(f'{n}_crest', -0.3, 0.04, 0.95, 0.3, 0.3, 1.18, c['brass'], r=0.08))
        objs.append(rbox(f'{n}_window', -0.22, -0.04, 0.98, 0.22, 0.02, 1.12, c['key'], r=0.02))
        for i in range(3):
            objs.append(rbox(f'{n}_digit_{i}', -0.15 + i * 0.12, -0.06, 1.01, -0.09 + i * 0.12, -0.03, 1.09, c['ink'], r=0.005))
        crank = cyl(f'{n}_crank', 0, 0, 0, 0.18, 0.025, c['brass'], verts=8)
        crank.location = (0.55, 0.05, 0.6)
        crank.rotation_euler = (0, math.pi / 2, 0)
        objs.append(crank)
        objs.append(blob(f'{n}_crank_knob', 0.68, 0.05, 0.6, 0.08, 0.08, 0.08, c['brass']))
        rot = 0.0 if face == -1 else -math.pi / 2
        cr, sr = math.cos(rot), math.sin(rot)
        for o in objs:
            lx, ly, lz = o.location
            o.location = (x + (lx * cr - ly * sr) * s, y + (lx * sr + ly * cr) * s, z + lz * s)
            o.scale = (s, s, s)
            o.rotation_euler.z += rot
