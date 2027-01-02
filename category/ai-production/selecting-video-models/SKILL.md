---
name: selecting-video-models
description: "AI 视频模型选型技能。用户要在 Veo、Kling、Seedance、Hailuo、Runway、Sora、Luma、Wan、混元、LTX 之间做镜头级路由时使用。触发词：选模型, 哪个模型, Kling, 即梦, 海螺, Veo, Wan, 可灵。"
license: MIT
---

# 镜头级模型路由

按镜头任务选模型，不按品牌信仰选模型。

| 任务 | 优先模型 |
|---|---|
| 分镜预演、低成本抽卡 | LTX-2.5 / Wan 2.2 5B |
| 中文短剧文戏、微表情 | Kling / Seedance / Hailuo |
| 武打、大幅度动作 | Kling / Wan + 动作参考 |
| 品牌 Hero、原生声景 | Veo 3 / Runway Gen-4 |
| 首尾帧转场、产品旋转 | Luma / Seedance 首尾帧 |
| 超现实奇观空镜 | Sora / Veo |
| 白模、局部重绘、私有 LoRA、对口型 | 自托管 Wan 2.1/2.2 |
| 开源写实空镜 | HunyuanVideo |

先跑 `python3 scripts/route_model.py "镜头描述"`，再查该模型安全参数。
新模型上线用 `knowledge/assets/cross_model_comparison_prompts.json` 做同题对比。
