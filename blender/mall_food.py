"""駅前モール 1F 食品 (mall-food) — clay diorama. Baked sweets and gifts by the station.

Left: a long curved-glass pastry showcase (fluted sage/cream base, two tiers of cakes on white trays),
a cake stand and a glass cloche of canelés on top, a pink cherry-blossom urn; behind it a lit alcove of
gift boxes and candy jars, a tall glass cabinet, a dark low showcase and two opal pendant lamps.
Centre back: the arcade — glass doors and transom, a short corridor, more glass doors and cherry trees
and hedges outside — flanked by brass sconces and a white-blossom urn. Centre: a fluted gift island of
ribboned box stacks, a lit pink-based glass case behind it. Right: the escalator with glass balustrades
up to the 2F balcony (glass rail, trailing ivy), a lit glass wall case of gift boxes, jars and open
assortments over a sage panelled counter with a cake stand, and a pink-and-white hydrangea urn.

Run:  blender --background --python blender/mall_food.py -- [--preview]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import modern  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402
from modern import Group  # noqa: E402
from room_kit import Room  # noqa: E402

R = Room('mall-food', '駅前モール 1F 食品', '', cols=16, rows=11, wall_h=5.4)
M, C, D = R.M, R.cols, R.rows
mm = modern.mats(R)
GL = mm['glass']
sky = R.mat('sky', '#f6e6c8', emit=clay.hexrgb('#fff0d8'), emit_strength=1.3)
sky_hi = R.mat('sky_hi', '#cfe0ee', emit=clay.hexrgb('#dcecf8'), emit_strength=1.2)
BOXES = (mm['pink_box'], mm['cream_box'], mm['rose_box'])

AX0, AX1 = 5.2, 8.4                                           # arcade opening in the back wall
EX0, EX1 = 11.2, 13.6                                         # escalator opening
modern.floor(R, mm)
R.back_wall(mat=mm['stone_wall'], beams=False, gaps=[(AX0, AX1, 0.0, 3.6), (EX0, EX1, 0.0, 5.39)])
R.side_walls(mat=mm['stone_wall'], posts=False)
R.roof()
modern.ceiling_cove(R, mm, -0.3, C + 0.3, 0.0, D, 4.6)
# This floor is all white stone, glass and lit cases: pull exposure down so whites stop clipping.
R.scene.view_settings.exposure = -1.0
mm['cove'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.4
# brass inlay in the terrazzo: a border band and a compass star in the open middle of the floor
inlay = mm.get('gold') or R.M['brass']
for (a, b, c, d) in ((2.6, 13.4, 1.6, 1.66), (2.6, 13.4, 6.9, 6.96), (2.6, 2.66, 1.6, 6.96), (13.34, 13.4, 1.6, 6.96)):
    rbox(f'inlay_border_{a}_{c}', a, c, 0.05, b, d, 0.068, inlay, r=0.005)
for (a, b, c, d) in ((2.8, 13.2, 1.8, 1.83), (2.8, 13.2, 6.73, 6.76)):
    rbox(f'inlay_inner_{a}_{c}', a, c, 0.05, b, d, 0.067, inlay, r=0.005)
for k in range(8):
    ang = k * math.pi / 4
    ln = 1.1 if k % 2 == 0 else 0.6
    ray = rbox(f'inlay_ray_{k}', -0.025, 0, 0.05, 0.025, ln, 0.068, inlay, r=0.005)
    ray.location, ray.rotation_euler = (8.0, 4.28, 0.0), (0, 0, ang)
cyl('inlay_ring', 8.0, 4.28, 0.05, 0.066, 0.75, inlay, verts=48)
cyl('inlay_ring_in', 8.0, 4.28, 0.05, 0.067, 0.7, mm['terrazzo'], verts=48)
modern.wall_panels(R, mm, skip=((AX0, AX1, 0, 3.6), (EX0, EX1, 0, 5.4)), z1=4.55)
for x in (AX0 - 0.15, AX1 + 0.15):                           # stone pilasters framing the arcade
    rbox(f'arcade_pilaster_{x:.1f}', x - 0.3, D - 0.2, 0, x + 0.3, D + 0.05, 4.6, mm['stone_wall'], r=0.04)
    rbox(f'arcade_pilaster_base_{x:.1f}', x - 0.33, D - 0.24, 0, x + 0.33, D + 0.05, 0.25, mm['stone_seam'], r=0.03)
rbox('skirting', 0.0, D - 0.04, 0.0, C, D + 0.01, 0.12, mm['stone_seam'], r=0.01)

# ---------------------------------------------------------------- arcade: glass front, corridor, glass doors, cherry trees
rbox('arcade_floor', AX0 - 0.3, D, -0.1, AX1 + 0.3, D + 9.0, 0.06, mm['terrazzo'], r=0.02)
for side, x in (('l', AX0 - 0.3), ('r', AX1)):
    rbox(f'arcade_wall_{side}', x, D, 0, x + 0.3, D + 3.2, 3.9, mm['stone_wall'], r=0.03)
    modern.sconce(f'arcade_sconce_{side}', R, mm, x + (0.32 if side == 'l' else -0.02), D + 1.6, 2.6,
                  facing='+x' if side == 'l' else '-x', energy=25)
rbox('arcade_ceiling', AX0 - 0.3, D, 3.6, AX1 + 0.3, D + 3.2, 3.9, mm['stone_wall'], r=0.03)
rbox('arcade_ceiling_glow', AX0 + 0.2, D + 0.4, 3.55, AX1 - 0.2, D + 2.8, 3.6, mm['cove'], r=0.02)


def glass_front(prefix, y, doors=3):
    """Steel-framed glass shopfront: doors with push bars and a glass transom."""
    w = (AX1 - AX0) / doors
    for k in range(doors + 1):
        x = AX0 + k * w
        rbox(f'{prefix}_mull_{k}', x - 0.05, y - 0.05, 0.06, x + 0.05, y + 0.05, 3.6, mm['steel'], r=0.015)
    rbox(f'{prefix}_transom_bar', AX0, y - 0.06, 2.75, AX1, y + 0.06, 2.85, mm['steel'], r=0.015)
    rbox(f'{prefix}_sill', AX0, y - 0.06, 0.0, AX1, y + 0.06, 0.1, mm['steel'], r=0.015)
    for k in range(doors):
        x0 = AX0 + k * w
        rbox(f'{prefix}_pane_{k}', x0 + 0.05, y - 0.012, 0.1, x0 + w - 0.05, y + 0.012, 2.75, GL, r=0.004)
        rbox(f'{prefix}_top_{k}', x0 + 0.05, y - 0.012, 2.85, x0 + w - 0.05, y + 0.012, 3.6, GL, r=0.004)
        if k != 1:
            continue
        for s in (-1, 1):
            cyl(f'{prefix}_pull_{k}_{s}', x0 + w / 2 + s * 0.08, y - 0.08, 0.9, 1.7, 0.02, mm['gold'], verts=8)


glass_front('arcade_front', D + 0.1)
glass_front('arcade_far', D + 3.15)
# outside: paving, hedges, cherry trees, a soft sky backdrop
rbox('outside_lawn', AX0 - 4, D + 3.2, -0.12, AX1 + 4, D + 9.0, 0.02, mm['grass'], r=0.02)
rbox('outside_path', AX0 + 0.3, D + 3.2, -0.1, AX1 - 0.3, D + 9.0, 0.04, mm['paving'], r=0.02)
for i in range(9):
    for side in (AX0 - 0.5, AX1 + 0.5):
        pass
for i, x in enumerate((AX0 - 1.4, AX0 - 0.3, AX0 + 0.9, AX1 - 0.9, AX1 + 0.3, AX1 + 1.4)):
    blob(f'hedge_{i}', x, D + 4.1, 0.35, 1.3, 0.7, 0.75, mm['hedge'])
for i, (x, y, s) in enumerate(((AX0 - 0.6, D + 5.2, 1.3), (AX0 + 0.8, D + 6.2, 1.15), (AX1 - 0.6, D + 5.5, 1.25),
                               (AX1 + 0.8, D + 6.4, 1.2), ((AX0 + AX1) / 2, D + 7.5, 1.0))):
    modern.cherry_tree(f'outside_cherry_{i}', R, x, y, 0.0, size=s)
rbox('arcade_sky', AX0 - 5, D + 8.6, -0.2, AX1 + 5, D + 8.7, 4.4, sky, r=0.02)
rbox('arcade_sky_hi', AX0 - 5, D + 8.55, 3.0, AX1 + 5, D + 8.6, 4.4, sky_hi, r=0.02)
clay.point_light('arcade_sun', ((AX0 + AX1) / 2, D + 2.0, 3.2), 300, color=(1, 0.92, 0.8), radius=2.0)
clay.point_light('outside_sun', ((AX0 + AX1) / 2, D + 5.0, 4.0), 600, color=(1, 0.92, 0.8), radius=3.0)
modern.blossom_vase('arcade_urn', R, AX0 - 0.9, D - 0.55, 0.06, size=1.25, white=True)
for x in (AX0 - 0.55, AX1 + 0.55):
    modern.sconce(f'pilaster_sconce_{x:.1f}', R, mm, x, D - 0.22, 2.7)

# ---------------------------------------------------------------- left rear: alcove case, tall glass cabinet, dark showcase, pendants


def alcove_fill(i, z, a0, a1, b0, b1):
    """Left-wall alcove (local coords): boxes, candy jars, a flower vase."""
    if i == 0:
        for k, cx in enumerate((a0 + 0.35, a0 + 1.0, a1 - 0.9)):
            modern.gift_box(f'alc_low_{k}', mm, cx, (b0 + b1) / 2, z, 0.45, 0.3, 0.18, BOXES[(k + 1) % 3])
        return
    if i == 1:
        for k in range(4):
            modern.jar(f'alc_jar_{k}', mm, a0 + 0.3 + k * 0.42, (b0 + b1) / 2, z, r=0.13, h=0.32, candy=k)
        modern.flowers('alc_vase', R, a1 - 0.35, (b0 + b1) / 2, z, size=0.7)
        return
    if i == 2:
        for k, cx in enumerate((a0 + 0.35, a0 + 0.95, a0 + 1.5)):
            modern.box_stack(f'alc_top_{k}', mm, cx, (b0 + b1) / 2, z, n=2, w=0.5, d=0.34, h=0.2)
        modern.blossom_vase('alc_blossom', R, a1 - 0.4, (b0 + b1) / 2, z, size=0.45, n_branch=5)


modern.glass_case('left_alcove', R, mm, 0.8, 9.1, 3.4, 0.8, 3.3, rot=math.pi / 2, shelves=(1.75, 2.55), fill=alcove_fill,
                  base_h=1.0, panels=True)
rbox('alcove_arch_l', 0.0, 7.2, 0.0, 0.9, 7.4, 3.5, mm['stone_wall'], r=0.05)
rbox('alcove_arch_r', 0.0, 10.8, 0.0, 0.9, D, 3.5, mm['stone_wall'], r=0.05)
rbox('alcove_head', 0.0, 7.2, 3.3, 0.95, D, 3.75, mm['stone_wall'], r=0.05)


def cabinet_fill(i, z, a0, a1, b0, b1):
    cy = (b0 + b1) / 2
    if i == 0:
        for k in range(4):
            modern.gift_box(f'cab_low_{k}', mm, a0 + 0.35 + k * 0.72, cy, z, 0.5, 0.36, 0.2, BOXES[k % 3])
    elif i == 1:
        modern.box_stack('cab_stack', mm, a0 + 0.4, cy, z, n=3, w=0.45, d=0.35, h=0.2)
        for k in range(3):
            modern.tray_of(f'cab_tray_{k}', mm, a0 + 1.2 + k * 0.62, cy, z, ('choux', 'tart'), w=0.5, d=0.3)
    elif i == 2:
        for k in range(4):
            modern.cake(f'cab_round_{k}', mm, 'bun', a0 + 0.9 + k * 0.48, cy, z, s=1.5)
        modern.gift_box('cab_top_box', mm, a0 + 0.35, cy, z, 0.4, 0.32, 0.36, mm['pink_box'])
    elif i == 3:
        modern.blossom_vase('cab_blossom', R, a0 + 1.4, cy, z, size=0.5, n_branch=6)


modern.glass_case('rear_cabinet', R, mm, 2.45, D - 0.75, 3.0, 0.7, 3.4, shelves=(1.6, 2.25, 2.9), fill=cabinet_fill,
                  base_h=0.95, base_mat=mm['blush_panel'])
for i, x in enumerate((1.25, 2.6)):
    modern.pendant(f'pendant_{i}', mm, x, D - 2.2, 3.2, R, drop=1.6)
modern.showcase('rear_case', R, mm, 1.6, D - 3.25, 3.9, D - 2.35, h=1.25, goods='cake', dark=True)
R.block('left-wall-and-rear-cases', 0.0, D - 3.4, 4.0, D)

# ---------------------------------------------------------------- left: the long curved pastry showcase
PX0, PY0, PX1, PY1 = 0.15, 2.35, 2.75, 6.75
modern.showcase('pastry_case', R, mm, PX0, PY0, PX1, PY1, h=1.7, goods='cake', fronts=('+x', '-y'),
                base=mm['cream_panel'], rib=mm['sage_panel'])
TOP = 1.7
modern.cake_stand('pastry_stand', mm, 1.0, 5.4, TOP, h=0.34, r=0.26, kind='round')
modern.cloche('pastry_cloche', mm, 2.0, 5.9, TOP, r=0.24)
modern.blossom_vase('pastry_blossom', R, 0.6, 6.35, TOP, size=0.9)
modern.gift_box('pastry_top_box', mm, 1.9, 6.45, TOP, 0.5, 0.3, 0.2, mm['cream_box'])
R.block('left-curved-pastry-case', 0.0, 2.2, 2.9, 7.0)
R.block('left-flower-pot', 4.1, D - 0.95, 5.0, D)

# ---------------------------------------------------------------- centre: gift island + pink-based case behind
IX0, IY0, IX1, IY1 = 8.2, D - 2.8, 10.8, D - 1.4
rbox('island_base', IX0, IY0, 0.06, IX1, IY1, 0.85, mm['cream_panel'], r=0.05)
modern.fluted('island_fl', mm, IX0 + 0.05, IY0 + 0.05, IX1 - 0.05, IY1 - 0.05, 0.14, 0.78, mm['sage_panel'], faces=('-y', '+x', '-x'))
rbox('island_kick', IX0 + 0.03, IY0 + 0.03, 0.0, IX1 - 0.03, IY1 - 0.03, 0.12, mm['gold'], r=0.02)
rbox('island_trim', IX0 - 0.05, IY0 - 0.05, 0.85, IX1 + 0.05, IY1 + 0.05, 0.92, mm['gold'], r=0.02)
rbox('island_top', IX0, IY0, 0.92, IX1, IY1, 0.96, mm['cream_panel'], r=0.02)
rbox('island_riser', IX0 + 0.5, IY0 + 0.6, 0.96, IX1 - 0.5, IY1 - 0.15, 1.3, mm['cream_panel'], r=0.03)
rbox('island_riser_trim', IX0 + 0.48, IY0 + 0.58, 1.3, IX1 - 0.48, IY1 - 0.13, 1.33, mm['gold'], r=0.01)
for i, x in enumerate((IX0 + 0.35, IX0 + 0.95, IX0 + 1.6, IX1 - 0.35)):
    modern.box_stack(f'island_front_{i}', mm, x, IY0 + 0.3, 0.96, n=2 + i % 2, w=0.5, d=0.38, h=0.2,
                     mats=(BOXES[i % 3], BOXES[(i + 1) % 3], BOXES[(i + 2) % 3]))
for i, x in enumerate((IX0 + 0.8, IX0 + 1.4, IX1 - 0.8)):
    modern.box_stack(f'island_back_{i}', mm, x, IY1 - 0.5, 1.33, n=2 + (i + 1) % 2, w=0.5, d=0.4, h=0.22,
                     mats=(BOXES[(i + 1) % 3], BOXES[i % 3]))
modern.gift_box('island_small_0', mm, IX0 + 0.25, IY1 - 0.3, 0.96, 0.3, 0.25, 0.15, mm['rose_box'])
modern.gift_box('island_small_1', mm, IX1 - 0.25, IY1 - 0.3, 0.96, 0.3, 0.25, 0.15, mm['cream_box'])


def back_case_fill(i, z, a0, a1, b0, b1):
    cy = (b0 + b1) / 2
    if i == 0:
        for k in range(4):
            modern.gift_box(f'bcase_low_{k}', mm, a0 + 0.3 + k * 0.55, cy, z, 0.42, 0.34, 0.2, BOXES[k % 3])
    elif i == 1:
        for k in range(4):
            modern.cake(f'bcase_round_{k}', mm, 'bun', a0 + 0.25 + k * 0.32, cy, z, s=1.3)
        modern.box_stack('bcase_stack_1', mm, a1 - 0.35, cy, z, n=2, w=0.45, d=0.34, h=0.2)
    elif i == 2:
        modern.box_stack('bcase_stack_2', mm, a0 + 0.35, cy, z, n=2, w=0.45, d=0.34, h=0.2, mats=(mm['rose_box'], mm['pink_box']))
        for k in range(3):
            modern.cake(f'bcase_top_{k}', mm, 'mousse', a0 + 1.0 + k * 0.35, cy, z, s=1.3)


modern.glass_case('back_case', R, mm, 9.8, D - 0.85, 2.4, 0.75, 3.0, shelves=(1.6, 2.25), fill=back_case_fill,
                  base_h=0.95, base_mat=mm['blush_panel'])
R.block('gift-island-and-back-shelves', 8.0, D - 3.0, 11.0, D)

# ---------------------------------------------------------------- right: escalator up to the 2F balcony
modern.escalator('escalator', R, mm, EX0, EX1, D - 3.9, D + 0.9, 4.0)
rbox('escalator_shaft_floor', EX0 - 0.3, D, -0.1, EX1 + 0.3, D + 2.6, 0.06, mm['terrazzo'], r=0.02)
rbox('escalator_shaft_back', EX0 - 0.3, D + 2.5, 0, EX1 + 0.3, D + 2.6, 5.4, mm['stone_wall'], r=0.02)
for side, x in (('l', EX0 - 0.3), ('r', EX1)):
    rbox(f'escalator_shaft_{side}', x, D, 0, x + 0.3, D + 2.6, 5.4, mm['stone_wall'], r=0.02)
rbox('balcony_slab', EX0 - 0.3, D + 0.9, 3.75, EX1 + 0.3, D + 2.5, 4.06, mm['stone_wall'], r=0.03)
rbox('balcony_glass', EX0 - 0.3, D + 0.86, 4.06, EX1 + 0.3, D + 0.9, 4.95, GL, r=0.005)
rbox('balcony_rail', EX0 - 0.3, D + 0.8, 4.95, EX1 + 0.3, D + 0.95, 5.02, mm['steel'], r=0.02)
rbox('balcony_shop', EX0, D + 2.45, 4.06, EX1, D + 2.5, 5.4, mm['case_back'], r=0.01)
modern.ivy('balcony_ivy', R, (EX0 + EX1) / 2 + 0.6, D + 1.05, 4.06, length=1.0, width=0.9)
clay.point_light('balcony_light', ((EX0 + EX1) / 2, D + 1.6, 5.0), 120, color=(1, 0.9, 0.75), radius=1.0)
rbox('stair_lintel', EX0, D - 0.3, 5.0, EX1, D + 0.3, 5.4, mm['stone_wall'], r=0.03)
modern.ivy('lintel_ivy', R, EX0 + 0.5, D - 0.25, 4.85, length=0.9, width=0.7, planter=True)
modern.ivy('wall_ivy', R, C - 0.2, D - 1.2, 4.3, length=1.4, width=0.9, axis='-x')
R.block('escalator-and-rail', 11.1, D - 3.9, 13.7, D)

# ---------------------------------------------------------------- right: wall case over a panelled counter, hydrangea


def right_fill(i, z, a0, a1, b0, b1):
    """Right-wall case, local coords (facing -y in local = -x in the room); a0..a1 runs front-to-back of the room."""
    cy = (b0 + b1) / 2
    L = a1 - a0
    if i == 0:
        return
    if i == 1:
        for k in range(int(L / 0.55)):
            modern.assortment(f'rc1_as_{k}', mm, a0 + 0.3 + k * 0.55, cy, z, w=0.42, d=0.3)
    elif i == 2:
        for k in range(int(L / 0.45)):
            if k % 3 == 1:
                modern.jar(f'rc2_jar_{k}', mm, a0 + 0.25 + k * 0.45, cy, z, r=0.12, h=0.3, candy=k)
            else:
                modern.gift_box(f'rc2_box_{k}', mm, a0 + 0.25 + k * 0.45, cy, z, 0.34, 0.3, 0.26, BOXES[k % 3])
    elif i == 3:
        for k in range(int(L / 0.6)):
            modern.box_stack(f'rc3_st_{k}', mm, a0 + 0.3 + k * 0.6, cy, z, n=2, w=0.48, d=0.34, h=0.2,
                             mats=(BOXES[k % 3], BOXES[(k + 1) % 3]))


modern.glass_case('right_case', R, mm, C - 0.85, 8.05, 5.3, 0.85, 3.9, rot=-math.pi / 2, shelves=(2.0, 2.65, 3.3),
                  fill=right_fill, base_h=1.35, base_mat=mm['cream_panel'], panels=False)
RC0 = C - 1.85
rbox('right_counter', RC0, 5.35, 0.06, C - 0.85, D - 0.4, 1.05, mm['sage_panel'], r=0.04)
for k in range(5):
    y0 = 5.45 + k * (D - 0.5 - 5.45) / 5
    y1 = 5.45 + (k + 1) * (D - 0.5 - 5.45) / 5
    rbox(f'right_counter_frame_{k}', RC0 - 0.03, y0 + 0.06, 0.18, RC0 + 0.02, y1 - 0.06, 0.95, mm['gold'], r=0.01)
    rbox(f'right_counter_panel_{k}', RC0 - 0.04, y0 + 0.1, 0.22, RC0 + 0.0, y1 - 0.1, 0.91, mm['sage_panel'], r=0.01)
rbox('right_counter_kick', RC0 + 0.03, 5.38, 0.0, C - 0.88, D - 0.43, 0.12, mm['gold'], r=0.02)
rbox('right_counter_top', RC0 - 0.08, 5.3, 1.05, C - 0.8, D - 0.35, 1.12, mm['cream_panel'], r=0.03)
modern.cake_stand('right_stand', mm, RC0 + 0.4, 6.0, 1.12, h=0.3, r=0.22, kind=None)
for k, (dx, dy) in enumerate(((-0.08, -0.06), (0.08, -0.06), (0.0, 0.08))):
    modern.cake(f'right_stand_bun_{k}', mm, 'bun', RC0 + 0.4 + dx, 6.0 + dy, 1.45, s=0.8)
for k, y in enumerate((6.8, 7.4, 8.1, 8.8, 9.5)):
    if k % 2:
        modern.gift_box(f'right_top_box_{k}', mm, RC0 + 0.45, y, 1.12, 0.45, 0.5, 0.22, BOXES[k % 3])
    else:
        modern.box_stack(f'right_top_stack_{k}', mm, RC0 + 0.45, y, 1.12, n=2, w=0.5, d=0.45, h=0.18,
                         mats=(BOXES[k % 3], BOXES[(k + 2) % 3]))
modern.hydrangea('hydrangea', R, C - 0.75, 4.75, 0.06, size=1.25, colors=('hydr_pink', 'hydr_white', 'hydr_pink'))
R.block('right-wall-gift-case', C - 1.9, 5.1, C, D)

# ---------------------------------------------------------------- wall sconces + misc
for y in (8.6, 4.2):
    modern.sconce(f'left_sconce_{y}', R, mm, 0.02, y, 3.0, facing='+x')
modern.sconce('right_sconce_back', R, mm, C - 0.02, 10.55, 3.6, facing='-x')
modern.sconce('right_sconce_front', R, mm, C - 0.02, 3.4, 3.0, facing='-x')
modern.sconce('back_sconce_mid', R, mm, 10.85, D - 0.02, 3.4)
modern.sconce('back_sconce_esc', R, mm, 14.2, D - 0.02, 3.0)

R.front_rail((5.0, 10.0), wood=mm['steel'], plaster=mm['cream_panel'], moss=False)
R.lights(key=3.0, fill=340, rim=240)
src_map = __import__('json').load(open(os.path.join(clay.DEMO, 'public', 'maps', 'mall-food.json')))
R.title, R.desc = src_map['title'], src_map['description']
src = {s['id']: s for s in src_map['spots']}
spots = []
for sid, at in (('entry', [7, 9]), ('samples', [3, 5]), ('gift-box', [9, 3]), ('arcade', [6, 1]), ('stairs-up', [12, 4]),
                ('station-door', [7, 10])):
    sp = {k: v for k, v in src[sid].items() if k not in ('hit', 'fixture')}
    sp['at'] = at
    spots.append(sp)
spots[1]['fixture3d'] = (1.6, 5.0, 1.4)
R.opening('station-door', (5.1, -0.3, 0), (9.9, -0.3, 1.3))
R.opening('stairs-up', (11.3, D - 4.0, 0), (13.5, D - 0.3, 4.4))
R.hit('samples', 0.15, 2.3, 0.0, 2.7, 6.8, 1.4)
R.camera(target=[[0.222, 0.519], [0.793, 0.519], [0.997, 0.931], [0.012, 0.931]])
R.finish(spots, spawn=[7, 9], meta={'rides': {'stairs-up': modern.escalator_up_ride(R, (12, 4), EX0, EX1, D - 3.9, D + 0.9, 4.0)}})
