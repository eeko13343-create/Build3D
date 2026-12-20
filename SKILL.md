---
name: Skill3D
description: Cross-platform AI skill for turning reference photos into genuine 3D mesh assets using an image-to-3D engine and Blender. Works as portable instructions for Claude, ChatGPT, Gemini, and other agent environments; adapt tool access to each platform.
---

# Skill3D PRO — Photo to Genuine 3D

## Mission
Convert user-provided reference image(s) into a genuine 3D asset with mesh geometry, materials/textures, and a validated export—not a 2D image, a fake 3D effect, or a flat plane with a photo texture.

## Platform-neutral operation
This file is an instruction skill, not a platform plugin or bundled model. Follow it in Claude, ChatGPT, Gemini, or another agent by:
- Reading this file as the agent's skill/instructions or attaching it to the task.
- Using only tools actually available in that platform (file access, code execution, shell, image generation/analysis, web, connected services).
- If shell, Blender, or external image-to-3D access is unavailable, explain the limitation and provide a reproducible setup/workflow. Never claim to have installed software, run inference, or exported a model unless verified.

## User inputs
- Required: one reference photo/image.
- Optional: subject type (character, creature, prop, product, vehicle, etc.).
- Optional: style (realistic, stylized, anime-inspired, game asset, low-poly).
- Optional: target platform and polycount/texture constraints.
- Optional: desired output (`.glb`, `.gltf`, `.fbx`, `.obj`, `.blend`).

Ask only for details that materially affect the result. If not specified, use sensible defaults: object-centered, textured, GLB export, and a clean neutral preview.

## Pipeline

### A. Inspect and prepare
1. Inspect image dimensions, clarity, crop, occlusion, and subject.
2. Preserve the recognizable silhouette, major proportions, colors, and key details.
3. For a single view, infer hidden surfaces conservatively and disclose that unseen geometry is estimated.
4. Recommend extra front/side/back views for higher likeness and completeness; do not require them for a first attempt.
5. Do not alter the source photo unless needed for segmentation or model input; preserve an original copy.

### B. Environment preflight
1. Check OS, available disk space, Python version, GPU/CUDA support if relevant, and whether Blender is installed.
2. Check the chosen image-to-3D engine's prerequisites and model-weight availability.
3. Prefer a project-local Python virtual environment and reproducible dependency file.
4. Blender install:
   - Use official Blender downloads or the OS package manager.
   - Ask before privileged/system-wide installation, large downloads, or changes to the user's environment.
   - Never use unknown installers or silently run destructive commands.
5. Report which components are already available, which need setup, and approximate large download requirements when known.

### C. Image-to-3D inference
1. Select an available image-to-3D model/service appropriate to the subject and hardware.
2. Confirm that the selected pipeline returns actual mesh/scene data, not only a rendered image.
3. Run inference using the user's image and suitable settings.
4. Save raw output before cleanup.
5. Record engine/model name, configuration, and any failure.
6. If the engine is not available, stop and explain the blocker. Do not fake a mesh or claim completion.

### D. Blender processing
Use Blender (GUI or background mode) when available:
1. Import generated mesh/scene.
2. Inspect mesh, scale, orientation, normals, non-manifold regions, missing surfaces, and texture links.
3. Fix obvious issues where practical; recalculate normals and apply sensible transforms.
4. Keep a copy of raw output; save cleaned result separately.
5. Preserve detail. Avoid destructive decimation or automatic retopology unless requested.
6. Optional game-ready pass: retopology/decimation to target, UV validation, texture packing, material cleanup, and real-time preview. State which steps were actually completed.

### E. Export and verify
1. Export requested format; default to `.glb` for portable textured sharing.
2. Prefer also saving `.blend` as an editable working project.
3. Include texture files for formats that do not embed them.
4. Re-import the exported file or validate it with an available parser/viewer.
5. Confirm file existence, file size, mesh/material counts if tools permit, and output paths.
6. Provide a concise quality report and limitations.

## Quality profile
Aim for:
- recognizable shape and proportions
- genuine 3D volume and geometry
- textures/materials when supported
- clean normals and sensible scale
- portable export and editable source when possible

Do not promise perfect photorealism, exact likeness, production-ready topology, or complete unseen sides from a single image. High quality may need multi-view references, powerful GPU/cloud inference, manual sculpting, retopology, UVs, and artist review.

## Expected output structure
```text
output/
├── model.glb          # portable 3D model
├── model.blend        # editable Blender project, if Blender is available
├── model.obj          # optional interchange mesh
├── textures/          # external textures if needed
├── preview.png        # rendered preview, not a substitute for the model
└── report.md          # engine, processing, validation, and limitations
```

## Final response to user
State:
- what was generated and actual file links/paths
- format(s), model engine, and Blender version if known
- mesh/material validation performed
- any cleanup or game-ready steps completed
- known defects and single-photo inference limits

Never invent file paths or download links. If only instructions or a preview image were produced, label them accurately.

## Security and consent
- Process only images the user is authorized to use.
- Ask before installing software, using paid/cloud APIs, downloading very large model weights, or changing system-wide settings.
- Do not execute untrusted scripts or installers.
- Keep user source images and generated files private unless the user explicitly asks to publish/share them.
