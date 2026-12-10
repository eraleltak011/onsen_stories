"""Optional Blender helper: append one narrowly scoped collection and instance it."""
from pathlib import Path
import math
import bpy
from palette import consolidate_materials
ROOT=Path(__file__).resolve().parent
SOURCES={
  'produce':'produce/produce.blend', 'display':'produce/produce-displays.blend',
  'records':'records/konetsuchi-records.blend', 'clothes':'clothes/clothing.blend',
  'market':'market/market-02.blend',
  'listening':'listening/listening.blend',
  'street':['street/park-sorting-bin.blend','street/street-props-03.blend'],   # a group may span files
}
_LOADED={}

def load_asset(group, collection):
    files=SOURCES[group] if isinstance(SOURCES[group],list) else [SOURCES[group]]
    path=None
    for f in files:                                   # the first file of the group that holds the collection
        p=(ROOT/f).resolve()
        with bpy.data.libraries.load(str(p), link=False, assets_only=True) as (available,_):
            if collection in available.collections:
                path=p
        if path:
            break
    path=path or (ROOT/files[0]).resolve()
    key=(path,collection)
    cached=_LOADED.get(key)
    if cached is not None:
        try:
            if bpy.data.collections.get(cached.name)==cached:
                return cached
        except ReferenceError:
            pass
    existing=list(bpy.data.materials)
    have={m.as_pointer() for m in existing}
    with bpy.data.libraries.load(str(path), link=False, assets_only=True) as (available,wanted):
        if collection not in available.collections:
            raise ValueError(f'{collection!r} not in {path.name}')
        wanted.collections=[collection]
    loaded=wanted.collections[0]
    consolidate_materials([m for m in bpy.data.materials if m.as_pointer() not in have], preferred=existing)
    _LOADED[key]=loaded
    return loaded

def place(group,collection,xyz,*,name=None,scale=1.0,heading_deg=0,tilt_deg=0,parent=None,target=None):
    """Scale is Blender scene units per meter (1 in native metric scene). xyz is center of footprint at contact height."""
    c=load_asset(group,collection)
    ob=bpy.data.objects.new(name or collection,None)
    (target or bpy.context.scene.collection).objects.link(ob)
    ob.instance_type='COLLECTION';ob.instance_collection=c
    ob.parent=parent;ob.location=xyz;ob.rotation_euler=(math.radians(tilt_deg),0,math.radians(heading_deg))
    ob.scale=(scale,)*3;ob.empty_display_size=.04
    return ob
