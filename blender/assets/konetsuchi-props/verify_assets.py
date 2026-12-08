"""Headless Blender smoke test for the package, independent of the game checkout."""
from pathlib import Path
import bpy, json, sys
from mathutils import Vector, Matrix
P=Path(__file__).parent.resolve()
sys.path.insert(0,str(P))
from place_asset import place
sets=[('produce','produce/produce.json'),('display','produce/produce-displays.json'),
      ('records','records/records.json'),('clothes','clothes/manifest.json'),('market','market/market-02.json'),
      ('listening','listening/listening.json')]
n=0
for kind,path in sets:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    checks=json.loads((P/path).read_text())
    for a in checks['assets']:
        assert all(v>0 for v in (a.get('dimensions_cm') or a.get('meters') or a.get('nominal_size_m') or a['dimensions_m'])),a
        ob=place(kind,a['collection'],(0,0,0))
        c=ob.instance_collection
        assert c is not None and c.asset_data is not None and not c.library and len(c.objects)>0,(kind,a)
        assert Vector(c.instance_offset).length<.00001,(kind,a)
        d=bpy.context.evaluated_depsgraph_get()
        def vertices(coll,xf):
            for orig in coll.objects:
                local=xf @ orig.matrix_basis
                if orig.instance_collection:
                    yield from vertices(orig.instance_collection,local@Matrix.Translation(-orig.instance_collection.instance_offset))
                elif orig.type in ('MESH','CURVE','FONT'):
                    e=orig.evaluated_get(d);m=e.to_mesh()
                    if m:
                        for v in m.vertices: yield local@v.co
                        e.to_mesh_clear()
        points=list(vertices(c,Matrix.Identity(4)))
        assert len(points)>20,(kind,a)
        lo=[min(v[i] for v in points) for i in range(3)]
        hi=[max(v[i] for v in points) for i in range(3)]
        assert max(b-a for a,b in zip(lo,hi))<2.0,(a,lo,hi)
        assert abs(lo[-1])<.033,(a,lo,hi)
        if kind in ('produce','display','clothes','market','listening'):
            nominal=[v/100 for v in a['dimensions_cm']] if kind=='produce' else (a.get('meters') or a['dimensions_m'])
            assert all(abs((H-L)-N)<.009 for L,H,N in zip(lo,hi,nominal)),(a,lo,hi)
        second=place(kind,a['collection'],(1,2,3),scale=1.3)
        assert second.instance_collection==c
        bpy.data.objects.remove(second,do_unlink=True);bpy.data.objects.remove(ob,do_unlink=True)
        n+=1
    assert not [(i.name,i.filepath) for i in bpy.data.images if i.source=='FILE' and i.filepath and not i.packed_file]
    print('OK',kind,len(checks['assets']))
print('VERIFIED_COLLECTIONS',n)

# Cross-file append in one scene, both repeating a collection and mixing categories.
from palette import MATERIAL_TAG, SIGNATURE_TAG, consolidate_materials, surface
bpy.ops.wm.read_factory_settings(use_empty=True)
seen={}
for kind,path in sets:
    for a in json.loads((P/path).read_text())["assets"]:
        row=place(kind,a["collection"],(0,0,0))
        if kind=="display" or a.get("type")=="display":
            items=[x for x in row.instance_collection.objects if x.instance_collection]
            assert items and len({x.instance_collection for x in items})<len(items),(a,"expected nested shared assets")
        if a.get("type")=="set":
            items=[x for x in row.instance_collection.objects if x.instance_collection]
            assert len(items)>=5 and len(items)==len(row.instance_collection.objects),(a,"expected modular set")
        seen[(kind,a["collection"])]=row.instance_collection
materials=[m for m in bpy.data.materials if m.get(MATERIAL_TAG)]
ids=[m[MATERIAL_TAG] for m in materials]
assert len(ids)==len(set(ids)),[(m.name,m[MATERIAL_TAG]) for m in materials]
assert len(ids)<=82, len(ids)
assert all(m.get(SIGNATURE_TAG) for m in materials)
for tag,channel,floor in [
    ("wood.chestnut","Coat Weight",.45),("enamel.teal","Coat Weight",.55),
    ("cloth.indigo","Sheen Weight",.40),("cloth.brick","Sheen Weight",.55),
    ("record.ebony","Coat Weight",.40),
    ("game.eggplant-purple","Coat Weight",.54),("game.varnish-cedar","Coat Weight",.51),
    ("game.enamel-milky-teal","Coat Weight",.56),("game.canvas-crimson","Sheen Weight",.45),
]:
    m=next(m for m in materials if m[MATERIAL_TAG]==tag)
    assert m.node_tree.nodes["Principled BSDF"].inputs[channel].default_value>=floor,(tag,channel)
for (kind,name),old in seen.items():
    v=place(kind,name,(2,0,0));assert v.instance_collection==old
assert len([m for m in bpy.data.materials if m.get(MATERIAL_TAG)])==len(ids)
wood=surface('wood.chestnut'); duplicate=wood.copy()
assert consolidate_materials([duplicate],preferred=[wood])==1
edit=wood.copy(); edit.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value=.92
assert consolidate_materials([edit],preferred=[wood])==0
assert bpy.data.materials.get(edit.name)==edit
print("VERIFIED_SHARED_MATERIALS",len(ids))

for m in materials:
    if not m[MATERIAL_TAG].startswith("game."):
        continue
    for node in m.node_tree.nodes:
        if node.bl_idname=="ShaderNodeBump":
            assert node.inputs["Strength"].default_value<=.051,m.name
    principled=m.node_tree.nodes["Principled BSDF"]
    assert principled.inputs["Roughness"].default_value<=.45,m.name
    if m.get("konetsuchi.finish") in ("wood","enamel","waxed_skin","produce"):
        assert .39<=principled.inputs["Coat Weight"].default_value<=.601,m.name
assert json.loads((P/"market/market-02.json").read_text())['reference_cell_width_px']==45.0
assert json.loads((P/"listening/listening.json").read_text())["reference_cell_width_px"]==45.0
print("VERIFIED_GAME_SCALE 45")
