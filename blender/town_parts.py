"""Shared outdoor pieces for the town / river / bus clay rooms: a painted-stage sky backdrop with
clouds, hills and a grove line, broad-leaf trees with real trunks/branches and clumped foliage,
potted hydrangeas, bicycles, utility poles with sagging wires, and a rod-between-two-points helper.
"""
import math
import random

from mathutils import Vector

import clay
from clay import blob, cyl, rbox, torus


def rod(name, p0, p1, radius, mat, verts=10, r_end=None):
    """Cylinder from point p0 to p1 (radius tapers to r_end at p1)."""
    a, b = Vector(p0), Vector(p1)
    d = b - a
    ob = cyl(name, 0, 0, -d.length / 2, d.length / 2, radius, mat, verts=verts, r_top=r_end)
    ob.location = (a + b) / 2
    ob.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return ob


def sky(R, BK, x0, x1, clouds=(), mountains=(), ridges=(), grove=None, rng=None, tops=(1.5, 4, 7, 11, 80),
        cols=('#d6e6f0', '#b4d4ee', '#9cc6ec', '#88b8e6', '#78aae0')):
    """Vertical backdrop at y=BK. clouds: (x, z, s); mountains/ridges: (x, w, h)."""
    rng = rng or random.Random(5)
    skies = [R.mat(f'sky_{i}', h, emit=clay.hexrgb(h), emit_strength=1.15) for i, h in enumerate(cols)]
    cloud = R.mat('cloud', '#ffffff', emit=clay.hexrgb('#fffaf2'), emit_strength=1.25, sss=0.3)
    cloud_sh = R.mat('cloud_shade', '#e8eef6', emit=clay.hexrgb('#e4ecf6'), emit_strength=1.1)
    mount = R.mat('mountain', '#7a9ca4', rough=0.9, bump=0.5, scale=6)
    ridge = R.mat('ridge', '#5f8a60', rough=0.9, bump=0.7, scale=8)
    grove_m = R.mat('grove', '#4a7642', rough=0.9, bump=0.9, scale=12)
    z = -3
    for i, z1 in enumerate(tops):
        rbox(f'sky_band_{i}', x0, BK, z, x1, BK + 0.1, z1, skies[i], r=0.0)
        z = z1
    for i, (x, zc, s) in enumerate(clouds):
        for k in range(6):
            blob(f'cloud_{i}_{k}', x + (k - 2.5) * 0.75 * s, BK - 0.3, zc + 0.4 * math.sin(k * 1.9 + i) * s + (0.25 * s if k in (2, 3) else 0),
                 1.3 * s, 0.3, 0.85 * s, cloud)
        rbox(f'cloud_base_{i}', x - 2.0 * s, BK - 0.25, zc - 0.32 * s, x + 2.0 * s, BK - 0.15, zc - 0.05 * s, cloud_sh, r=0.1 * s)
    for i, (x, w, h) in enumerate(mountains):
        blob(f'mountain_{i}', x, BK - 0.6, -0.5, w, 0.6, h, mount)
    for i, (x, w, h) in enumerate(ridges):
        blob(f'ridge_{i}', x, BK - 1.4, -0.5, w, 0.8, h, ridge)
        for k in range(int(w / 1.1)):                          # bumpy tree-covered crest
            a = math.pi * (k + 0.5) / int(w / 1.1)
            blob(f'ridge_{i}_bump_{k}', x - w / 2 * math.cos(a), BK - 1.5, -0.5 + h / 2 * math.sin(a) - 0.1, 1.2, 0.5, 0.8, ridge)
    if grove:
        gx0, gx1, gy, gz = grove
        n = int((gx1 - gx0) / 1.1)
        for i in range(n):
            blob(f'grove_{i}', gx0 + i * 1.1 + rng.uniform(-0.2, 0.2), gy + rng.uniform(-0.3, 0.3), gz + 0.6,
                 1.3, 0.8, 1.8 + rng.uniform(0, 0.9), grove_m)
    return skies


def tree(R, name, x, y, z0, h, spread, leaf_mats, bark, lean=0.0, n_clumps=14, rng=None, depth=1.2):
    """Broad-leaf tree: a tapering trunk with a few forking branches and clumped leaf clusters."""
    rng = rng or random.Random(hash(name) & 0xffff)
    top = (x + lean * h * 0.35, y, z0 + h * 0.62)
    rod(f'{name}_trunk_lo', (x, y, z0 - 0.2), (x + lean * h * 0.15, y, z0 + h * 0.35), 0.42 * (h / 6), bark, verts=14,
        r_end=0.34 * (h / 6))
    rod(f'{name}_trunk_hi', (x + lean * h * 0.15, y, z0 + h * 0.35), top, 0.34 * (h / 6), bark, verts=14, r_end=0.24 * (h / 6))
    blob(f'{name}_root', x, y, z0 + 0.05, 1.3 * (h / 6), 1.0 * (h / 6), 0.5, bark)
    ends = []
    for k in range(6):
        a = -2.4 + k * 0.95 + rng.uniform(-0.15, 0.15)
        L = spread * rng.uniform(0.5, 0.8)
        end = (top[0] + L * math.cos(a) * 0.9 + lean * 0.4, top[1] + rng.uniform(-0.5, 0.5) * depth,
               top[2] + abs(L * math.sin(a)) * 0.35 + h * 0.15 + rng.uniform(0, 0.6))
        start = (top[0] * 0.7 + x * 0.3, y, z0 + h * (0.42 + 0.05 * k))
        rod(f'{name}_branch_{k}', start, end, 0.16 * (h / 6), bark, verts=8, r_end=0.07 * (h / 6))
        ends.append(end)
    for i in range(n_clumps):
        e = ends[i % len(ends)]
        cx = e[0] + rng.uniform(-0.8, 0.8)
        cy = e[1] + rng.uniform(-0.4, 0.4) * depth
        cz = e[2] + rng.uniform(-0.3, 0.7)
        s = rng.uniform(0.8, 1.15) * (spread / 3.2)
        m = leaf_mats[i % len(leaf_mats)]
        blob(f'{name}_clump_{i}', cx, cy, cz, 1.5 * s, 1.1 * s * depth, 1.05 * s, m)
        for k in range(5):                                       # little leaf-ball bumps
            a = k * 1.26 + rng.uniform(0, 0.5)
            blob(f'{name}_clump_{i}_{k}', cx + 0.62 * s * math.cos(a), cy - 0.35 * s * depth, cz + 0.42 * s * math.sin(a) + 0.1,
                 0.55 * s, 0.45 * s, 0.5 * s, leaf_mats[(i + k) % len(leaf_mats)])
    if hasattr(R, 'sway_objects'):                                 # the game rustles the canopy (src/ambient.js)
        R.sway_objects(f'{name}_clump', amp=3.0 * (h / 6))


def pot_hydrangea(R, name, x, y, mats, size=1.0, pot=None, z=0.12):
    pot = pot or R.M['stone']
    cyl(f'{name}_pot', x, y, z, z + 0.55 * size, 0.3 * size, pot, verts=16, r_top=0.36 * size)
    cyl(f'{name}_rim', x, y, z + 0.5 * size, z + 0.6 * size, 0.38 * size, pot, verts=16)
    hydrangea(R, name, x, y, z + 0.75 * size, mats, size)


def hydrangea(R, name, x, y, z, mats, size=1.0, n=9, leaf=None):
    leaf = leaf or R.M['moss']
    for i in range(5):
        blob(f'{name}_leaf_{i}', x + 0.34 * math.cos(i * 1.3) * size, y + 0.2 * math.sin(i * 1.3) * size, z - 0.05 * size,
             0.32 * size, 0.2 * size, 0.1 * size, leaf, rot=(0.4, 0, i * 1.3))
    for i in range(n):
        a = i * 2.39
        rr = 0.12 + 0.11 * (i % 3)
        hx, hy, hz = x + rr * math.cos(a) * size, y + rr * math.sin(a) * size * 0.6, z + (0.12 + 0.1 * (i % 2)) * size
        blob(f'{name}_head_{i}', hx, hy, hz, 0.3 * size, 0.28 * size, 0.25 * size, mats[i % len(mats)])
        for k in range(3):                                       # florets
            b = k * 2.1 + i
            blob(f'{name}_head_{i}_{k}', hx + 0.09 * size * math.cos(b), hy - 0.1 * size, hz + 0.08 * size * math.sin(b),
                 0.1 * size, 0.08 * size, 0.1 * size, mats[(i + 1) % len(mats)])


def bicycle(R, name, x, y, frame, black, metal, basket=None, s=1.0, z=0.12):
    for dx in (-0.6, 0.6):
        torus(f'{name}_wheel_{dx}', x + dx * s, y, z + 0.43 * s, 0.42 * s, 0.045 * s, black, rot=(math.pi / 2, 0, 0))
        torus(f'{name}_rim_{dx}', x + dx * s, y, z + 0.43 * s, 0.36 * s, 0.015 * s, metal, rot=(math.pi / 2, 0, 0))
        for k in range(6):
            a = k * math.pi / 6
            rod(f'{name}_spoke_{dx}_{k}', (x + dx * s - 0.35 * s * math.cos(a), y, z + 0.43 * s - 0.35 * s * math.sin(a)),
                (x + dx * s + 0.35 * s * math.cos(a), y, z + 0.43 * s + 0.35 * s * math.sin(a)), 0.006, metal, verts=4)
        blob(f'{name}_hub_{dx}', x + dx * s, y, z + 0.43 * s, 0.09 * s, 0.09 * s, 0.09 * s, metal)
    pts = {'rear': (-0.6, 0.43), 'seat': (-0.12, 1.0), 'head': (0.48, 1.0), 'crank': (0.02, 0.43), 'front': (0.6, 0.43)}
    P = {k: (x + v[0] * s, y, z + v[1] * s) for k, v in pts.items()}
    for a, b in (('rear', 'seat'), ('seat', 'head'), ('seat', 'crank'), ('crank', 'rear'), ('crank', 'head'), ('head', 'front')):
        rod(f'{name}_tube_{a}_{b}', P[a], P[b], 0.035 * s, frame, verts=8)
    rod(f'{name}_seatpost', P['seat'], (P['seat'][0] - 0.05 * s, y, P['seat'][2] + 0.15 * s), 0.025 * s, metal, verts=6)
    rbox(f'{name}_saddle', P['seat'][0] - 0.22 * s, y - 0.08 * s, P['seat'][2] + 0.14 * s, P['seat'][0] + 0.08 * s, y + 0.08 * s,
         P['seat'][2] + 0.22 * s, R.M.get('bike_saddle', black), r=0.03)
    rod(f'{name}_stem', P['head'], (P['head'][0] - 0.04 * s, y, P['head'][2] + 0.25 * s), 0.025 * s, metal, verts=6)
    rbox(f'{name}_bar', P['head'][0] - 0.1 * s, y - 0.32 * s, P['head'][2] + 0.22 * s, P['head'][0] - 0.02 * s, y + 0.32 * s,
         P['head'][2] + 0.28 * s, metal, r=0.02)
    blob(f'{name}_crank_disc', P['crank'][0], y - 0.05, P['crank'][2], 0.2 * s, 0.03, 0.2 * s, metal)
    for dx in (-0.6, 0.6):                                       # fenders
        torus(f'{name}_fender_{dx}', x + dx * s, y, z + 0.43 * s, 0.47 * s, 0.03 * s, frame, arc=0.35,
              rot=(math.pi / 2, 0, 0)).rotation_euler = (-math.pi / 2, 0, 0)
    if basket is not None:
        bx = P['head'][0] + 0.25 * s
        rbox(f'{name}_basket', bx - 0.2 * s, y - 0.22 * s, P['head'][2] - 0.05 * s, bx + 0.2 * s, y + 0.22 * s, P['head'][2] + 0.25 * s,
             basket, r=0.03)
        for k in range(4):
            rbox(f'{name}_basket_wire_{k}', bx - 0.21 * s + k * 0.13 * s, y - 0.23 * s, P['head'][2] - 0.04 * s,
                 bx - 0.19 * s + k * 0.13 * s, y - 0.21 * s, P['head'][2] + 0.24 * s, metal, r=0.005)
    rbox(f'{name}_rack', P['rear'][0] - 0.15 * s, y - 0.12 * s, P['seat'][2] - 0.18 * s, P['rear'][0] + 0.35 * s, y + 0.12 * s,
         P['seat'][2] - 0.13 * s, metal, r=0.02)
    rod(f'{name}_stand', P['crank'], (P['crank'][0] - 0.15 * s, y + 0.2, z), 0.015, metal, verts=4)


def utility_pole(R, name, x, y, top, pole, band_a, band_b, metal, arm, insul, transformer=True):
    cyl(f'{name}', x, y, 0.1, top, 0.17, pole, verts=14, r_top=0.13)
    for k in range(6):
        cyl(f'{name}_band_{k}', x, y, 1.2 + k * 0.22, 1.42 + k * 0.22, 0.18, band_a if k % 2 == 0 else band_b, verts=14)
    rbox(f'{name}_arm', x - 1.0, y - 0.06, top - 0.8, x + 1.0, y + 0.06, top - 0.65, arm, r=0.02)
    for dx in (-0.8, 0.0, 0.8):
        cyl(f'{name}_insulator_{dx}', x + dx, y, top - 0.65, top - 0.4, 0.06, insul, verts=8)
    for k in range(5):
        rbox(f'{name}_step_{k}', x - 0.25, y - 0.03, 3.0 + k * 0.6, x + 0.25, y + 0.03, 3.05 + k * 0.6, metal, r=0.01).rotation_euler = (0, 0, 0.9 * (k % 2) - 0.45)
    if transformer:
        cyl(f'{name}_transformer', x + 0.4, y - 0.1, top - 3.0, top - 2.1, 0.26, metal, verts=14)
        rbox(f'{name}_transformer_cap', x + 0.12, y - 0.38, top - 2.12, x + 0.68, y + 0.18, top - 2.02, metal, r=0.03)


def wires(name, xs, y, zs, mat, sag=0.35):
    """Sagging wires between consecutive x positions (list) at heights zs."""
    for k, z in enumerate(zs):
        for s in range(len(xs) - 1):
            x0, x1 = xs[s], xs[s + 1]
            n = 8
            for j in range(n):
                a0, a1 = j / n, (j + 1) / n
                z0 = z - sag * 4 * a0 * (1 - a0)
                z1 = z - sag * 4 * a1 * (1 - a1)
                rod(f'{name}_{k}_{s}_{j}', (x0 + (x1 - x0) * a0, y, z0), (x0 + (x1 - x0) * a1, y, z1), 0.018, mat, verts=5)
