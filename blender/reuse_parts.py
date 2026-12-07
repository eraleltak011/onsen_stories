"""Clay pieces for the 路地のリユース店 (reuse): a flower-painted sideboard and tube radio, patterned plates,
teapot, cups and bowls, folded knits, an electric fan, a wooden racket, a glass-fronted cabinet, a fringed
floor lamp, a counter bell, LP bins with painted sleeves, a bookcase with cameras, a box of cassettes.
Pieces are built facing -y unless said otherwise; market_parts.Place turns them."""
import math
import random

import clay
from clay import blob, cyl, rbox, torus
import market_parts as mp

RNG = random.Random(21)
_X = {}


def mats(R):
    if _X.get('_scene') is R:
        return _X
    _X.clear()
    _X['_scene'] = R
    m = R.mat
    _X.update({
        'sage': m('rp_sage', '#8fa47e', rough=0.45, coat=0.4, bump=0.6, scale=9),
        'sage_dk': m('rp_sage_dk', '#6e8660', rough=0.45, coat=0.4, bump=0.6, scale=9),
        'panel': m('rp_panel', '#e8dcb4', rough=0.6, bump=0.5, scale=10),
        'radio': clay.wood('rp_radio_wood', '#9a5a32', '#6a3620', rough=(0.15, 0.3), coat=0.8),
        'grille': m('rp_grille', '#d8b070', rough=0.7, bump=1.4, scale=60),
        'dial': m('rp_dial', '#f6d488', emit=clay.hexrgb('#ffb44a'), emit_strength=1.2),
        'red': m('rp_red', '#c8503a', rough=0.5, bump=0.2),
        'orange': m('rp_orange', '#e8903a', rough=0.5, bump=0.2),
        'leafg': m('rp_leaf', '#6a8a48', rough=0.5, bump=0.2),
        'blue': m('rp_blue', '#4f6fa8', rough=0.4, coat=0.5),
        'china': m('rp_china', '#f6f0e2', rough=0.18, coat=0.9, bump=0.1),
        'lace': m('rp_lace', '#fbf6ea', rough=0.8, bump=1.0, scale=50, sss=0.3),
        'fan': m('rp_fan', '#9cc8a8', rough=0.25, coat=0.8, bump=0.1),
        'racket': clay.wood('rp_racket', '#d8a868', '#b07a40', rough=(0.25, 0.4), coat=0.5),
        'string': m('rp_string', '#f2e8d0', rough=0.5),
        'grip': m('rp_grip', '#5a3426', rough=0.7, bump=0.6, scale=30),
        'shade': m('rp_shade', '#f6e6c0', emit=clay.hexrgb('#ffc878'), emit_strength=1.4, sss=0.5, bump=0.4, scale=20),
        'fringe': m('rp_fringe', '#e8c888', rough=0.8),
        'cream_in': m('rp_cab_inside', '#efe2c0', rough=0.7, bump=0.3),
        'cam_body': m('rp_cam_black', '#2e2c2c', rough=0.4, coat=0.5, bump=0.4, scale=40),
        'chrome': m('rp_chrome', '#d6d2ca', rough=0.15, metallic=1.0),
        'lens': m('rp_lens', '#2a3440', rough=0.05, coat=1.0),
        'sky': m('rp_sleeve_sky', '#9cc0d8', rough=0.5),
        'sunset': m('rp_sleeve_sun', '#f0b070', rough=0.5),
        'mount': m('rp_sleeve_mount', '#5a7a8a', rough=0.5),
        'tree': m('rp_sleeve_tree', '#4f7a3a', rough=0.5),
    })
    _X['covers'] = [m(f'rp_cover_{i}', h, rough=0.5, bump=0.2) for i, h in enumerate(
        ('#c8504a', '#4f7aa8', '#e8b84a', '#6a9a5a', '#8a5a8a', '#d98a48', '#3e5a7a', '#a8483a', '#d8c8a0', '#5a7a4a'))]
    _X['knits'] = [m(f'rp_knit_{i}', h, rough=0.95, bump=1.2, scale=50, sss=0.2) for i, h in enumerate(
        ('#e8dcc0', '#c86a3a', '#e8c070', '#7f9a6a', '#5d6fa8', '#b8503a', '#d9cfc0', '#6a8a5a'))]
    return _X


# ---------------------------------------------------------------- back left
def painted_sideboard(R, n, x0, y0, x1, y1, h=1.2):
    X, M = mats(R), R.M
    for fx in (x0 + 0.2, x1 - 0.2):
        for fy in (y0 + 0.15, y1 - 0.15):
            blob(f'{n}_foot_{fx:.1f}_{fy:.1f}', fx, fy, 0.09, 0.22, 0.22, 0.2, M['wood_dark'])
    rbox(f'{n}_body', x0, y0, 0.15, x1, y1, h - 0.08, X['sage'], r=0.05)
    rbox(f'{n}_plinth', x0 - 0.03, y0 - 0.03, 0.15, x1 + 0.03, y1, 0.28, X['sage_dk'], r=0.03)
    rbox(f'{n}_top', x0 - 0.08, y0 - 0.08, h - 0.1, x1 + 0.08, y1 + 0.02, h, M['wood'], r=0.04)
    k = 3
    pw = (x1 - x0 - 0.2) / k
    for i in range(k):
        a, b = x0 + 0.1 + i * pw + 0.06, x0 + 0.1 + (i + 1) * pw - 0.06
        za, zb = 0.36, h - 0.2
        rbox(f'{n}_frame_{i}', a, y0 - 0.04, za, b, y0, zb, X['sage_dk'], r=0.03)
        rbox(f'{n}_panel_{i}', a + 0.06, y0 - 0.06, za + 0.06, b - 0.06, y0 - 0.03, zb - 0.06, X['panel'], r=0.02)
        cx, cz = (a + b) / 2, (za + zb) / 2
        rbox(f'{n}_stem_{i}', cx - 0.012, y0 - 0.075, za + 0.12, cx + 0.012, y0 - 0.06, cz + 0.15, X['leafg'], r=0.005)
        for s in (-1, 1):                                          # leaves and side blooms
            for t in range(2):
                blob(f'{n}_leaf_{i}_{s}_{t}', cx + s * (0.1 + 0.05 * t), y0 - 0.07, za + 0.2 + t * 0.15, 0.16, 0.02, 0.06,
                     X['leafg'], rot=(0, s * (0.5 - 0.2 * t), 0))
            blob(f'{n}_side_bloom_{i}_{s}', cx + s * 0.28, y0 - 0.07, cz + 0.02, 0.1, 0.02, 0.1, X['orange'])
        blob(f'{n}_bloom_{i}', cx, y0 - 0.075, cz + 0.17, 0.15, 0.025, 0.15, X['red'])
        blob(f'{n}_bloom_eye_{i}', cx, y0 - 0.09, cz + 0.17, 0.05, 0.02, 0.05, X['orange'])
        blob(f'{n}_knob_{i}', cx, y0 - 0.08, za + 0.04, 0.06, 0.05, 0.06, M['brass'])
    return h


def radio(R, n, x, y, z, s=1.0):
    """Arched tube radio in a glossy wooden case with a woven grille and an amber dial; faces -y."""
    X, M = mats(R), R.M
    with mp.Place(n, at=(x, y, z), scale=s):
        rbox(f'{n}_case', -0.85, -0.27, 0.04, 0.85, 0.27, 0.95, X['radio'], r=0.26)
        for fx in (-0.6, 0.6):
            rbox(f'{n}_foot_{fx}', fx - 0.12, -0.2, 0.0, fx + 0.12, 0.2, 0.08, M['wood_dark'], r=0.03)
        rbox(f'{n}_bezel', -0.74, -0.3, 0.12, 0.74, -0.24, 0.86, M['wood_dark'], r=0.2)
        rbox(f'{n}_grille', -0.46, -0.32, 0.42, 0.46, -0.28, 0.66, X['grille'], r=0.03)
        arch = cyl(f'{n}_grille_arch', 0, -0.3, -0.02, 0.02, 0.46, X['grille'], verts=32, rot=(math.pi / 2, 0, 0))
        arch.location.z, arch.scale = 0.66, (1, 0.34, 1)
        for i in range(9):                                         # wooden fret over the cloth
            gx = -0.36 + i * 0.09
            hh = 0.2 + 0.15 * math.sqrt(max(0, 1 - (gx / 0.46) ** 2))
            rbox(f'{n}_fret_{i}', gx - 0.012, -0.34, 0.44, gx + 0.012, -0.31, 0.64 + hh * 0.5, M['wood_dark'], r=0.006)
        rbox(f'{n}_dial', -0.4, -0.33, 0.18, 0.4, -0.28, 0.36, X['dial'], r=0.04)
        for i in range(9):
            rbox(f'{n}_tick_{i}', -0.32 + i * 0.08, -0.345, 0.27, -0.31 + i * 0.08, -0.33, 0.33, M['wood_dark'], r=0.003)
        rbox(f'{n}_needle', -0.05, -0.35, 0.2, -0.035, -0.335, 0.34, X['red'], r=0.003)
        for kx in (-0.58, 0.0, 0.58):
            kn = cyl(f'{n}_knob_{kx}', kx, -0.3, -0.06, 0.06, 0.07 if kx else 0.05, M['brass'], verts=16, rot=(math.pi / 2, 0, 0))
            kn.location = (kx, -0.33, 0.16 if kx == 0 else 0.27)
        for sx in (-1, 1):                                         # painted flowers either side of the grille
            cx = sx * 0.6
            for t, (dz, col) in enumerate(((0.62, X['orange']), (0.45, X['red']), (0.75, X['orange']))):
                blob(f'{n}_paint_{sx}_{t}', cx + sx * 0.03 * t, -0.29, dz, 0.11, 0.02, 0.11, col)
            for t in range(3):
                blob(f'{n}_paintleaf_{sx}_{t}', cx - sx * 0.05, -0.285, 0.52 + t * 0.1, 0.12, 0.015, 0.05, X['leafg'],
                     rot=(0, sx * (0.6 - 0.4 * t), 0))


def doily(R, n, x, y, z, r=0.36):
    X = mats(R)
    cyl(n, x, y, z, z + 0.015, r, X['lace'], verts=32)
    for i in range(16):
        a = i * math.pi / 8
        blob(f'{n}_scallop_{i}', x + r * math.cos(a), y + r * math.sin(a), z + 0.008, 0.12, 0.12, 0.016, X['lace'])


def book_stack(R, n, x, y, z, k=4, w=0.6, d=0.42, rot=0.0):
    X = mats(R)
    for t in range(k):
        b = rbox(f'{n}_{t}', -w / 2 + RNG.uniform(-0.04, 0.04), -d / 2, 0, w / 2, d / 2, 0.1, X['covers'][(t * 3 + len(n)) % 10], r=0.02)
        b.location = (x, y, z + t * 0.105 + 0.05)
        b.rotation_euler = (0, 0, rot + RNG.uniform(-0.12, 0.12))
        p = rbox(f'{n}_{t}_pages', -w / 2 + 0.03, -d / 2 - 0.005, 0, w / 2 - 0.05, d / 2 - 0.02, 0.07, mats(R)['panel'], r=0.01)
        p.location = (x + 0.01, y - 0.005, z + t * 0.105 + 0.05)
        p.rotation_euler = b.rotation_euler
    return z + k * 0.105


# ---------------------------------------------------------------- dishes and knits
def plate_on_stand(R, n, x, y, z, r=0.32, motif='blue'):
    X = mats(R)
    p = cyl(n, x, y, -0.025, 0.025, r, X['china'], verts=32, rot=(math.pi / 2 - 0.22, 0, 0))
    p.location = (x, y, z + r + 0.02)
    col = X['blue'] if motif == 'blue' else X['red']
    t = torus(f'{n}_rim', x, y - 0.03, z + r + 0.02, r * 0.86, 0.018, col, rot=(math.pi / 2 - 0.22, 0, 0))
    for i in range(6 if motif == 'blue' else 4):                  # centre motif
        a = i * math.pi / 3
        blob(f'{n}_motif_{i}', x + 0.09 * math.cos(a), y - 0.035, z + r + 0.02 + 0.09 * math.sin(a), 0.08, 0.015, 0.05,
             col if i % 2 else X['leafg'], rot=(0, -a, 0))
    blob(f'{n}_centre', x, y - 0.04, z + r + 0.02, 0.08, 0.015, 0.08, X['orange'])
    rbox(f'{n}_stand', x - 0.12, y - 0.1, z, x + 0.12, y + 0.08, z + 0.05, R.M['wood_dark'], r=0.015)
    return t


def teapot(R, n, x, y, z, s=1.0):
    X = mats(R)
    blob(n, x, y, z + 0.16 * s, 0.46 * s, 0.4 * s, 0.32 * s, X['china'])
    blob(f'{n}_lid', x, y, z + 0.31 * s, 0.24 * s, 0.22 * s, 0.08 * s, X['china'])
    blob(f'{n}_knob', x, y, z + 0.36 * s, 0.07 * s, 0.07 * s, 0.06 * s, X['china'])
    sp = cyl(f'{n}_spout', 0, 0, 0, 0.2 * s, 0.035 * s, X['china'], verts=10, r_top=0.022 * s)
    sp.location, sp.rotation_euler = (x - 0.27 * s, y, z + 0.22 * s), (0, -0.9, 0)
    torus(f'{n}_handle', x + 0.24 * s, y, z + 0.2 * s, 0.09 * s, 0.022 * s, X['china'], rot=(math.pi / 2, 0, 0))
    for i in range(5):
        a = -1.2 + i * 0.6
        blob(f'{n}_dot_{i}', x + 0.2 * s * math.sin(a), y - 0.18 * s * math.cos(a), z + 0.17 * s, 0.06 * s, 0.03 * s, 0.06 * s,
             X['red'] if i % 2 else X['leafg'])


def cup(R, n, x, y, z, s=1.0, mat=None):
    X = mats(R)
    mat = mat or X['china']
    cyl(n, x, y, z, z + 0.15 * s, 0.085 * s, mat, verts=16, r_top=0.1 * s)
    torus(f'{n}_handle', x + 0.1 * s, y, z + 0.08 * s, 0.045 * s, 0.014 * s, mat, rot=(math.pi / 2, 0, 0))
    torus(f'{n}_band', x, y, z + 0.12 * s, 0.095 * s, 0.008 * s, X['blue'], rot=(0, 0, 0))


def bowl_stack(R, n, x, y, z, k=3, s=1.0):
    X = mats(R)
    for t in range(k):
        cyl(f'{n}_{t}', x, y, z + t * 0.07 * s, z + (t * 0.07 + 0.11) * s, 0.15 * s, X['china'], verts=24, r_top=0.22 * s)
        torus(f'{n}_{t}_rim', x, y, z + (t * 0.07 + 0.11) * s, 0.21 * s, 0.012 * s, X['blue'] if t % 2 else X['china'],
              rot=(0, 0, 0))


def sweater_stack(R, n, x0, y0, x1, y1, z, k=3, seed=0):
    X = mats(R)
    kn = X['knits']
    for t in range(k):
        zz = z + t * 0.18
        c = kn[(seed * 3 + t * 2) % len(kn)]
        rbox(f'{n}_{t}', x0 + RNG.uniform(-0.03, 0.03), y0, zz, x1 + RNG.uniform(-0.03, 0.03), y1, zz + 0.17, c, r=0.07)
        rbox(f'{n}_{t}_fold', x0 + 0.08, y0 - 0.01, zz + 0.12, x1 - 0.08, y0 + 0.05, zz + 0.16, c, r=0.02)
        if (t + seed) % 2 == 0:                                    # fair-isle band
            band = kn[(seed + t + 4) % len(kn)]
            rbox(f'{n}_{t}_band', x0 + 0.04, y0 - 0.015, zz + 0.05, x1 - 0.04, y0 + 0.02, zz + 0.1, band, r=0.015)
            for i in range(int((x1 - x0) / 0.1)):
                blob(f'{n}_{t}_dot_{i}', x0 + 0.08 + i * 0.1, y0 - 0.02, zz + 0.075, 0.04, 0.02, 0.04,
                     kn[(seed + t + 1) % len(kn)])


def fan(R, n, x, y, z, s=1.0, turn=0.25):
    X = mats(R)
    with mp.Place(n, at=(x, y, z), rot=(0, 0, turn), scale=s):
        cyl(f'{n}_base', 0, 0, 0, 0.08, 0.26, X['fan'], verts=24, r_top=0.22)
        cyl(f'{n}_stem', 0, 0, 0.08, 0.55, 0.035, X['fan'], verts=10)
        blob(f'{n}_motor', 0, 0.12, 0.62, 0.2, 0.3, 0.2, X['fan'])
        for dy in (-0.08, 0.02):
            torus(f'{n}_cage_{dy}', 0, dy, 0.62, 0.32, 0.015, X['fan'], rot=(math.pi / 2, 0, 0))
        for i in range(12):
            a = i * math.pi / 6
            sp = rbox(f'{n}_spoke_{i}', -0.006, -0.006, -0.16, 0.006, 0.006, 0.16, X['fan'], r=0.003)
            sp.location, sp.rotation_euler = (0.16 * math.sin(a), -0.09, 0.62 + 0.16 * math.cos(a)), (0, a, 0)
        for i in range(3):
            a = i * 2 * math.pi / 3 + 0.3
            blob(f'{n}_blade_{i}', 0.15 * math.cos(a), -0.03, 0.62 + 0.15 * math.sin(a), 0.26, 0.02, 0.14, X['fan'],
                 rot=(0.3, -a, 0))
        blob(f'{n}_hub', 0, -0.07, 0.62, 0.08, 0.06, 0.08, X['chrome'])


def racket(R, n, x, y, z, lean=0.12, turn=0.15):
    """Wooden tennis racket standing on its handle, leaning back on the wall."""
    X = mats(R)
    with mp.Place(n, at=(x, y, z), rot=(lean, 0, turn)):
        hz = 1.35
        hd = torus(f'{n}_head', 0, 0, hz, 0.3, 0.035, X['racket'], rot=(math.pi / 2, 0, 0))
        hd.scale = (0.85, 1.25, 1)
        for i in range(9):
            sx = -0.2 + i * 0.05
            hh = 0.36 * math.sqrt(max(0, 1 - (sx / 0.25) ** 2))
            rbox(f'{n}_vstring_{i}', sx - 0.004, -0.004, hz - hh, sx + 0.004, 0.004, hz + hh, X['string'], r=0.002)
        for i in range(11):
            sz = -0.3 + i * 0.06
            ww = 0.24 * math.sqrt(max(0, 1 - (sz / 0.36) ** 2))
            rbox(f'{n}_hstring_{i}', -ww, -0.004, hz + sz - 0.004, ww, 0.004, hz + sz + 0.004, X['string'], r=0.002)
        for sx in (-1, 1):
            th = cyl(f'{n}_throat_{sx}', 0, 0, 0, 0.36, 0.025, X['racket'], verts=8)
            th.location, th.rotation_euler = (sx * 0.06, 0, hz - 0.52), (0, sx * 0.28, 0)
        cyl(f'{n}_shaft', 0, 0, 0.55, 0.85, 0.035, X['racket'], verts=10)
        cyl(f'{n}_grip', 0, 0, 0.02, 0.58, 0.045, X['grip'], verts=10)
        cyl(f'{n}_butt', 0, 0, 0.0, 0.04, 0.052, X['racket'], verts=10)


def slat_crate(R, n, x0, y0, x1, y1, z=0.0, h=0.55, filler=None):
    M = R.M
    rbox(f'{n}_floor', x0, y0, z, x1, y1, z + 0.05, M['wood_dark'], r=0.01)
    for k in range(3):
        zz = z + 0.06 + k * (h - 0.06) / 3
        hz = (h - 0.06) / 3 - 0.05
        for (a, b, c, d) in ((x0, y0, x1, y0 + 0.05), (x0, y1 - 0.05, x1, y1), (x0, y0, x0 + 0.05, y1), (x1 - 0.05, y0, x1, y1)):
            rbox(f'{n}_slat_{k}_{a:.2f}_{b:.2f}', a, b, zz, c, d, zz + hz, M['wood_light'], r=0.015)
    for (a, b) in ((x0, y0), (x1 - 0.08, y0), (x0, y1 - 0.08), (x1 - 0.08, y1 - 0.08)):
        rbox(f'{n}_post_{a:.2f}_{b:.2f}', a, b, z, a + 0.08, b + 0.08, z + h, M['wood'], r=0.015)
    if filler:
        rbox(f'{n}_fill', x0 + 0.07, y0 + 0.07, z + h - 0.25, x1 - 0.07, y1 - 0.07, z + h - 0.05, filler, r=0.06)


# ---------------------------------------------------------------- right
def glass_cabinet(R, n, x0, y0, x1, y1, h=3.5):
    """Tall painted cabinet: glazed upper doors with muntins over shelves of jugs and books, panel doors below."""
    X, M = mats(R), R.M
    sg, sd = X['sage'], X['sage_dk']
    for fx in (x0 + 0.12, x1 - 0.12):
        cyl(f'{n}_foot_{fx:.1f}', fx, y0 + 0.15, 0, 0.12, 0.07, sd, verts=10)
    rbox(f'{n}_back', x0, y1 - 0.1, 0.1, x1, y1, h, sg, r=0.04)
    rbox(f'{n}_inside', x0 + 0.1, y1 - 0.13, 1.2, x1 - 0.1, y1 - 0.1, h - 0.2, X['cream_in'], r=0.01)
    for xx in (x0, x1 - 0.1):
        rbox(f'{n}_side_{xx:.1f}', xx, y0, 0.1, xx + 0.1, y1, h, sg, r=0.04)
    rbox(f'{n}_crown', x0 - 0.08, y0 - 0.08, h - 0.12, x1 + 0.08, y1 + 0.02, h + 0.04, sd, r=0.04)
    rbox(f'{n}_lower', x0, y0, 0.1, x1, y1, 1.2, sg, r=0.04)
    for i, (a, b) in enumerate(((x0 + 0.1, (x0 + x1) / 2 - 0.02), ((x0 + x1) / 2 + 0.02, x1 - 0.1))):
        rbox(f'{n}_ldoor_{i}', a, y0 - 0.04, 0.22, b, y0, 1.1, sg, r=0.03)
        rbox(f'{n}_ldoor_panel_{i}', a + 0.1, y0 - 0.06, 0.34, b - 0.1, y0 - 0.03, 0.98, sd, r=0.02)
        blob(f'{n}_lknob_{i}', b - 0.08 if i == 0 else a + 0.08, y0 - 0.08, 0.7, 0.06, 0.05, 0.06, M['brass'])
    shelves = (1.2, 1.95, 2.7)
    for z in shelves[1:]:
        rbox(f'{n}_shelf_{z}', x0 + 0.1, y0 + 0.08, z - 0.04, x1 - 0.1, y1 - 0.1, z, sg, r=0.01)
    # contents
    cx = (x0 + x1) / 2
    for i, jx in enumerate((cx - 0.38, cx + 0.32)):              # top: two jugs
        blob(f'{n}_jug_{i}', jx, y0 + 0.5, 2.7 + 0.2, 0.32, 0.3, 0.38, X['china'])
        cyl(f'{n}_jug_{i}_neck', jx, y0 + 0.5, 3.02, 3.12, 0.1, X['china'], verts=14, r_top=0.12)
        torus(f'{n}_jug_{i}_handle', jx + 0.17, y0 + 0.5, 2.95, 0.08, 0.02, X['china'], rot=(math.pi / 2, 0, 0))
        blob(f'{n}_jug_{i}_spout', jx - 0.15, y0 + 0.5, 3.1, 0.1, 0.06, 0.05, X['china'])
        blob(f'{n}_jug_{i}_flower', jx, y0 + 0.36, 2.92, 0.1, 0.02, 0.1, X['red'])
    for i in range(4):                                             # middle: books and a lidded pot
        rbox(f'{n}_book_{i}', cx - 0.65 + i * 0.12, y0 + 0.3, 1.95, cx - 0.55 + i * 0.12, y1 - 0.2, 2.45 - 0.04 * (i % 2),
             X['covers'][(i * 3 + 2) % 10], r=0.015)
    blob(f'{n}_pot', cx + 0.3, y0 + 0.5, 2.15, 0.4, 0.38, 0.36, X['china'])
    blob(f'{n}_pot_lid', cx + 0.3, y0 + 0.5, 2.34, 0.26, 0.24, 0.08, X['china'])
    blob(f'{n}_pot_flower', cx + 0.3, y0 + 0.31, 2.15, 0.12, 0.02, 0.1, X['red'])
    for i in range(2):                                             # bottom: lidded boxes
        rbox(f'{n}_box_{i}', cx - 0.6 + i * 0.62, y0 + 0.3, 1.2, cx - 0.06 + i * 0.62, y1 - 0.2, 1.48, R.M['wood_light'], r=0.02)
        rbox(f'{n}_box_lid_{i}', cx - 0.62 + i * 0.62, y0 + 0.28, 1.48, cx - 0.04 + i * 0.62, y1 - 0.18, 1.54, R.M['wood'], r=0.02)
    clay.point_light(f'{n}_inner', (cx, y0 + 0.6, h - 0.4), 18, color=(1, 0.85, 0.6), radius=0.2)
    # glazed doors
    zt = h - 0.12
    for i, (a, b) in enumerate(((x0 + 0.08, cx), (cx, x1 - 0.08))):
        for (p, q, r_, s_) in ((a, a + 0.08, 1.2, zt), (b - 0.08, b, 1.2, zt), (a, b, 1.2, 1.3), (a, b, zt - 0.1, zt),
                               (a, b, 1.95 - 0.04, 1.95 + 0.03), (a, b, 2.7 - 0.04, 2.7 + 0.03)):
            rbox(f'{n}_gdoor_{i}_{p:.2f}_{r_:.2f}', p, y0 - 0.05, r_, q, y0 + 0.01, s_, sg, r=0.015)
        rbox(f'{n}_glass_{i}', a + 0.06, y0 - 0.02, 1.28, b - 0.06, y0 - 0.01, zt - 0.08, clay.glass(), r=0.004)
    blob(f'{n}_gknob', cx - 0.12, y0 - 0.08, 2.0, 0.06, 0.05, 0.06, M['brass'])


def floor_lamp(R, n, x, y, z=0.0, h=2.6):
    X, M = mats(R), R.M
    cyl(f'{n}_base', x, y, z, z + 0.08, 0.28, M['wood_dark'], verts=24, r_top=0.24)
    cyl(f'{n}_pole', x, y, z + 0.08, z + h - 0.3, 0.045, M['wood'], verts=10)
    for t, (zz, rr) in enumerate(((0.3, 0.1), (0.75, 0.08), (1.3, 0.09), (h - 0.5, 0.07))):
        blob(f'{n}_turn_{t}', x, y, z + zz, rr * 2, rr * 2, rr * 2.4, M['wood'])
    sz0, sz1 = z + h - 0.35, z + h + 0.25
    cyl(f'{n}_shade', x, y, sz0, sz1, 0.52, X['shade'], verts=32, r_top=0.3)
    for i in range(10):                                            # painted roses on the front of the shade
        a = -math.pi / 2 + (i - 4.5) * 0.28
        zz = sz0 + 0.18 + 0.2 * (i % 2)
        rr = 0.52 - (zz - sz0) / (sz1 - sz0) * 0.22 + 0.01
        blob(f'{n}_rose_{i}', x + rr * math.cos(a), y + rr * math.sin(a), zz, 0.09, 0.09, 0.08, X['red'] if i % 3 else X['leafg'])
    for i in range(40):
        a = i * 2 * math.pi / 40
        cyl(f'{n}_fringe_{i}', x + 0.52 * math.cos(a), y + 0.52 * math.sin(a), sz0 - 0.14, sz0, 0.014, X['fringe'], verts=4)
    torus(f'{n}_rim', x, y, sz0, 0.52, 0.02, X['fringe'], rot=(0, 0, 0))
    cyl(f'{n}_chain', x + 0.12, y - 0.1, sz0 - 0.3, sz0, 0.006, M['brass'], verts=4)
    blob(f'{n}_bead', x + 0.12, y - 0.1, sz0 - 0.32, 0.04, 0.04, 0.05, M['brass'])
    clay.point_light(f'{n}_light', (x, y, sz0 + 0.1), 90, color=(1, 0.72, 0.42), radius=0.3)
    R.glow(x, y, sz0 + 0.1)


def bell(R, n, x, y, z, s=1.0):
    M = R.M
    cyl(f'{n}_base', x, y, z, z + 0.04 * s, 0.14 * s, M['wood_dark'], verts=20)
    blob(f'{n}_dome', x, y, z + 0.06 * s, 0.24 * s, 0.24 * s, 0.24 * s, M['brass'])
    cyl(f'{n}_button', x, y, z + 0.16 * s, z + 0.22 * s, 0.02 * s, M['brass'], verts=8)
    blob(f'{n}_cap', x, y, z + 0.22 * s, 0.05 * s, 0.05 * s, 0.03 * s, M['brass'])


# ---------------------------------------------------------------- left
def lp_bin(R, n, x0, y0, x1, y1, h=0.75, cols=2, art=True):
    """Wooden bin of LPs standing in rows along y, leaning back so their sleeves face up toward the camera."""
    X, M = mats(R), R.M
    rbox(f'{n}_floor', x0, y0, 0.0, x1, y1, 0.12, M['wood'], r=0.03)
    rbox(f'{n}_front', x0, y0, 0.0, x1, y0 + 0.08, h * 0.65, M['wood'], r=0.03)
    rbox(f'{n}_back', x0, y1 - 0.08, 0.0, x1, y1, h, M['wood'], r=0.03)
    for xx in (x0, x1 - 0.08):
        rbox(f'{n}_side_{xx:.1f}', xx, y0, 0.0, xx + 0.08, y1, h, M['wood'], r=0.03)
    for k in range(4):                                             # board seams
        zz = 0.12 + k * h * 0.15
        rbox(f'{n}_seam_{k}', x0 + 0.02, y0 - 0.01, zz, x1 - 0.02, y0 + 0.01, zz + 0.012, M['wood_dark'], r=0.004)
    cw = (x1 - x0 - 0.16) / cols
    n_rec = int((y1 - y0 - 0.2) / 0.08)
    for c in range(cols):
        cx = x0 + 0.08 + (c + 0.5) * cw
        size = min(cw - 0.04, 0.8)
        for i in range(n_rec):
            yy = y0 + 0.15 + i * 0.08
            cov = X['covers'][(i * 3 + c * 5) % 10]
            rec = rbox(f'{n}_lp_{c}_{i}', -size / 2, -0.015, 0, size / 2, 0.015, size, cov, r=0.008)
            tilt = -0.38 + RNG.uniform(-0.05, 0.05)
            rec.location = (cx + RNG.uniform(-0.02, 0.02), yy - math.sin(tilt) * size / 2, 0.12 + math.cos(tilt) * size / 2)
            rec.rotation_euler = (tilt, 0, 0)
        if art:                                                    # painted sleeve on the front record
            yy = y0 + 0.15 - 0.03
            with mp.Place(f'{n}_sleeve_{c}', pivot=(cx, yy, 0.12), rot=(-0.38, 0, 0)):
                rbox(f'{n}_sleeve_{c}', cx - size / 2, yy - 0.016, 0.12, cx + size / 2, yy + 0.016, 0.12 + size,
                     X['sky'] if c % 2 == 0 else X['sunset'], r=0.008)
                blob(f'{n}_sleeve_{c}_mount', cx - 0.08, yy - 0.02, 0.12 + size * 0.35, size * 0.8, 0.012, size * 0.4, X['mount'])
                blob(f'{n}_sleeve_{c}_tree', cx + size * 0.18, yy - 0.025, 0.12 + size * 0.45, size * 0.3, 0.012, size * 0.35, X['tree'])
                rbox(f'{n}_sleeve_{c}_trunk', cx + size * 0.17, yy - 0.026, 0.12 + 0.03, cx + size * 0.2, yy - 0.02, 0.12 + size * 0.32,
                     R.M['wood_dark'], r=0.004)


def bookcase(R, n, y0, y1, depth=0.8, h=3.6, shelves=(0.15, 1.0, 1.75, 2.5, 3.25)):
    """Bookcase against the left wall (x = 0), facing +x. Returns shelf heights for dressing."""
    M = R.M
    rbox(f'{n}_back', 0.0, y0, 0.0, 0.08, y1, h, M['wood_dark'], r=0.02)
    for yy in (y0, y1 - 0.1):
        rbox(f'{n}_side_{yy:.1f}', 0.0, yy, 0.0, depth, yy + 0.1, h, M['wood'], r=0.03)
    for z in shelves:
        rbox(f'{n}_shelf_{z}', 0.05, y0 + 0.05, z - 0.07, depth, y1 - 0.05, z, M['wood'], r=0.02)
    rbox(f'{n}_top', 0.0, y0 - 0.05, h - 0.05, depth + 0.06, y1 + 0.05, h + 0.06, M['wood'], r=0.03)
    return shelves


def books_row(R, n, y0, y1, z, depth=0.7, hmin=0.45, hmax=0.62, lean_end=True):
    """Books standing on a left-wall shelf (spines face +x)."""
    X = mats(R)
    y = y0
    i = 0
    while y < y1 - 0.12:
        t = RNG.uniform(0.07, 0.13)
        hh = RNG.uniform(hmin, hmax)
        c = X['covers'][(i * 7 + len(n)) % 10]
        rbox(f'{n}_{i}', 0.12, y, z, 0.12 + depth * RNG.uniform(0.75, 0.95), y + t, z + hh, c, r=0.015)
        if i % 3 == 0:
            rbox(f'{n}_{i}_band', 0.12 + depth * 0.7, y - 0.003, z + hh * 0.75, 0.12 + depth * 0.72 + 0.03, y + t + 0.003,
                 z + hh * 0.8, R.M['brass'], r=0.004)
        y += t + 0.01
        i += 1
    if lean_end:
        b = rbox(f'{n}_lean', 0.12, -0.05, 0, 0.12 + depth * 0.85, 0.05, hmax, X['covers'][3], r=0.015)
        b.location = (0.12 + depth * 0.42, y + 0.2, z + hmax / 2 - 0.02)
        b.rotation_euler = (-0.35, 0, 0)


def camera(R, n, x, y, z, kind='slr'):
    """Film camera on a left-wall shelf, lens toward +x."""
    X = mats(R)
    if kind == 'tlr':
        rbox(n, x - 0.17, y - 0.17, z, x + 0.17, y + 0.17, z + 0.5, X['cam_body'], r=0.04)
        rbox(f'{n}_hood', x - 0.15, y - 0.15, z + 0.5, x + 0.15, y + 0.15, z + 0.58, X['chrome'], r=0.02)
        for zz in (z + 0.15, z + 0.36):
            cyl(f'{n}_lens_{zz:.2f}', x + 0.17, y, 0, 0.08, 0.08, X['chrome'], verts=16, rot=(0, math.pi / 2, 0)).location = (x + 0.21, y, zz)
            cyl(f'{n}_glass_{zz:.2f}', 0, 0, 0, 0.02, 0.055, X['lens'], verts=16, rot=(0, math.pi / 2, 0)).location = (x + 0.26, y, zz)
        return
    rbox(n, x - 0.13, y - 0.3, z, x + 0.13, y + 0.3, z + 0.3, X['cam_body'], r=0.05)
    rbox(f'{n}_top', x - 0.12, y - 0.29, z + 0.22, x + 0.12, y + 0.29, z + 0.33, X['chrome'], r=0.04)
    rbox(f'{n}_prism', x - 0.09, y - 0.09, z + 0.3, x + 0.09, y + 0.09, z + 0.42, X['chrome'], r=0.03)
    cyl(f'{n}_lens', 0, 0, 0, 0.18, 0.11, X['chrome'], verts=20, rot=(0, math.pi / 2, 0)).location = (x + 0.2, y, z + 0.15)
    cyl(f'{n}_lens_ring', 0, 0, 0, 0.06, 0.12, X['cam_body'], verts=20, rot=(0, math.pi / 2, 0)).location = (x + 0.18, y, z + 0.15)
    cyl(f'{n}_glass', 0, 0, 0, 0.02, 0.08, X['lens'], verts=20, rot=(0, math.pi / 2, 0)).location = (x + 0.3, y, z + 0.15)
    for dy in (-0.2, 0.2):
        cyl(f'{n}_dial_{dy}', x, y + dy, z + 0.33, z + 0.38, 0.05, X['chrome'], verts=12)


def cassette_box(R, n, x0, y0, x1, y1, h=0.55):
    """Open wooden box of cassettes standing on edge (labels toward +x)."""
    X, M = mats(R), R.M
    rbox(f'{n}_floor', x0, y0, 0.0, x1, y1, 0.08, M['wood'], r=0.02)
    for (a, b, c, d, hh) in ((x0, y0, x1, y0 + 0.07, h), (x0, y1 - 0.07, x1, y1, h), (x0, y0, x0 + 0.07, y1, h),
                             (x1 - 0.07, y0, x1, y1, h * 0.75)):
        rbox(f'{n}_wall_{a:.2f}_{b:.2f}', a, b, 0.0, c, d, hh, M['wood_light'], r=0.02)
    rows = int((x1 - x0 - 0.14) / 0.42)
    for r_ in range(max(1, rows)):
        xx = x0 + 0.1 + r_ * 0.42
        y = y0 + 0.1
        i = 0
        while y < y1 - 0.15:
            c = X['covers'][(i * 3 + r_) % 10]
            rbox(f'{n}_tape_{r_}_{i}', xx, y, 0.08, xx + 0.36, y + 0.07, 0.08 + h * 0.85, c, r=0.01)
            rbox(f'{n}_tape_{r_}_{i}_label', xx + 0.34, y + 0.01, 0.2, xx + 0.37, y + 0.06, 0.08 + h * 0.7, X['panel'], r=0.005)
            y += 0.085
            i += 1
