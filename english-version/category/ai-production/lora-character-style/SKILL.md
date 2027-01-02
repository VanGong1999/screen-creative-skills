---
name: lora-character-style
description: "Train character or style LoRAs for Flux, Wan, Hunyuan, or LTX, including dataset rules and trainer choice. Use when locking a recurring face or look. Triggers: LoRA, train, character model, musubi, ai-toolkit."
license: MIT
---

# Character and Style LoRA

- Character image LoRA: 18-35 stills; close-up 40 percent, medium 35 percent, full or profile 25 percent; at least five outfits, five lighting setups, varied expressions.
- Style LoRA: 50-120 stills across subjects so it does not memorize one face.
- Video LoRA: every clip is a single take, 2-5 seconds. Wan/Hunyuan frames 4n+1; LTX 8n+1.

Trainers: ai-toolkit for Flux characters; musubi-tuner for 24GB Wan; diffusion-pipe for multi-GPU or Wan 2.2 MoE; official LTX trainer for IC-LoRA.

Configs: `knowledge/assets/lora_configs/`. Put the trigger first. Inference strength is usually 0.70-0.85.
