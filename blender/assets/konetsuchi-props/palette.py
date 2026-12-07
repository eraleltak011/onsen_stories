"""One versioned material registry for the Blender prop generators and their imports."""
import hashlib, json, re
import bpy

MATERIAL_TAG = "konetsuchi.palette_id"
SIGNATURE_TAG = "konetsuchi.palette_signature"

# Spec keys describe what light does, not what room owns the material.
FINISHES = {
    "matte": dict(rough=.73, coat=0., coat_rough=.28, sheen=0.),
    "produce": dict(rough=.48, coat=.27, coat_rough=.23, sheen=0.),
    "waxed_skin": dict(rough=.37, coat=.40, coat_rough=.18, sheen=0.),
    "wood": dict(rough=.34, coat=.57, coat_rough=.13, sheen=0.),
    "enamel": dict(rough=.30, coat=.66, coat_rough=.12, sheen=0.),
    "cloth": dict(rough=.63, coat=0., coat_rough=.28, sheen=.48),
    "linen": dict(rough=.72, coat=0., coat_rough=.28, sheen=.36),
    "wool": dict(rough=.69, coat=0., coat_rough=.28, sheen=.63),
    "vinyl": dict(rough=.24, coat=.52, coat_rough=.10, sheen=0.),
    "metal": dict(rough=.34, coat=.13, coat_rough=.21, sheen=0.),
    "paper": dict(rough=.71, coat=.03, coat_rough=.26, sheen=0.),
    "satin_print": dict(rough=.53, coat=.17, coat_rough=.24, sheen=0.),
    "plastic": dict(rough=.45, coat=.31, coat_rough=.22, sheen=0.),
    "rubber": dict(rough=.80, coat=.02, coat_rough=.29, sheen=0.),
}

# Common swatches. These keys are used directly by new assets; never rename a released key.
SHARED = {
    "wood.chestnut": ("926745", "b98b64", "wood", dict(axis=(.18,6,6), noise=12, bump=.17, depth=.0015)),
    "wood.smoked": ("624934", "946743", "wood", dict(axis=(.18,6,6), noise=12, bump=.16, depth=.0015)),
    "wood.cedar-end": ("b98e68", "d3ae85", "wood", dict(axis=(5,.22,3), noise=16, bump=.14, depth=.0013)),
    "metal.brass": ("a47744", "bb9259", "metal", dict(metal=.65, bump=.10)),
    "metal.silver": ("aab3b4", "c3c9ca", "metal", dict(metal=.62, bump=.10)),
    "metal.dark": ("535350", "767b75", "metal", dict(metal=.49)),
    "enamel.teal": ("4d746e", "729287", "enamel", dict(bump=.14)),
    "paper.ivory": ("dbccaa", "f4e8cc", "paper", dict(bump=.12)),
    "paper.kraft": ("a98a65", "c8a982", "paper", dict(bump=.18)),
    "studio.bisque": ("c8baa8", "d4c8b6", "matte", dict(bump=.02, depth=.00065)),
}

def linear(s):
    rgb=(int(s[i:i+2],16)/255 for i in (0,2,4))
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb)

def surface(key, color=None, dark_or_light=None, finish=None, **overrides):
    """Use a shared swatch or register a deliberately distinct category color."""
    if not re.fullmatch(r"[a-z][a-z0-9.-]+", key):
        raise ValueError(f"Material ID must be stable lowercase ASCII: {key}")
    if color is None:
        color, dark_or_light, finish, params = SHARED[key]
        overrides = {**params, **overrides}
    elif key in SHARED:
        raise ValueError(f"Use shared preset {key} without a color override.")
    finish = finish or "matte"
    spec = {**FINISHES[finish], **dict(noise=24., bump=.15, depth=.0010, sss=0., axis=(1,1,1), metal=0.), **overrides}
    signature = hashlib.sha256(json.dumps([color,dark_or_light,finish,spec],sort_keys=True).encode()).hexdigest()[:16]
    for old in bpy.data.materials:
        if old.get(MATERIAL_TAG)==key and old.get(SIGNATURE_TAG)==signature:
            return old
        if old.get(MATERIAL_TAG)==key:
            raise ValueError(f"Inconsistent recipe for shared material {key}")
    ma=bpy.data.materials.new("KN | "+key);ma.use_nodes=True;ma.diffuse_color=(*linear(color),1)
    ma[MATERIAL_TAG]=key;ma[SIGNATURE_TAG]=signature;ma["konetsuchi.finish"]=finish
    n,l=ma.node_tree.nodes,ma.node_tree.links
    p=n.get("Principled BSDF")
    for socket,value in dict(Roughness=spec["rough"],Metallic=spec["metal"]).items():p.inputs[socket].default_value=value
    p.inputs["Coat Weight"].default_value=spec["coat"]
    p.inputs["Coat Roughness"].default_value=spec["coat_rough"]
    p.inputs["Sheen Weight"].default_value=spec["sheen"]
    p.inputs["Sheen Roughness"].default_value=.42
    p.inputs["Subsurface Weight"].default_value=spec["sss"]
    p.inputs["Subsurface Scale"].default_value=.006
    if finish=="cloth":p.inputs["Specular IOR Level"].default_value=.32
    p.inputs["Base Color"].default_value=ma.diffuse_color
    coord=n.new("ShaderNodeTexCoord");axis=n.new("ShaderNodeVectorMath");axis.operation="MULTIPLY"
    axis.inputs[1].default_value=spec["axis"];l.new(coord.outputs["Generated"],axis.inputs[0])
    noise=n.new("ShaderNodeTexNoise");noise.inputs["Scale"].default_value=spec["noise"];noise.inputs["Detail"].default_value=2.
    l.new(axis.outputs["Vector"],noise.inputs["Vector"])
    if dark_or_light and dark_or_light!=color:
        ramp=n.new("ShaderNodeValToRGB")
        for e,c,t in zip(ramp.color_ramp.elements,(color,dark_or_light),(.17,.83)):
            e.position=t;e.color=(*linear(c),1)
        l.new(noise.outputs["Fac"],ramp.inputs[0]);l.new(ramp.outputs[0],p.inputs["Base Color"])
    if spec["bump"]:
        b=n.new("ShaderNodeBump");b.inputs["Strength"].default_value=spec["bump"];b.inputs["Distance"].default_value=spec["depth"]
        l.new(noise.outputs["Fac"],b.inputs["Height"]);l.new(b.outputs["Normal"],p.inputs["Normal"])
    return ma

def _shader_snapshot(material):
    """Guard against merging someone's edited material with the original recipe."""
    if not material.use_nodes or not material.node_tree:return None
    def value(s):
        try:
            v=s.default_value
            return v if isinstance(v,(float,int,str,bool)) else tuple(v)
        except (AttributeError, TypeError):return None
    rows=[]
    for n in sorted(material.node_tree.nodes,key=lambda n:n.name):
        ext=None
        if hasattr(n,"color_ramp"):
            r=n.color_ramp;ext=(r.interpolation,r.color_mode,[(e.position,tuple(e.color)) for e in r.elements])
        rows.append((n.name,n.bl_idname,getattr(n,"operation",None),[value(s) for s in n.inputs],ext))
    links=sorted((l.from_node.name,l.from_socket.identifier,l.to_node.name,l.to_socket.identifier) for l in material.node_tree.links)
    return (tuple(material.diffuse_color),rows,links)

def consolidate_materials(materials=None, preferred=()):
    """Merge only matching KN recipes with identical live shader graphs, preserving edited variants."""
    source=list(bpy.data.materials if materials is None else materials)
    initial={m.as_pointer() for m in preferred}
    candidates=sorted(list(bpy.data.materials),key=lambda m:(m.as_pointer() not in initial,m.name))
    allowed={m.as_pointer() for m in source}
    canonical={}
    removed=0
    for m in candidates:
        key=(m.get(MATERIAL_TAG),m.get(SIGNATURE_TAG))
        if not all(key) or m.library:continue
        state=_shader_snapshot(m)
        # Same ID can be intentionally edited; keep separate buckets for actual graph differences.
        bucket=canonical.setdefault(key,[])
        match=next((p for signature,p in bucket if signature==state),None)
        if match is None:
            bucket.append((state,m))
        elif m.as_pointer() in allowed:
            m.user_remap(match)
            bpy.data.materials.remove(m)
            removed+=1
    return removed
