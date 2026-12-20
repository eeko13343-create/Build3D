"""Skill3D PRO: basic Blender environment check.
Run with: blender --background --python scripts/blender_check.py
This script does not install Blender or generate a model.
"""
import bpy
import json
import sys

info = {
    "blender_version": bpy.app.version_string,
    "blender_executable": bpy.app.binary_path,
    "python_version": sys.version.split()[0],
    "scene_objects": len(bpy.context.scene.objects),
    "available_exporters": ["glTF/GLB (built-in operator, version-dependent)"],
}
print("SKILL3D_ENVIRONMENT=" + json.dumps(info, indent=2))
