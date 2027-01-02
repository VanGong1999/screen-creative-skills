---
name: comfyui-film-workflows
description: "ComfyUI 影视工作流技能。用户要选可运行工作流、按显存部署 Wan/混元/LTX、做一致性、口型、超分或局部重绘时使用。触发词：ComfyUI, 工作流, Wan I2V, VACE, LatentSync, 超分。"
license: MIT
---

# ComfyUI 影视工作流

先定任务和显存，再选工作流，不要从节点海开始。

## 任务到工作流
- 高质量 I2V：Wan 2.1/2.2 14B，16–24GB，必要时 FP8/BlockSwap
- 快速预演：LTX-2.5 两阶段蒸馏
- 长视频低显存：FramePack
- 多主体：SkyReels-A2 / Phantom
- 局部编辑：Wan VACE
- 口型：LatentSync 1.5 / InfiniteTalk
- 超分：SeedVR2
- 白模控制：Depth ControlNet / Fun-Control
- 多角色分区：regional IP-Adapter

目录：`knowledge/assets/comfyui_top_workflows_catalog.json`
可运行 JSON：`knowledge/assets/comfyui_workflows/`
清单：`knowledge/assets/comfyui_workflows_manifest.json`

部署时核对模型文件名、分辨率桶和帧数：Wan/混元用 4n+1，LTX 用 8n+1。
