"""Pieces for the station-front mall and the station concourse: terrazzo, cream stone walls,
glass showcases, escalators, ceiling coves. Still clay — just a lighter, newer building."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402


def mats(R):
    """Adds the modern materials to R.M and returns them."""
    m = {
        'terrazzo': R.mat('terrazzo', '#efe6d6', rough=0.2, coat=0.8, bump=0.35, scale=40),
        'stone_wall': R.mat('stone_wall', '#ece2d0', rough=0.6, bump=0.25, scale=3),
        'sage_panel': R.mat('sage_panel', '#9fb8a0', rough=0.35, coat=0.6, bump=0.15),
        'glass': R.mat('case_glass', '#e4f0f0', rough=0.03, coat=1.0, bump=0.0),
        'gold': R.mat('gold_trim', '#d4b060', rough=0.25, metallic=1.0, bump=0.05),
        'steel': R.mat('steel', '#c8c8c0', rough=0.2, metallic=0.9, bump=0.05),
        'cove': R.mat('cove_glow', '#fff2d0', emit=clay.hexrgb('#ffe6b0'), emit_strength=2.4),
        'step': R.mat('escalator_step', '#5a5a5e', rough=0.4, metallic=0.4, bump=0.3),
        'pink_box': R.mat('pink_box', '#f2b8c0', rough=0.5, coat=0.3, bump=0.2),
        'cream_box': R.mat('cream_box', '#f4e8d0', rough=0.5, coat=0.3, bump=0.2),
        'cake': R.mat('cake', '#e8c098', rough=0.5, coat=0.4, bump=0.4, scale=12),
        'choco': R.mat('choco', '#6a4030', rough=0.4, coat=0.5, bump=0.3),
    }
    return m


def floor(R, mm):
    rbox('floor', -0.1, -0.1, -0.25, R.cols + 0.1, R.rows + 0.05, 0.06, mm['terrazzo'], r=0.03)
    for i in range(1, int(R.cols / 2)):
        rbox(f'floor_seam_x_{i}', i * 2 - 0.015, 0.0, 0.055, i * 2 + 0.015, R.rows, 0.065, R.M['stone'], r=0.005)


def ceiling_cove(R, mm, x0, x1, y0, y1, z):
    """A glowing recessed ceiling rim along the back and sides (no ceiling slab, so it stays a cut-away)."""
    rbox('cove_back', x0, y1 - 0.4, z, x1, y1, z + 0.25, mm['stone_wall'], r=0.05)
    rbox('cove_back_glow', x0 + 0.1, y1 - 0.45, z - 0.06, x1 - 0.1, y1 - 0.35, z, mm['cove'], r=0.02)
    for side, x in (('l', x0), ('r', x1 - 0.4)):
        rbox(f'cove_{side}', x, y0, z, x + 0.4, y1, z + 0.25, mm['stone_wall'], r=0.05)
        rbox(f'cove_{side}_glow', x + 0.05, y0 + 0.2, z - 0.06, x + 0.35, y1 - 0.2, z, mm['cove'], r=0.02)
    clay.point_light('cove_light', ((x0 + x1) / 2, y1 - 1.5, z - 0.4), 500, color=(1, 0.92, 0.75), radius=3.0)


def showcase(name, R, mm, x0, y0, x1, y1, h=1.1, base=None, goods='cake'):
    """Glass-topped showcase with a sage panel base and little goods inside."""
    rbox(f'{name}_base', x0, y0, 0.06, x1, y1, h * 0.55, base or mm['sage_panel'], r=0.06)
    rbox(f'{name}_trim', x0 - 0.03, y0 - 0.03, h * 0.55, x1 + 0.03, y1 + 0.03, h * 0.6, mm['gold'], r=0.02)
    rbox(f'{name}_glass', x0 + 0.04, y0 + 0.04, h * 0.6, x1 - 0.04, y0 + 0.08, h, mm['glass'], r=0.01)   # front pane only
    rbox(f'{name}_floor', x0 + 0.04, y0 + 0.04, h * 0.6 - 0.02, x1 - 0.04, y1 - 0.04, h * 0.6, R.M['white'], r=0.01)
    for k, (a0, b0, a1, b1) in enumerate(((x0, y0, x1, y0 + 0.06), (x0, y1 - 0.06, x1, y1), (x0, y0, x0 + 0.06, y1),
                                           (x1 - 0.06, y0, x1, y1))):
        rbox(f'{name}_rim_{k}', a0 - 0.02, b0 - 0.02, h, a1 + 0.02, b1 + 0.02, h + 0.05, mm['gold'], r=0.015)
    nx = max(1, int((x1 - x0) / 0.45))
    ny = max(1, int((y1 - y0) / 0.45))
    for i in range(nx):
        for j in range(ny):
            x = x0 + (i + 0.5) * (x1 - x0) / nx
            y = y0 + (j + 0.5) * (y1 - y0) / ny
            if goods == 'cake':
                cyl(f'{name}_g_{i}_{j}', x, y, h * 0.6, h * 0.6 + 0.18, 0.13, mm['choco'] if (i + j) % 3 == 0 else mm['cake'], verts=14)
            else:
                rbox(f'{name}_g_{i}_{j}', x - 0.15, y - 0.12, h * 0.6, x + 0.15, y + 0.12, h * 0.6 + 0.16,
                     mm['pink_box'] if (i + j) % 2 else mm['cream_box'], r=0.03)


def gift_stack(name, mm, x, y, z, n=3, w=0.5):
    for k in range(n):
        s = w * (1 - 0.15 * k)
        rbox(f'{name}_{k}', x - s / 2, y - s / 2.4, z + k * 0.22, x + s / 2, y + s / 2.4, z + k * 0.22 + 0.2,
             mm['pink_box'] if k % 2 == 0 else mm['cream_box'], r=0.03)
        rbox(f'{name}_{k}_ribbon', x - 0.03, y - s / 2.4 - 0.01, z + k * 0.22, x + 0.03, y + s / 2.4 + 0.01, z + k * 0.22 + 0.21,
             mm['gold'], r=0.01)


def wall_case(name, R, mm, x0, y0, x1, y1, h=2.6, shelves=3, goods='box'):
    """Tall glass-fronted wall case with shelves of goods."""
    long_x = (x1 - x0) >= (y1 - y0)
    if long_x:   # against the back wall: panel at y1
        rbox(f'{name}_back', x0, y1 - 0.08, 0.06, x1, y1, h, mm['stone_wall'], r=0.03)
        for x in (x0, x1 - 0.08):
            rbox(f'{name}_side_{x:.1f}', x, y0, 0.06, x + 0.08, y1, h, mm['stone_wall'], r=0.03)
    else:        # against a side wall: panel on the wall side
        wx = x1 - 0.08 if x1 > R.cols / 2 else x0
        rbox(f'{name}_back', wx, y0, 0.06, wx + 0.08, y1, h, mm['stone_wall'], r=0.03)
        for y in (y0, y1 - 0.08):
            rbox(f'{name}_side_{y:.1f}', x0, y, 0.06, x1, y + 0.08, h, mm['stone_wall'], r=0.03)
    rbox(f'{name}_base', x0 - 0.02, y0 - 0.02, 0.06, x1 + 0.02, y1 + 0.02, 0.8, mm['sage_panel'], r=0.04)
    for k in range(shelves):
        z = 0.95 + k * (h - 1.2) / shelves
        rbox(f'{name}_shelf_{k}', x0, y0, z - 0.03, x1, y1, z, mm['gold'], r=0.01)
        n = int(((x1 - x0) if long_x else (y1 - y0)) / 0.5)
        for i in range(n):
            t = (i + 0.5) / n
            x = x0 + t * (x1 - x0) if long_x else (x0 + x1) / 2
            y = (y0 + y1) / 2 if long_x else y0 + t * (y1 - y0)
            rbox(f'{name}_g_{k}_{i}', x - 0.17, y - 0.15, z, x + 0.17, y + 0.15, z + 0.3,
                 mm['pink_box'] if (i + k) % 2 else mm['cream_box'], r=0.03)
    rbox(f'{name}_top', x0 - 0.03, y0 - 0.03, h, x1 + 0.03, y1 + 0.03, h + 0.08, mm['gold'], r=0.02)


def escalator(name, R, mm, x0, x1, y0, y1, z1, up_dir=1):
    """An escalator rising from y0 (front, floor) to y1 (back, z1). Glass balustrades both sides."""
    n = 14
    for k in range(n):
        t0, t1 = k / n, (k + 1) / n
        z = z1 * t1
        rbox(f'{name}_step_{k}', x0 + 0.15, y0 + (y1 - y0) * t0, max(0.06, z - 0.25), x1 - 0.15, y0 + (y1 - y0) * t1, z + 0.06,
             mm['step'], r=0.01)
    for side, x in (('l', x0), ('r', x1 - 0.12)):
        for k in range(n):
            t0, t1 = k / n, (k + 1) / n
            rbox(f'{name}_glass_{side}_{k}', x, y0 + (y1 - y0) * t0, z1 * t0 + 0.1, x + 0.12, y0 + (y1 - y0) * t1, z1 * t1 + 1.0,
                 mm['glass'], r=0.01)
            rbox(f'{name}_rail_{side}_{k}', x - 0.02, y0 + (y1 - y0) * t0, z1 * t1 + 1.0, x + 0.14, y0 + (y1 - y0) * t1, z1 * t1 + 1.1,
                 R.M['charcoal'], r=0.02)
        rbox(f'{name}_skirt_{side}', x, y0, 0.06, x + 0.12, y0 + 0.6, 1.0, mm['steel'], r=0.04)
    rbox(f'{name}_landing', x0, y1, z1 - 0.2, x1, y1 + 1.0, z1 + 0.06, mm['stone_wall'], r=0.03)
    rbox(f'{name}_comb', x0 + 0.1, y0 - 0.5, 0.06, x1 - 0.1, y0 + 0.05, 0.1, mm['steel'], r=0.02)


def pendant(name, mm, x, y, z, R):
    cyl(f'{name}_cord', x, y, z + 0.3, z + 1.6, 0.012, R.M['charcoal'], verts=6)
    blob(f'{name}_shade', x, y, z + 0.15, 0.45, 0.45, 0.35, mm['cove'])
    clay.point_light(f'{name}_light', (x, y, z - 0.2), 60, color=(1, 0.85, 0.6), radius=0.3)


def flowers(name, R, x, y, z, pink=True, n=9, size=1.0):
    M = R.M
    cyl(f'{name}_vase', x, y, z, z + 0.45 * size, 0.18 * size, M['white'], verts=16, r_top=0.12 * size)
    for i in range(n):
        a = i * 2.39
        rr = 0.12 + 0.08 * (i % 3)
        blob(f'{name}_bloom_{i}', x + rr * math.cos(a) * size, y + rr * math.sin(a) * size * 0.6,
             z + (0.6 + 0.25 * (i % 3)) * size, 0.18 * size, 0.18 * size, 0.16 * size,
             M['pink'] if (pink and i % 3) else M['blossom_white'])
