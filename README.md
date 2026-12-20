# Skill3D PRO

Portable AI-agent skill for converting a reference photo into a **genuine 3D model** using an image-to-3D inference engine and Blender cleanup/export.

## Cross-platform use

The core skill is in `skills/skill3d/SKILL.md`. It is platform-neutral and can be used with:

- **Claude**: add the folder as a Claude Skill / project instruction according to the current Claude interface and supported skill packaging.
- **ChatGPT**: upload `SKILL.md` or the repository ZIP as project knowledge/instructions, or use it in a custom GPT that supports file-based instructions and tools.
- **Gemini**: attach `SKILL.md` to a Gem's instructions/knowledge or upload it in a conversation where file context is supported.
- **Other agents**: load the Markdown file as their system/task skill.

Exact installation UI and support for running shell code varies by platform and account. The file itself does not install a 3D engine or grant tool access.

## Repository layout

```text
Skill3D-PRO/
├── README.md
├── LICENSE
├── .gitignore
├── skills/
│   └── skill3d/
│       └── SKILL.md
├── scripts/
│   └── blender_check.py
└── docs/
    └── WORKFLOW.md
```

## What it does

1. Inspect photo and subject.
2. Check runtime, GPU, Blender, and model prerequisites.
3. Use an actual image-to-3D engine to generate mesh/texture data.
4. Import and clean geometry in Blender.
5. Export and validate GLB/OBJ/FBX/BLEND where supported.
6. Report output and limitations honestly.

## Important

- A single photo cannot reveal unseen sides accurately; multi-view references improve reconstruction.
- This is a workflow skill, not an AI model, Blender installer, or bundled image-to-3D checkpoint.
- To make an asset, the agent needs access to an image-to-3D engine/service and file execution tools. A text-only chat cannot independently run Blender or export a mesh.
- Check licenses and hardware requirements for any chosen AI model or service.

## Quick start

1. Upload this repository to GitHub.
2. Give `skills/skill3d/SKILL.md` to your AI agent as a skill/instruction file.
3. Provide a reference photo and request a `.glb` model.
4. Let the agent use available inference tools and Blender, then verify the actual output files.
