---
name: scoring-ai-video
description: "AI 成片质检评分技能。用户要验收镜头、做废片门禁、对照 VBench 或判断能否进时间线时使用。触发词：质检, 评分, 验收, VBench, 废片, 一票否决。"
license: MIT
---

# 成片评分与门禁

综合分 = 0.35 客观 + 0.25 VLM + 0.40 导演盲测。

## 一票否决
- 主角串脸或身份分过低
- 多指、断肢、关节反折
- 悬浮、穿模、反重力
- 对白口型偏移超过 120ms

## 准入
- ≥85：商业 Hero，可入库
- 75–85：短剧上线，必要时超分补帧
- 65–75：只作短空镜或修复后使用
- <65 或触发否决：废片，按诊断码重抽或换模型

评分脚本：`knowledge/assets/eval_scripts/frameweave_eval_scorer.py`
量表：`knowledge/assets/frameweave_eval_rubric.json`
不要只看“更好看”的榜单分；慢动作可能刷高一致性，却不能剪。
