"""Bridge to the reusable prop library in blender/assets/konetsuchi-props.

KitProduce mimics goods.Goods' produce methods (n, x, y, z, s=1.0, rot=0.0) so existing layout code
(market_parts.mound, crate rows) can swap in library assets without changes.

Library assets are metric (1 unit = 1 m, origin at the bottom centre, +Z up). Room scenes are
1 unit = 1 cell, so every kind has a per-metre scale chosen to match the old model of the same kind.
"""
import json
import math
import os
import sys

from mathutils import Euler, Vector

LIB = os.path.join(os.path.dirname(__file__), 'assets', 'konetsuchi-props')
sys.path.insert(0, LIB)
import place_asset  # noqa: E402

# kind -> (library id, scene units per metre at s=1, lie the long axis flat)
PRODUCE = {
    'tomato': ('tomato', 3.4, False),
    'apple': ('apple', 3.5, False),
    'onion': ('onion', 3.6, False),
    'eggplant': ('eggplant', 2.2, True),
    'sweet_potato': ('sweet-potato', 2.0, False),
    'carrot': ('carrot', 2.4, True),
    'radish': ('radish', 2.6, False),
    'broccoli': ('broccoli', 2.4, False),
    'cabbage': ('cabbage', 3.2, False),
    'lettuce': ('lettuce', 2.8, False),
}


MANIFESTS = {'produce': 'produce/produce.json', 'display': 'produce/produce-displays.json',
             'records': 'records/records.json', 'clothes': 'clothes/manifest.json',
             'market': 'market/market-02.json', 'street': ['street/park-sorting-bin.json', 'street/street-props-03.json']}


def _manifest(path, key=None):
    if isinstance(path, list):                         # a group spread over several manifests
        out = {}
        for p in path:
            out.update(_manifest(p))
        return out
    with open(os.path.join(LIB, path)) as f:
        return {a['id']: a for a in json.load(f)['assets']}


def size_m(a):
    """(w, d, h) in metres from any manifest entry."""
    if 'dimensions_cm' in a:
        return tuple(v / 100 for v in a['dimensions_cm'])
    return tuple(a.get('meters') or a.get('nominal_size_m') or a['dimensions_m'])


def preload(group, *ids):
    """Append collections BEFORE any market_parts.Place block (Place re-parents new parentless objects)."""
    meta = _manifest(MANIFESTS[group])
    return [place_asset.load_asset(group, meta[i]['collection']) for i in ids]


def put(group, aid, xyz, *, units=None, scale=None, heading=0.0, name=None, parent=None):
    """Place library asset `aid` (manifest id) with its base centre at xyz (scene units).

    Give `units` = desired width in scene units (scale derived from the manifest width), or a raw
    `scale` = scene units per metre. heading is radians about +Z (asset front is -Y)."""
    a = _manifest(MANIFESTS[group])[aid]
    if scale is None:
        scale = (units or 1.0) / size_m(a)[0]
    return place_asset.place(group, a['collection'], xyz, name=name, scale=scale,
                             heading_deg=math.degrees(heading), parent=parent)


_GLAZED = set()


def glaze(collection, coat=0.55, rough_mul=0.55, bump_mul=0.35):
    """Extra gloss pass (library v01 shipped matte; later versions carry finishes, so this is opt-in)."""
    def objs(c):
        for o in c.objects:
            yield o
            if o.instance_collection:
                yield from objs(o.instance_collection)
        for ch in c.children:
            yield from objs(ch)
    for o in objs(collection):
        for slot in getattr(o, 'material_slots', ()):
            m = slot.material
            if not m or m.name in _GLAZED or not m.node_tree:
                continue
            _GLAZED.add(m.name)
            for n in m.node_tree.nodes:
                if n.bl_idname == 'ShaderNodeBsdfPrincipled':
                    n.inputs['Roughness'].default_value *= rough_mul
                    n.inputs['Coat Weight'].default_value = coat
                    n.inputs['Coat Roughness'].default_value = 0.15
                elif n.bl_idname == 'ShaderNodeBump':
                    n.inputs['Strength'].default_value *= bump_mul


class KitProduce:
    def __init__(self, kinds=None, gloss=False):
        self.meta = _manifest('produce/produce.json', 'produce')
        # Append every collection up front: market_parts.Place re-parents any new parentless object,
        # which would otherwise grab the appended collection's own objects.
        for kind in kinds or PRODUCE:
            c = place_asset.load_asset('produce', self.meta[PRODUCE[kind][0]]['collection'])
            if gloss:
                glaze(c)

    def __getattr__(self, kind):
        if kind not in PRODUCE:
            raise AttributeError(kind)
        return lambda n, x, y, z, s=1.0, rot=0.0, **_: self.place(kind, n, x, y, z, s, rot)

    def place(self, kind, n, x, y, z, s=1.0, rot=0.0):
        aid, per_m, lie = PRODUCE[kind]
        a = self.meta[aid]
        w, d, h = (v / 100 for v in a['dimensions_cm'])
        k = per_m * s
        if not lie:
            return place_asset.place('produce', a['collection'], (x, y, z), name=n, scale=k, heading_deg=math.degrees(rot))
        # Lying down: tip the long (Z) axis flat, then point it along +x turned by rot; keep it resting on z.
        e = Euler((math.radians(90), 0, rot + math.pi / 2))
        centre = e.to_matrix() @ Vector((0, 0, h * k / 2))
        loc = Vector((x, y, z + d * k / 2)) - centre
        ob = place_asset.place('produce', a['collection'], loc, name=n, scale=k)
        ob.rotation_euler = e
        return ob
