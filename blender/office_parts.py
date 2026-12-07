"""Clay pieces for the 古いビル (office): a riveted name-plate board, a two-drawer steel filing cabinet with
boxes, a green steel door with wired frosted glass and rust, a panelled wooden desk with a letter tray,
pen cup, papers and a red rotary phone, a drooping potted plant, a steamer trunk, a slatted window blind,
a fluorescent fixture, a stair with balusters, an umbrella stand with umbrellas."""
import math
import random

import clay
from clay import blob, cyl, rbox, torus
import market_parts as mp

RNG = random.Random(31)
_X = {}


def mats(R):
    if _X.get('_scene') is R:
        return _X
    _X.clear()
    _X['_scene'] = R
    m = R.mat
    _X.update({
        'steel': m('op_steel', '#7f9a88', rough=0.45, coat=0.4, bump=0.35, scale=8),
        'steel_dk': m('op_steel_dk', '#62786a', rough=0.45, coat=0.4, bump=0.35, scale=8),
        'rust': m('op_rust', '#a8643a', rough=0.8, bump=1.0, scale=20),
        'rust_lt': m('op_rust_lt', '#c08a5a', rough=0.8, bump=1.0, scale=20),
        'plate': m('op_plate', '#ecd8b0', rough=0.5, coat=0.3, bump=0.4, scale=10),
        'cabinet': m('op_cabinet', '#a8a68a', rough=0.4, coat=0.4, metallic=0.25, bump=0.4, scale=10),
        'cabinet_dk': m('op_cabinet_dk', '#8a8a70', rough=0.4, coat=0.4, metallic=0.25, bump=0.4, scale=10),
        'chrome': m('op_chrome', '#d0ccc0', rough=0.2, metallic=1.0),
        'card': m('op_card', '#e8c890', rough=0.8, bump=0.4, scale=12),
        'card_dk': m('op_card_dk', '#c8985a', rough=0.8, bump=0.4, scale=12),
        'redbox': m('op_redbox', '#a8583a', rough=0.6, bump=0.3),
        'frost': m('op_frost', '#e6ead8', rough=0.4, emit=clay.hexrgb('#f6f0d6'), emit_strength=0.6, bump=0.9, scale=14),
        'wire': m('op_wire', '#8a9088', rough=0.4, metallic=0.6),
        'red': m('op_phone_red', '#c83a2a', rough=0.18, coat=0.9, bump=0.05),
        'dial': m('op_dial', '#f4efe6', rough=0.3, coat=0.6),
        'paper': m('op_paper', '#f6f0e0', rough=0.7, bump=0.2, sss=0.2),
        'envelope': m('op_envelope', '#e8d0a0', rough=0.7, bump=0.2),
        'memo': m('op_memo', '#f2d050', rough=0.7),
        'pot': m('op_pot', '#efe6d2', rough=0.35, coat=0.6, bump=0.5, scale=25),
        'leaf': m('op_leaf', '#7a9a3a', rough=0.4, coat=0.3, bump=0.5, scale=12, sss=0.2),
        'leaf_dry': m('op_leaf_dry', '#b0a040', rough=0.5, bump=0.5, scale=12, sss=0.2),
        'leather': m('op_leather', '#8a4a28', rough=0.6, bump=0.6, scale=14),
        'trunk': clay.wood('op_trunk', '#c07a40', '#94582a', rough=(0.35, 0.55), coat=0.3),
        'blind': m('op_blind', '#e0c088', rough=0.5, bump=0.3, scale=10),
        'tube': m('op_tube', '#fffbe8', emit=clay.hexrgb('#fff4d6'), emit_strength=3.0),
        'housing': m('op_housing', '#d8d4c4', rough=0.4, coat=0.4, metallic=0.2),
        'navy': m('op_navy', '#2e3a5a', rough=0.5, bump=0.4, scale=20, sheen=0.5),
        'beige': m('op_umbrella', '#e8d8b0', rough=0.5, bump=0.4, scale=20, sheen=0.5),
        'tread': m('op_tread', '#b8a890', rough=0.7, bump=0.6, scale=6),
        'skirting': m('op_skirting', '#6a6a62', rough=0.6, bump=0.3),
        'sky': m('op_sky', '#cfe0e0', emit=clay.hexrgb('#fbe8c8'), emit_strength=1.0),
        'field': m('op_field', '#c8c070', rough=0.9, bump=0.6, scale=8),
        'hill': m('op_hill', '#8aa868', rough=0.9, bump=0.5, scale=4),
        'tree': m('op_tree', '#5f8a3e', rough=0.6, bump=1.0, scale=14),
    })
    return _X


def name_board(R, n, x0, x1, y, z0, z1, k=3):
    X = mats(R)
    rbox(n, x0, y - 0.08, z0, x1, y, z1, X['steel_dk'], r=0.05)
    rbox(f'{n}_face', x0 + 0.06, y - 0.1, z0 + 0.06, x1 - 0.06, y - 0.07, z1 - 0.06, X['steel'], r=0.03)
    for (rx, rz) in ((x0 + 0.12, z0 + 0.12), (x1 - 0.12, z0 + 0.12), (x0 + 0.12, z1 - 0.12), (x1 - 0.12, z1 - 0.12)):
        blob(f'{n}_bolt_{rx:.1f}_{rz:.1f}', rx, y - 0.11, rz, 0.07, 0.04, 0.07, X['rust'])
    ph = (z1 - z0 - 0.3) / k
    for i in range(k):
        za = z0 + 0.15 + i * ph + 0.05
        zb = za + ph - 0.1
        rbox(f'{n}_plate_{i}', x0 + 0.25, y - 0.14, za, x1 - 0.25, y - 0.1, zb, X['plate'], r=0.05)
        for rx in (x0 + 0.38, x1 - 0.38):
            blob(f'{n}_plate_{i}_rivet_{rx:.1f}', rx, y - 0.15, (za + zb) / 2, 0.06, 0.03, 0.06, X['rust'])
        for t in range(3):
            blob(f'{n}_plate_{i}_rust_{t}', x0 + 0.6 + RNG.uniform(0, x1 - x0 - 1.2), y - 0.145, za + RNG.uniform(0.05, zb - za - 0.05),
                 RNG.uniform(0.06, 0.16), 0.01, RNG.uniform(0.03, 0.06), X['rust_lt'])


def filing_cabinet(R, n, x0, y0, x1, y1, h=1.7):
    X = mats(R)
    rbox(n, x0, y0, 0.05, x1, y1, h, X['cabinet'], r=0.05)
    rbox(f'{n}_base', x0 + 0.05, y0 + 0.05, 0.0, x1 - 0.05, y1 - 0.05, 0.1, X['cabinet_dk'], r=0.03)
    rbox(f'{n}_top', x0 - 0.03, y0 - 0.03, h - 0.06, x1 + 0.03, y1 + 0.02, h, X['cabinet_dk'], r=0.03)
    dh = (h - 0.25) / 2
    cx = (x0 + x1) / 2
    for k in range(2):
        za = 0.15 + k * dh + 0.04
        zb = za + dh - 0.08
        rbox(f'{n}_drawer_{k}', x0 + 0.08, y0 - 0.05, za, x1 - 0.08, y0 + 0.01, zb, X['cabinet'], r=0.04)
        rbox(f'{n}_label_{k}', cx - 0.22, y0 - 0.08, zb - 0.28, cx + 0.22, y0 - 0.04, zb - 0.12, X['chrome'], r=0.02)
        rbox(f'{n}_label_card_{k}', cx - 0.17, y0 - 0.09, zb - 0.25, cx + 0.17, y0 - 0.07, zb - 0.15, X['plate'], r=0.01)
        rbox(f'{n}_pull_{k}', cx - 0.25, y0 - 0.12, zb - 0.45, cx + 0.25, y0 - 0.04, zb - 0.36, X['chrome'], r=0.03)
        for t in range(2):
            blob(f'{n}_rust_{k}_{t}', x0 + 0.2 + RNG.uniform(0, x1 - x0 - 0.4), y0 - 0.06, za + RNG.uniform(0.05, dh - 0.2),
                 0.14, 0.01, 0.06, X['rust'])


def card_box(R, n, x0, y0, x1, y1, z, h, mat=None, lid=None):
    X = mats(R)
    rbox(n, x0, y0, z, x1, y1, z + h, mat or X['card'], r=0.03)
    rbox(f'{n}_lid', x0 - 0.03, y0 - 0.03, z + h - 0.1, x1 + 0.03, y1 + 0.03, z + h + 0.02, lid or X['card_dk'], r=0.03)


def steel_door(R, n, x0, x1, y, h=3.2):
    X, M = mats(R), R.M
    rbox(f'{n}_frame', x0 - 0.18, y - 0.16, 0, x1 + 0.18, y, h + 0.18, X['steel_dk'], r=0.04)
    rbox(f'{n}_leaf', x0, y - 0.22, 0.04, x1, y - 0.12, h, X['steel'], r=0.04)
    cx = (x0 + x1) / 2
    gx0, gx1, gz0, gz1 = x0 + 0.4, x1 - 0.4, h * 0.6, h - 0.35
    rbox(f'{n}_glass_frame', gx0 - 0.06, y - 0.25, gz0 - 0.06, gx1 + 0.06, y - 0.2, gz1 + 0.06, X['steel_dk'], r=0.02)
    rbox(f'{n}_glass', gx0, y - 0.26, gz0, gx1, y - 0.22, gz1, X['frost'], r=0.01)
    for i in range(1, 6):                                          # wired glass grid
        gx = gx0 + i * (gx1 - gx0) / 6
        rbox(f'{n}_wire_v_{i}', gx - 0.005, y - 0.27, gz0, gx + 0.005, y - 0.26, gz1, X['wire'], r=0.002)
    for i in range(1, 7):
        gz = gz0 + i * (gz1 - gz0) / 7
        rbox(f'{n}_wire_h_{i}', gx0, y - 0.27, gz - 0.005, gx1, y - 0.26, gz + 0.005, X['wire'], r=0.002)
    rbox(f'{n}_lockplate', x1 - 0.32, y - 0.26, 1.35, x1 - 0.18, y - 0.22, 1.7, X['chrome'], r=0.02)
    blob(f'{n}_knob', x1 - 0.25, y - 0.32, 1.5, 0.14, 0.12, 0.14, X['chrome'])
    rbox(f'{n}_kick', x0 + 0.08, y - 0.24, 0.1, x1 - 0.08, y - 0.21, 0.45, X['steel_dk'], r=0.02)
    for (hx, hz) in ((x0 + 0.05, 0.5), (x0 + 0.05, h - 0.5)):
        cyl(f'{n}_hinge_{hz:.1f}', hx, y - 0.23, hz - 0.15, hz + 0.15, 0.04, X['wire'], verts=8)
    for t in range(9):                                             # rust bloom along edges and the kick plate
        ex = RNG.choice((x0 + 0.1, x1 - 0.1, cx + RNG.uniform(-0.8, 0.8)))
        ez = RNG.uniform(0.15, h - 0.2) if t > 3 else RNG.uniform(0.1, 0.55)
        blob(f'{n}_rust_{t}', ex, y - 0.225, ez, RNG.uniform(0.12, 0.3), 0.01, RNG.uniform(0.06, 0.18),
             X['rust'] if t % 2 else X['rust_lt'])


def rotary_phone(R, n, x, y, z, s=1.0, turn=0.0):
    X = mats(R)
    with mp.Place(n, at=(x, y, z), rot=(0, 0, turn), scale=s):
        rbox(f'{n}_base', -0.36, -0.3, 0.0, 0.36, 0.3, 0.08, X['red'], r=0.04)
        body = rbox(f'{n}_body', -0.32, -0.26, -0.1, 0.32, 0.26, 0.1, X['red'], r=0.1)
        body.location, body.rotation_euler = (0, 0.02, 0.2), (-0.35, 0, 0)
        blob(f'{n}_crown', 0, 0.08, 0.3, 0.56, 0.4, 0.22, X['red'])
        dial = cyl(f'{n}_dial', 0, 0, -0.02, 0.02, 0.17, X['dial'], verts=28, rot=(math.pi / 2 - 0.55, 0, 0))
        dial.location = (0, -0.2, 0.27)
        for i in range(10):                                        # finger holes
            a = 0.6 + i * 0.5
            hx, hz = 0.12 * math.cos(a), 0.12 * math.sin(a)
            blob(f'{n}_hole_{i}', hx, -0.235 - hz * 0.55, 0.27 + hz * 0.85, 0.05, 0.02, 0.05, X['red'])
        blob(f'{n}_dial_hub', 0, -0.24, 0.27, 0.08, 0.03, 0.08, X['red'])
        for sx in (-1, 1):                                         # cradle prongs
            blob(f'{n}_prong_{sx}', sx * 0.25, 0.1, 0.43, 0.1, 0.12, 0.12, X['red'])
        hs = rbox(f'{n}_handset', -0.42, -0.07, -0.05, 0.42, 0.07, 0.05, X['red'], r=0.05)
        hs.location = (0, 0.1, 0.5)
        for sx in (-1, 1):
            blob(f'{n}_cup_{sx}', sx * 0.4, 0.1, 0.46, 0.18, 0.2, 0.12, X['red'])
        for i in range(9):                                         # coiled cord to the side
            torus(f'{n}_coil_{i}', -0.45 - i * 0.04, 0.1 - i * 0.03, 0.1 + 0.02 * math.sin(i), 0.04, 0.008, X['red'],
                  rot=(0, math.pi / 2, 0.4))


def letter_tray(R, n, x, y, z):
    X, M = mats(R), R.M
    rbox(f'{n}_base', x - 0.3, y - 0.2, z, x + 0.3, y + 0.2, z + 0.06, M['wood'], r=0.02)
    for sx in (-1, 1):
        rbox(f'{n}_side_{sx}', x + sx * 0.3 - 0.03, y - 0.2, z, x + sx * 0.3 + 0.03, y + 0.2, z + 0.4, M['wood'], r=0.015)
    rbox(f'{n}_back', x - 0.3, y + 0.17, z, x + 0.3, y + 0.2, z + 0.45, M['wood'], r=0.015)
    for i in range(5):
        e = rbox(f'{n}_env_{i}', x - 0.25, y - 0.012, z + 0.05, x + 0.25, y + 0.012, z + 0.5 - 0.03 * (i % 2),
                 X['envelope'] if i % 2 else X['card'], r=0.008)
        e.location.y = y - 0.12 + i * 0.065
        e.rotation_euler = (0.18, 0, 0)


def pen_cup(R, n, x, y, z):
    X = mats(R)
    cyl(n, x, y, z, z + 0.25, 0.1, X['pot'], verts=16)
    for i, (dx, dy, tilt, col) in enumerate(((0.03, 0.0, 0.2, X['red']), (-0.03, 0.02, -0.15, R.M['charcoal']),
                                             (0.0, -0.03, 0.05, X['memo']))):
        p = cyl(f'{n}_pen_{i}', 0, 0, -0.2, 0.2, 0.014, col, verts=6)
        p.location, p.rotation_euler = (x + dx, y + dy, z + 0.32), (0, tilt, 0)


def papers(R, n, x, y, z, k=4):
    X = mats(R)
    for i in range(k):
        p = rbox(f'{n}_{i}', -0.3, -0.21, 0, 0.3, 0.21, 0.008, X['paper'], r=0.003)
        p.location = (x + RNG.uniform(-0.1, 0.1), y + RNG.uniform(-0.08, 0.08), z + 0.005 + i * 0.009)
        p.rotation_euler = (0, 0, RNG.uniform(-0.5, 0.5))


def droop_plant(R, n, x, y, z, s=1.0):
    """Cream pot with a few big drooping leaves on long stalks (a tired dieffenbachia)."""
    X = mats(R)
    blob(f'{n}_pot', x, y, z + 0.22 * s, 0.5 * s, 0.5 * s, 0.46 * s, X['pot'])
    cyl(f'{n}_rim', x, y, z + 0.38 * s, z + 0.46 * s, 0.21 * s, X['pot'], verts=20)
    cyl(f'{n}_soil', x, y, z + 0.44 * s, z + 0.46 * s, 0.18 * s, R.M['wood_dark'], verts=16)
    for i in range(7):
        a = i * 2.2 + 0.3
        L = (0.75 + 0.15 * (i % 3)) * s
        st = cyl(f'{n}_stalk_{i}', 0, 0, 0, L, 0.018 * s, X['leaf'], verts=6)
        tilt = 0.3 + 0.1 * (i % 3)
        st.rotation_euler = (-tilt * math.sin(a), tilt * math.cos(a), 0)
        st.location = (x + math.sin(tilt) * math.cos(a) * L / 2, y + math.sin(tilt) * math.sin(a) * L / 2, z + 0.45 * s + L / 2)
        tx = x + math.sin(tilt) * math.cos(a) * L
        ty = y + math.sin(tilt) * math.sin(a) * L
        tz = z + 0.45 * s + math.cos(tilt) * L
        for t in range(3):                                         # drooping blade: three segments bending down
            ox = math.cos(a) * (0.1 + 0.12 * t) * s
            oy = math.sin(a) * (0.1 + 0.12 * t) * s
            blob(f'{n}_leaf_{i}_{t}', tx + ox * 1.3, ty + oy * 1.3, tz - (0.02 + 0.12 * t * t) * s, (0.42 - 0.08 * t) * s, 0.24 * s, 0.035 * s,
                 X['leaf'] if (i + t) % 4 else X['leaf_dry'], rot=(0.2, 0.3 + 0.45 * t, a))


def trunk(R, n, x0, y0, x1, y1, h=1.05):
    """Steamer trunk lying with its long side along y, front toward -x."""
    X = mats(R)
    rbox(f'{n}_body', x0, y0, 0.05, x1, y1, h - 0.25, X['trunk'], r=0.08)
    rbox(f'{n}_lid', x0 - 0.02, y0 - 0.02, h - 0.3, x1 + 0.02, y1 + 0.02, h, X['trunk'], r=0.12)
    for (a, b) in ((h - 0.32, h - 0.26),):
        rbox(f'{n}_seam', x0 - 0.04, y0 - 0.04, a, x1 + 0.04, y1 + 0.04, b, X['leather'], r=0.02)
    for yy in (y0 + 0.4, y1 - 0.4):                                # straps over the lid and front
        rbox(f'{n}_strap_{yy:.1f}', x0 - 0.04, yy - 0.08, 0.05, x1 + 0.04, yy + 0.08, h + 0.03, X['leather'], r=0.03)
    for zz in (0.3, h - 0.45):                                     # wooden ribs
        rbox(f'{n}_rib_{zz:.1f}', x0 - 0.03, y0 + 0.05, zz, x0 + 0.02, y1 - 0.05, zz + 0.08, R.M['wood_dark'], r=0.02)
    for (cy, cz) in ((y0, 0.05), (y1, 0.05), (y0, h), (y1, h)):     # brass corner caps
        blob(f'{n}_corner_{cy:.1f}_{cz:.1f}', x0 + 0.02, cy, cz - 0.03 if cz > 0.1 else cz + 0.05, 0.2, 0.2, 0.18, R.M['brass'])
    cy = (y0 + y1) / 2
    rbox(f'{n}_latch', x0 - 0.06, cy - 0.12, h - 0.5, x0 + 0.01, cy + 0.12, h - 0.18, R.M['brass'], r=0.03)
    blob(f'{n}_lock', x0 - 0.07, cy, h - 0.38, 0.04, 0.1, 0.1, X['rust'])
    torus(f'{n}_handle', (x0 + x1) / 2, y0 - 0.05, h - 0.45, 0.14, 0.025, X['leather'], rot=(math.pi / 2, 0, 0), arc=0.5)


def blind(R, n, x, y0, y1, z0, z1, slats=14, sgn=-1):
    """Venetian blind hanging inside a window on a side wall (slats along y, tilted)."""
    X = mats(R)
    a, b = sorted((x, x + 0.06 * sgn))
    rbox(f'{n}_head', a - 0.03, y0 - 0.05, z1 - 0.12, b + 0.03, y1 + 0.05, z1, X['blind'], r=0.02)
    for k in range(slats):
        zz = z1 - 0.18 - k * 0.075
        if zz < z0:
            break
        sl = rbox(f'{n}_slat_{k}', -0.07, -(y1 - y0) / 2, -0.006, 0.07, (y1 - y0) / 2, 0.006, X['blind'], r=0.004)
        sl.location = ((a + b) / 2, (y0 + y1) / 2, zz)
        sl.rotation_euler = (0, 0.5 * sgn, 0)
    rbox(f'{n}_bottom', a - 0.02, y0 - 0.03, z1 - 0.2 - slats * 0.075, b + 0.02, y1 + 0.03, z1 - 0.17 - slats * 0.075,
         R.M['wood'], r=0.015)
    for yy in (y0 + 0.4, y1 - 0.4):
        cyl(f'{n}_cord_{yy:.1f}', (a + b) / 2, yy, z1 - 0.2 - slats * 0.075, z1, 0.006, X['plate'], verts=4)


def fluorescent(R, n, x0, x1, y, z, hang=0.4):
    X = mats(R)
    for xx in (x0 + 0.3, x1 - 0.3):
        cyl(f'{n}_rod_{xx:.1f}', xx, y, z + 0.15, z + 0.15 + hang, 0.015, X['wire'], verts=6)
    rbox(f'{n}_housing', x0, y - 0.18, z + 0.08, x1, y + 0.18, z + 0.2, X['housing'], r=0.04)
    for sx in (x0, x1 - 0.12):
        rbox(f'{n}_cap_{sx:.1f}', sx, y - 0.14, z - 0.05, sx + 0.12, y + 0.14, z + 0.1, X['housing'], r=0.02)
    tb = cyl(f'{n}_tube', 0, 0, -(x1 - x0) / 2 + 0.12, (x1 - x0) / 2 - 0.12, 0.065, X['tube'], verts=14, rot=(0, math.pi / 2, 0))
    tb.location = ((x0 + x1) / 2, y, z + 0.02)
    clay.point_light(f'{n}_light', ((x0 + x1) / 2, y - 0.6, z - 0.3), 240, color=(1, 0.96, 0.85), radius=1.2)


def umbrella(R, n, x, y, z, length=1.35, mat=None, hook=True, tilt=(0, 0)):
    X = mats(R)
    with mp.Place(n, pivot=(x, y, z), rot=(tilt[0], tilt[1], 0)):
        cyl(f'{n}_tip', x, y, z, z + 0.15, 0.012, X['wire'], verts=6)
        cyl(f'{n}_canopy', x, y, z + 0.12, z + length * 0.7, 0.03, mat or X['navy'], verts=8, r_top=0.09)
        blob(f'{n}_fold', x, y, z + length * 0.55, 0.19, 0.19, length * 0.35, mat or X['navy'])
        cyl(f'{n}_shaft', x, y, z + length * 0.7, z + length * 0.9, 0.014, X['wire'], verts=6)
        if hook:
            torus(f'{n}_hook', x + 0.07, y, z + length * 0.9, 0.07, 0.022, R.M['wood_dark'], rot=(math.pi / 2, 0, 0), arc=0.5).rotation_euler = (
                -math.pi / 2, 0, 0)
        else:
            cyl(f'{n}_handle', x, y, z + length * 0.9, z + length, 0.03, R.M['wood_light'], verts=10)


def umbrella_stand(R, n, x, y, r=0.26, h=0.8):
    X = mats(R)
    cyl(n, x, y, 0, h, r, X['steel_dk'], verts=24)
    for zz in (0.08, h * 0.5, h - 0.06):
        torus(f'{n}_ring_{zz:.2f}', x, y, zz, r + 0.01, 0.02, X['rust'], rot=(0, 0, 0))
    cyl(f'{n}_inside', x, y, h - 0.05, h + 0.001, r - 0.03, R.M['charcoal'], verts=24)
    for t in range(5):
        a = RNG.uniform(-2.4, -0.6)
        blob(f'{n}_rust_{t}', x + r * math.cos(a), y + r * math.sin(a), RNG.uniform(0.15, h - 0.15), 0.12, 0.12, 0.1, X['rust_lt'])
    umbrella(R, f'{n}_umb_a', x - 0.06, y, 0.05, length=1.45, mat=X['navy'], hook=True, tilt=(0.05, -0.12))
    umbrella(R, f'{n}_umb_b', x + 0.08, y + 0.04, 0.05, length=1.4, mat=X['beige'], hook=True, tilt=(-0.04, 0.16))
