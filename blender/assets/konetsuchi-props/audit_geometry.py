"""Audit Blender evaluated polygon counts, expanding nested collection instances.

Run: blender -b -t 4 --python-exit-code 1 --python audit_geometry.py -- /path/to/konetsuchi-props
Reads only; reports unique source and expanded equivalents at the saved viewport modifier levels.
"""
from pathlib import Path
import functools,json,sys,bpy

args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
check = "--check" in args
args=[a for a in args if a!="--check"]
root=Path(args[0]).resolve() if args else Path(__file__).resolve().parent
parts=[
    ("produce","produce/produce.blend","produce/produce.json"),
    ("display","produce/produce-displays.blend","produce/produce-displays.json"),
    ("records","records/konetsuchi-records.blend","records/records.json"),
    ("clothes","clothes/clothing.blend","clothes/manifest.json"),
    ("market","market/market-02.blend","market/market-02.json"),
    ("listening","listening/listening.blend","listening/listening.json"),
]
total={}
for group,file,manifest in parts:
    bpy.ops.wm.open_mainfile(filepath=str(root/file))
    # Showroom instances ensure that the depsgraph includes nested asset geometry.
    dg=bpy.context.evaluated_depsgraph_get()
    @functools.lru_cache(None)
    def size(name):
        ob=bpy.data.objects[name]
        e=ob.evaluated_get(dg);m=e.to_mesh()
        if m is None:return (0,0)
        quads=len(m.polygons)
        tr=sum(max(0,p.loop_total-2) for p in m.polygons)
        e.to_mesh_clear()
        return (quads,tr)

    def children(c):
        for ob in c.all_objects:
            if ob.instance_collection:
                yield from children(ob.instance_collection)
            elif ob.type in {"MESH","CURVE","FONT"}:
                yield ob.name

    for a in json.loads((root/manifest).read_text())["assets"]:
        col=bpy.data.collections[a["collection"]]
        expanded=list(children(col))
        def count(names):
            pair=[size(n) for n in names]
            return dict(faces=sum(a for a,_ in pair),triangles=sum(b for _,b in pair))
        total[a["collection"]]=dict(expanded=count(expanded),unique=count(set(expanded)))
print("ASSET_AUDIT "+json.dumps(total,sort_keys=True))

if check:
    budgets={"Produce | carrot":9000,"Produce | cherry-tomatoes":9500,
             "Display | long-vegetable-crate":94000,"Display | greens-crate":175000,
             "Display | vegetable-counter":125000,"Market | summer-crate":45000,
             "Market | market-counter":65000,
             "Listening | jukebox":4500,"Listening | listening-shelf":9500,
             "Listening | cafe-corner":9500}
    for key,limit in budgets.items():
        got=total[key]["expanded"]["triangles"]
        assert got<=limit,(key,got,limit)
    print("VERIFIED_GEOMETRY_BUDGETS",len(budgets))
