"""パチンコ店 (pachinko) — clay diorama. A hushed room of old pachinko machines kept as a lamp exhibit.

Rows of cream-and-sage machines (round dial windows full of brass pins, a purple flower in the middle,
chrome trays, a crown of glowing bulbs) stand on wooden counters along the back and both side walls,
with red-cushioned chrome stools in front. Back: a roll shutter over a plank door, the tall violet
exhibit machine with glowing light columns and a fan-glass arch, a cork board with notices, a plank
cabinet with a round-leaf plant. A scalloped purple/cream flag valance and two purple paper lanterns
hang above; wooden lantern sconces on the walls, a slatted transom high on the left.

Run:  blender --background --python blender/pachinko.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402
from modern import Group, disc  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('pachinko', 'パチンコ店', '', cols=14, rows=13)
M, P, C, D = R.M, R.P, R.cols, R.rows
GL = clay.glass()
cream = R.mat('machine_cream', '#efe2c2', rough=0.3, coat=0.7, bump=0.15)
sage = R.mat('machine_sage', '#9fb49a', rough=0.3, coat=0.7, bump=0.15)
sage_dk = R.mat('machine_sage_dark', '#7f9a84', rough=0.3, coat=0.7, bump=0.15)
dial = R.mat('dial_face', '#f0c49a', rough=0.35, coat=0.8, bump=0.3, scale=20)
dial_in = R.mat('dial_inner', '#e8b08a', rough=0.35, coat=0.8, bump=0.3, scale=20)
violet = R.mat('violet', '#8a78c4', rough=0.3, coat=0.6, bump=0.15)
navy = R.mat('navy', '#3e4a8a', rough=0.3, coat=0.7, bump=0.15)
lilac = R.mat('lilac', '#b8a0e0', rough=0.4, coat=0.5, bump=0.2)
bulb_p = R.mat('bulb_violet', '#d0b8ff', emit=clay.hexrgb('#a888ff'), emit_strength=3.4)
bulb_a = R.mat('bulb_amber', '#ffe090', emit=clay.hexrgb('#ffbe50'), emit_strength=3.4)
column = R.mat('light_column', '#f8d8f0', emit=clay.hexrgb('#e8b0ff'), emit_strength=2.6, sss=0.4)
column_a = R.mat('light_column_amber', '#ffe8b0', emit=clay.hexrgb('#ffc070'), emit_strength=2.6, sss=0.4)
fan_glass = R.mat('fan_glass', '#a8a0e8', emit=clay.hexrgb('#9088e0'), emit_strength=0.9, rough=0.2, coat=0.8)
cushion = R.mat('stool_cushion', '#9e4a58', rough=0.45, coat=0.5, bump=0.5, scale=30)
chrome = R.mat('chrome', '#d8d6cc', rough=0.15, metallic=1.0, bump=0.05)
pin = R.mat('pin_brass', '#d8b060', rough=0.25, metallic=1.0, bump=0.02)
ball_r = R.mat('ball_red', '#c84040', rough=0.25, coat=0.8, bump=0.05)
knob = R.mat('knob_cream', '#f2d8a8', rough=0.3, coat=0.7, bump=0.1)
lantern_p = R.mat('lantern_violet', '#c8b0f0', emit=clay.hexrgb('#a080f0'), emit_strength=1.3, sss=0.4)
cork = R.mat('cork', '#c08a58', rough=0.9, bump=0.9, scale=30)
shutter = R.mat('shutter', '#b8b0a0', rough=0.5, metallic=0.3, bump=0.3)
shutter_dk = R.mat('shutter_dark', '#8a8478', rough=0.5, metallic=0.3, bump=0.3)
wall_pl = R.mat('pachi_plaster', '#e8bf98', rough=0.95, bump=0.5, scale=3.5, spec=0.15)
flag_c = R.mat('flag_cream', '#f4dcc0', rough=0.9, bump=0.3, scale=14, sheen=0.6, sss=0.2)
flag_p = R.mat('flag_purple', '#8f74b8', rough=0.9, bump=0.3, scale=14, sheen=0.6, sss=0.1)
pinkflower = R.mat('flag_flower_pink', '#e8a8b8', rough=0.8, bump=0.2)
creamflower = R.mat('flag_flower_cream', '#f8e8d0', rough=0.8, bump=0.2)
pot = R.mat('pilea_pot', '#c89068', rough=0.6, coat=0.3, bump=0.4)
pilea = R.mat('pilea_leaf', '#7aa040', rough=0.35, coat=0.5, bump=0.2, sss=0.2)
paper = R.mat('notice_paper', '#f4e6c8', rough=0.9, bump=0.2)
floor_a = R.mat('pfloor_a', '#e2b07c', rough=0.22, coat=0.7, bump=0.25)
floor_b = R.mat('pfloor_b', '#d69c68', rough=0.22, coat=0.7, bump=0.25)

R.floor_tiles(floor_a, floor_b, size=1.0)
R.back_wall(mat=wall_pl, z_beam=(4.75,))
R.side_walls(mat=wall_pl)
R.roof()
for x in (0.9, 13.1):                                         # back-wall posts framing the alcoves
    rbox(f'back_post_{x}', x - 0.14, D - 0.2, 0, x + 0.14, D, 5.0, M['wood'], r=0.05)


def flower(name, x, y, z, r, petal, centre, n=5, facing='-y'):
    """Five-petal clay flower emblem standing on a face that looks toward -y."""
    for i in range(n):
        a = math.pi / 2 + i * 2 * math.pi / n
        blob(f'{name}_p{i}', x + r * 0.55 * math.cos(a), y, z + r * 0.55 * math.sin(a), r * 0.62, r * 0.18, r * 0.62, petal)
    blob(f'{name}_c', x, y - r * 0.08, z, r * 0.42, r * 0.22, r * 0.42, centre)


def dial_face(name, cx, y, cz, rad, centre_mat, pins=True):
    """Round dial window: brass ring, peach face, rings of brass pins, red balls, flower in the middle."""
    disc(f'{name}_face', cx, y, cz, rad, dial, depth=0.04)
    disc(f'{name}_inner', cx, y - 0.021, cz - rad * 0.05, rad * 0.62, dial_in, depth=0.01)
    torus(f'{name}_ring', cx, y - 0.03, cz, rad, 0.035, pin)
    torus(f'{name}_rail', cx, y - 0.03, cz, rad * 0.86, 0.012, pin)
    if pins:
        k = 0
        for ring, n in ((0.74, 22), (0.55, 16), (0.36, 10)):
            for i in range(n):
                a = i * 2 * math.pi / n + ring
                if ring == 0.74 and -0.9 < math.sin(a) < -0.55:
                    continue
                blob(f'{name}_pin_{k}', cx + rad * ring * math.cos(a), y - 0.035, cz + rad * ring * math.sin(a),
                     0.05, 0.06, 0.05, pin)
                k += 1
        for i, dx in enumerate((-0.42, 0.42)):
            blob(f'{name}_ball_{i}', cx + rad * dx, y - 0.05, cz - rad * 0.32, 0.09, 0.08, 0.09, ball_r)
        for i, dx in enumerate((-0.25, 0.25)):     # little tulip pockets
            blob(f'{name}_tulip_{i}', cx + rad * dx, y - 0.04, cz + rad * 0.42, 0.08, 0.05, 0.1, pin)
        rbox(f'{name}_start', cx - 0.06, y - 0.06, cz - rad * 0.78, cx + 0.06, y - 0.02, cz - rad * 0.6, pin, r=0.02)
    flower(f'{name}_fl', cx, y - 0.05, cz + rad * 0.04, rad * 0.32, centre_mat, lilac)
    disc(f'{name}_glass', cx, y - 0.075, cz, rad * 0.98, GL, depth=0.01)


def machine(name, x, y, rot, w=1.6, h=1.95, z0=1.0):
    """An old machine sitting on a counter at z0, facing -y before `rot` turns it."""
    with Group(name, x, y, rot=rot):
        hw = w / 2
        rbox(f'{name}_body', -hw, -0.25, z0, hw, 0.3, z0 + h, cream, r=0.07)
        rbox(f'{name}_frame', -hw + 0.08, -0.29, z0 + 0.5, hw - 0.08, -0.2, z0 + h - 0.12, sage, r=0.06)
        rbox(f'{name}_frame_in', -hw + 0.15, -0.31, z0 + 0.58, hw - 0.15, -0.26, z0 + h - 0.2, cream, r=0.04)
        rad = min(hw - 0.2, (h - 0.85) / 2)
        cz = z0 + 0.58 + (h - 0.78) / 2
        dial_face(f'{name}_dial', 0, -0.32, cz, rad, violet)
        for sx in (-1, 1):                                    # corner rivets + medallions
            for sz in (-1, 1):
                blob(f'{name}_rivet_{sx}_{sz}', sx * (hw - 0.22), -0.33, cz + sz * (rad + 0.03), 0.07, 0.04, 0.07, pin)
        # lower panel: tray, knob, handle
        rbox(f'{name}_low', -hw + 0.08, -0.3, z0 + 0.06, hw - 0.08, -0.2, z0 + 0.48, sage, r=0.05)
        rbox(f'{name}_tray', -hw + 0.3, -0.42, z0 + 0.16, hw - 0.42, -0.26, z0 + 0.34, chrome, r=0.07)
        rbox(f'{name}_tray_slot', -hw + 0.4, -0.44, z0 + 0.27, hw - 0.52, -0.4, z0 + 0.31, M['charcoal'], r=0.015)
        blob(f'{name}_knob', -hw + 0.22, -0.34, z0 + 0.26, 0.2, 0.12, 0.2, knob)
        cyl(f'{name}_handle_axle', 0, 0, 0, 0.14, 0.05, chrome, verts=12, rot=(math.pi / 2, 0, 0)).location = (hw - 0.24, -0.36, z0 + 0.3)
        blob(f'{name}_handle', hw - 0.24, -0.46, z0 + 0.3, 0.16, 0.12, 0.16, chrome)
        cyl(f'{name}_handle_lever', 0, 0, 0, 0.2, 0.025, chrome, verts=8, rot=(0, 0, 0)).location = (hw - 0.24, -0.47, z0 + 0.4)
        # crown: shelf + three arched bulb housings
        rbox(f'{name}_crown_shelf', -hw - 0.02, -0.3, z0 + h - 0.02, hw + 0.02, 0.3, z0 + h + 0.08, M['wood'], r=0.03)
        for i, dx in enumerate((-0.34, 0.0, 0.34)):
            big = i == 1
            rr = 0.25 if big else 0.2
            disc(f'{name}_hood_{i}', dx * w, 0.0, z0 + h + 0.08 + rr * 0.6, rr + 0.04, cream if big else sage_dk, depth=0.4)
            bulb = bulb_p if i == 0 else bulb_a
            blob(f'{name}_bulb_{i}', dx * w, -0.23, z0 + h + 0.08 + rr * 0.55, rr * 1.1, rr * 0.9, rr * 1.1, bulb)
            torus(f'{name}_bulb_cup_{i}', dx * w, -0.2, z0 + h + 0.08 + rr * 0.55, rr * 0.55, 0.025, pin)
        flower(f'{name}_crown_fl', 0, -0.21, z0 + h + 0.55, 0.12, M['blossom_white'], pin)


def counter(name, x0, x1, y0, y1, side):
    """Wooden counter the machines stand on: plank front, ledge, brackets. side: 'back', 'left' or 'right'."""
    if side == 'back':
        rbox(f'{name}_body', x0, y0 + 0.25, 0.0, x1, y1, 0.95, M['wood'], r=0.03)
        rbox(f'{name}_ledge', x0 - 0.05, y0, 0.95, x1 + 0.05, y1, 1.02, M['wood_light'], r=0.03)
        n = int((x1 - x0) / 0.32)
        for i in range(n):
            xx = x0 + 0.04 + i * (x1 - x0 - 0.08) / n
            rbox(f'{name}_plank_{i}', xx + 0.015, y0 + 0.2, 0.06, xx + (x1 - x0 - 0.08) / n - 0.015, y0 + 0.26, 0.9,
                 M['wood'] if i % 2 else M['wood_light'], r=0.015)
        rbox(f'{name}_kick', x0, y0 + 0.18, 0.0, x1, y0 + 0.28, 0.08, M['wood_dark'], r=0.02)
    else:
        sgn = 1 if side == 'left' else -1
        a, b = (x0, x1 - 0.25) if side == 'left' else (x0 + 0.25, x1)
        rbox(f'{name}_body', a, y0, 0.0, b, y1, 0.95, M['wood'], r=0.03)
        rbox(f'{name}_ledge', x0, y0 - 0.05, 0.95, x1, y1 + 0.05, 1.02, M['wood_light'], r=0.03)
        fx = x1 - 0.26 if side == 'left' else x0 + 0.2
        n = int((y1 - y0) / 0.32)
        for i in range(n):
            yy = y0 + 0.04 + i * (y1 - y0 - 0.08) / n
            rbox(f'{name}_plank_{i}', fx, yy + 0.015, 0.06, fx + 0.06, yy + (y1 - y0 - 0.08) / n - 0.015, 0.9,
                 M['wood'] if i % 2 else M['wood_light'], r=0.015)
        for k, yy in enumerate((y0 + 0.3, (y0 + y1) / 2, y1 - 0.3)):    # ledge brackets
            bx = x1 - 0.3 if side == 'left' else x0 + 0.1
            rbox(f'{name}_bracket_{k}', bx, yy - 0.06, 0.55, bx + 0.2, yy + 0.06, 0.95, M['wood_dark'], r=0.03)
        _ = sgn


def stool(name, x, y):
    cyl(f'{name}_foot', x, y, 0.0, 0.05, 0.28, chrome, verts=24, r_top=0.24)
    cyl(f'{name}_flare', x, y, 0.05, 0.2, 0.17, chrome, verts=20, r_top=0.08)
    cyl(f'{name}_post', x, y, 0.2, 0.7, 0.075, chrome, verts=14)
    cyl(f'{name}_collar', x, y, 0.68, 0.74, 0.2, chrome, verts=20)
    cyl(f'{name}_seat', x, y, 0.74, 0.92, 0.32, cushion, verts=28)
    blob(f'{name}_seat_top', x, y, 0.92, 0.62, 0.62, 0.1, cushion)
    torus(f'{name}_piping', x, y, 0.9, 0.315, 0.025, cushion, rot=(0, 0, 0))


# ---------------------------------------------------------------- back wall: shutter, machines, exhibit, cork, cabinet
# roll shutter over a plank door (left alcove)
SX0, SX1 = 1.0, 2.75
rbox('shutter_frame_l', SX0 - 0.15, D - 0.25, 0, SX0, D, 3.5, M['wood'], r=0.03)
rbox('shutter_frame_r', SX1, D - 0.25, 0, SX1 + 0.15, D, 3.5, M['wood'], r=0.03)
rbox('shutter_box', SX0 - 0.15, D - 0.35, 3.25, SX1 + 0.15, D, 3.6, M['wood'], r=0.04)
rbox('shutter_back', SX0, D - 0.1, 1.15, SX1, D - 0.05, 3.25, shutter_dk, r=0.01)
for k in range(14):
    z = 1.2 + k * 0.145
    rbox(f'shutter_slat_{k}', SX0 + 0.02, D - 0.16, z, SX1 - 0.02, D - 0.08, z + 0.12, shutter, r=0.03)
rbox('shutter_bar', SX0 + 0.02, D - 0.2, 1.08, SX1 - 0.02, D - 0.08, 1.2, M['wood_dark'], r=0.03)
for i in range(6):
    xx = SX0 + 0.02 + i * (SX1 - SX0 - 0.04) / 6
    rbox(f'shutter_plank_{i}', xx + 0.01, D - 0.13, 0.05, xx + (SX1 - SX0 - 0.04) / 6 - 0.01, D - 0.06, 1.08,
         M['wood_light'] if i % 2 else M['wood'], r=0.015)

# three machines on a counter
counter('back_counter', 2.95, 8.25, D - 1.05, D - 0.05, 'back')
BACK_XS = (3.83, 5.6, 7.37)
for i, x in enumerate(BACK_XS):
    machine(f'back_m{i}', x, D - 0.45, 0.0, w=1.7, h=2.0)
    stool(f'back_stool_{i}', x, D - 1.75)

# tall exhibit machine: violet cabinet, glowing columns, fan-glass arch (spot demo)
EX = 9.35
EW = 1.25
rbox('exhibit_plinth', EX - 1.05, D - 0.95, 0.0, EX + 1.05, D - 0.05, 0.14, M['wood_dark'], r=0.04)
for sx in (-1, 1):
    cyl(f'exhibit_foot_{sx}', EX + sx * 0.85, D - 0.75, 0.0, 0.16, 0.13, chrome, verts=16)
rbox('exhibit_base', EX - EW / 2, D - 0.85, 0.14, EX + EW / 2, D - 0.05, 1.05, navy, r=0.05)
rbox('exhibit_base_panel', EX - EW / 2 + 0.12, D - 0.88, 0.25, EX + EW / 2 - 0.12, D - 0.8, 0.95, lilac, r=0.04)
rbox('exhibit_ledge', EX - 1.0, D - 0.95, 1.0, EX + 1.0, D - 0.05, 1.1, pin, r=0.03)
rbox('exhibit_body', EX - EW / 2, D - 0.6, 1.1, EX + EW / 2, D - 0.05, 3.6, cream, r=0.06)
rbox('exhibit_frame', EX - EW / 2 + 0.06, D - 0.64, 1.6, EX + EW / 2 - 0.06, D - 0.55, 3.5, M['wood'], r=0.04)
rbox('exhibit_frame_in', EX - EW / 2 + 0.12, D - 0.66, 1.66, EX + EW / 2 - 0.12, D - 0.6, 3.44, dial, r=0.03)
dial_face('exhibit_dial', EX, D - 0.67, 2.6, 0.5, violet)
rbox('exhibit_low', EX - EW / 2 + 0.06, D - 0.66, 1.15, EX + EW / 2 - 0.06, D - 0.56, 1.55, navy, r=0.04)
flower('exhibit_low_fl', EX, D - 0.68, 1.35, 0.14, M['blossom_white'], pin)
blob('exhibit_handle', EX + 0.45, D - 0.72, 1.4, 0.16, 0.12, 0.16, chrome)
for sx in (-1, 1):
    cx = EX + sx * (EW / 2 + 0.2)
    rbox(f'exhibit_col_case_{sx}', cx - 0.2, D - 0.7, 1.05, cx + 0.2, D - 0.05, 3.7, navy, r=0.06)
    for k in range(10):
        z = 1.15 + k * 0.245
        rbox(f'exhibit_col_{sx}_{k}', cx - 0.13, D - 0.74, z, cx + 0.13, D - 0.6, z + 0.235, column if k % 2 else column_a, r=0.05)
    cyl(f'exhibit_col_cap_{sx}', cx, D - 0.38, 3.7, 3.82, 0.24, pin, verts=16)
    blob(f'exhibit_star_{sx}', cx, D - 0.42, 4.0, 0.22, 0.12, 0.22, bulb_a)
    clay.point_light(f'exhibit_col_light_{sx}', (cx, D - 1.3, 2.3), 60, color=(0.9, 0.7, 1.0), radius=0.4)
disc('exhibit_arch_back', EX, D - 0.3, 3.6, EW / 2 + 0.05, navy, depth=0.5)
disc('exhibit_arch_glass', EX, D - 0.57, 3.6, EW / 2 - 0.08, fan_glass, depth=0.02)
for k in range(7):
    a = math.pi * (k + 0.5) / 7
    ray = rbox(f'exhibit_ray_{k}', -0.015, -0.01, 0, 0.015, 0.01, EW / 2 - 0.1, pin, r=0.006)
    ray.location = (EX, D - 0.6, 3.6)
    ray.rotation_euler = (0, math.pi / 2 - a, 0)
    ray.location = (EX + math.cos(a) * (EW / 4 - 0.05), D - 0.6, 3.6 + math.sin(a) * (EW / 4 - 0.05))
torus('exhibit_arch_rim', EX, D - 0.6, 3.6, EW / 2, 0.05, pin, arc=0.5, rot=(math.pi / 2, math.pi, 0))
flower('exhibit_arch_fl', EX, D - 0.62, 3.78, 0.16, M['blossom_white'], pin)
rbox('exhibit_arch_floor', EX - EW / 2, D - 0.62, 3.55, EX + EW / 2, D - 0.05, 3.62, pin, r=0.02)
stool('exhibit_stool', EX, D - 1.75)
clay.point_light('exhibit_glow', (EX, D - 1.6, 2.6), 90, color=(0.85, 0.7, 1.0), radius=0.6)
R.glow(EX, D - 0.7, 3.0)

# cork board + notices
CBX0, CBX1 = 10.8, 12.6
rbox('cork_board', CBX0, D - 0.08, 2.35, CBX1, D, 3.75, M['wood'], r=0.04)
rbox('cork', CBX0 + 0.1, D - 0.11, 2.45, CBX1 - 0.1, D - 0.05, 3.65, cork, r=0.02)
for i, (x, z, w, h) in enumerate(((11.3, 3.05, 0.6, 0.85), (12.05, 3.15, 0.5, 0.65), (11.9, 2.6, 0.35, 0.3))):
    rbox(f'notice_{i}', x - w / 2, D - 0.13, z - h / 2, x + w / 2, D - 0.11, z + h / 2, paper, r=0.01)
    blob(f'notice_pin_{i}', x, D - 0.15, z + h / 2 - 0.06, 0.06, 0.04, 0.06, pin)
    for k in range(3):
        rbox(f'notice_line_{i}_{k}', x - w / 2 + 0.08, D - 0.14, z + h / 4 - k * h / 5, x + w / 2 - 0.08, D - 0.135,
             z + h / 4 - k * h / 5 + 0.025, M['wood_dark'], r=0.004)
rbox('notice_below', 10.95, D - 0.11, 1.75, 11.4, D - 0.09, 2.2, paper, r=0.01)

# plank cabinet + round-leaf plant
KX0, KX1 = 10.65, 12.75
rbox('cabinet', KX0, D - 0.95, 0.0, KX1, D - 0.05, 1.35, M['wood'], r=0.04)
rbox('cabinet_top', KX0 - 0.06, D - 1.0, 1.35, KX1 + 0.06, D - 0.02, 1.45, M['wood_light'], r=0.04)
for d, (a, b) in enumerate(((KX0 + 0.08, (KX0 + KX1) / 2 - 0.02), ((KX0 + KX1) / 2 + 0.02, KX1 - 0.08))):
    for k in range(4):
        xx = a + k * (b - a) / 4
        rbox(f'cabinet_door_{d}_{k}', xx + 0.01, D - 0.99, 0.12, xx + (b - a) / 4 - 0.01, D - 0.93, 1.25,
             M['wood_light'] if (k + d) % 2 else M['wood'], r=0.015)
    blob(f'cabinet_knob_{d}', b - 0.12 if d == 0 else a + 0.12, D - 1.02, 0.8, 0.07, 0.06, 0.07, pin)
cyl('pilea_pot', 11.7, D - 0.5, 1.45, 1.85, 0.27, pot, verts=24, r_top=0.32)
torus('pilea_pot_lip', 11.7, D - 0.5, 1.85, 0.31, 0.04, pot, rot=(0, 0, 0))
cyl('pilea_soil', 11.7, D - 0.5, 1.8, 1.84, 0.28, M['wood_dark'], verts=20)
for i in range(16):
    a = i * 2.4
    rr = 0.12 + 0.2 * ((i * 7) % 5) / 4
    lx, ly, lz = 11.7 + rr * math.cos(a), D - 0.5 + rr * math.sin(a) * 0.8, 2.05 + 0.32 * ((i * 3) % 4) / 3
    cyl(f'pilea_stem_{i}', 0, 0, 0, lz - 1.83, 0.012, pilea, verts=6).location = ((11.7 + lx) / 2, (D - 0.5 + ly) / 2, (lz + 1.83) / 2)
    blob(f'pilea_leaf_{i}', lx, ly, lz, 0.24, 0.24, 0.07, pilea, rot=(0.5 * math.sin(a), 0.5 * math.cos(a), 0))
R.block('rear-cabinets-and-stools', 2.9, D - 2.05, 12.0, D)

# ---------------------------------------------------------------- side rows (left and right walls), stools in front
SIDE_YS = (11.25, 9.6, 7.95, 6.3)
counter('left_counter', 0.0, 1.0, 3.55, D - 0.3, 'left')
counter('right_counter', C - 1.0, C, 3.55, D - 0.3, 'right')
for i, y in enumerate(SIDE_YS):
    machine(f"left_m{i}", 0.42, y, math.pi / 2, w=1.6, h=2.0)
    machine(f"right_m{i}", C - 0.42, y, -math.pi / 2, w=1.6, h=2.0)
for i, y in enumerate((10.5, 8.8, 7.1, 5.4, 4.0)):
    stool(f'left_stool_{i}', 1.5, y)
    stool(f'right_stool_{i}', C - 1.5, y)
R.block('left-machines-and-stools', 0.0, 3.5, 1.9, D)
R.block('right-machines-and-stools', C - 1.9, 3.5, C, D)

# ---------------------------------------------------------------- flag valance + purple paper lanterns
rbox('valance_beam', 0.0, D - 0.5, 4.55, C, D - 0.1, 4.75, M['wood'], r=0.04)
cyl('valance_rod', 0, 0, -C / 2, C / 2, 0.035, M['wood_dark'], verts=10, rot=(0, math.pi / 2, 0)).location = (C / 2, D - 0.55, 4.5)
NF = 12
FW = (C - 0.6) / NF
for k in range(NF):
    x0 = 0.3 + k * FW
    cx = x0 + FW / 2
    mat, fl = (flag_p, creamflower) if k % 2 == 0 else (flag_c, pinkflower)
    rbox(f'flag_{k}', x0 + 0.04, D - 0.6, 4.0, x0 + FW - 0.04, D - 0.55, 4.5, mat, r=0.02)
    disc(f'flag_tip_{k}', cx, D - 0.575, 4.0, FW / 2 - 0.04, mat, depth=0.05)
    for s in (-1, 1):
        rbox(f'flag_loop_{k}_{s}', cx + s * FW * 0.3 - 0.05, D - 0.62, 4.42, cx + s * FW * 0.3 + 0.05, D - 0.5, 4.58, mat, r=0.02)
    flower(f'flag_fl_{k}', cx, D - 0.62, 4.15, 0.17, fl, M['blossom_white'] if k % 2 else pinkflower)
for x in (4.4, 8.6):
    cyl(f'lantern_cord_{x}', x, D - 1.9, 4.05, 5.2, 0.015, M['wood_dark'], verts=6)
    cyl(f'lantern_cap_{x}', x, D - 1.9, 3.92, 4.07, 0.14, pin, verts=16, r_top=0.08)
    blob(f'lantern_{x}', x, D - 1.9, 3.6, 0.62, 0.62, 0.6, lantern_p)
    for k, z in enumerate((3.42, 3.6, 3.78)):
        torus(f'lantern_rib_{x}_{k}', x, D - 1.9, z, 0.31 - abs(z - 3.6) * 0.5, 0.008, lilac, rot=(0, 0, 0))
    cyl(f'lantern_foot_{x}', x, D - 1.9, 3.22, 3.33, 0.12, pin, verts=16, r_top=0.15)
    clay.point_light(f'lantern_light_{x}', (x, D - 1.9, 3.4), 150, color=(0.85, 0.7, 1.0), radius=0.4)
    R.glow(x, D - 1.9, 3.6)
clay.point_light('machine_glow_back', (6.0, D - 2.6, 3.0), 240, color=(1, 0.8, 0.6), radius=2.0)
for x in (1.6, C - 1.6):
    clay.point_light(f'machine_glow_side_{x}', (x, 8.0, 3.2), 160, color=(1, 0.78, 0.6), radius=1.5)

# ---------------------------------------------------------------- wall lanterns + slatted transom
for x, sgn in ((0.0, 1), (C, -1)):
    R.lamp(x, 2.4, sgn=sgn, z=3.3)
for i, x in enumerate((0.45, C - 0.45)):                       # lanterns on the back corners
    clay.lantern(f'back_lantern_{i}', x, D - 0.02, 4.15, M['wood_dark'], M['lamp'], energy=70)
    R.glow(x, D - 0.4, 4.15)
TY0, TY1 = 7.0, D - 0.6
rbox('transom_frame', 0.0, TY0, 3.95, 0.12, TY1, 4.75, M['wood'], r=0.03)
rbox('transom_paper', 0.02, TY0 + 0.1, 4.05, 0.13, TY1 - 0.1, 4.65, M['paper_glow'], r=0.01)
for k in range(int((TY1 - TY0) / 0.2)):
    y = TY0 + 0.15 + k * 0.2
    rbox(f'transom_slat_{k}', 0.1, y - 0.035, 4.0, 0.18, y + 0.035, 4.7, M['wood_light'], r=0.012)

R.front_rail((5.0, 9.0), moss=False)
R.lights(key=2.8, fill=260, rim=200)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'pachinko.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 10]), ('lanes-door', [7, 12]), ('demo', [9, 3]), ('glass', [4, 3]), ('stools', [2, 5]),
                ('scale-front-stools', [2, 8]), ('scale-rear-stools', [6, 2])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[2]['fixture3d'] = (EX, D - 0.9, 3.0)
R.opening('lanes-door', (5.1, -0.3, 0), (8.9, -0.3, 1.3))
R.hit('demo', EX - 1.0, D - 0.8, 0.0, EX + 1.0, D - 0.3, 4.0)
# ---------------------------------------------------------------- ambient: running bulbs, blinking crowns, swaying flags
for sx in (-1, 1):                                             # light runs up the exhibit's glowing columns
    cx = EX + sx * (EW / 2 + 0.2)
    R.bulbs([(cx, D - 0.75, 1.27 + k * 0.245) for k in range(10)], r=24, rgb=(240, 214, 255), speed=0.8, period=5)
R.bulbs([(EX + sx * (EW / 2 + 0.2), D - 0.55, 4.0) for sx in (-1, 1)], r=20, mode='twinkle', speed=1.6)
crowns = []
for i, dx in enumerate((-0.34, 0.0, 0.34)):                    # each machine's three crown bulbs blink out of step
    zc = 1.0 + 2.0 + 0.08 + (0.25 if i == 1 else 0.2) * 0.55
    crowns += [(x + dx * 1.7, D - 0.68, zc) for x in BACK_XS]
    crowns += [(0.65, y + dx * 1.6, zc) for y in SIDE_YS] + [(C - 0.65, y - dx * 1.6, zc) for y in SIDE_YS]
R.bulbs(crowns, r=17, mode='twinkle', speed=1.0)
for k in range(NF):                                            # the flag valance and the paper lanterns hang and sway
    x0 = 0.3 + k * FW
    R.sway(x0 + 0.04, D - 0.62, 4.0 - FW / 2, x0 + FW - 0.04, D - 0.55, 4.5, amp=2.6, phase=k * 0.42, hang=True)
for j, x in enumerate((4.4, 8.6)):
    R.sway(x - 0.36, D - 2.25, 3.15, x + 0.36, D - 1.55, 4.1, amp=3.2, phase=1.1 + j * 2.3, hang=True)
R.camera(target=[[0.233, 0.576], [0.77, 0.576], [0.98, 0.932], [0.022, 0.932]])
R.finish(spots, spawn=[7, 10])
