"""Shared shell for the cut-away clay rooms: scene, materials, walls, roof, front rail, camera,
and the map/meta export. A room script builds its furniture between `Room(...)` and `finish()`.

    R = Room('lounge', '休憩所', '...', cols=14, rows=10)
    R.walls(back=..., sides=...)      # optional helpers
    rbox(...); R.block('id', x0, y0, x1, y1)
    R.finish(spots=[...], spawn=[7, 9])

World units: x = column, y = rows-from-front (y=0 is the front edge, y=rows the back wall).
"""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(__file__))
import clay  # noqa: E402
import props  # noqa: E402
from clay import blob, cyl, rbox  # noqa: E402,F401

PREVIEW = '--preview' in sys.argv
TARGET = [[0.2, 0.47], [0.8, 0.47], [0.95, 0.83], [0.05, 0.83]]   # floor corners on screen


class Room:
    def __init__(self, slug, title, desc, cols, rows, wall_h=5.0, bg='#d8735a', art=None):
        self.slug, self.title, self.desc, self.art = slug, title, desc, art or slug
        self.cols, self.rows, self.wall_h, self.bg = cols, rows, wall_h, bg
        self.scene = clay.reset_scene()
        clay.setup_render(self.scene, samples=16 if PREVIEW else 96)
        if PREVIEW:
            self.scene.render.resolution_percentage = 50
        self.M, self.P = clay.palette(), props.mats()
        self.blocking, self.lamps, self.openings_world, self.front = [], [], {}, None
        self.steam, self.meta, self.data = [], {}, {}
        self.amb_specs = []                        # ambient motion, converted to screen space in finish()
        self.cam = None
        self.doors = {}

    def mat(self, name, hexcol, **kw):
        m = clay.clay(name, clay.hexrgb(hexcol), **kw)
        self.M[name] = m
        return m

    def block(self, oid, x0, y0, x1, y1):
        self.blocking.append((oid, x0, y0, x1, y1))

    # ------------------------------------------------------------ shell pieces
    def floor_planks(self, mat_a=None, mat_b=None, strip=0.55, base=None):
        M = self.M
        rbox('floor_base', -0.1, -0.1, -0.25, self.cols + 0.1, self.rows + 0.05, 0.0, base or M['wood_dark'], r=0.03)
        for j in range(int(self.rows / strip) + 1):
            y0 = j * strip
            if y0 >= self.rows - 0.05:
                break
            x, k = -clay.RNG.uniform(0, 2.5), 0
            while x < self.cols:
                length = clay.RNG.uniform(2.4, 5.0)
                x0, x1 = max(x, 0), min(x + length, self.cols)
                if x1 - x0 > 0.2:
                    rbox(f'plank_{j}_{k}', x0 + 0.02, y0 + 0.02, 0, x1 - 0.02, min(y0 + strip, self.rows) - 0.02,
                         0.06 + clay.RNG.uniform(0, 0.01), (mat_a or M['plank']) if (j + k) % 2 else (mat_b or M['plank_b']),
                         r=0.03, wobble=0.004)
                x, k = x + length, k + 1

    def floor_tiles(self, mat_a, mat_b, size=1.0, grout=None, base=None):
        rbox('floor_base', -0.1, -0.1, -0.25, self.cols + 0.1, self.rows + 0.05, 0.0, base or grout or self.M['grout'], r=0.03)
        for j in range(int(math.ceil(self.rows / size))):
            for i in range(int(math.ceil(self.cols / size))):
                x0, y0 = i * size, j * size
                rbox(f'tile_{j}_{i}', x0 + 0.04, y0 + 0.04, 0, min(x0 + size, self.cols) - 0.04, min(y0 + size, self.rows) - 0.04,
                     0.06, mat_a if (i + j) % 2 else mat_b, r=0.03, wobble=0.004)

    def tatami(self, x0, y0, x1, y1, n_x=None):
        """Tatami mats with dark edging, laid in alternating directions."""
        M = self.M
        w = x1 - x0
        n_x = n_x or max(1, round(w / 2.0))
        cw = w / n_x
        for i in range(n_x):
            yy, k = y0, 0
            while yy < y1 - 0.05:
                h = min(4.0 if (i + k) % 2 == 0 else 2.0, y1 - yy)
                a, b = x0 + i * cw, yy
                rbox(f'tatami_{i}_{k}', a + 0.03, b + 0.03, 0, a + cw - 0.03, b + h - 0.03, 0.12, M['tatami'], r=0.04, wobble=0.004)
                for (p0, p1, q0, q1) in ((a + 0.03, a + 0.12, b + 0.03, b + h - 0.03), (a + cw - 0.12, a + cw - 0.03, b + 0.03, b + h - 0.03)):
                    rbox(f'tatami_edge_{i}_{k}_{p0:.2f}', p0, q0, 0.005, p1, q1, 0.125, M['tatami_edge'], r=0.02)
                yy, k = yy + h, k + 1

    def back_wall(self, mat=None, beams=True, z_beam=(3.6,), gaps=()):
        """gaps: [(x0, x1, z0, z1)] holes (windows, doorways) cut through the wall."""
        M = self.M
        D = self.rows
        mat = mat or M['plaster']
        x = -0.3
        for i, (g0, g1, z0, z1) in enumerate(sorted(gaps)):
            rbox(f'back_wall_{i}', x, D, 0, g0, D + 0.3, self.wall_h, mat, r=0.04)
            if z0 > 0.01:
                rbox(f'back_wall_{i}_low', g0, D, 0, g1, D + 0.3, z0, mat, r=0.04)
            rbox(f'back_wall_{i}_high', g0, D, z1, g1, D + 0.3, self.wall_h, mat, r=0.04)
            x = g1
        rbox('back_wall', x, D, 0, self.cols + 0.3, D + 0.3, self.wall_h, mat, r=0.04)
        if beams:
            for z in z_beam:
                rbox(f'back_beam_{z}', -0.3, D - 0.12, z, self.cols + 0.3, D, z + 0.18, M['wood_dark'], r=0.05)
            rbox('back_sill', -0.3, D - 0.1, 0, self.cols + 0.3, D, 0.25, M['wood_dark'], r=0.04)

    def side_walls(self, mat=None, height=None, posts=True):
        M = self.M
        D, h = self.rows, height or self.wall_h
        for side, x0, x1 in (('l', -0.3, 0.0), ('r', self.cols, self.cols + 0.3)):
            rbox(f'{side}_wall', x0, -0.15, 0, x1, D + 0.3, h, mat or M['plaster'], r=0.04)
            if posts:
                xi = 0.0 if side == 'l' else self.cols
                for y in (-0.05, D / 2, D - 0.1):
                    rbox(f'{side}_post_{y:.1f}', xi - 0.16, y - 0.16, 0, xi + 0.16, y + 0.16, h, M['wood'], r=0.06)
                rbox(f'{side}_beam', xi - 0.14, -0.15, h - 0.3, xi + 0.14, D + 0.3, h, M['wood'], r=0.05)
                rbox(f'{side}_rail', xi - 0.1, -0.1, 0, xi + 0.1, D, 0.22, M['wood_dark'], r=0.04)

    def roof(self):
        M, D, C = self.M, self.rows, self.cols
        clay.kawara_back('roof_back', -0.6, C + 0.6, D + 0.15, self.wall_h + 0.15, M['roof'])
        clay.kawara_side('roof_l', -0.25, -0.2, D + 0.2, self.wall_h + 0.17, M['roof'], -0.25)
        clay.kawara_side('roof_r', C + 0.25, -0.2, D + 0.2, self.wall_h + 0.17, M['roof'], 0.25)

    def lamp(self, wall_x, y, z=3.4, sgn=1, energy=90):
        """Paper lantern on a side wall (sgn=+1 on the left wall facing +x, -1 on the right)."""
        M = self.M
        i = len(self.lamps)
        x0, x1 = sorted((wall_x, wall_x + 0.32 * sgn))
        rbox(f'lantern_{i}', x0, y - 0.25, z - 0.32, x1, y + 0.25, z + 0.32, M['wood_dark'], r=0.05)
        g0, g1 = sorted((wall_x + 0.03 * sgn, wall_x + 0.34 * sgn))
        rbox(f'lantern_{i}_glow', g0, y - 0.19, z - 0.25, g1, y + 0.19, z + 0.25, M['lamp'], r=0.04)
        clay.point_light(f'lantern_{i}_light', (wall_x + 0.6 * sgn, y, z), energy, color=(1, 0.66, 0.34), radius=0.45)
        self.lamps.append((wall_x + 0.4 * sgn, y, z))

    def glow(self, x, y, z):
        """Register an extra light point for the game's flicker/lighting overlay."""
        self.lamps.append((x, y, z))

    def front_rail(self, open_=(None, None), height=0.6, wood=None, plaster=None, moss=True, step=True):
        """Low front wall with a gap; the gap is the 'entry' opening."""
        M, C = self.M, self.cols
        a, b = open_
        if a is None:
            a, b = C / 2 - 1.5, C / 2 + 1.5
        self.front = (a, b, height)
        for side, (x0, x1) in (('l', (-0.3, a)), ('r', (b, C + 0.3))):
            if x1 - x0 < 0.2:
                continue
            clay.front_rail(f'front_{side}', x0, x1, height, plaster or M['plaster'], wood or M['wood'], M['stone'],
                            M['moss'] if moss else None, y=-0.3)
            self.block(f'front-rail-{"left" if side == "l" else "right"}', max(x0, 0), 0, min(x1, C), 0.15)
        for x in (a, b):
            rbox(f'exit_post_{x}', x - 0.12, -0.42, 0, x + 0.12, -0.18, height + 0.6, wood or M['wood'], r=0.05)
        if step:
            rbox('front_step', a + 0.05, -0.6, -0.1, b - 0.05, 0.0, 0.04, M['wood_light'], r=0.04)
        self.openings_world['entry'] = [(a + 0.1, -0.3, 0), (b - 0.1, -0.3, 1.3)]

    def slide_door(self, did, groups, box, fracs=(0.0, 0.25, 0.5, 0.75, 1.0)):
        """An animated door the game slides when the hero walks through spot `did` (src/sliding-doors.js).

        groups: [(object-name prefixes, dx)] — every object whose name starts with a prefix moves by
        dx * frac along x (signed, so bi-parting leaves use +dx and -dx). box: world points covering the
        door closed and open (the crop rect). Frames are rendered only inside that rect and pasted onto
        the full render, so the light pass matches frame 0 exactly."""
        self.doors[did] = (groups, box, list(fracs))

    def _door_frames(self, rects):
        import numpy as np
        scene = self.scene
        W, H = scene.render.resolution_x, scene.render.resolution_y
        out = os.path.join(clay.DEMO, 'out')
        door_dir = os.path.join(clay.DEMO, 'public', 'art', 'doors')
        os.makedirs(door_dir, exist_ok=True)
        base_png = os.path.join(out, f'{self.slug}.png')

        def load(path):
            img = bpy.data.images.load(path)
            w, h = img.size
            a = np.empty(w * h * 4, dtype=np.float32)
            img.pixels.foreach_get(a)
            bpy.data.images.remove(img)
            return a.reshape(h, w, 4)
        base = load(base_png)
        r = scene.render
        for did, (groups, _, fracs) in self.doors.items():
            x, y, w, h = rects[did]
            objs = [(o, dx) for prefixes, dx in groups for o in scene.objects if o.name.startswith(tuple(prefixes))]
            home = {o.name: o.location.x for o, _ in objs}
            for k, frac in enumerate(fracs):
                frame = base
                if k:
                    for o, dx in objs:
                        o.location.x = home[o.name] + dx * frac
                    pad = 24
                    r.use_border, r.use_crop_to_border = True, False
                    r.border_min_x, r.border_max_x = max(0, (x - pad) / W), min(1, (x + w + pad) / W)
                    r.border_min_y, r.border_max_y = max(0, 1 - (y + h + pad) / H), min(1, 1 - (y - pad) / H)
                    tmp = os.path.join(out, f'{self.slug}-door-{did}-{k}.png')
                    r.filepath = tmp
                    r.image_settings.file_format, r.image_settings.color_mode = 'PNG', 'RGBA'   # save_rgb leaves WEBP/RGB
                    bpy.ops.render.render(write_still=True)
                    part = load(tmp)
                    frame = base.copy()
                    # rows are bottom-up in Blender images
                    y0, y1 = H - (y + h + pad), H - (y - pad)
                    sl = (slice(max(0, y0), min(H, y1)), slice(max(0, x - pad), min(W, x + w + pad)))
                    frame[sl] = part[sl]
                    r.use_border = False
                full = os.path.join(out, f'{self.slug}-door-{did}-{k}-full.png')
                img = bpy.data.images.new('door_frame', W, H, alpha=True)
                img.pixels.foreach_set(frame.ravel())
                img.filepath_raw, img.file_format = full, 'PNG'
                img.save()
                bpy.data.images.remove(img)
                rgb = clay.flat_array(full, self.bg)
                clay.save_rgb(clay.crop_px(rgb, [x, y, w, h]), os.path.join(door_dir, f'{self.slug}-{did}-{k}.webp'), quality=92)
                print('DOOR FRAME', did, k)
            for o, _ in objs:
                o.location.x = home[o.name]

    def hit(self, oid, x0, y0, z0, x1, y1, z1):
        """Tap box around a 3D object (all eight corners projected)."""
        self.openings_world[oid] = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]

    def opening(self, oid, p0, p1):
        """A doorway hit box in world coordinates (two opposite corners)."""
        self.openings_world[oid] = [p0, p1]

    # ------------------------------------------------------------ lights, camera, export
    def lights(self, key=3.6, fill=300, rim=200, warm=1.0):
        C, D = self.cols, self.rows
        clay.sun('key', (math.radians(50), math.radians(-12), math.radians(-25)), key, angle=8)
        clay.area_light('fill', (C / 2, 0, 8), (math.radians(25), 0, 0), C, fill, color=(1, 0.88 - 0.1 * (warm - 1), 0.76))
        clay.area_light('rim', (C / 2, D + 1, 6), (math.radians(-35), 0, 0), C - 2, rim, color=(1, 0.85, 0.65))

    def camera(self, target=None, cy=None, cz=None, lens=55, shift=-0.4):
        C, D = self.cols, self.rows
        corners = [(0, D, 0), (C, D, 0), (C, 0, 0), (0, 0, 0)]
        k = max(C / 14, D / 11)
        self.cam = clay.camera_level(self.scene, corners, target or TARGET,
                                     dict(cx=C / 2, cy=cy if cy is not None else -24.0 * k, cz=cz if cz is not None else 12.0 * k,
                                          lens=lens, shift=shift))
        return self.cam

    # ---------------------------------------------------------------- ambient motion (src/ambient.js)
    def sway(self, x0, y0, z0, x1, y1, z1, amp=4.0, phase=None, hang=False):
        """Let the plate inside this world box sway gently: rooted (tree canopies) or hanging from
        its top edge (noren, lanterns, straps)."""
        self.amb_specs.append(('sway', (x0, y0, z0, x1, y1, z1, amp, phase, hang)))

    def bulbs(self, pts, r=10, rgb=(255, 226, 170), mode='chase', speed=1.0, period=5):
        """Blinking bulbs at world points: 'chase' runs along the list, 'twinkle' blinks each one alone."""
        self.amb_specs.append(('bulbs', (list(pts), r, list(rgb), mode, speed, period)))

    def passing(self, panes, floor=None, speed=0.3, direction=-1):
        """Scenery running past windows: panes = world boxes on the window plane, floor = a world box."""
        self.amb_specs.append(('passing', (panes, floor, speed, direction)))

    def sway_objects(self, prefix, amp=3.5, phase=None):
        """Sway the plate over everything named prefix* (a tree's leaf clumps), measured in finish()."""
        self.amb_specs.append(('sway_obj', (prefix, amp, phase)))

    def dust(self, x0, y0, z0, x1, y1, z1, n=26, scale=1.0):
        """Dust motes drifting inside this world box."""
        self.amb_specs.append(('dust', (x0, y0, z0, x1, y1, z1, n, scale)))

    def wind(self, source, wide=0.3, fall=0.45, n=14, ink=('#ffc4b5', '#f5a18f', '#ffe9ce'), scale=1.0, key='wind'):
        """Petals or leaves blowing from a world point (wide/fall are fractions of the plate)."""
        self.amb_specs.append(('wind', (source, wide, fall, n, list(ink), scale, key)))

    def belt(self, quad, rails=(), steps=14, speed=0.55, direction=1):
        """Moving escalator steps: quad = 4 world points (near-left, near-right, far-right, far-left)."""
        self.amb_specs.append(('belt', (quad, rails, steps, speed, direction)))

    def _ambient(self, lamp_pts):
        amb = {'rocks': [], 'lamps': [l[:3] for l in lamp_pts]}
        box = lambda x0, y0, z0, x1, y1, z1: clay.screen_box(self.scene, self.cam, [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)])  # noqa: E731
        for i, (kind, a) in enumerate(self.amb_specs):
            if kind == 'sway':
                b = box(*a[:6])
                amb['rocks'].append([b[0], b[1], round(b[2] - b[0], 4), round(b[3] - b[1], 4), a[6], a[7] if a[7] is not None else round(i * 1.37 % 6.28, 2)]
                                    + ([1] if a[8] else []))
            elif kind == 'bulbs':
                pts, r, rgb, mode, speed, period = a
                amb.setdefault('bulbs', []).append({'pts': [[round(v, 1) for v in self.px(p)] for p in pts], 'r': r,
                                                    'rgb': rgb, 'mode': mode, 'speed': speed, 'period': period})
            elif kind == 'passing':
                panes, floor, speed, d = a
                rect = lambda b: [b[0], b[1], round(b[2] - b[0], 4), round(b[3] - b[1], 4)]  # noqa: E731
                amb['passing'] = {'panes': [rect(box(*q)) for q in panes], 'speed': speed, 'dir': d}
                if floor:
                    amb['passing']['floor'] = rect(box(*floor))
            elif kind == 'sway_obj':
                from mathutils import Vector
                bpy.context.view_layer.update()
                pts = [tuple(o.matrix_world @ Vector(c)) for o in self.scene.objects if o.name.startswith(a[0])
                       for c in o.bound_box]
                if pts:
                    b = clay.screen_box(self.scene, self.cam, pts)
                    b = [max(0.0, b[0]), max(0.0, b[1]), min(1.0, b[2]), min(1.0, b[3])]
                    if b[2] > b[0] and b[3] > b[1]:
                        amb['rocks'].append([b[0], b[1], round(b[2] - b[0], 4), round(b[3] - b[1], 4), a[1],
                                             a[2] if a[2] is not None else round(i * 1.37 % 6.28, 2)])
            elif kind == 'dust':
                b = box(*a[:6])
                amb['dust'] = {'rect': [b[0], b[1], round(b[2] - b[0], 4), round(b[3] - b[1], 4)], 'n': a[6], 'scale': a[7]}
            elif kind == 'wind':
                src, wide, fall, n, ink, scale, key = a
                amb[key] = {'source': self.S(src), 'wide': wide, 'fall': fall, 'n': n, 'ink': ink, 'scale': scale}
            elif kind == 'belt':
                quad, rails, steps, speed, d = a
                amb.setdefault('belts', []).append({
                    'quad': [[round(v, 1) for v in self.px(p)] for p in quad],
                    'rails': [[[round(v, 1) for v in self.px(p)] for p in r] for r in rails],
                    'steps': steps, 'speed': speed, 'dir': d})
        return amb

    def S(self, p):
        return [round(v, 4) for v in clay.to_screen(self.scene, self.cam, p)]

    def px(self, p):
        r = self.scene.render
        return clay.px(self.scene, self.cam, p, W=r.resolution_x, H=r.resolution_y)

    def finish(self, spots, spawn, water=None, footprints=None, extra=None, meta=None, cam=None):
        if self.cam is None:
            self.camera(**(cam or {}))
        scene, cam_, C, R = self.scene, self.cam, self.cols, self.rows
        corners = [(0, R, 0), (C, R, 0), (C, 0, 0), (0, 0, 0)]
        proj = [self.S(p) for p in corners]
        blocked = [{'id': oid, 'rect': clay.cells_of(R, C, x0, y0, x1, y1)} for oid, x0, y0, x1, y1 in self.blocking]
        if self.front:
            a, b, h = self.front
            for oid, x0, y0, x1, y1 in list(self.blocking):
                if oid.startswith('front-'):
                    rows = clay.cutaway_rows(scene, cam_, R, (x0 + x1) / 2, ((x0 + x1) / 2, 0.15, h + 0.14))
                    c0, c1 = math.floor(x0 + 0.05), math.ceil(x1 - 0.05)
                    if rows and min(rows) < R - 1:
                        blocked.append({'id': f'{oid}-cutaway', 'rect': [c0, min(rows), c1 - c0, R - min(rows)]})
        openings = {k: clay.screen_box(scene, cam_, v) for k, v in self.openings_world.items()}
        for sp in spots:
            if 'fixture3d' in sp:                      # facility glow point (plate pixels)
                sp['fixture'] = self.px(sp.pop('fixture3d'))
            if sp['id'] in openings and 'hit' not in sp:
                sp['hit'] = openings[sp['id']]
        data = {'schemaVersion': 1, 'id': self.slug, 'title': self.title, 'description': self.desc,
                'cols': C, 'rows': R, 'spawn': spawn, 'projection': proj, 'blocked': blocked, 'spots': spots,
                'water': water or []}
        if footprints:
            data['footprints'] = footprints
        if self.steam:
            data['steam'] = self.steam
        if self.front:
            a, b, h = self.front
            data['occluders'] = clay.rail_occluders(scene, cam_, [(-0.3, a), (b, C + 0.3)], h)
        data.update(extra or {})
        lamp_pts = [self.S(p) + [0.06] for p in self.lamps]
        m = {'room': self.slug, 'openings': openings, 'anchors': {},
             'light': {'lights': lamp_pts, 'reflections': [self.S((C * 0.3, R * 0.45, 0)) + [0.22],
                                                          self.S((C * 0.7, R * 0.4, 0)) + [0.22]]}}
        for k, v in (meta or {}).items():
            if k == 'anchors':
                m['anchors'].update(v)
            else:
                m[k] = v
        amb = self._ambient(lamp_pts)
        for k, v in (meta or {}).get('ambient', {}).items():   # a room's own ambient keys win, rocks add up
            if k == 'rocks':
                amb['rocks'] += v
            elif k == 'lamps' and not v:
                continue
            else:
                amb[k] = v
        m['ambient'] = amb
        door_rects = {did: clay.px_rect(scene, cam_, box, pad=4, W=scene.render.resolution_x, H=scene.render.resolution_y) for did, (_, box, _) in self.doors.items()}
        if self.doors:
            m.setdefault('doors', {}).setdefault(self.slug, {}).update(
                {did: {'rect': door_rects[did], 'frames': len(f)} for did, (_, _, f) in self.doors.items()})
        print('PROJECTION', proj)
        print('BLOCKED', blocked)
        clay.write_outputs(self.slug, self.art, scene, data, m, self.bg, PREVIEW)
        if self.doors and not PREVIEW and '--meta-only' not in sys.argv:
            self._door_frames(door_rects)
        return data, m
