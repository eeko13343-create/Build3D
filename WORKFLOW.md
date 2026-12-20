# Skill3D PRO Workflow

## Minimal flow
Photo → image inspection/segmentation → image-to-3D inference → raw mesh/texture → Blender import and cleanup → GLB export → validation → report.

## Required truth checks
- Is there a real mesh with vertices/faces?
- Are materials/textures included or correctly linked?
- Did Blender actually run, or was it only recommended?
- Does the exported file exist and open?
- Are inferred unseen details disclosed?

## Suggested agent behavior
Start with a lightweight preflight. If local GPU inference is unavailable, ask before choosing a paid/cloud service or downloading large model weights. Do not substitute a generated preview image for the requested 3D file.
