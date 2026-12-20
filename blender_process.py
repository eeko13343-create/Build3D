# Skill3D basic Blender import, cleanup, and export
# Usage: blender --background --python blender_process.py -- --input in.obj --output out.glb --format GLB
import bpy, sys, os, argparse

def args_after_dash():
    argv = sys.argv
    argv = argv[argv.index("--")+1:] if "--" in argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    p.add_argument("--format", choices=["GLB","GLTF","OBJ","FBX","BLEND"], default="GLB")
    return p.parse_args(argv)

def main():
    a = args_after_dash()
    if not os.path.isfile(a.input): raise FileNotFoundError(a.input)
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    ext = os.path.splitext(a.input)[1].lower()
    if ext == ".obj": bpy.ops.wm.obj_import(filepath=a.input)
    elif ext in (".glb",".gltf"): bpy.ops.import_scene.gltf(filepath=a.input)
    elif ext == ".fbx": bpy.ops.import_scene.fbx(filepath=a.input)
    elif ext == ".ply": bpy.ops.import_mesh.ply(filepath=a.input)
    else: raise RuntimeError("Unsupported input: "+ext)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    if not meshes: raise RuntimeError("No mesh objects found")
    for obj in meshes:
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.select_all(action="DESELECT"); obj.select_set(True)
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT")
    os.makedirs(os.path.dirname(os.path.abspath(a.output)), exist_ok=True)
    if a.format == "GLB": bpy.ops.export_scene.gltf(filepath=a.output, export_format="GLB")
    elif a.format == "GLTF": bpy.ops.export_scene.gltf(filepath=a.output, export_format="GLTF_SEPARATE")
    elif a.format == "OBJ": bpy.ops.wm.obj_export(filepath=a.output)
    elif a.format == "FBX": bpy.ops.export_scene.fbx(filepath=a.output)
    elif a.format == "BLEND": bpy.ops.wm.save_as_mainfile(filepath=a.output)
    print("Skill3D exported:", a.output, "| Blender:", bpy.app.version_string, "| meshes:", len(meshes))

if __name__ == "__main__": main()
