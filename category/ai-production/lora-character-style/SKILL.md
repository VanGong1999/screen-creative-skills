---
name: lora-character-style
description: "影视角色与画风 LoRA 训练技能。用户要训练 Flux/Wan/混元/LTX LoRA，准备数据集或选择训练框架时使用。触发词：LoRA, 训练, 角色模型, 画风模型, musubi, ai-toolkit。"
license: MIT
---

# 角色与画风 LoRA

## 数据
- 角色图像 LoRA：18–35 张，近景 40% / 半身 35% / 全身侧面 25%；至少 5 套服装、5 种光、多种表情。
- 画风 LoRA：50–120 张，必须跨题材，防止记住某一张脸。
- 视频 LoRA：每条必须单镜头无硬切，2–5 秒；Wan/混元帧数 4n+1，LTX 8n+1。

## 框架
- 图像角色：ostris ai-toolkit
- 单卡 24GB 训 Wan：musubi-tuner，FP8 + blocks swap
- 多卡或 Wan 2.2 MoE：diffusion-pipe
- LTX：官方 trainer，可做 IC-LoRA

配置模板：`knowledge/assets/lora_configs/`
触发词前置，推理强度通常 0.70–0.85。训练后用同一套分镜做锁脸回归测试。
