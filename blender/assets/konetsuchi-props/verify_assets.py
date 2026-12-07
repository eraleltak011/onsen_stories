"""Headless Blender smoke test for the package, independent of the game checkout."""
from pathlib import Path
import bpy, json, sys
from mathutils import Vector, Matrix
P=Path(__file__).parent.resolve()
sys.path.insert(0,str(P))
from place_asset import place
sets=[('produce','produce/produce.json'),('display','produce/produce-displays.json'),
      ('records','records/records.json'),('clothes','clothes/manifest.json')]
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
        if kind in ('produce','display','clothes'):
            nominal=[v/100 for v in a['dimensions_cm']] if kind=='produce' else (a.get('meters') or a['dimensions_m'])
            assert all(abs((H-L)-N)<.009 for L,H,N in zip(lo,hi,nominal)),(a,lo,hi)
        second=place(kind,a['collection'],(1,2,3),scale=1.3)
        assert second.instance_collection==c
        bpy.data.objects.remove(second,do_unlink=True);bpy.data.objects.remove(ob,do_unlink=True)
        n+=1
    assert not [(i.name,i.filepath) for i in bpy.data.images if i.source=='FILE' and i.filepath and not i.packed_file]
    print('OK',kind,len(checks['assets']))
print('VERIFIED_COLLECTIONS',n)
