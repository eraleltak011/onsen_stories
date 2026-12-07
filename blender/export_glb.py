"""Portable GLB export. Procedural surface detail is simplified to PBR colors."""
import json
from pathlib import Path
import bpy


def export_room(room, scene):
    out = Path(__file__).resolve().parents[1] / 'public' / 'models'
    out.mkdir(parents=True, exist_ok=True)
    # Convert text/curves, preserving their evaluated shapes and transforms.
    bpy.ops.object.select_all(action='DESELECT')
    for obj in scene.objects:
        if obj.type in {'MESH', 'CURVE', 'FONT', 'SURFACE'}:
            obj.select_set(True)
    bpy.context.view_layer.objects.active = next(o for o in scene.objects if o.select_get())
    bpy.ops.object.convert(target='MESH')
    for mat in bpy.data.materials:
        if not mat.use_nodes:
            continue
        bsdf = next((n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not bsdf:
            continue
        for name in ('Base Color', 'Normal', 'Coat Normal', 'Roughness'):
            socket = bsdf.inputs.get(name)
            if socket:
                for link in list(socket.links):
                    mat.node_tree.links.remove(link)
        bsdf.inputs['Base Color'].default_value = mat.diffuse_color
    target = out / f'{room}.glb'
    bpy.ops.export_scene.gltf(filepath=str(target), export_format='GLB',
                              use_selection=True, export_apply=True, export_cameras=False,
                              export_lights=False, export_animations=False)
    evaluated = bpy.context.evaluated_depsgraph_get()
    triangles = 0
    for obj in scene.objects:
        if obj.type == 'MESH':
            mesh = obj.evaluated_get(evaluated).to_mesh()
            mesh.calc_loop_triangles()
            triangles += len(mesh.loop_triangles)
            obj.evaluated_get(evaluated).to_mesh_clear()
    (out / f'{room}.json').write_text(json.dumps({'room': room, 'bytes': target.stat().st_size,
        'triangles': triangles, 'materials': len(bpy.data.materials)}, indent=2))
    print('DONE', target)
