---
name: selecting-video-models
description: "Route each shot to Veo, Kling, Seedance, Hailuo, Runway, Sora, Luma, Wan, Hunyuan, or LTX. Use when choosing a video model. Triggers: which model, Kling, Seedance, Veo, Wan."
license: MIT
---

# Shot-Level Model Routing

Choose by shot job.

| Job | Prefer |
|---|---|
| Previz and cheap exploration | LTX-2.5 / Wan 2.2 5B |
| Chinese dialogue and micro-expression | Kling / Seedance / Hailuo |
| Fights and large action | Kling / Wan plus motion reference |
| Brand hero and native soundscape | Veo 3 / Runway Gen-4 |
| Start/end frame transition or product spin | Luma / Seedance start-end |
| Surreal spectacle | Sora / Veo |
| Greybox, local repair, private LoRA, lipsync | Self-hosted Wan 2.1/2.2 |
| Open-source live-action plates | HunyuanVideo |

Run `python3 scripts/route_model.py "shot description"` first.
