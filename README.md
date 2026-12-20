# Skill3D — Image to 3D Starter Pipeline

This add-on provides a practical starter workflow for photo-to-3D using **TripoSR in Google Colab** and a Blender script for mesh processing/export.

## Important
- This is a workflow starter, not a bundled AI model or guaranteed one-click production tool.
- A single photo cannot reveal unseen sides accurately; hidden geometry is inferred.
- Colab GPU availability, package versions, and model interfaces can change. The notebook may need updates if upstream dependencies change.
- The Blender script processes an already-generated mesh; AI inference happens in Colab.

## Files
- `colab/Skill3D_TripoSR_Colab.ipynb` — image-to-3D starter notebook.
- `blender/blender_process.py` — imports a mesh, applies basic transforms/normals cleanup, and exports.
- `docs/USAGE.md` — step-by-step instructions.

## Quick start
1. Upload the notebook to Google Colab.
2. Select GPU runtime if available and run cells in order.
3. Upload a clear photo of one subject.
4. Download the generated mesh.
5. Run the Blender script or open the mesh in Blender to export GLB/OBJ/FBX/BLEND.

AI agents like Claude, ChatGPT, and Gemini can read and guide this repo, but need an execution environment (Colab/local computer) to actually run inference and Blender.
