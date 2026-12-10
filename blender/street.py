"""町 (town) — the whole street outside the bathhouse as one long plate you walk along.

West to east (cols): a little Inari shrine with a vermilion torii, stone lanterns, foxes and a
camphor tree, a notice board and a red post box (0..11) | the bathhouse, bus stop and grocery on
the prefectural road (12..35, built by blender/town.py) | the corner where the road bends south,
with a Jizo in a little hut, a street lamp and a farm path between the fields (36..41) | the back
street: pachinko hall, second-hand shop and the old building (42..65, built by blender/lanes.py),
then the path down to the river.

The two old rooms are not copied: their scripts run here unchanged inside an offset proxy, with
their own ground and sky dropped, so a fix to either script shows up in this plate as well.

Run:  blender --background --python blender/street.py -- [--preview | --meta-only]
"""
import json
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
import bpy  # noqa: E402
import clay  # noqa: E402
import room_kit  # noqa: E402
import town_parts as tp  # noqa: E402
from clay import blob, cyl, rbox, torus  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PLATE_W, PLATE_H = 3520, 1056                # 811 for the street itself + the far side of the road
NORTH, SOUTH = 15, 8                          # rows of the street / rows across the road
COLS, ROWS = 66, NORTH + SOUTH
TOWN_DX, LANES_DX, LANES_DY = 12, 42, 3        # where the two old streets sit in this grid
CURB_ROAD, CURB_LANE = 8.0, 3.0               # sidewalk front edge: prefectural road / back street
SPLIT = 42.0                                  # x where the back street's deep paving begins
RNG = random.Random(23)

R = room_kit.Room('town', '町', '', cols=COLS, rows=ROWS, wall_h=4.0, bg='#9cc4ea')
R.scene.render.resolution_x, R.scene.render.resolution_y = PLATE_W, 811
M, D, C = R.M, NORTH, COLS      # the street is built in its own coordinates (y=0 at the road's far edge)


# ================================================================ run the two old street scripts in place
class Part:
    """Stands in for room_kit.Room while an old street script runs: everything it registers
    (blocks, lights, doors, ambient, spots) is moved by (dx, dy) into this grid."""

    def __init__(self, tag, dx, dy, cols, rows):
        self.tag, self.dx, self.dy, self.cols, self.rows = tag, dx, dy, cols, rows
        self.M, self.P = R.M, R.P
        self.blocks, self.openings, self.spots, self.meta = [], {}, [], {}
        self.title = self.desc = ''

    def o(self, p):
        return (p[0] + self.dx, p[1] + self.dy) + tuple(p[2:])

    def mat(self, name, hexcol, **kw):
        return R.mat(name, hexcol, **kw)

    def block(self, oid, x0, y0, x1, y1):
        self.blocks.append((oid, x0 + self.dx, y0 + self.dy, x1 + self.dx, y1 + self.dy))

    def glow(self, x, y, z):
        R.glow(*self.o((x, y, z)))

    def sway(self, x0, y0, z0, x1, y1, z1, *a, **kw):
        R.sway(*self.o((x0, y0, z0)), *self.o((x1, y1, z1)), *a, **kw)

    def sway_objects(self, prefix, **kw):
        R.sway_objects(self.tag + prefix, **kw)

    def bulbs(self, pts, **kw):
        R.bulbs([self.o(p) for p in pts], **kw)

    def wind(self, source, **kw):                              # 'wide' is a share of the plate: keep its size
        kw['wide'] = kw.get('wide', 0.3) * 1440 / PLATE_W
        R.wind(self.o(source), **kw)

    def slide_door(self, did, groups, box, *a):
        R.slide_door(did, [(tuple(self.tag + p for p in prefixes), d) for prefixes, d in groups], [self.o(p) for p in box], *a)

    def opening(self, oid, p0, p1):
        self.openings[oid] = [self.o(p0), self.o(p1)]

    def hit(self, oid, x0, y0, z0, x1, y1, z1):
        self.openings[oid] = [self.o((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]

    def px(self, p):                                           # resolved once the real camera exists
        return ('px', self.o(p))

    def lights(self, *a, **kw):
        pass

    def camera(self, *a, **kw):
        pass

    def finish(self, spots, spawn=None, meta=None, **kw):
        self.spots, self.meta = spots, meta or {}


def run_part(script, tag, dx, dy, cols, rows, source_json, drop_from, drop_to):
    """Exec an old room script with Room swapped for a Part. Objects made between the two
    section markers (its own ground and sky) are removed; the rest is renamed and moved."""
    part = Part(tag, dx, dy, cols, rows)
    path = os.path.join(HERE, script)
    src = open(path).read().replace(
        f"os.path.join(clay.DEMO, 'public', 'maps', '{script[:-3]}.json')", repr(source_json))
    a, b = src.index(drop_from), src.index(drop_to)
    before = set(bpy.data.objects)
    ns = {'__file__': path, '__name__': f'part_{tag}'}
    real = room_kit.Room
    room_kit.Room = lambda *args, **kw: part
    try:
        exec(compile(src[:a], path, 'exec'), ns)
        mid = set(bpy.data.objects)
        exec(compile('\n' * src[:a].count('\n') + src[a:b], path, 'exec'), ns)
        dropped = set(bpy.data.objects) - mid
        exec(compile('\n' * src[:b].count('\n') + src[b:], path, 'exec'), ns)
    finally:
        room_kit.Room = real
    for ob in dropped:
        bpy.data.objects.remove(ob, do_unlink=True)
    for ob in set(bpy.data.objects) - before:
        ob.name = tag + ob.name
        if ob.parent is None:
            ob.location.x += dx
            ob.location.y += dy
    return part, ns


town, TN = run_part('town.py', 'T_', TOWN_DX, 0, 24, 15, os.path.join(HERE, 'source-maps', 'town-road.json'),
                    '# ================================================================ ground', '# ================================================================ bathhouse')
lanes, LN = run_part('lanes.py', 'L_', LANES_DX, LANES_DY, 24, 10, os.path.join(HERE, 'source-maps', 'lanes.json'),
                     '# ================================================================ ground', '# ================================================================ lamp-exhibit hall')
for name in [o.name for o in bpy.data.objects if o.name.startswith(('L_wire_', 'T_wire', 'T_util_pole_r'))]:
    bpy.data.objects.remove(bpy.data.objects[name], do_unlink=True)   # one run of wires for the whole street

# ================================================================ materials for the new pieces
asphalt = R.mat('st_asphalt', '#5f5c5f', rough=0.85, bump=0.7, scale=30)
asphalt_lane = R.mat('st_asphalt_lane', '#696466', rough=0.85, bump=0.7, scale=30)
paint = R.mat('st_paint', '#f2efe6', rough=0.6, bump=0.4, scale=20)
slab_a = R.mat('st_slab_a', '#d8cfc0', rough=0.75, bump=0.5, scale=10)
slab_b = R.mat('st_slab_b', '#cfc5b4', rough=0.75, bump=0.5, scale=10)
slab_c = R.mat('st_slab_c', '#dccbb4', rough=0.75, bump=0.5, scale=10)
slab_d = R.mat('st_slab_d', '#d3c0a8', rough=0.75, bump=0.5, scale=10)
joint = R.mat('st_joint', '#aea494', rough=0.8, bump=0.3)
curb = R.mat('st_curb', '#c4baa8', rough=0.7, bump=0.5, scale=8)
reflector = R.mat('st_reflector', '#f0b830', rough=0.3, coat=0.8)
metal = R.mat('st_metal', '#a8a8a4', rough=0.35, metallic=0.7)
black = R.mat('st_black', '#2e2c2c', rough=0.6)
gravel = R.mat('st_gravel', '#c9bca6', rough=0.95, bump=1.0, scale=60)
gravel_dk = R.mat('st_gravel_dark', '#b3a58e', rough=0.95, bump=1.0, scale=60)
paddy = R.mat('st_paddy', '#9cc85a', rough=0.9, bump=0.9, scale=40)
paddy_row = R.mat('st_paddy_row', '#86b44c', rough=0.9, bump=0.8, scale=40)
rice = R.mat('st_rice', '#8cbc48', rough=0.8, bump=1.0, scale=50, sss=0.2)
rice_dk = R.mat('st_rice_dark', '#74a23e', rough=0.8, bump=1.0, scale=50, sss=0.2)
levee = R.mat('st_levee', '#b8a070', rough=0.95, bump=0.9, scale=20)
grass = R.mat('st_grass', '#8eb850', rough=0.9, bump=1.0, scale=30, sss=0.15)
leaves = R.mat('st_leaves', '#a8c45c', rough=0.8, bump=0.9, scale=14, sss=0.25)
leaves_dk = R.mat('st_leaves_dark', '#86a84a', rough=0.8, bump=0.9, scale=14, sss=0.2)
leaves_lt = R.mat('st_leaves_light', '#c4d470', rough=0.8, bump=0.9, scale=14, sss=0.25)
camphor = R.mat('st_camphor', '#7a9e48', rough=0.8, bump=0.9, scale=14, sss=0.2)
camphor_dk = R.mat('st_camphor_dark', '#5f8640', rough=0.8, bump=0.9, scale=14, sss=0.2)
bark = R.mat('st_bark', '#7a5a42', rough=0.8, bump=0.9, scale=10)
board = R.mat('st_board', '#ece4d2', rough=0.75, bump=0.4, scale=6)
kawara_dk = R.mat('st_kawara', '#6e4a3e', rough=0.45, coat=0.35, bump=0.5, scale=5)
kawara_g = R.mat('st_kawara_grey', '#7e7a80', rough=0.45, coat=0.35, bump=0.5, scale=5)
timber_dk = R.mat('st_timber_dark', '#6e3e24', rough=0.5, coat=0.3, bump=0.5, scale=8)
timber = R.mat('st_timber', '#9a6a44', rough=0.55, coat=0.25, bump=0.5, scale=8)
pole = R.mat('st_pole', '#b8b0a4', rough=0.7, bump=0.5, scale=6)
yellow_band = R.mat('st_pole_band', '#f0c030', rough=0.4, coat=0.5)
trim = R.mat('st_trim', '#f0e8da', rough=0.6, bump=0.2)
fence = R.mat('st_fence', '#9a7454', rough=0.8, bump=0.6, scale=10)
# shrine
vermilion = R.mat('st_vermilion', '#d0482e', rough=0.45, coat=0.45, bump=0.3, scale=6)
vermilion_dk = R.mat('st_vermilion_dark', '#a83624', rough=0.45, coat=0.4, bump=0.3, scale=6)
torii_black = R.mat('st_torii_black', '#2c2624', rough=0.5, coat=0.3)
granite = R.mat('st_granite', '#b4ada2', rough=0.85, bump=0.9, scale=14)
granite_dk = R.mat('st_granite_dark', '#948d84', rough=0.85, bump=0.9, scale=14)
moss = R.mat('st_moss', '#7a9a4a', rough=0.95, bump=1.0, scale=30)
rope = R.mat('st_rope', '#e6d29a', rough=0.85, bump=0.8, scale=40, sheen=0.3)
shide = R.mat('st_shide', '#fbf8f0', rough=0.7, bump=0.2)
fox_white = R.mat('st_fox', '#f2ece0', rough=0.5, coat=0.3, bump=0.3)
bib_red = R.mat('st_bib', '#d84a3c', rough=0.85, bump=0.4, sheen=0.5)
wood_old = R.mat('st_wood_old', '#8a6e54', rough=0.8, bump=0.8, scale=10)
offer_box = R.mat('st_offer_box', '#7a4e30', rough=0.5, coat=0.4, bump=0.4)
flag_red = R.mat('st_flag_red', '#d8503a', rough=0.85, bump=0.3, sheen=0.5)
flag_white = R.mat('st_flag_white', '#f4eee2', rough=0.85, bump=0.3, sheen=0.4)
lamp_glow = R.mat('st_lamp_glow', '#fff0c8', emit=clay.hexrgb('#ffd890'), emit_strength=3.2)
paper_glow = R.mat('st_paper_glow', '#fff0d8', emit=clay.hexrgb('#ffcf88'), emit_strength=1.6)
# post box, notice board
post_red = R.mat('st_post_red', '#d23a2c', rough=0.3, coat=0.7, bump=0.15)
cork = R.mat('st_cork', '#b88a5a', rough=0.9, bump=0.9, scale=30)
notes = [R.mat(f'st_note_{i}', h, rough=0.7, bump=0.2) for i, h in
         enumerate(('#f6f0e0', '#f4d8a0', '#cfe4f0', '#f6c8c8', '#d8eccb', '#f8eaa8'))]
ink = R.mat('st_ink', '#3a3430', rough=0.7)
bucket_blue = R.mat('st_bucket_blue', '#4a7ab8', rough=0.35, coat=0.6)
hydr_b = R.mat('st_hydr_b', '#8fa0e0', bump=0.6, scale=24, sss=0.2)
hydr_p = R.mat('st_hydr_p', '#f0a0bc', bump=0.6, scale=24, sss=0.2)
hydr_v = R.mat('st_hydr_v', '#b090d8', bump=0.6, scale=24, sss=0.2)
cosmos = R.mat('st_cosmos', '#f0a8c8', bump=0.4, sss=0.3)
sunflower = R.mat('st_sunflower', '#f4c430', bump=0.5, sss=0.2)

# ================================================================ ground: one street, two depths of sidewalk
X0, X1 = -14.0, C + 14.0
rbox('st_base', X0, -0.6, -1.2, X1, D + 0.6, -0.15, M['stone'], r=0.08)
rbox('st_road', X0, -0.6, -0.2, SPLIT, CURB_ROAD - 0.3, 0.0, asphalt, r=0.03)
rbox('st_lane_road', SPLIT - 0.05, -0.6, -0.2, X1, CURB_LANE - 0.3, 0.0, asphalt_lane, r=0.03)


def slabs(name, x0, x1, bands, mats, sl=2.0):
    for j, (y0, y1) in enumerate(bands):
        off = (j % 2) * sl / 2
        x, i = x0 - off, 0
        while x < x1:
            a, b = max(x, x0), min(x + sl, x1)
            if b - a > 0.15:
                rbox(f'{name}_{j}_{i}', a + 0.03, y0 + 0.03, -0.2, b - 0.03, y1 - 0.03, 0.14 + RNG.uniform(-0.01, 0.01),
                     mats[0] if (i + j) % 3 else mats[1], r=0.04)
            x += sl
            i += 1
    rbox(f'{name}_joints', x0, bands[0][0], -0.2, x1, bands[-1][1], 0.1, joint, r=0.01)


slabs('st_slab_w', X0, SPLIT, ((CURB_ROAD + 0.1, CURB_ROAD + 2.4), (CURB_ROAD + 2.4, CURB_ROAD + 4.7), (CURB_ROAD + 4.7, D + 0.6)), (slab_a, slab_b))
slabs('st_slab_e', SPLIT, X1, ((CURB_LANE + 0.1, 4.9), (4.9, 6.7), (6.7, 8.5), (8.5, 10.3), (10.3, 12.1), (12.1, D + 0.6)),
      (slab_c, slab_d), sl=1.6)
# where the deep paving meets the road: a corner of curb stones and a lowered kerb for bicycles
for i in range(int((SPLIT - X0) / 1.6)):
    x = X0 + i * 1.6
    rbox(f'st_curb_w_{i}', x + 0.03, CURB_ROAD - 0.3, -0.2, min(x + 1.57, SPLIT - 0.02), CURB_ROAD + 0.1, 0.22, curb, r=0.05)
for i in range(int((X1 - SPLIT) / 1.2)):
    x = SPLIT + 0.3 + i * 1.2
    rbox(f'st_curb_e_{i}', x + 0.02, CURB_LANE - 0.4, -0.2, x + 1.18, CURB_LANE, 0.2, curb, r=0.05)
for k in range(5):
    y = CURB_LANE - 0.4 + k * (CURB_ROAD + 0.1 - CURB_LANE + 0.4) / 5
    rbox(f'st_curb_corner_{k}', SPLIT - 0.1, y + 0.02, -0.2, SPLIT + 0.3, y + (CURB_ROAD + 0.5 - CURB_LANE) / 5 - 0.02, 0.21, curb, r=0.05)
for i, x in enumerate((1.0, 5.2, 9.4, 15.4, 19.2, 25.0, 29.4, 38.8)):
    rbox(f'st_curb_mark_{i}', x, CURB_ROAD - 0.34, 0.08, x + 0.45, CURB_ROAD - 0.28, 0.18, reflector, r=0.02)
for i, x in enumerate((47.5, 55.0, 60.5)):
    rbox(f'st_curb_mark_e_{i}', x, CURB_LANE - 0.43, 0.08, x + 0.45, CURB_LANE - 0.38, 0.17, reflector, r=0.02)


def drain(name, x, y, slats=9):
    rbox(f'{name}_frame', x, y - 0.36, 0.0, x + 1.4, y + 0.1, 0.23, metal, r=0.02)
    for k in range(slats):
        rbox(f'{name}_slat_{k}', x + 0.1 + k * 0.145, y - 0.33, 0.0, x + 0.17 + k * 0.145, y + 0.06, 0.24, black, r=0.005)


drain('st_drain_a', 23.4, CURB_ROAD)
drain('st_drain_b', 3.4, CURB_ROAD)
drain('st_drain_c', 52.8, CURB_LANE - 0.05)


def manhole(name, x, y, rr=0.55):
    cyl(name, x, y, 0.0, 0.03, rr, M['charcoal'], verts=32)
    for k, q in enumerate((0.82, 0.6, 0.38, 0.16)):
        torus(f'{name}_ring_{k}', x, y, 0.035, rr * q, 0.018, metal, rot=(0, 0, 0))


manhole('st_manhole_a', 16.0, 2.0)
manhole('st_manhole_b', 51.0, 1.2, rr=0.45)
manhole('st_manhole_c', 29.0, 11.2, rr=0.42)                  # a small water-main lid in the sidewalk
# road paint: edge line + centre dashes on the prefectural road, the crosswalk, a stop line on the lane
rbox('st_edge_line', X0, CURB_ROAD - 1.0, 0.0, SPLIT - 2.6, CURB_ROAD - 0.85, 0.02, paint, r=0.01)
for i in range(12):
    x = X0 + 1.0 + i * 4.2
    if x + 2.8 < SPLIT - 2.2 and not 30.4 < x + 1.4 < 35.0:
        rbox(f'st_centre_dash_{i}', x, 3.9, 0.0, x + 2.8, 4.05, 0.02, paint, r=0.01)
for i in range(5):                                             # crosswalk (town cols 19..21 -> 31..33)
    y = 0.5 + i * 1.45
    rbox(f'st_zebra_{i}', 30.9 + 0.06 * i, y, 0.0, 33.9 + 0.06 * i, y + 0.7, 0.025, paint, r=0.02)
rbox('st_lane_line', SPLIT + 1.2, 1.15, 0.0, X1, 1.28, 0.02, paint, r=0.01)
rbox('st_stop_line', SPLIT + 0.4, -0.5, 0.0, SPLIT + 0.75, 1.1, 0.02, paint, r=0.01)
# the prefectural road bends away south at the corner: its far edge curves toward the camera
for k in range(7):
    a = k / 6 * math.pi / 2
    x = SPLIT - 2.6 + 2.2 * math.sin(a)
    y = CURB_ROAD - 1.0 - 2.2 * (1 - math.cos(a))
    rbox(f'st_bend_line_{k}', x - 0.2, y - 0.08, 0.0, x + 0.2, y + 0.08, 0.02, paint, r=0.01).rotation_euler.z = -a
rbox('st_bend_line_down', SPLIT - 0.48, -0.6, 0.0, SPLIT - 0.33, CURB_ROAD - 3.1, 0.02, paint, r=0.01)
# worn sidewalk detail: a tactile strip toward the crosswalk, a few cracked/odd slabs and a puddle stain
tactile = R.mat('st_tactile', '#e8c448', rough=0.6, bump=0.6, scale=30)
for k in range(4):
    rbox(f'st_tactile_{k}', 31.0 + k * 0.75, CURB_ROAD + 0.25, 0.0, 31.65 + k * 0.75, CURB_ROAD + 0.9, 0.16, tactile, r=0.03)
    for j in range(3):
        for i in range(3):
            blob(f'st_tactile_dot_{k}_{j}_{i}', 31.12 + k * 0.75 + i * 0.2, CURB_ROAD + 0.38 + j * 0.2, 0.17, 0.08, 0.08, 0.04, tactile)
stain = R.mat('st_stain', '#b8ae9e', rough=0.3, coat=0.5)
blob('st_puddle', 56.5, 6.0, 0.13, 1.6, 0.8, 0.02, stain)
blob('st_puddle_b', 6.0, 9.2, 0.13, 1.1, 0.5, 0.02, stain)

# ================================================================ backdrop: sky, hills, paddies and farmhouses
BK = D + 9.0
tp.sky(R, BK, X0 - 20, X1 + 20,
       clouds=((-8.0, 3.6, 0.55), (1.0, 3.3, 0.5), (13.5, 3.7, 0.45), (21.6, 3.45, 0.6), (28.5, 3.8, 0.45),
               (37.0, 3.3, 0.55), (45.5, 3.6, 0.5), (53.0, 3.4, 0.6), (61.0, 3.75, 0.45), (70.0, 3.4, 0.55)),
       mountains=((-14, 16, 6.0), (2, 16, 6.4), (16, 18, 7.4), (25, 14, 6.6), (38, 16, 6.0), (50, 18, 7.0), (63, 16, 6.2), (76, 14, 6.0)),
       ridges=((-10, 14, 4.2), (4, 14, 4.0), (19, 16, 4.8), (34, 14, 4.2), (47, 16, 4.6), (60, 14, 4.0), (73, 14, 4.2)),
       grove=(X0 - 6, X1 + 6, BK - 2.6, 0.0), rng=RNG, tops=(0.5, 1.5, 2.6, 3.6, 80))
rbox('st_fields', X0 - 10, D + 0.6, -0.25, X1 + 10, BK, 0.05, paddy, r=0.02)
for k in range(8):
    rbox(f'st_paddy_row_{k}', X0 - 10, D + 1.6 + k * 0.85, 0.05, X1 + 10, D + 1.68 + k * 0.85, 0.14, paddy_row, r=0.02)
for k in range(3):                                             # earth levees between the paddies
    rbox(f'st_levee_{k}', X0 - 10, D + 2.9 + k * 2.3, 0.0, X1 + 10, D + 3.3 + k * 2.3, 0.22, levee, r=0.08)
for k in range(3):                                             # tall rice in the bus-stop gap (as on the old road)
    for i in range(30):
        x = TOWN_DX + 9.6 + i * 0.18 + RNG.uniform(-0.05, 0.05)
        blob(f'st_rice_{k}_{i}', x, D + 0.9 + k * 0.45, 0.6, 0.22, 0.2, 1.1 + RNG.uniform(0, 0.25), rice if (i + k) % 3 else rice_dk)
for i, (x, y, roof) in enumerate(((20.4, BK - 1.9, kawara_dk), (14.5, BK - 2.2, kawara_dk), (-3.0, BK - 2.4, kawara_g),
                                  (40.5, BK - 2.0, kawara_g), (52.0, BK - 2.3, kawara_dk), (64.0, BK - 1.9, kawara_dk))):
    rbox(f'st_farm_{i}', x - 0.9, y, 0.0, x + 0.9, y + 0.9, 1.1, board, r=0.04)
    rbox(f'st_farm_roof_{i}', x - 1.15, y - 0.15, 1.1, x + 1.15, y + 1.05, 1.55, roof, r=0.12)
    rbox(f'st_farm_ridge_{i}', x - 1.0, y + 0.35, 1.5, x + 1.0, y + 0.6, 1.75, roof, r=0.1)
    for k in range(2):
        rbox(f'st_farm_win_{i}_{k}', x - 0.6 + k * 0.8, y - 0.03, 0.35, x - 0.2 + k * 0.8, y, 0.8, timber_dk, r=0.02)
    blob(f'st_farm_tree_{i}', x + 1.6, y + 0.4, 0.9, 1.2, 0.9, 1.8, leaves_dk)
for i, x in enumerate((-6.0, 8.5, 33.0, 47.0, 62.5)):            # a white heron or two standing in the paddies
    y = D + 3.0 + (i % 3) * 1.3
    blob(f'st_heron_body_{i}', x, y, 0.75, 0.32, 0.18, 0.22, fox_white)
    blob(f'st_heron_neck_{i}', x + 0.12, y, 0.98, 0.07, 0.07, 0.28, fox_white)
    cyl(f'st_heron_leg_{i}', x, y, 0.1, 0.65, 0.015, black, verts=4)

# ================================================================ west end (cols 0..7): the Inari shrine
SX = 4.6                                                      # torii centre
SY = D - 1.6                                                  # torii stands on the back sidewalk line
# precinct: gravel, stepping stones toward a small hokora under the camphor tree
rbox('st_precinct', -3.2, D - 2.0, 0.0, 9.4, D + 4.2, 0.12, gravel, r=0.05)
for k in range(9):
    for j in range(2):
        blob(f'st_gravel_tone_{k}_{j}', -2.4 + k * 1.2 + RNG.uniform(-0.2, 0.2), D - 1.0 + j * 2.4 + RNG.uniform(-0.3, 0.3), 0.12,
             1.3, 0.9, 0.03, gravel_dk)
for k in range(6):
    y = D - 1.8 + k * 0.85
    rbox(f'st_sando_{k}', SX - 0.55, y, 0.1, SX + 0.55, y + 0.62, 0.17, granite, r=0.06, wobble=0.01)
# tamagaki: low stone posts with a rail either side of the torii
for side, xs in (('l', (-1.8, -0.7, 0.4, 1.5, 2.6)), ('r', (6.6, 7.7, 8.8))):
    for k, x in enumerate(xs):
        rbox(f'st_tamagaki_{side}_{k}', x - 0.16, D - 1.95, 0.1, x + 0.16, D - 1.65, 1.05, granite, r=0.04)
        rbox(f'st_tamagaki_cap_{side}_{k}', x - 0.2, D - 1.99, 1.02, x + 0.2, D - 1.61, 1.12, granite_dk, r=0.04)
    rbox(f'st_tamagaki_rail_{side}', xs[0], D - 1.9, 0.78, xs[-1], D - 1.7, 0.9, granite, r=0.03)
    rbox(f'st_tamagaki_rail_lo_{side}', xs[0], D - 1.9, 0.28, xs[-1], D - 1.7, 0.36, granite, r=0.03)
# the torii (myojin style, vermilion with black kasagi)
TW, TH = 1.45, 3.6
for s in (-1, 1):
    cyl(f'st_torii_pillar_{s}', SX + s * TW, SY, 0.12, TH, 0.17, vermilion, verts=20, r_top=0.15)
    cyl(f'st_torii_base_{s}', SX + s * TW, SY, 0.1, 0.45, 0.22, torii_black, verts=20)
    cyl(f'st_torii_footing_{s}', SX + s * TW, SY, 0.05, 0.16, 0.32, granite, verts=20)
rbox('st_torii_nuki', SX - TW - 0.45, SY - 0.1, TH - 0.95, SX + TW + 0.45, SY + 0.1, TH - 0.72, vermilion, r=0.04)
rbox('st_torii_shimaki', SX - TW - 0.75, SY - 0.17, TH - 0.02, SX + TW + 0.75, SY + 0.17, TH + 0.25, vermilion_dk, r=0.06)
rbox('st_torii_kasagi', SX - TW - 0.95, SY - 0.22, TH + 0.25, SX + TW + 0.95, SY + 0.22, TH + 0.5, torii_black, r=0.08)
for s in (-1, 1):                                              # upswept kasagi ends
    blob(f'st_torii_kasagi_tip_{s}', SX + s * (TW + 0.95), SY, TH + 0.47, 0.45, 0.42, 0.22, torii_black, rot=(0, s * 0.35, 0))
rbox('st_torii_gakuzuka', SX - 0.07, SY - 0.12, TH - 0.72, SX + 0.07, SY + 0.12, TH - 0.02, vermilion, r=0.02)
rbox('st_torii_gaku', SX - 0.32, SY - 0.18, TH - 0.62, SX + 0.32, SY - 0.12, TH - 0.08, torii_black, r=0.03)
clay.text('st_torii_gaku_text', '稲荷', SX, SY - 0.19, TH - 0.36, 0.2, M['brass'])
# shimenawa rope with paper streamers under the nuki
for k in range(12):
    a = k / 11
    x = SX - TW + 0.15 + a * (2 * TW - 0.3)
    blob(f'st_shimenawa_{k}', x, SY - 0.2, TH - 1.12 - 0.18 * math.sin(math.pi * a), 0.34, 0.16, 0.16, rope, rot=(0.0, 0.5, 0))
for k, a in enumerate((0.2, 0.5, 0.8)):
    x = SX - TW + 0.15 + a * (2 * TW - 0.3)
    z = TH - 1.25 - 0.18 * math.sin(math.pi * a)
    for j in range(3):
        rbox(f'st_shide_{k}_{j}', x - 0.08 + (j % 2) * 0.07, SY - 0.23, z - 0.18 * (j + 1), x + 0.04 + (j % 2) * 0.07, SY - 0.21,
             z - 0.18 * j, shide, r=0.005)
R.sway(SX - TW, SY - 0.3, TH - 1.9, SX + TW, SY - 0.1, TH - 1.0, amp=1.4, hang=True)
# stone lanterns and the two foxes on plinths flanking the approach
for s in (-1, 1):
    x = SX + s * 2.35
    y = D - 1.2
    rbox(f'st_lantern_base_{s}', x - 0.34, y - 0.34, 0.1, x + 0.34, y + 0.34, 0.32, granite_dk, r=0.05)
    cyl(f'st_lantern_post_{s}', x, y, 0.32, 1.25, 0.12, granite, verts=12)
    rbox(f'st_lantern_table_{s}', x - 0.3, y - 0.3, 1.25, x + 0.3, y + 0.3, 1.38, granite, r=0.04)
    rbox(f'st_lantern_box_{s}', x - 0.22, y - 0.22, 1.38, x + 0.22, y + 0.22, 1.82, granite, r=0.03)
    rbox(f'st_lantern_window_{s}', x - 0.12, y - 0.24, 1.48, x + 0.12, y - 0.2, 1.72, paper_glow, r=0.01)
    blob(f'st_lantern_roof_{s}', x, y, 1.9, 0.82, 0.82, 0.24, granite_dk)
    blob(f'st_lantern_jewel_{s}', x, y, 2.07, 0.16, 0.16, 0.18, granite)
    clay.point_light(f'st_lantern_light_{s}', (x, y - 0.4, 1.6), 8, color=(1, 0.75, 0.42), radius=0.15)
    R.glow(x, y - 0.3, 1.6)
    blob(f'st_lantern_moss_{s}', x - 0.15, y - 0.2, 0.33, 0.4, 0.2, 0.07, moss)
for s in (-1, 1):
    x, y = SX + s * 1.0, D + 1.1
    rbox(f'st_fox_plinth_{s}', x - 0.3, y - 0.3, 0.1, x + 0.3, y + 0.3, 0.85, granite_dk, r=0.05)
    blob(f'st_fox_body_{s}', x, y, 1.12, 0.36, 0.3, 0.5, fox_white)
    blob(f'st_fox_head_{s}', x + s * -0.04, y - 0.05, 1.47, 0.26, 0.24, 0.24, fox_white)
    blob(f'st_fox_snout_{s}', x - s * 0.08, y - 0.16, 1.44, 0.14, 0.12, 0.09, fox_white)
    for e in (-1, 1):
        blob(f'st_fox_ear_{s}_{e}', x + e * 0.08, y - 0.03, 1.62, 0.07, 0.06, 0.13, fox_white)
    blob(f'st_fox_tail_{s}', x + s * 0.2, y + 0.06, 1.25, 0.16, 0.14, 0.42, fox_white, rot=(0, s * 0.5, 0))
    blob(f'st_fox_bib_{s}', x, y - 0.14, 1.25, 0.26, 0.08, 0.16, bib_red)
# the hokora: a little gabled shrine on a stone base, with an offertory box and a bell rope
HX, HY = SX, D + 2.6
rbox('st_hokora_base', HX - 1.0, HY - 0.8, 0.1, HX + 1.0, HY + 0.8, 0.55, granite, r=0.05)
rbox('st_hokora_step', HX - 0.6, HY - 1.15, 0.1, HX + 0.6, HY - 0.75, 0.32, granite_dk, r=0.04)
rbox('st_hokora_body', HX - 0.62, HY - 0.45, 0.55, HX + 0.62, HY + 0.5, 1.75, wood_old, r=0.04)
for s in (-1, 1):
    rbox(f'st_hokora_post_{s}', HX + s * 0.62 - 0.07, HY - 0.5, 0.55, HX + s * 0.62 + 0.07, HY - 0.36, 1.8, timber_dk, r=0.02)
rbox('st_hokora_doors', HX - 0.45, HY - 0.48, 0.7, HX + 0.45, HY - 0.44, 1.55, vermilion_dk, r=0.02)
for k in range(5):
    rbox(f'st_hokora_lattice_{k}', HX - 0.4 + k * 0.2, HY - 0.5, 0.75, HX - 0.37 + k * 0.2, HY - 0.47, 1.5, timber_dk, r=0.005)
for s in (-1, 1):                                              # gable roof, two slopes
    ob = rbox(f'st_hokora_slope_{s}', -0.55, -0.85, -0.05, 0.55, 0.85, 0.05, kawara_g, r=0.04)
    ob.location = (HX + s * 0.45, HY, 2.0)
    ob.rotation_euler.y = -s * 0.62
rbox('st_hokora_ridge', HX - 0.08, HY - 0.9, 2.26, HX + 0.08, HY + 0.9, 2.38, kawara_g, r=0.04)
rbox('st_saisen', HX - 0.42, HY - 1.15, 0.32, HX + 0.42, HY - 0.85, 0.72, offer_box, r=0.03)
for k in range(5):
    rbox(f'st_saisen_slat_{k}', HX - 0.38 + k * 0.17, HY - 1.17, 0.66, HX - 0.31 + k * 0.17, HY - 0.86, 0.74, timber_dk, r=0.01)
blob('st_suzu', HX, HY - 0.8, 1.95, 0.2, 0.2, 0.2, M['brass'])
for k in range(5):
    blob(f'st_suzu_rope_{k}', HX + 0.02 * math.sin(k), HY - 0.82, 1.78 - k * 0.24, 0.1, 0.1, 0.26, flag_red if k % 2 else flag_white)
R.sway(HX - 0.2, HY - 0.95, 0.6, HX + 0.2, HY - 0.7, 2.0, amp=1.2, hang=True)
# nobori flags along the approach
for k, x in enumerate((SX - 1.95, SX + 1.95, 7.9)):
    y = D - 0.55 + (k == 2) * 0.4
    cyl(f'st_nobori_pole_{k}', x, y, 0.1, 3.2, 0.03, timber_dk, verts=6)
    rbox(f'st_nobori_{k}', x + 0.04, y - 0.02, 1.2, x + 0.5, y + 0.02, 3.05, flag_red, r=0.01)
    rbox(f'st_nobori_head_{k}', x + 0.04, y - 0.03, 2.75, x + 0.5, y + 0.03, 3.05, flag_white, r=0.01)
    clay.text(f'st_nobori_text_{k}', '奉納', x + 0.27, y - 0.04, 2.1, 0.2, flag_white)
    R.sway(x, y - 0.1, 1.2, x + 0.55, y + 0.1, 3.1, amp=1.6, hang=True)
# the camphor tree that shades the precinct, and a hedge closing the west edge
tp.tree(R, 'st_camphor', SX + 3.0, D + 3.4, 0.0, 7.2, 4.4, [camphor, camphor_dk, leaves], bark, lean=-0.2, n_clumps=20, rng=RNG, depth=1.6)
cyl('st_camphor_rope', SX + 3.0, D + 3.4, 1.2, 1.42, 0.52, rope, verts=24)
for k in range(10):
    blob(f'st_hedge_{k}', -3.0 + k * 0.32, D - 0.5 + k * 0.42, 0.55, 0.9, 0.8, 1.0, leaves_dk if k % 2 else camphor_dk)
tp.tree(R, 'st_west_tree', -4.6, D + 1.4, 0.0, 6.0, 3.6, [leaves, leaves_dk, leaves_lt], bark, lean=0.25, n_clumps=14, rng=RNG)
# a hydrangea row and a bucket at the tamagaki
for k, x in enumerate((-1.2, 0.5, 8.0)):
    tp.hydrangea(R, f'st_shrine_hydr_{k}', x, D - 1.35, 0.55, [hydr_b, hydr_v, hydr_p], size=0.9)
cyl('st_bucket', 2.2, D - 1.2, 0.12, 0.5, 0.2, bucket_blue, verts=16, r_top=0.23)
# the town notice board (keijiban) on the west sidewalk
NX, NY = 0.9, D - 2.35
for s in (-1, 1):
    cyl(f'st_board_leg_{s}', NX + s * 0.85, NY, 0.12, 2.3, 0.05, timber_dk, verts=8)
rbox('st_board_back', NX - 0.95, NY - 0.05, 1.05, NX + 0.95, NY + 0.05, 2.15, cork, r=0.03)
rbox('st_board_frame', NX - 1.0, NY - 0.07, 2.1, NX + 1.0, NY + 0.08, 2.2, timber_dk, r=0.02)
rbox('st_board_roof', NX - 1.15, NY - 0.3, 2.2, NX + 1.15, NY + 0.15, 2.32, kawara_g, r=0.04)
for k, (x, z, w, h) in enumerate(((-0.75, 1.2, 0.5, 0.65), (-0.18, 1.35, 0.42, 0.55), (0.3, 1.15, 0.55, 0.42), (0.3, 1.62, 0.45, 0.4),
                                  (-0.72, 1.9, 0.38, 0.16), (-0.18, 1.95, 0.34, 0.12))):
    rbox(f'st_board_note_{k}', NX + x, NY - 0.09, z, NX + x + w, NY - 0.06, z + h, notes[k], r=0.01)
    for j in range(int(h / 0.12)):
        if z + h - 0.12 - j * 0.1 > z + 0.06:
            rbox(f'st_board_line_{k}_{j}', NX + x + 0.06, NY - 0.1, z + h - 0.12 - j * 0.1, NX + x + w * (0.6 + 0.3 * (j % 2)), NY - 0.095,
                 z + h - 0.1 - j * 0.1, ink, r=0.002)
clay.text('st_board_title', 'お知らせ', NX - 0.4, NY - 0.1, 1.98, 0.13, ink)
# the round red post box in front of the bathhouse planter
PX, PY = 11.5, D - 2.45
cyl('st_post_body', PX, PY, 0.12, 1.45, 0.3, post_red, verts=28)
blob('st_post_cap', PX, PY, 1.5, 0.68, 0.68, 0.24, post_red)
rbox('st_post_slot', PX - 0.17, PY - 0.31, 1.18, PX + 0.17, PY - 0.27, 1.25, black, r=0.01)
rbox('st_post_plate', PX - 0.12, PY - 0.31, 0.7, PX + 0.12, PY - 0.28, 1.0, M['white'], r=0.01)
cyl('st_post_foot', PX, PY, 0.1, 0.2, 0.34, M['charcoal'], verts=28)
clay.text('st_post_mark', '〒', PX, PY - 0.32, 0.85, 0.16, post_red)
# a street lamp on a concrete pole where the shrine path meets the road
for i, (x, y) in enumerate(((-1.6, D - 2.2), (36.7, D - 1.8), (63.4, D - 1.75))):
    cyl(f'st_lamp_pole_{i}', x, y, 0.12, 5.2, 0.09, pole, verts=12, r_top=0.07)
    tp.rod(f'st_lamp_arm_{i}', (x, y, 5.0), (x + 0.75, y - 0.35, 5.35), 0.05, metal, verts=8)
    rbox(f'st_lamp_head_{i}', x + 0.5, y - 0.55, 5.2, x + 1.1, y - 0.2, 5.4, metal, r=0.05)
    rbox(f'st_lamp_glass_{i}', x + 0.56, y - 0.5, 5.14, x + 1.04, y - 0.25, 5.22, lamp_glow, r=0.03)
    clay.point_light(f'st_lamp_light_{i}', (x + 0.8, y - 0.6, 4.8), 40, color=(1, 0.86, 0.62), radius=0.2)
    R.glow(x + 0.8, y - 0.4, 5.1)

# ================================================================ the corner (cols 36..41): farm path, jizo hut, mirror
# the gravel farm path heading north between the grocery and the pachinko hall, a bit of grass either side
rbox('st_farm_path', 37.2, D - 2.0, 0.0, 41.4, D + 9.0, 0.1, gravel, r=0.05)
for k in range(14):
    blob(f'st_path_rut_{k}', 38.4 + (k % 2) * 1.6, D - 1.4 + k * 0.7, 0.1, 0.35, 0.55, 0.02, gravel_dk)
for side, x in (('l', 36.8), ('r', 41.8)):
    for k in range(16):
        blob(f'st_verge_{side}_{k}', x + RNG.uniform(-0.2, 0.2), D - 1.6 + k * 0.62, 0.15, 0.6, 0.5, 0.35 + RNG.uniform(0, 0.25), grass)
for k in range(7):                                             # cosmos and sunflowers on the verge
    x = 36.9 + (k % 2) * 0.2
    y = D + 0.6 + k * 0.9
    cyl(f'st_cosmos_stem_{k}', x, y, 0.1, 1.0 + 0.2 * (k % 3), 0.015, grass, verts=4)
    blob(f'st_cosmos_{k}', x, y, 1.05 + 0.2 * (k % 3), 0.2, 0.05, 0.2, cosmos if k % 3 else sunflower)
# Jizo in a little wooden hut, with a red bib, a cap, flowers and a cup of water
JX, JY = 39.3, D - 1.0
rbox('st_jizo_base', JX - 0.7, JY - 0.6, 0.1, JX + 0.7, JY + 0.5, 0.42, granite_dk, r=0.05)
for s in (-1, 1):
    rbox(f'st_jizo_post_{s}', JX + s * 0.62 - 0.06, JY - 0.55, 0.42, JX + s * 0.62 + 0.06, JY - 0.43, 2.0, wood_old, r=0.02)
    rbox(f'st_jizo_post_b_{s}', JX + s * 0.62 - 0.06, JY + 0.32, 0.42, JX + s * 0.62 + 0.06, JY + 0.44, 2.0, wood_old, r=0.02)
rbox('st_jizo_back', JX - 0.62, JY + 0.38, 0.42, JX + 0.62, JY + 0.46, 1.95, wood_old, r=0.02)
ob = rbox('st_jizo_roof_l', -0.48, -0.7, -0.05, 0.48, 0.7, 0.05, kawara_g, r=0.04)
ob.location, ob.rotation_euler.y = (JX - 0.38, JY - 0.05, 2.18), 0.55
ob = rbox('st_jizo_roof_r', -0.48, -0.7, -0.05, 0.48, 0.7, 0.05, kawara_g, r=0.04)
ob.location, ob.rotation_euler.y = (JX + 0.38, JY - 0.05, 2.18), -0.55
rbox('st_jizo_ridge', JX - 0.07, JY - 0.75, 2.36, JX + 0.07, JY + 0.65, 2.46, kawara_g, r=0.03)
blob('st_jizo_body', JX, JY - 0.05, 0.85, 0.42, 0.36, 0.85, granite)
blob('st_jizo_head', JX, JY - 0.08, 1.42, 0.3, 0.28, 0.32, granite)
blob('st_jizo_cap', JX, JY - 0.06, 1.58, 0.34, 0.3, 0.16, bib_red)
blob('st_jizo_bib', JX, JY - 0.2, 1.1, 0.4, 0.12, 0.28, bib_red)
for s in (-1, 1):
    cyl(f'st_jizo_vase_{s}', JX + s * 0.48, JY - 0.4, 0.42, 0.68, 0.07, M['celadon'], verts=10)
    blob(f'st_jizo_flower_{s}', JX + s * 0.48, JY - 0.42, 0.8, 0.18, 0.12, 0.18, cosmos if s < 0 else sunflower)
cyl('st_jizo_cup', JX, JY - 0.45, 0.42, 0.52, 0.05, M['white'], verts=10)
for k in range(3):                                             # little pinwheels in the gravel
    x = JX - 0.5 + k * 0.5
    cyl(f'st_pinwheel_stick_{k}', x, JY - 0.75, 0.1, 0.62, 0.012, timber, verts=4)
    for j in range(4):
        blob(f'st_pinwheel_{k}_{j}', x + 0.07 * math.cos(j * 1.57), JY - 0.78, 0.62 + 0.07 * math.sin(j * 1.57), 0.1, 0.02, 0.06,
             (flag_red, sunflower, bucket_blue, cosmos)[(j + k) % 4], rot=(0, j * 1.57, 0))
# a low concrete block wall along the far side of the path, wire fence, and a field sign
cblock = R.mat('st_cblock', '#cfc6b6', rough=0.85, bump=0.6, scale=8)
for k in range(5):
    rbox(f'st_cblock_{k}', 41.45, D - 1.6 + k * 0.8, 0.1, 41.75, D - 0.85 + k * 0.8, 0.9, cblock, r=0.03)
rbox('st_field_sign', 37.4, D + 1.6, 0.9, 38.4, D + 1.66, 1.5, M['white'], r=0.03)
cyl('st_field_sign_post', 37.9, D + 1.7, 0.1, 1.0, 0.04, timber_dk, verts=6)
clay.text('st_field_sign_text', 'たんぼ', 37.9, D + 1.58, 1.2, 0.18, ink)
# the corner gets the long wire run's last pole and a scarecrow out in the field
tp.utility_pole(R, 'st_util_pole_c', 41.0, D - 0.5, 9.4, pole, yellow_band, black, metal, timber_dk, trim)
# one run of wires along the whole street, pole to pole (the back street's poles stand a little higher)
WIRE_POLES = [(X0, D - 0.3, 8.75), (TOWN_DX + 10.65, D - 0.3, 8.75), (41.0, D - 0.5, 8.75),
              (LANES_DX + 7.65, LANES_DY + 10.35, 9.35), (LANES_DX + 23.5, LANES_DY + 9.55, 9.35), (X1, D - 1.0, 9.35)]
for k, dz in enumerate((0.0, -0.3, -0.6)):
    for s in range(len(WIRE_POLES) - 1):
        (xa, ya, za), (xb, yb, zb) = WIRE_POLES[s], WIRE_POLES[s + 1]
        n = 10
        for j in range(n):
            a0, a1 = j / n, (j + 1) / n
            p0 = (xa + (xb - xa) * a0, ya + (yb - ya) * a0, za + (zb - za) * a0 + dz - 0.5 * 4 * a0 * (1 - a0))
            p1 = (xa + (xb - xa) * a1, ya + (yb - ya) * a1, za + (zb - za) * a1 + dz - 0.5 * 4 * a1 * (1 - a1))
            tp.rod(f'st_wire_{k}_{s}_{j}', p0, p1, 0.018, black, verts=5)
SCX, SCY = 44.0, D + 4.0
cyl('st_scarecrow_post', SCX, SCY, 0.0, 2.2, 0.05, timber, verts=6)
rbox('st_scarecrow_arms', SCX - 0.7, SCY - 0.04, 1.6, SCX + 0.7, SCY + 0.04, 1.68, timber, r=0.02)
blob('st_scarecrow_head', SCX, SCY, 2.15, 0.34, 0.3, 0.34, flag_white)
blob('st_scarecrow_hat', SCX, SCY, 2.35, 0.7, 0.6, 0.12, rope)
rbox('st_scarecrow_coat', SCX - 0.45, SCY - 0.12, 1.05, SCX + 0.45, SCY + 0.12, 1.75, bucket_blue, r=0.08)
# a bigger tree behind the corner (shared by the grocery and the hall)
tp.tree(R, 'st_corner_tree', 37.0, D + 3.0, 0.0, 6.4, 4.0, [leaves, leaves_dk, leaves_lt], bark, lean=0.15, n_clumps=16, rng=RNG)

# ================================================================ back street extras: a parked kei truck, a bench and a cat
truck_w = R.mat('st_truck_white', '#eeeae2', rough=0.3, coat=0.8, bump=0.1)
truck_glass = R.mat('st_truck_glass', '#7a98a8', rough=0.1, coat=1.0)
tire = R.mat('st_tire', '#2a2828', rough=0.7, bump=0.4, scale=20)
KX, KY = 50.0, 1.35                                           # parked on the lane, nose to the west
rbox('st_kei_bed_floor', KX + 0.2, KY - 0.75, 0.45, KX + 2.6, KY + 0.75, 0.62, truck_w, r=0.05)
for yy in (KY - 0.78, KY + 0.68):
    rbox(f'st_kei_side_{yy:.1f}', KX + 0.2, yy, 0.62, KX + 2.6, yy + 0.1, 1.05, truck_w, r=0.03)
rbox('st_kei_tail', KX + 2.5, KY - 0.75, 0.62, KX + 2.62, KY + 0.75, 1.05, truck_w, r=0.03)
rbox('st_kei_cab', KX - 1.25, KY - 0.75, 0.45, KX + 0.25, KY + 0.75, 1.95, truck_w, r=0.18)
rbox('st_kei_window', KX - 0.9, KY - 0.77, 1.25, KX + 0.1, KY - 0.7, 1.82, truck_glass, r=0.05)
rbox('st_kei_bumper', KX - 1.32, KY - 0.72, 0.35, KX - 1.2, KY + 0.72, 0.62, metal, r=0.04)
blob('st_kei_lamp', KX - 1.28, KY - 0.55, 0.85, 0.06, 0.2, 0.18, lamp_glow)
for x in (KX - 0.65, KX + 1.9):
    for yy in (KY - 0.75, KY + 0.75):
        cyl(f'st_kei_tire_{x:.1f}_{yy:.1f}', x, yy, 0.18, 0.42, 0.3, tire, verts=20, rot=(math.pi / 2, 0, 0))
for k, (dx, m_) in enumerate(((0.6, R.M['green']), (1.3, crate_ := R.mat('st_crate', '#e0c43a', rough=0.55)), (1.95, R.M['green']))):
    rbox(f'st_kei_crate_{k}', KX + dx - 0.3, KY - 0.35, 0.62, KX + dx + 0.3, KY + 0.35, 1.0, m_, r=0.04)
    for j in range(3):
        blob(f'st_kei_veg_{k}_{j}', KX + dx - 0.15 + j * 0.15, KY - 0.1 + (j % 2) * 0.2, 1.04, 0.2, 0.2, 0.16,
             (cosmos, sunflower, grass)[(k + j) % 3])
BX = 49.2                                                      # a wooden bench and two planters on the deep paving
for k, dy in enumerate((0.0, 0.42)):
    rbox(f'st_bench_slat_{k}', BX, 8.08 + dy, 0.55, BX + 1.7, 8.36 + dy, 0.62, timber, r=0.03)
rbox('st_bench_back', BX, 8.78, 0.75, BX + 1.7, 8.88, 1.15, timber, r=0.03)
for x in (BX + 0.15, BX + 1.55):
    rbox(f'st_bench_leg_{x:.1f}', x - 0.06, 8.12, 0.12, x + 0.06, 8.84, 0.55, M['charcoal'], r=0.02)
for k, x in enumerate((BX - 0.55, BX + 2.25)):
    cyl(f'st_planter_{k}', x, 8.48, 0.12, 0.75, 0.32, terracotta_ := R.mat('st_terracotta', '#c07a58', rough=0.6, bump=0.5), verts=16, r_top=0.38)
    tp.hydrangea(R, f'st_planter_hydr_{k}', x, 8.48, 0.95, [hydr_b, hydr_p, hydr_v], size=0.85)
cat = R.mat('st_cat', '#e8a860', rough=0.8, bump=0.6, scale=30, sheen=0.5)
blob('st_cat_body', BX + 0.95, 8.38, 0.78, 0.55, 0.32, 0.26, cat)                # a ginger cat asleep on the bench
blob('st_cat_head', BX + 0.6, 8.33, 0.84, 0.26, 0.24, 0.2, cat)
for e in (-1, 1):
    blob(f'st_cat_ear_{e}', BX + 0.6 + e * 0.07, 8.33, 0.96, 0.07, 0.05, 0.08, cat)
blob('st_cat_tail', BX + 1.3, 8.23, 0.72, 0.4, 0.1, 0.08, cat)

# ================================================================ east end: the river path
for k in range(8):                                             # stepping stones off the paving toward the river
    blob(f'st_river_step_{k}', C + 0.6 + k * 0.7, 5.6 - k * 0.25, 0.1, 0.55, 0.4, 0.1, granite)
rbox('st_east_grass', C + 0.3, CURB_LANE, 0.0, X1, D + 0.6, 0.1, grass, r=0.04)
for k in range(12):
    blob(f'st_east_bush_{k}', C + 1.2 + (k % 4) * 0.9, D - 0.4 - (k // 4) * 2.6, 0.5, 1.0, 0.8, 0.9, leaves_dk if k % 2 else camphor_dk)
rbox('st_river_sign', C + 0.5, 7.2, 1.1, C + 1.6, 7.26, 1.65, M['white'], r=0.03)
cyl('st_river_sign_post', C + 1.05, 7.3, 0.1, 1.2, 0.04, timber_dk, verts=6)
clay.text('st_river_sign_text', '川辺 →', C + 1.05, 7.18, 1.33, 0.17, ink)
tp.tree(R, 'st_east_tree', C + 3.4, D + 0.6, 0.0, 6.4, 3.8, [leaves, leaves_dk, leaves_lt], bark, lean=-0.25, n_clumps=14, rng=RNG)

# ================================================================ lights, map, camera
R.lights(key=4.3, fill=420, rim=270)

blocks = list(town.blocks) + list(lanes.blocks)
blocks += [('shrine-precinct', 0.0, D - 2.0, TOWN_DX, D),
           ('notice-board', 0.0, D - 3.0, 2.0, D - 2.0), ('post-box', 11.0, D - 3.0, 12.0, D - 2.0),
           ('bench', 48.0, 8.0, 52.0, 9.0),
           ('corner-jizo', 36.0, D - 2.0, SPLIT, D),
           ('lanes-backs', LANES_DX, D - 2.0, C, D),
           ('road-far-west', 0.0, 0.0, TOWN_DX, CURB_ROAD), ('road-corner', 36.0, 0.0, SPLIT, CURB_ROAD),
           ('lane-road', SPLIT, 0.0, C, CURB_LANE), ('lane-pole-east', 65.0, 12.0, 66.0, 13.0)]

spots = []
for sp in town.spots:
    if sp['id'] == 'lanes-door':
        continue
    sp = dict(sp, at=[sp['at'][0] + TOWN_DX, sp['at'][1]])
    if 'fixture3d' in sp:
        sp['fixture3d'] = town.o(sp['fixture3d'])
        sp['fixture3d'] = (sp['fixture3d'][0], sp['fixture3d'][1] + SOUTH, sp['fixture3d'][2])
    spots.append(sp)
for sp in lanes.spots:
    if sp['id'] in ('entry', 'road-door'):
        continue
    sp = dict(sp, at=[sp['at'][0] + LANES_DX, sp['at'][1] + 2])
    spots.append(sp)
byid = {sp['id']: sp for sp in spots}
byid['entry']['label'], byid['entry']['note'] = '県道沿いの歩道', '銭湯の前から、裏通りの店まで続く一本の通り。'
new_spots = [
    {'id': 'shrine', 'label': '小さなお稲荷さん', 'at': [4, 2],
     'note': '朱い鳥居の奥に、苔むした祠と白いきつね。お賽銭箱に十円玉の音がする。'},
    {'id': 'notice-board', 'label': '町内の掲示板', 'at': [1, 3],
     'note': '夏祭りの手伝い募集、迷い猫、ラジオ体操の時間。字の癖で誰が書いたか分かる。'},
    {'id': 'postbox', 'label': '丸い郵便ポスト', 'at': [11, 3],
     'note': '昔ながらの丸ポスト。取集は一日二回、最後は夕方の五時。'},
    {'id': 'jizo', 'label': '角のお地蔵さん', 'at': [39, 2],
     'note': '赤い前かけと、だれかが替えた新しい花。風車がからから回っている。'},
    {'id': 'umbrella-stand', 'label': '銭湯前の傘立て', 'at': [20, 3],
     'note': '紺と赤の傘が一本ずつ。どちらも柄がすっかり手の形になじんでいる。湯上がりに忘れていく人が多いらしい。'},
    {'id': 'capsule-machine', 'label': 'カプセル自販機', 'at': [44, 3],
     'note': '中身は「こね土の湯 ミニ湯桶」。百円玉を入れてハンドルを回すと、カタンと出てくる。'},
]
spots += new_spots
for oid, pts in list(town.openings.items()) + list(lanes.openings.items()):
    if oid in byid:
        R.openings_world[oid] = pts
R.openings_world['shrine'] = [(SX - TW - 0.2, SY, 0.1), (SX + TW + 0.2, SY, TH + 0.5)]
R.openings_world['jizo'] = [(JX - 0.7, JY - 0.6, 0.1), (JX + 0.7, JY - 0.6, 2.4)]
R.openings_world['notice-board'] = [(NX - 1.0, NY, 1.0), (NX + 1.0, NY, 2.3)]
R.openings_world['postbox'] = [(PX - 0.35, PY - 0.3, 0.1), (PX + 0.35, PY - 0.3, 1.7)]
byid['river-path']['note'] = byid['river-path'].get('note') or '草の間の踏み石を下りると、川辺の小公園。'
# ================================================================ across the road (y < 0 here; rows 15..22 in the map)
# a sidewalk along the far side, then: a canal and paddies (west), the grocery's car park, the road
# running south at the corner, and a small children's park (east). All low, so the street stays in view.
YS = -SOUTH                                                    # front edge of the plate
water = R.mat('st_canal_water', '#8ec4c8', rough=0.15, coat=0.5, bump=0.2, scale=8, emit=clay.hexrgb('#9cc8cc'), emit_strength=0.25)
water_dk = R.mat('st_canal_deep', '#b8dcdc', rough=0.2, coat=0.5)
concrete = R.mat('st_concrete', '#c9c0b0', rough=0.85, bump=0.6, scale=8)
concrete_dk = R.mat('st_concrete_dark', '#aaa292', rough=0.85, bump=0.7, scale=8)
earth = R.mat('st_park_earth', '#d8c49e', rough=0.95, bump=0.8, scale=24)
sand = R.mat('st_sand', '#ecd8a8', rough=0.95, bump=1.0, scale=40)
rail_green = R.mat('st_rail_green', '#6f9a7a', rough=0.35, coat=0.6)
swing_red = R.mat('st_swing_red', '#d8573e', rough=0.35, coat=0.6)
slide_yellow = R.mat('st_slide_yellow', '#eec04a', rough=0.25, coat=0.8)
slide_blue = R.mat('st_slide_blue', '#5a8cc8', rough=0.3, coat=0.7)
car_cols = [R.mat(f'st_car_{i}', h, rough=0.25, coat=0.9, bump=0.1) for i, h in enumerate(('#e8e2d4', '#9cc4c8', '#e6a07a'))]
car_glass = R.mat('st_car_glass', '#6d8c9c', rough=0.08, coat=1.0)
rbox('st_base_south', X0, YS - 0.6, -1.2, X1, -0.55, -0.15, M['stone'], r=0.08)
rbox('st_road_south', X0, -1.0, -0.2, X1, -0.55, 0.0, asphalt, r=0.03)          # the road reaches its far curb
for i in range(int((X1 - X0) / 1.6)):                             # far curb
    x = X0 + i * 1.6
    if not (36.0 < x + 0.8 < SPLIT):
        rbox(f'st_curb_s_{i}', x + 0.03, -1.4, -0.2, x + 1.57, -1.0, 0.22, curb, r=0.05)
slabs('st_slab_s', X0, 36.0, ((-3.0, -1.4),), (slab_a, slab_b))
slabs('st_slab_se', SPLIT, X1, ((-3.0, -1.4),), (slab_c, slab_d), sl=1.6)
rbox('st_zebra_s', 30.9, -0.95, 0.0, 33.9, -0.3, 0.025, paint, r=0.02)          # the zebra reaches the far curb
for i in range(3):                                             # and a crossing over the back lane
    y = -0.3 + i * 1.1
    rbox(f'st_lane_zebra_{i}', 55.1, y, 0.0, 57.9, y + 0.6, 0.025, paint, r=0.02)
# ---- the road heads south at the corner (cols 36..41), with its centre line
rbox('st_road_south_arm', 36.0, YS - 0.6, -0.2, SPLIT, -0.9, 0.0, asphalt, r=0.03)
for k in range(2):
    rbox(f'st_south_dash_{k}', 38.93, YS + 0.2 + k * 2.4, 0.0, 39.07, YS + 1.6 + k * 2.4, 0.02, paint, r=0.01)
for x in (36.0, SPLIT - 0.3):                                 # its kerbs stop for a crossing on the far sidewalk line
    rbox(f'st_south_arm_curb_{x}', x - 0.05, YS - 0.6, -0.2, x + 0.3, -3.1, 0.21, curb, r=0.05)
for i in range(5):
    x = 36.45 + i * 1.08
    rbox(f'st_arm_zebra_{i}', x, -2.9, 0.0, x + 0.6, -1.1, 0.025, paint, r=0.02)
# ---- west: irrigation canal with a stone bridge, paddies beyond and a levee path to the front
CW0, CW1 = -6.0, -3.4                                          # canal (water) between these y
rbox('st_canal_bed', X0, CW0 - 0.3, -1.1, 26.0, CW1 + 0.3, -0.7, concrete_dk, r=0.04)
rbox('st_canal_water', X0, CW0, -0.75, 26.0, CW1, -0.2, water, r=0.02)
for k in range(9):                                             # slow ripples
    blob(f'st_canal_ripple_{k}', X0 + 4 + k * 3.7, (CW0 + CW1) / 2 + RNG.uniform(-0.6, 0.6), -0.19, 1.2, 0.18, 0.02, water_dk)
for y0, y1, nm in ((CW1, CW1 + 0.4, 'n'), (CW0 - 0.4, CW0, 's')):
    rbox(f'st_canal_wall_{nm}', X0, y0, -0.8, 26.0, y1, 0.25, concrete, r=0.05)
for k in range(int((26.0 - X0) / 2.0)):                       # a low pipe railing on the sidewalk side
    x = X0 + 1.0 + k * 2.0
    if not 5.4 < x < 8.6:
        cyl(f'st_canal_post_{k}', x, CW1 + 0.25, 0.2, 0.95, 0.045, rail_green, verts=8)
rbox('st_canal_rail_w', X0, CW1 + 0.2, 0.85, 5.4, CW1 + 0.3, 0.95, rail_green, r=0.03)
rbox('st_canal_rail_e', 8.6, CW1 + 0.2, 0.85, 26.0, CW1 + 0.3, 0.95, rail_green, r=0.03)
rbox('st_bridge', 5.6, CW0 - 0.5, 0.0, 8.4, CW1 + 0.5, 0.28, granite, r=0.06)    # stone slab bridge, cols 6..7
for x in (5.6, 8.2):
    rbox(f'st_bridge_kerb_{x}', x, CW0 - 0.5, 0.28, x + 0.2, CW1 + 0.5, 0.5, granite_dk, r=0.04)
rbox('st_paddy_s', X0, YS - 0.6, -0.3, 26.0, CW0 - 0.4, -0.05, paddy, r=0.02)
for k in range(3):
    rbox(f'st_paddy_s_row_{k}', X0, CW0 - 0.9 - k * 0.8, -0.05, 26.0, CW0 - 0.84 - k * 0.8, 0.06, paddy_row, r=0.02)
for i in range(70):                                            # young rice in rows
    x = X0 + 1.0 + (i % 35) * 1.15
    if 5.3 < x < 8.7:
        continue
    y = CW0 - 0.9 - (i // 35) * 1.1
    for j in range(3):
        blob(f'st_rice_s_{i}_{j}', x + j * 0.22, y, 0.15, 0.12, 0.12, 0.45 + RNG.uniform(0, 0.15), rice if (i + j) % 3 else rice_dk)
rbox('st_levee_path', 5.7, YS - 0.6, -0.1, 8.3, CW0 - 0.4, 0.14, levee, r=0.08)     # the levee path to the front
for k in range(6):
    blob(f'st_levee_grass_{k}', 5.8 + (k % 2) * 2.4, CW0 - 0.8 - k * 0.35, 0.18, 0.35, 0.3, 0.22, grass)
blob('st_heron_s_body', 14.0, CW0 - 1.5, 0.45, 0.32, 0.18, 0.22, fox_white)          # a heron fishing in the paddy
blob('st_heron_s_neck', 14.13, CW0 - 1.5, 0.68, 0.07, 0.07, 0.28, fox_white)
cyl('st_heron_s_leg', 14.0, CW0 - 1.5, -0.1, 0.35, 0.015, black, verts=4)
blob('st_frog', 19.0, CW1 + 0.15, 0.3, 0.16, 0.12, 0.1, R.mat('st_frog', '#7aa848', rough=0.3, coat=0.6))
# ---- middle: the grocery's car park, opposite the shop (cols 26..35)
rbox('st_lot', 26.0, YS - 0.6, -0.2, 36.0, -3.0, 0.02, asphalt_lane, r=0.03)
rbox('st_lot_kerb_w', 25.9, YS - 0.6, -0.2, 26.2, -3.0, 0.2, curb, r=0.04)
for k in range(5):                                             # stalls, nose toward the camera
    x = 26.6 + k * 1.9
    rbox(f'st_stall_line_{k}', x, YS + 0.2, 0.02, x + 0.1, -4.6, 0.035, paint, r=0.005)
    rbox(f'st_wheel_stop_{k}', x + 0.4, YS + 0.6, 0.02, x + 1.5, YS + 0.85, 0.16, concrete, r=0.04)
rbox('st_stall_line_end', 26.6 + 5 * 1.9, YS + 0.2, 0.02, 26.7 + 5 * 1.9, -4.6, 0.035, paint, r=0.005)


def kei_car(name, x, y, body):
    """A little boxy kei car facing the camera."""
    rbox(f'{name}_body', x - 0.72, y - 1.35, 0.22, x + 0.72, y + 1.35, 0.95, body, r=0.18)
    rbox(f'{name}_cabin', x - 0.66, y - 0.85, 0.9, x + 0.66, y + 1.25, 1.62, body, r=0.2)
    rbox(f'{name}_windscreen', x - 0.58, y - 0.88, 1.0, x + 0.58, y - 0.8, 1.52, car_glass, r=0.05)
    for s in (-1, 1):
        rbox(f'{name}_side_glass_{s}', x + s * 0.67 - 0.02, y - 0.6, 1.02, x + s * 0.67 + 0.02, y + 1.05, 1.5, car_glass, r=0.03)
        blob(f'{name}_lamp_{s}', x + s * 0.48, y - 1.36, 0.7, 0.24, 0.05, 0.14, lamp_glow)
        for yy in (y - 0.85, y + 0.9):
            cyl(f'{name}_tire_{s}_{yy:.1f}', x + s * 0.62, yy, 0.18, 0.42, 0.28, tire, verts=18, rot=(0, math.pi / 2, 0))
    rbox(f'{name}_bumper', x - 0.74, y - 1.42, 0.25, x + 0.74, y - 1.3, 0.45, metal, r=0.04)
    rbox(f'{name}_plate', x - 0.22, y - 1.44, 0.3, x + 0.22, y - 1.42, 0.45, M['white'], r=0.01)


kei_car('st_car_a', 27.55, YS + 2.3, car_cols[0])
kei_car('st_car_b', 31.35, YS + 2.3, car_cols[1])
for k in range(3):                                             # shopping cart corral, bicycle rack
    rbox(f'st_cart_{k}', 34.0 + k * 0.12, -4.4 + k * 0.05, 0.25, 34.9 + k * 0.12, -3.6 + k * 0.05, 0.85, metal, r=0.05)
rbox('st_cart_rail', 33.8, -4.6, 0.95, 35.2, -4.5, 1.02, rail_green, r=0.02)
for k in range(5):
    torus(f'st_bike_rack_{k}', 27.0 + k * 0.5, -3.5, 0.4, 0.3, 0.03, metal, rot=(math.pi / 2, 0, math.pi / 2))
tp.bicycle(R, 'st_bike_s', 27.85, -3.7, bike_ := R.mat('st_bike_red', '#c86a5a', rough=0.3, coat=0.6), black, metal, basket=metal, s=0.95)
sign_board = R.mat('st_lot_sign', '#4f8f5f', rough=0.5, coat=0.4)
cyl('st_lot_sign_post', 26.6, -3.4, 0.0, 1.6, 0.04, metal, verts=8)
rbox('st_lot_sign', 26.1, -3.46, 1.2, 27.1, -3.4, 1.8, sign_board, r=0.04)
clay.text('st_lot_sign_text', 'P', 26.6, -3.48, 1.34, 0.36, M['white'])
# ---- east: a small park opposite the back street (cols 42..65)
rbox('st_park', SPLIT, YS - 0.6, -0.2, X1, -3.0, 0.08, earth, r=0.04)
for k in range(int((X1 - SPLIT) / 0.6)):                      # low hedge, gap for the gate at cols 50..52
    x = SPLIT + 0.3 + k * 0.6
    if 49.8 < x < 52.4 or x > C + 0.5:
        continue
    blob(f'st_park_hedge_{k}', x, -3.25, 0.4, 0.75, 0.55, 0.65, leaves_dk if k % 2 else camphor_dk)
for x in (49.8, 52.2):
    rbox(f'st_gate_post_{x}', x - 0.12, -3.4, 0.0, x + 0.12, -3.1, 0.9, concrete, r=0.03)
rbox('st_park_sign', 52.4, -3.1, 0.55, 53.6, -3.04, 1.05, M['white'], r=0.03)
clay.text('st_park_sign_text', 'こども公園', 53.0, -3.12, 0.72, 0.16, ink)
# swings (cols 44..47)
for x in (44.0, 47.6):
    for dy in (-0.45, 0.45):
        tp.rod(f'st_swing_leg_{x}_{dy}', (x, -5.4 + dy, 0.05), (x, -5.4, 2.3), 0.05, swing_red, verts=8)
tp.rod('st_swing_bar', (43.8, -5.4, 2.32), (47.8, -5.4, 2.32), 0.06, swing_red, verts=10)
for k, x in enumerate((44.9, 46.7)):
    for dx in (-0.25, 0.25):
        tp.rod(f'st_swing_chain_{k}_{dx}', (x + dx, -5.4, 2.28), (x + dx, -5.4, 0.62), 0.012, metal, verts=4)
    rbox(f'st_swing_seat_{k}', x - 0.32, -5.55, 0.55, x + 0.32, -5.25, 0.64, slide_yellow, r=0.03)
R.sway(44.5, -5.6, 0.5, 47.2, -5.2, 2.3, amp=1.0, hang=True)
# slide (cols 54..57)
rbox('st_slide_deck', 54.0, -5.6, 1.4, 55.0, -4.6, 1.52, slide_blue, r=0.04)
for x in (54.05, 54.95):
    for y in (-5.55, -4.65):
        cyl(f'st_slide_post_{x}_{y}', x, y, 0.05, 1.45, 0.05, slide_blue, verts=8)
for k in range(5):
    rbox(f'st_slide_rung_{k}', 54.05, -4.6 + 0.02, 0.25 + k * 0.27, 54.95, -4.56, 0.31 + k * 0.27, metal, r=0.01)
ob = rbox('st_slide_chute', -1.3, -0.42, -0.04, 1.3, 0.42, 0.04, slide_yellow, r=0.04)
ob.location, ob.rotation_euler.y = (56.1, -5.1, 0.78), 0.52
for s in (-1, 1):
    ob = rbox(f'st_slide_side_{s}', -1.3, -0.04, -0.06, 1.3, 0.04, 0.12, slide_yellow, r=0.02)
    ob.location, ob.rotation_euler.y = (56.1, -5.1 + s * 0.42, 0.86), 0.52
# sandbox with a bucket and spade (cols 59..62)
rbox('st_sandbox_rim', 59.0, -6.8, 0.0, 62.4, -4.4, 0.32, timber, r=0.05)
rbox('st_sandbox_sand', 59.2, -6.6, 0.0, 62.2, -4.6, 0.3, sand, r=0.04)
for k in range(4):
    blob(f'st_sand_mound_{k}', 59.8 + k * 0.7, -5.6 + 0.3 * math.sin(k * 2), 0.32, 0.6, 0.5, 0.18, sand)
cyl('st_sand_bucket', 60.4, -5.0, 0.3, 0.55, 0.14, swing_red, verts=12, r_top=0.17)
rbox('st_sand_spade', 61.2, -5.4, 0.32, 61.3, -4.9, 0.36, slide_blue, r=0.01)
# a bench, a drinking fountain and a clock pole
for k, dy in enumerate((0.0, 0.42)):
    rbox(f'st_park_bench_slat_{k}', 63.6, -6.4 + dy, 0.5, 65.2, -6.1 + dy, 0.57, timber, r=0.03)
for x in (63.75, 65.05):
    rbox(f'st_park_bench_leg_{x}', x - 0.06, -6.4, 0.08, x + 0.06, -5.7, 0.5, M['charcoal'], r=0.02)
cyl('st_fountain', 48.6, -6.2, 0.05, 0.95, 0.2, concrete, verts=16, r_top=0.16)
cyl('st_fountain_bowl', 48.6, -6.2, 0.95, 1.08, 0.3, concrete, verts=16)
blob('st_fountain_tap', 48.6, -6.25, 1.12, 0.06, 0.06, 0.06, metal)
cyl('st_clock_pole', 52.0, -7.0, 0.05, 3.1, 0.06, metal, verts=10)
# the sorting bin (paper | bottles) just inside the gate, from the prop library (street/, by dot);
# about 1.1 scene units per metre, like the parked kei cars
import kit  # noqa: E402
kit.put('street', 'park-sorting-bin', (53.05, -4.75, 0.0), units=0.9, name='st_park_bin_a')
kit.put('street', 'park-payphone', (49.5, -4.7, 0.0), units=0.59, name='st_park_payphone_a')   # the other side of the gate
# street props 03 (dot): an umbrella stand by the bathhouse noren (clear of the entrance steps), a capsule toy machine by the pachinko doors
kit.put('street', 'bath-umbrella-stand', (20.6, 12.4, 0.0), units=0.57, name='st_bath_umbrella_stand_a')
kit.put('street', 'capsule-machine', (44.5, 12.45, 0.0), units=0.54, name='st_capsule_machine_a')
blob('st_clock', 52.0, -7.0, 3.15, 0.6, 0.18, 0.6, M['white'])
rbox('st_clock_hand_h', 51.98, -7.1, 3.12, 52.02, -7.09, 3.32, ink, r=0.005)
rbox('st_clock_hand_m', 52.0, -7.1, 3.13, 52.22, -7.09, 3.17, ink, r=0.005)
for k in range(6):                                             # little flower clumps along the park's edge
    blob(f'st_park_flowers_{k}', 43.0 + k * 3.7, -7.6, 0.25, 0.5, 0.3, 0.3, (cosmos, sunflower, hydr_v)[k % 3])
# ---- far west and far east ends of the south side
for k in range(8):
    blob(f'st_south_bush_e_{k}', C + 0.8 + (k % 3) * 0.9, -3.4 - (k // 3) * 1.8, 0.5, 1.0, 0.8, 0.9, leaves_dk if k % 2 else camphor_dk)
# a street lamp on the far sidewalk by the crosswalk, facing back over the road
cyl('st_lamp_pole_s', 30.2, -2.7, 0.12, 5.2, 0.09, pole, verts=12, r_top=0.07)
tp.rod('st_lamp_arm_s', (30.2, -2.7, 5.0), (30.95, -2.35, 5.35), 0.05, metal, verts=8)
rbox('st_lamp_head_s', 30.7, -2.55, 5.2, 31.3, -2.2, 5.4, metal, r=0.05)
rbox('st_lamp_glass_s', 30.76, -2.5, 5.14, 31.24, -2.25, 5.22, lamp_glow, r=0.03)
clay.point_light('st_lamp_light_s', (31.0, -2.2, 4.8), 40, color=(1, 0.86, 0.62), radius=0.2)
R.glow(31.0, -2.4, 5.1)

blocks += [('road-south-west', 0.0, -1.0, 31.0, 0.0), ('road-south-east', 34.0, -1.0, SPLIT, 0.0),
           ('lane-road-west', SPLIT, 0.0, 55.0, CURB_LANE), ('lane-road-east', 58.0, 0.0, C, CURB_LANE),
           ('lane-road-south', SPLIT, -1.0, 55.0, 0.0), ('lane-road-south-east', 58.0, -1.0, C, 0.0),
           ('road-south-arm', 36.0, YS, SPLIT, -3.0),
           ('canal-west', 0.0, CW0 - 0.4, 6.0, CW1 + 0.4), ('canal-east', 8.0, CW0 - 0.4, 26.0, CW1 + 0.4),
           ('paddies-west', 0.0, YS, 6.0, CW0 - 0.4), ('paddies-east', 8.0, YS, 26.0, CW0 - 0.4),
           ('parked-car-a', 26.8, YS, 28.4, YS + 3.6), ('parked-car-b', 30.6, YS, 32.2, YS + 3.6),
           ('cart-corral', 34.0, -5.0, 36.0, -3.0), ('lot-sign', 26.0, -4.0, 27.0, -3.0),
           ('park-hedge-west', SPLIT, -4.0, 50.0, -3.0), ('park-hedge-east', 52.0, -4.0, C, -3.0),
           ('swings', 44.0, -6.0, 48.0, -5.0), ('slide', 54.0, -6.0, 57.0, -4.0), ('sandbox', 59.0, -7.0, 62.0, -4.0),
           ('park-bench', 63.0, -7.0, 65.0, -6.0), ('fountain', 48.0, -7.0, 49.0, -6.0), ('clock', 52.0, -8.0, 53.0, -7.0)]
blocks = [b for b in blocks if b[0] != 'lane-road']
spots += [
    {'id': 'canal', 'label': '用水路', 'at': [10, 17],
     'note': '田んぼへ水を運ぶ細い用水路。メダカの群れが、影が通るたびにくるっと向きを変える。'},
    {'id': 'levee', 'label': '田んぼのあぜ道', 'at': [7, 21],
     'note': '石橋を渡った先のあぜ道。足もとの土がやわらかくて、稲の匂いが近い。'},
    {'id': 'car-park', 'label': 'スーパーの駐車場', 'at': [29, 18],
     'note': '軽自動車が二台。片方の運転席に、さっき買ったばかりの花束が置いてある。'},
    {'id': 'swing', 'label': '公園のブランコ', 'at': [45, 21],
     'note': '座るとまだ少しあたたかい。だれかがさっきまで漕いでいたらしい。'},
    {'id': 'park-payphone', 'label': '公園入口の緑電話', 'at': [49, 20],
     'note': '緑色の公衆電話。受話器を持ち上げると、ツーという音がちゃんと鳴る。テレホンカードの差し込み口が少し日に焼けている。'},
    {'id': 'park-bin', 'label': '公園の二連ごみ箱', 'at': [53, 20],
     'note': '左が紙、右がボトル。扉はそれぞれ別に開く。ボトル側の丸い口から、ラムネの瓶がのぞいている。'},
    {'id': 'sandbox', 'label': '砂場', 'at': [58, 19],
     'note': '赤いバケツとスコップが置きっぱなし。砂の山には小さなトンネルが掘ってある。'},
]


def shift_world(dy):
    """Move the whole scene back by dy so the grid starts at the plate's front edge (y=0)."""
    for ob in R.scene.objects:            # not bpy.data: a prop-library collection's own meshes move with their instance
        if ob.parent is None:
            ob.location.y += dy
    R.blocking = [(o, x0, y0 + dy, x1, y1 + dy) for o, x0, y0, x1, y1 in R.blocking]
    R.lamps = [(x, y + dy, z) for x, y, z in R.lamps]
    R.openings_world = {k: [(p[0], p[1] + dy, p[2]) for p in v] for k, v in R.openings_world.items()}
    R.doors = {k: (g, [(p[0], p[1] + dy, p[2]) for p in box], f) for k, (g, box, f) in R.doors.items()}
    sh = lambda p: (p[0], p[1] + dy) + tuple(p[2:])                    # noqa: E731
    specs = []
    for kind, a in R.amb_specs:
        if kind in ('sway', 'dust'):
            a = (a[0], a[1] + dy, a[2], a[3], a[4] + dy, a[5]) + tuple(a[6:])
        elif kind == 'wind':
            a = (sh(a[0]),) + tuple(a[1:])
        elif kind == 'bulbs':
            a = ([sh(p) for p in a[0]],) + tuple(a[1:])
        elif kind == 'belt':
            a = ([sh(p) for p in a[0]], [[sh(p) for p in r] for r in a[1]]) + tuple(a[2:])
        specs.append((kind, a))
    R.amb_specs = specs


# ---------------------------------------------------------------- objects
# Things on the walkable ground that people can stand in front of or behind. Each one is named here
# once and everything else follows from its meshes: its footprint becomes collision (so it cannot be
# walked through), and its silhouette is rendered as a mask (--object-masks) that the game uses to
# draw it again over anyone standing behind it (src/scene-objects.js). The id is how the game can
# give an object something to do later; the label is what people call it.
OBJECTS = [
    ('curve-mirror', 'カーブミラー', ('T_mirror_',)),
    ('parked-bikes', '駐輪の自転車', ('T_bike',)),
    ('post-box', '郵便ポスト', ('st_post_',)),
    ('notice-board', '町内の掲示板', ('st_board_',)),
    ('lane-bench', '裏通りのベンチ', ('st_bench_', 'st_planter_', 'st_cat_')),
    ('home-sign', '住宅の看板', ('L_home_sign',)),
    ('kei-truck', '軽トラ', ('st_kei_',)),
    ('canal-rail', '用水路の柵', ('st_canal_rail_', 'st_canal_post_')),
    ('lot-sign', '駐車場の看板', ('st_lot_sign',)),
    ('lot-bike', '赤い自転車', ('st_bike_s', 'st_bike_rack_')),
    ('car-a', '白い軽自動車', ('st_car_a_',)),
    ('car-b', '水色の軽自動車', ('st_car_b_',)),
    ('cart-corral', 'カート置き場', ('st_cart_',)),
    ('lamp-south', '街灯', ('st_lamp_pole_s', 'st_lamp_arm_s', 'st_lamp_head_s', 'st_lamp_glass_s')),
    ('park-hedge', '公園の生け垣', ('st_park_hedge_', 'st_gate_post_', 'st_park_sign')),
    ('swings', 'ブランコ', ('st_swing_',)),
    ('slide', 'すべり台', ('st_slide_',)),
    ('fountain', '水飲み場', ('st_fountain',)),
    ('clock', '公園の時計', ('st_clock',)),
    ('park-bench', '公園のベンチ', ('st_park_bench_',)),
    ('park-sorting-bin', '公園の二連ごみ箱', ('st_park_bin_a',)),
    ('bath-umbrella-stand', '銭湯前の傘立て', ('st_bath_umbrella_stand_a',)),
    ('capsule-machine', 'カプセル自販機', ('st_capsule_machine_a',)),
    ('park-payphone', '公園入口の緑電話', ('st_park_payphone_a',)),
]


def object_parts(prefixes):
    """Meshes, and prop-library assets placed by kit.put (collection instances), named by prefix."""
    return [o for o in bpy.data.objects if o.name.startswith(prefixes)
            and (o.type == 'MESH' or (o.type == 'EMPTY' and o.instance_collection))]


def corners(o):
    """World corners of a mesh, or of every mesh inside a placed collection instance."""
    from mathutils import Vector
    if o.type == 'MESH':
        return [o.matrix_world @ Vector(c) for c in o.bound_box]
    inner = [m for m in o.instance_collection.all_objects if m.type == 'MESH']
    return [o.matrix_world @ m.matrix_world @ Vector(c) for m in inner for c in m.bound_box]


def world_box(parts, ground=False):
    """xy(z) bounds of parts; ground=True keeps only parts that stand on the ground (the footprint)."""
    if ground:
        low = [o for o in parts if min(p.z for p in corners(o)) < 0.35]
        parts = low or parts
    return [p for o in parts for p in corners(o)]


# long runs with gaps (the bridge, the park gate) keep the hand-made blocks above as their collision;
# the home sign marks the lane home itself (spot home-lane), so its cell stays the way in
OPEN_FOOTPRINT = {'canal-rail', 'park-hedge', 'home-sign'}
bpy.context.view_layer.update()                                # parts moved after creation (mirror face, slide chute)
for oid, _, prefixes in OBJECTS:
    if oid in OPEN_FOOTPRINT:
        continue
    parts = object_parts(prefixes)
    if not parts:
        print('OBJECT WITHOUT MESHES', oid)
        continue
    pts = world_box(parts, ground=True)
    print('FOOTPRINT', oid, *(round(v, 2) for v in (min(p.x for p in pts), max(p.x for p in pts), min(p.y for p in pts), max(p.y for p in pts))),
          sorted({o.name.rsplit('_', 1)[0] for o in parts if min(q.z for q in corners(o)) < 0.35})[:6])
    blocks.append(('obj-' + oid, min(p.x for p in pts), min(p.y for p in pts), max(p.x for p in pts), max(p.y for p in pts)))

for oid, x0, y0, x1, y1 in blocks:
    R.block(oid, x0, y0, x1, y1)

def street_camera(back=(0.03125, 0.42), front=(0.022, 0.955)):
    """Level camera (verticals stay vertical) solved in closed form: a long telephoto shot so the
    whole street reads with the same, nearly parallel perspective from end to end."""
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector
    wb, wf = 1 - 2 * back[0], 1 - 2 * front[0]                 # floor width as a fraction of the plate
    dist = D / (wf / wb - 1)                                   # camera distance to the front edge
    k = wb * (dist + D) / C                                    # focal length / sensor width
    aspect = 811 / PLATE_W
    vb, vf = (0.5 - back[1]) * aspect, (0.5 - front[1]) * aspect
    cz = (vb - vf) / (k * (1 / dist - 1 / (dist + D)))
    cd = bpy.data.cameras.new('Camera')
    cd.sensor_fit, cd.sensor_width, cd.lens = 'HORIZONTAL', 36.0, 36.0 * k
    cd.clip_start, cd.clip_end = 1.0, dist * 3
    cam = bpy.data.objects.new('Camera', cd)
    R.scene.collection.objects.link(cam)
    R.scene.camera = cam
    cam.rotation_euler = (math.pi / 2, 0, 0)
    cam.location = (C / 2, -dist, cz)
    lo, hi = -10.0, 10.0                                        # shift_y: bisect the back edge onto its row
    for _ in range(80):
        cd.shift_y = (lo + hi) / 2
        bpy.context.view_layer.update()
        y = 1 - world_to_camera_view(R.scene, cam, Vector((0, D, 0))).y
        lo, hi = (lo, cd.shift_y) if y > back[1] else (cd.shift_y, hi)
    print('STREET CAMERA', dict(dist=round(dist, 1), cz=round(cz, 1), lens=round(cd.lens, 1), shift=round(cd.shift_y, 4)))
    return cam


R.cam = street_camera()
# The far side of the road: the plate grows downward only, the street keeps its framing.
R.scene.render.resolution_y = PLATE_H
R.cam.data.shift_y -= (PLATE_H - 811) / 2 / PLATE_W
shift_world(SOUTH)


def object_meta():
    """Plate rect (clipped to the plate), feet and cells of each object, once the camera is in place."""
    bpy.context.view_layer.update()
    out = []
    for oid, label, prefixes in OBJECTS:
        parts = object_parts(prefixes)
        if not parts:
            continue
        pts = world_box(parts)
        foot = world_box(parts, ground=True)
        x0, x1 = min(p.x for p in foot), max(p.x for p in foot)
        y0, y1 = min(p.y for p in foot), max(p.y for p in foot)
        rx, ry, rw, rh = clay.px_rect(R.scene, R.cam, [tuple(p) for p in pts], pad=4, W=PLATE_W, H=PLATE_H)
        x0p, y0p = max(rx, 0), max(ry, 0)
        rect = [x0p, y0p, min(rx + rw, PLATE_W) - x0p, min(ry + rh, PLATE_H) - y0p]
        out.append({'id': oid, 'label': label, 'cells': clay.cells_of(R.rows, R.cols, x0, y0, x1, y1),
                    'rect': rect, 'foot': R.px(((x0 + x1) / 2, y0, 0.0)), 'mask': f'town-obj-{oid}'})
    return out


if '--object-masks' in sys.argv:
    # Each object alone (everything else a holdout, so whatever stands in front still cuts it),
    # rendered only inside its rect; the alpha is saved as a white mask.
    import numpy as np
    sc, r = R.scene, R.scene.render
    sc.render.film_transparent = True
    sc.eevee.taa_render_samples = 16
    meshes = [o for o in sc.objects if o.type == 'MESH' or (o.type == 'EMPTY' and o.instance_collection)]
    out_dir = os.path.join(clay.DEMO, 'public', 'art', 'sprites')
    only = [a.split('=', 1)[1] for a in sys.argv if a.startswith('--only=')]
    for ob in object_meta():
        if only and ob['id'] not in only[0].split(','):
            continue
        prefixes = next(p for i, _, p in OBJECTS if i == ob['id'])
        for o in meshes:
            o.is_holdout = not o.name.startswith(prefixes)
            if o.type == 'EMPTY':                              # prop-library instance: its inner meshes too
                for inner in o.instance_collection.all_objects:
                    inner.is_holdout = o.is_holdout
        bx, by, bw, bh = ob['rect']
        r.use_border, r.use_crop_to_border = True, True
        r.border_min_x, r.border_max_x = bx / PLATE_W, (bx + bw) / PLATE_W
        r.border_min_y, r.border_max_y = 1 - (by + bh) / PLATE_H, 1 - by / PLATE_H
        raw = os.path.join(clay.DEMO, 'out', f'town-obj-{ob["id"]}.png')
        r.filepath = raw
        r.image_settings.file_format, r.image_settings.color_mode = 'PNG', 'RGBA'
        bpy.ops.render.render(write_still=True)
        img = bpy.data.images.load(raw)
        w, h = img.size
        a = np.empty(w * h * 4, dtype=np.float32)
        img.pixels.foreach_get(a)
        bpy.data.images.remove(img)
        a = a.reshape(h, w, 4)
        a[..., :3] = 1.0
        im = bpy.data.images.new('mask', w, h, alpha=True)
        im.pixels.foreach_set(a.ravel())
        r.image_settings.file_format, r.image_settings.color_mode, r.image_settings.quality = 'WEBP', 'RGBA', 90
        im.save_render(os.path.join(out_dir, f'town-obj-{ob["id"]}.webp'), scene=sc)
        bpy.data.images.remove(im)
        print('OBJECT MASK', ob['id'], w, h, ob['rect'])
    sys.exit(0)


if '--car-sprites' in sys.argv:
    # Sprites for the kei car that drives along the road in the game (src/roadside-audio.js draws it):
    # the same car, side-on, nose to the camera and tail to the camera, rendered by the street camera
    # with everything else hidden, cropped to its alpha and saved with its ground anchor.
    import numpy as np
    from mathutils import Vector
    others = [o for o in bpy.data.objects if o.type == 'MESH']
    views = {'side': (20.0, SOUTH + 4.0, math.pi / 2), 'front': (39.0, 6.0, 0.0), 'back': (37.6, 4.0, math.pi)}
    for o in others:
        o.hide_render = True
    out_dir = os.path.join(clay.DEMO, 'public', 'art', 'sprites')
    os.makedirs(out_dir, exist_ok=True)
    meta = {}
    sc = R.scene
    sc.render.film_transparent = True
    sc.render.resolution_percentage = 100
    for view, (x, y, rot) in views.items():
        before = set(bpy.data.objects)
        kei_car(f'sprite_{view}', 0.0, 0.0, car_cols[0])
        pivot = bpy.data.objects.new(f'sprite_{view}_pivot', None)
        sc.collection.objects.link(pivot)
        for o in set(bpy.data.objects) - before - {pivot}:
            o.parent = pivot
        pivot.location, pivot.rotation_euler.z = (x, y, 0.0), rot
        bpy.context.view_layer.update()
        pts = [o.matrix_world @ Vector(c) for o in pivot.children for c in o.bound_box]
        box = clay.px_rect(sc, R.cam, [tuple(v) for v in pts], pad=10, W=PLATE_W, H=PLATE_H)
        bx, by, bw, bh = box
        r = sc.render
        r.use_border, r.use_crop_to_border = True, True
        r.border_min_x, r.border_max_x = bx / PLATE_W, (bx + bw) / PLATE_W
        r.border_min_y, r.border_max_y = 1 - (by + bh) / PLATE_H, 1 - by / PLATE_H
        path = os.path.join(clay.DEMO, 'out', f'town-car-{view}.png')
        r.filepath = path
        r.image_settings.file_format, r.image_settings.color_mode = 'PNG', 'RGBA'
        bpy.ops.render.render(write_still=True)
        img = bpy.data.images.load(path)
        w, h = img.size
        a = np.empty(w * h * 4, dtype=np.float32)
        img.pixels.foreach_get(a)
        bpy.data.images.remove(img)
        a = a.reshape(h, w, 4)
        ys, xs = np.nonzero(a[:, :, 3] > 0.02)
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        part = a[y0:y1, x0:x1].copy()
        o = bpy.data.images.new(f'car_{view}', x1 - x0, y1 - y0, alpha=True)
        o.pixels.foreach_set(part.ravel())
        o.filepath_raw, o.file_format = os.path.join(out_dir, f'town-car-{view}.webp'), 'WEBP'
        sc.render.image_settings.quality = 92
        o.save()
        foot = R.px((x, y, 0.0))
        left, top = bx + x0, by + (h - y1)                     # Blender rows run bottom-up
        meta[view] = {'w': int(x1 - x0), 'h': int(y1 - y0), 'anchor': [int(foot[0] - left), int(foot[1] - top)]}
        for c in list(pivot.children):
            c.hide_render = True
        print('CAR SPRITE', view, meta[view])
    with open(os.path.join(out_dir, 'town-car.json'), 'w') as f:
        json.dump(meta, f)
    sys.exit(0)


def resolve(v):
    if isinstance(v, tuple) and len(v) == 2 and v[0] == 'px':
        return R.px((v[1][0], v[1][1] + SOUTH) + tuple(v[1][2:]))
    if isinstance(v, dict):
        return {k: resolve(x) for k, x in v.items()}
    return v


meta = resolve(town.meta)
data, m = R.finish(spots, spawn=byid['entry']['at'], meta=meta, extra={'plate': [PLATE_W, PLATE_H], 'objects': object_meta()})
