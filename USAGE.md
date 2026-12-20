# Skill3D usage

## Photo to mesh in Colab
1. Open https://colab.research.google.com/
2. Upload `colab/Skill3D_TripoSR_Colab.ipynb`.
3. Select Runtime → Change runtime type → GPU if available.
4. Run cells in order and upload a clear photo with a single subject.
5. The notebook clones the TripoSR repository and runs its inference command. Upstream setup or CLI arguments may change; if a cell fails, consult the current TripoSR README.
6. Download generated OBJ/GLB/PLY and texture files when produced.

## Blender processing/export
Install Blender from https://www.blender.org/download/

Example:
```bash
blender --background --python blender/blender_process.py -- --input /path/to/generated.obj --output /path/to/model.glb --format GLB
```

Formats: GLB, GLTF, OBJ, FBX, BLEND (depending on Blender version/exporter availability).

This is basic cleanup—not professional sculpting, retopology, rigging, or guaranteed game-ready optimization.
