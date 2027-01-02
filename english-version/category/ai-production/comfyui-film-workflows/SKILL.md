---
name: comfyui-film-workflows
description: "Pick runnable ComfyUI workflows by task and VRAM for Wan, Hunyuan, LTX, consistency, lipsync, upscale, or local repair. Use for ComfyUI film pipelines. Triggers: ComfyUI, workflow, Wan I2V, VACE, LatentSync."
license: MIT
---

# ComfyUI Film Workflows

Start from task and VRAM.

- High-quality I2V: Wan 2.1/2.2 14B, 16-24GB, FP8 or block swap if needed
- Fast previz: LTX-2.5 two-stage distilled
- Long video, low VRAM: FramePack
- Multi-subject: SkyReels-A2 / Phantom
- Local edit: Wan VACE
- Lipsync: LatentSync 1.5 / InfiniteTalk
- Upscale: SeedVR2
- Greybox control: Depth ControlNet / Fun-Control

Catalog: `knowledge/assets/comfyui_top_workflows_catalog.json`
Runnable JSON: `knowledge/assets/comfyui_workflows/`
Wan/Hunyuan frames follow 4n+1; LTX follows 8n+1.
