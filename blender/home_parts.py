"""Clay pieces for 主人公の自宅 (home): sage timber framing, opened glazed casements, the rice-field view,
a panelled wardrobe, a wicker basket, hanging dried persimmons, a quilted futon, a low sliding-door
cabinet, a painted table lamp, a framed landscape, a writing desk and a Windsor chair, zori sandals."""
import math
import random

import clay
from clay import blob, cyl, rbox, torus
import market_parts as mp

RNG = random.Random(41)
_X = {}


def mats(R):
    if _X.get('_scene') is R:
        return _X
    _X.clear()
    _X['_scene'] = R
    m = R.mat
    _X.update({
        'timber': clay.wood('hp_timber', '#86967e', '#6c7c66', rough=(0.4, 0.6), coat=0.2, bump=0.4),
        'sage': m('hp_sage', '#88a080', rough=0.4, coat=0.4, bump=0.5, scale=8),
        'sage_dk': m('hp_sage_dk', '#6e8668', rough=0.4, coat=0.4, bump=0.5, scale=8),
        'futon': m('hp_futon', '#6f8f94', rough=0.95, bump=0.8, scale=30, sss=0.2, sheen=0.5),
        'futon_dk': m('hp_futon_dk', '#5a7a80', rough=0.95, bump=0.8, scale=30, sss=0.2),
        'sheet': m('hp_sheet', '#efe6d4', rough=0.95, bump=0.6, scale=30, sss=0.3),
        'kaki': m('hp_kaki', '#e8742a', rough=0.3, coat=0.6, bump=0.3, scale=14, sss=0.2),
        'calyx': m('hp_calyx', '#4a5a2a', rough=0.6),
        'string': m('hp_string', '#b89a6a', rough=0.8),
        'wicker': m('hp_wicker', '#c89a5a', rough=0.8, bump=1.2, scale=50),
        'cab': clay.wood('hp_cab', '#b8643a', '#8e4626', rough=(0.25, 0.4), coat=0.5),
        'pull': m('hp_pull', '#4a2a1a', rough=0.5),
        'vase_blue': m('hp_vase_blue', '#4f6a8a', rough=0.2, coat=0.9, bump=0.2),
        'book_g': m('hp_book_green', '#6a8a5a', rough=0.5, bump=0.2),
        'book_c': m('hp_book_cream', '#ece0c0', rough=0.6),
        'ceramic': m('hp_ceramic', '#f2ece0', rough=0.2, coat=0.9, bump=0.15),
        'paint_g': m('hp_paint_green', '#5a8a6a', rough=0.3, coat=0.6),
        'shade': m('hp_shade', '#f8e8c4', emit=clay.hexrgb('#ffcc80'), emit_strength=1.8, sss=0.5, bump=0.3, scale=20),
        'navy': m('hp_navy', '#34406a', rough=0.5, coat=0.3, bump=0.2),
        'cushion': m('hp_cushion', '#6a7f8c', rough=0.9, bump=0.6, scale=30, sheen=0.4),
        'zori': m('hp_zori', '#a8683a', rough=0.7, bump=0.6, scale=20),
        'strap': m('hp_strap', '#4a3020', rough=0.5),
        'step': m('hp_step', '#a89a8a', rough=0.6, bump=0.8, scale=5),
        # view
        'rice': m('hp_rice', '#d8cc4a', rough=0.8, bump=1.0, scale=30, sss=0.2),
        'rice_dk': m('hp_rice_dk', '#a8b040', rough=0.8, bump=1.0, scale=30),
        'mount': m('hp_mount', '#7a8f72', rough=0.9, bump=0.4, scale=4),
        'mount_far': m('hp_mount_far', '#9aaab0', rough=0.9, bump=0.3, scale=4),
        'sky': m('hp_sky', '#a8c8e0', emit=clay.hexrgb('#cfe2f0'), emit_strength=1.0),
        'cloud': m('hp_cloud', '#fbf4e8', emit=clay.hexrgb('#fff4e0'), emit_strength=0.8),
        'leaf': m('hp_leaf', '#8aae4a', rough=0.5, bump=0.4, scale=12, sss=0.3),
        'tree': m('hp_tree', '#5f8a3e', rough=0.6, bump=1.0, scale=14),
        'farm_wall': m('hp_farm_wall', '#e8dcc0', rough=0.9, bump=0.4),
        'farm_roof': m('hp_farm_roof', '#5e5a60', rough=0.5, coat=0.2, bump=0.4, scale=6),
        'farm_wood': m('hp_farm_wood', '#6a4a32', rough=0.7),
    })
    return _X


def casement(R, n, hinge_x, y, z0, z1, w, swing, cols=2, rows=4):
    """Glazed wooden casement hinged at hinge_x, opened into the room by `swing` radians.
    Builds toward +x when swing sign is negative (left sash), toward -x otherwise."""
    M = R.M
    d = 1 if swing < 0 else -1
    with mp.Place(n, pivot=(hinge_x, y, 0), rot=(0, 0, swing)):
        a, b = sorted((hinge_x, hinge_x + d * w))
        for (p, q, r_, s_) in ((a, a + 0.09, z0, z1), (b - 0.09, b, z0, z1), (a, b, z0, z0 + 0.1), (a, b, z1 - 0.1, z1)):
            rbox(f'{n}_frame_{p:.2f}_{r_:.2f}', p, y - 0.05, r_, q, y + 0.05, s_, M['wood'], r=0.02)
        for i in range(1, cols):
            xx = a + i * (b - a) / cols
            rbox(f'{n}_mv_{i}', xx - 0.025, y - 0.035, z0 + 0.1, xx + 0.025, y + 0.035, z1 - 0.1, M['wood'], r=0.01)
        for i in range(1, rows):
            zz = z0 + i * (z1 - z0) / rows
            rbox(f'{n}_mh_{i}', a + 0.09, y - 0.035, zz - 0.025, b - 0.09, y + 0.035, zz + 0.025, M['wood'], r=0.01)
        g = rbox(f'{n}_glass', a + 0.08, y - 0.01, z0 + 0.09, b - 0.08, y + 0.01, z1 - 0.09, clay.glass(), r=0.004)
        g.visible_shadow = False
        blob(f'{n}_latch', b - 0.05 if d > 0 else a + 0.05, y - 0.07, (z0 + z1) / 2, 0.05, 0.05, 0.1, M['brass'])


def field_view(R, x0, x1, D, z_sill):
    """Rice fields, farmhouses, trees, layered mountains and clouds framed by the back window."""
    X = mats(R)
    fz = z_sill - 0.3                                              # raised field: the camera looks down through the window
    W0, W1 = x0 - 2.5, x1 + 2.5
    rbox('view_field', W0, D + 0.3, 0, W1, D + 4.6, fz, X['rice'], r=0.05)
    for i in range(14):                                            # furrows of ripening rice
        yy = D + 0.6 + i * 0.28
        rbox(f'view_furrow_{i}', W0, yy, fz - 0.02, W1, yy + 0.06, fz + 0.04, X['rice_dk'], r=0.02)
    for i in range(30):
        blob(f'view_tuft_{i}', W0 + 0.3 + RNG.uniform(0, W1 - W0 - 0.6), D + 0.5 + RNG.uniform(0, 1.6), fz + 0.06, 0.28, 0.2, 0.18,
             X['rice'] if i % 3 else X['rice_dk'])
    # farmhouses
    for i, (hx, hw, hy) in enumerate(((x0 + 1.1, 1.5, D + 3.0), (x0 + 3.0, 1.1, D + 3.4))):
        rbox(f'view_farm_{i}', hx - hw / 2, hy - 0.35, fz, hx + hw / 2, hy + 0.35, fz + 0.5, X['farm_wall'], r=0.03)
        for k in range(4):
            px = hx - hw / 2 + 0.05 + k * (hw - 0.1) / 3
            rbox(f'view_farm_{i}_post_{k}', px - 0.03, hy - 0.37, fz, px + 0.03, hy - 0.34, fz + 0.5, X['farm_wood'], r=0.01)
        for s in (-1, 1):
            rf = rbox(f'view_farm_{i}_roof_{s}', -hw / 2 - 0.15, -0.28, -0.04, hw / 2 + 0.15, 0.28, 0.04, X['farm_roof'], r=0.03)
            rf.location, rf.rotation_euler = (hx, hy + s * 0.22, fz + 0.62), (s * 0.55, 0, 0)
    for i in range(7):                                             # tree clumps along the field edge
        tx = W0 + 0.8 + i * (W1 - W0 - 1.6) / 6 + RNG.uniform(-0.3, 0.3)
        blob(f'view_tree_{i}', tx, D + 3.9, fz + 0.35, 0.9, 0.6, 0.8, X['tree'])
    # mountains and sky on a backdrop
    rbox('view_sky', W0, D + 4.9, 0, W1, D + 5.0, 3.6, X['sky'], r=0.02)
    for i, (mx, w, h) in enumerate(((x0 + 0.5, 3.2, 1.0), (x0 + 3.4, 3.4, 1.5), (x1 + 0.8, 3.0, 0.9))):
        blob(f'view_mount_far_{i}', mx + 0.6, D + 4.8, fz + 0.2, w * 1.1, 0.2, h * 2.4, X['mount_far'])
        blob(f'view_mount_{i}', mx, D + 4.6, fz + 0.1, w, 0.25, h * 1.9, X['mount'])
    for i, (cx, cz, w) in enumerate(((x0 + 2.8, 3.0, 1.2), (x0 + 0.6, 3.3, 0.8), (x1 - 0.4, 2.8, 1.0))):
        for k in range(3):
            blob(f'view_cloud_{i}_{k}', cx + (k - 1) * w * 0.35, D + 4.85, cz + 0.08 * (k % 2), w * 0.6, 0.06, w * 0.35, X['cloud'])
    # a leafy branch reaching in at the left of the frame
    for i in range(18):
        a = i * 0.5
        blob(f'view_branch_leaf_{i}', x0 + 0.2 + 0.6 * math.sin(a * 0.7) + i * 0.03, D + 0.6, z_sill + 0.6 + i * 0.12,
             0.32, 0.08, 0.2, X['leaf'], rot=(0.3, 0.6 * math.sin(a), a))
    clay.area_light('view_day', ((x0 + x1) / 2, D + 2.5, 6.0), (math.radians(-15), 0, 0), x1 - x0 + 4, 700, color=(1, 0.95, 0.85))


def wardrobe(R, n, x0, y0, x1, y1, h=3.0):
    X, M = mats(R), R.M
    sg, sd = X['sage'], X['sage_dk']
    rbox(f'{n}_plinth', x0 + 0.05, y0 + 0.05, 0.0, x1 - 0.05, y1, 0.2, sd, r=0.03)
    rbox(f'{n}_body', x0, y0, 0.15, x1, y1, h - 0.1, sg, r=0.06)
    rbox(f'{n}_crown', x0 - 0.08, y0 - 0.08, h - 0.15, x1 + 0.08, y1 + 0.02, h, sg, r=0.04)
    cx = (x0 + x1) / 2
    for k, (a, b) in enumerate(((x0 + 0.1, cx - 0.03), (cx + 0.03, x1 - 0.1))):
        rbox(f'{n}_door_{k}', a, y0 - 0.05, 1.15, b, y0, h - 0.25, sg, r=0.03)
        rbox(f'{n}_door_panel_{k}', a + 0.16, y0 - 0.07, 1.32, b - 0.16, y0 - 0.04, h - 0.42, sd, r=0.04)
        rbox(f'{n}_door_inset_{k}', a + 0.24, y0 - 0.08, 1.4, b - 0.24, y0 - 0.06, h - 0.5, sg, r=0.04)
        blob(f'{n}_knob_{k}', b - 0.12 if k == 0 else a + 0.12, y0 - 0.11, 1.95, 0.11, 0.08, 0.11, M['brass'])
        rbox(f'{n}_drawer_{k}', a, y0 - 0.05, 0.3, b, y0, 1.02, sg, r=0.03)
        rbox(f'{n}_drawer_panel_{k}', a + 0.1, y0 - 0.07, 0.4, b - 0.1, y0 - 0.04, 0.92, sd, r=0.03)
        blob(f'{n}_dknob_{k}', (a + b) / 2, y0 - 0.1, 0.66, 0.1, 0.08, 0.1, M['brass'])
    rbox(f'{n}_rail', x0 + 0.05, y0 - 0.06, 1.03, x1 - 0.05, y0, 1.14, sd, r=0.02)


def wicker_basket(R, n, x, y, z, w=0.8, d=0.55, h=0.35):
    X = mats(R)
    b = cyl(f'{n}_body', x, y, z, z + h, w / 2, X['wicker'], verts=32, r_top=w / 2 * 1.08)
    b.scale = (1, d / w, 1)
    for k in range(4):
        band = torus(f'{n}_band_{k}', x, y, z + h * (0.2 + 0.22 * k), w / 2 * (1 + 0.08 * (0.2 + 0.22 * k)) + 0.01, 0.025, X['wicker'],
                     rot=(0, 0, 0))
        band.scale = (1, d / w, 1)
    rim = torus(f'{n}_rim', x, y, z + h, w / 2 * 1.08, 0.04, X['wicker'], rot=(0, 0, 0))
    rim.scale = (1, d / w, 1)
    hd = torus(f'{n}_handle', x, y, z + h, w / 2 * 0.9, 0.03, X['wicker'], rot=(math.pi / 2, 0, 0), arc=0.5)
    hd.rotation_euler = (-math.pi / 2, 0, 0)


def persimmons(R, n, x, y, ztop, k=7):
    """Dried persimmons tied along a hanging string on the left wall."""
    X = mats(R)
    cyl(f'{n}_string', x, y, ztop - 0.2 - k * 0.2, ztop, 0.01, X['string'], verts=6)
    blob(f'{n}_hook', x - 0.04, y, ztop + 0.02, 0.06, 0.06, 0.06, R.M['wood_dark'])
    for i in range(k):
        side = 1 if i % 2 else -1
        zz = ztop - 0.25 - i * 0.2
        px, py = x + 0.12, y + side * 0.1
        blob(f'{n}_{i}', px, py, zz, 0.2, 0.2, 0.22, X['kaki'])
        blob(f'{n}_{i}_calyx', px, py, zz + 0.1, 0.12, 0.12, 0.04, X['calyx'])
        cyl(f'{n}_{i}_tie', 0, 0, -0.06, 0.06, 0.008, X['string'], verts=4, rot=(side * 1.0, 0, 0)).location = (x + 0.06, y + side * 0.05, zz + 0.12)


def futon(R, n, x0, y0, x1, y1):
    """Shikibuton with a quilted blue kakebuton and a white pillow at the back (+y) end."""
    X = mats(R)
    rbox(f'{n}_mattress', x0, y0, 0.1, x1, y1, 0.36, X['sheet'], r=0.12)
    rbox(f'{n}_mattress2', x0 + 0.04, y0 + 0.04, 0.33, x1 - 0.04, y1 - 0.04, 0.48, X['sheet'], r=0.07)
    qy1 = y1 - 0.85
    rbox(f'{n}_quilt', x0 - 0.04, y0 - 0.04, 0.4, x1 + 0.04, qy1, 0.72, X['futon'], r=0.16)
    rbox(f'{n}_quilt_fold', x0 - 0.02, qy1 - 0.45, 0.6, x1 + 0.02, qy1 + 0.04, 0.78, X['futon'], r=0.12)
    for i in range(1, 4):                                          # quilting stitches
        yy = y0 + i * (qy1 - y0 - 0.45) / 4
        rbox(f'{n}_stitch_y_{i}', x0 + 0.08, yy - 0.012, 0.715, x1 - 0.08, yy + 0.012, 0.73, X['futon_dk'], r=0.006)
    for i in range(1, 3):
        xx = x0 + i * (x1 - x0) / 3
        rbox(f'{n}_stitch_x_{i}', xx - 0.012, y0 + 0.1, 0.715, xx + 0.012, qy1 - 0.1, 0.73, X['futon_dk'], r=0.006)
    blob(f'{n}_pillow', (x0 + x1) / 2, y1 - 0.42, 0.6, x1 - x0 - 0.3, 0.6, 0.3, X['sheet'])


def low_cabinet(R, n, x0, y0, x1, y1, h=1.3):
    X, M = mats(R), R.M
    rbox(f'{n}_body', x0, y0, 0.12, x1, y1, h - 0.08, X['cab'], r=0.04)
    rbox(f'{n}_top', x0 - 0.06, y0 - 0.06, h - 0.1, x1 + 0.06, y1 + 0.02, h, X['cab'], r=0.03)
    rbox(f'{n}_base', x0 + 0.05, y0 + 0.02, 0.0, x1 - 0.05, y1, 0.14, M['wood_dark'], r=0.02)
    cx = (x0 + x1) / 2
    for k, (a, b) in enumerate(((x0 + 0.1, cx + 0.02), (cx - 0.02, x1 - 0.1))):
        dy = 0.0 if k == 0 else 0.03
        rbox(f'{n}_door_{k}', a, y0 - 0.05 + dy, 0.25, b, y0 + dy, h - 0.22, X['cab'], r=0.025)
        px = b - 0.25 if k == 0 else a + 0.25
        cyl(f'{n}_pull_{k}', px, y0 - 0.04 + dy, -0.02, 0.02, 0.07, X['pull'], verts=16, rot=(math.pi / 2, 0, 0)).location = (
            px, y0 - 0.055 + dy, (0.25 + h - 0.22) / 2)
    rbox(f'{n}_rail', x0 + 0.08, y0 - 0.06, h - 0.22, x1 - 0.08, y0 - 0.01, h - 0.16, M['wood_dark'], r=0.01)


def table_lamp(R, n, x, y, z, s=1.0):
    X = mats(R)
    blob(f'{n}_base', x, y, z + 0.28 * s, 0.5 * s, 0.5 * s, 0.56 * s, X['ceramic'])
    cyl(f'{n}_foot', x, y, z, z + 0.06 * s, 0.17 * s, X['ceramic'], verts=20)
    for i in range(8):                                             # painted leaves on the belly
        a = -math.pi / 2 + (i - 3.5) * 0.35
        blob(f'{n}_paint_{i}', x + 0.245 * s * math.cos(a), y + 0.245 * s * math.sin(a), z + (0.22 + 0.12 * (i % 2)) * s,
             0.08 * s, 0.03 * s, 0.12 * s, X['paint_g'], rot=(0, 0.5 * (1 if i % 2 else -1), a + math.pi / 2))
    cyl(f'{n}_neck', x, y, z + 0.52 * s, z + 0.66 * s, 0.05 * s, X['ceramic'], verts=12)
    cyl(f'{n}_shade', x, y, z + 0.6 * s, z + 1.02 * s, 0.38 * s, X['shade'], verts=28, r_top=0.24 * s)
    clay.point_light(f'{n}_light', (x, y - 0.3, z + 0.8 * s), 80, color=(1, 0.72, 0.42), radius=0.3)
    R.glow(x, y, z + 0.8 * s)


def bud_vase(R, n, x, y, z, s=1.0):
    X, M = mats(R), R.M
    blob(f'{n}_body', x, y, z + 0.18 * s, 0.34 * s, 0.34 * s, 0.38 * s, X['vase_blue'])
    cyl(f'{n}_neck', x, y, z + 0.32 * s, z + 0.44 * s, 0.07 * s, X['vase_blue'], verts=14, r_top=0.09 * s)
    for i in range(13):
        a = i * 2.39
        rr = (0.05 + 0.1 * ((i * 0.618) % 1)) * s
        h = (0.5 + 0.3 * ((i * 0.37) % 1)) * s
        bx, by = x + rr * 1.6 * math.cos(a), y + rr * math.sin(a)
        st = cyl(f'{n}_stem_{i}', 0, 0, -h / 2, h / 2, 0.007 * s, X['leaf'], verts=4)
        st.location = ((x + bx) / 2, (y + by) / 2, z + 0.42 * s + h / 2)
        st.rotation_euler = (-(by - y) / h, (bx - x) / h, 0)
        for t in range(3):
            blob(f'{n}_bloom_{i}_{t}', bx + 0.04 * s * math.cos(t * 2.1), by, z + 0.42 * s + h + 0.03 * s * math.sin(t * 2.1),
                 0.07 * s, 0.07 * s, 0.05 * s, M['blossom_white'])


def picture(R, n, x0, x1, y, z0, z1):
    X, M = mats(R), R.M
    rbox(f'{n}_frame', x0, y - 0.08, z0, x1, y, z1, M['wood'], r=0.03)
    rbox(f'{n}_mat', x0 + 0.1, y - 0.1, z0 + 0.1, x1 - 0.1, y - 0.07, z1 - 0.1, X['sky'], r=0.01)
    w, h = x1 - x0 - 0.2, z1 - z0 - 0.2
    cx = (x0 + x1) / 2
    blob(f'{n}_mount', cx + 0.15 * w, y - 0.1, z0 + 0.1 + h * 0.45, w * 0.7, 0.01, h * 0.7, X['mount'])
    rbox(f'{n}_field', x0 + 0.1, y - 0.11, z0 + 0.1, x1 - 0.1, y - 0.095, z0 + 0.1 + h * 0.42, X['rice'], r=0.01)
    for i in range(3):
        rbox(f'{n}_furrow_{i}', x0 + 0.12, y - 0.115, z0 + 0.15 + i * h * 0.12, x1 - 0.12, y - 0.105, z0 + 0.17 + i * h * 0.12,
             X['rice_dk'], r=0.004)
    rbox(f'{n}_house', cx - 0.45 * w / 2, y - 0.12, z0 + 0.1 + h * 0.4, cx - 0.2 * w / 2, y - 0.105, z0 + 0.1 + h * 0.55,
         X['farm_wall'], r=0.005)
    blob(f'{n}_roof', cx - 0.325 * w / 2, y - 0.12, z0 + 0.1 + h * 0.58, w * 0.18, 0.01, h * 0.1, X['farm_roof'])
    for i in range(3):
        blob(f'{n}_tree_{i}', x0 + 0.3 + i * 0.25, y - 0.115, z0 + 0.1 + h * 0.48, 0.2, 0.01, 0.18, X['tree'])


def writing_desk(R, n, x0, y0, x1, y1, h=1.17):
    """Small desk against the right wall; the drawer and the sitter face -x."""
    M = R.M
    rbox(f'{n}_top', x0 - 0.05, y0 - 0.05, h - 0.1, x1, y1 + 0.05, h, M['wood'], r=0.04)
    rbox(f'{n}_apron', x0 + 0.05, y0 + 0.08, h - 0.32, x1 - 0.05, y1 - 0.08, h - 0.1, M['wood'], r=0.03)
    rbox(f'{n}_drawer', x0 + 0.02, y0 + 0.5, h - 0.3, x0 + 0.06, y1 - 0.5, h - 0.12, M['wood_light'], r=0.015)
    blob(f'{n}_knob', x0 - 0.01, (y0 + y1) / 2, h - 0.21, 0.05, 0.06, 0.05, M['brass'])
    for x in (x0 + 0.12, x1 - 0.12):
        for y in (y0 + 0.12, y1 - 0.12):
            cyl(f'{n}_leg_{x:.1f}_{y:.1f}', x, y, 0.1, h - 0.1, 0.06, M['wood'], verts=10, r_top=0.07)
    for y in (y0 + 0.12, y1 - 0.12):
        rbox(f'{n}_stretch_{y:.1f}', x0 + 0.12, y - 0.025, 0.35, x1 - 0.12, y + 0.025, 0.42, M['wood'], r=0.015)
    rbox(f'{n}_stretch_long', x1 - 0.15, y0 + 0.12, 0.35, x1 - 0.09, y1 - 0.12, 0.42, M['wood'], r=0.015)


def windsor_chair(R, n, x, y, turn=0.0, s=1.0):
    """Windsor chair built facing -y (back at +y) then turned."""
    X, M = mats(R), R.M
    with mp.Place(n, at=(x, y, 0), rot=(0, 0, turn), scale=s):
        rbox(f'{n}_seat', -0.36, -0.34, 0.62, 0.36, 0.34, 0.72, M['wood_light'], r=0.08)
        rbox(f'{n}_cushion', -0.31, -0.3, 0.72, 0.31, 0.26, 0.8, X['cushion'], r=0.07)
        for (lx, ly) in ((-0.27, -0.25), (0.27, -0.25), (-0.27, 0.25), (0.27, 0.25)):
            leg = cyl(f'{n}_leg_{lx}_{ly}', 0, 0, -0.31, 0.31, 0.035, M['wood_light'], verts=8, r_top=0.03)
            leg.location, leg.rotation_euler = (lx * 1.08, ly * 1.08, 0.32), (-ly * 0.25, lx * 0.25, 0)
        for ly in (-0.25, 0.25):
            rbox(f'{n}_stretch_{ly}', -0.3, ly - 0.02, 0.27, 0.3, ly + 0.02, 0.32, M['wood_light'], r=0.015)
        bow = torus(f'{n}_bow', 0, 0.3, 1.18, 0.33, 0.035, M['wood_light'], rot=(math.pi / 2, 0, 0), arc=0.5)
        bow.rotation_euler = (-math.pi / 2 + 0.15, 0, 0)
        for i in range(5):                                         # spindles
            sx = -0.24 + i * 0.12
            top = 1.18 + 0.33 * math.sqrt(max(0, 1 - (sx / 0.33) ** 2)) - 0.05
            sp = cyl(f'{n}_spindle_{i}', sx, 0.3, 0.72, top, 0.018, M['wood_light'], verts=6)
            sp.rotation_euler = (-0.15, 0, 0)
        for sx in (-1, 1):
            cyl(f'{n}_post_{sx}', sx * 0.31, 0.3, 0.72, 1.2, 0.028, M['wood_light'], verts=8).rotation_euler = (-0.15, 0, 0)


def zori(R, n, x, y, z, turn=0.0):
    X = mats(R)
    with mp.Place(n, at=(x, y, z), rot=(0, 0, turn)):
        rbox(f'{n}_sole', -0.13, -0.27, 0, 0.13, 0.27, 0.07, X['zori'], r=0.06)
        rbox(f'{n}_insole', -0.11, -0.25, 0.05, 0.11, 0.25, 0.08, X['wicker'], r=0.05)
        blob(f'{n}_knot', 0, -0.13, 0.1, 0.05, 0.05, 0.04, X['strap'])
        for s in (-1, 1):
            st = cyl(f'{n}_strap_{s}', 0, 0, -0.12, 0.12, 0.022, X['strap'], verts=8)
            st.location, st.rotation_euler = (s * 0.06, -0.04, 0.12), (math.pi / 2 - 0.3, 0, s * 0.55)
