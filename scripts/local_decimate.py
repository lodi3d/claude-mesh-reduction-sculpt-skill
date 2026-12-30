"""Make a new GLB from a rigid single-mesh sculpt with Blender Decimate."""
from pathlib import Path
import argparse
import sys
import bpy
import bmesh


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--ratio", type=float, default=.1)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    if not bpy.app.background or args.output.exists() or args.output.suffix.lower() != ".glb":
        raise ValueError("Use background Blender and a new .glb output path.")
    if not 0 < args.ratio < 1:
        raise ValueError("Ratio must be between zero and one.")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=str(args.input.resolve()))
    obj, = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    if obj.find_armature() or obj.data.shape_keys:
        raise ValueError("Only static sculptures are supported.")
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=max(obj.dimensions)*1e-6)
    bm.to_mesh(obj.data)
    bm.free()
    modifier = obj.modifiers.new("Local fallback", 'DECIMATE')
    modifier.decimate_type = 'COLLAPSE'
    modifier.ratio = args.ratio
    modifier.use_collapse_triangulate = True
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(filepath=str(args.output.resolve()), export_format='GLB',
                              use_selection=True, export_animations=False, export_materials='NONE')
    print("Local fallback. Triangles:", len(obj.data.polygons))


if __name__ == "__main__":
    main()
