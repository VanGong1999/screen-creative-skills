---
name: diagnosing-ai-video-failures
description: "AI 视频失败诊断与修复技能。用户遇到变脸、多指、口型错位、闪烁、物理穿模、字幕乱码或成片不合格时使用。触发词：翻车, 修复, 多指, 闪烁, 口型, 穿模, 重抽, 局部重绘。"
license: MIT
---

# 失败诊断与修复

先分诊，再决定是否重抽。目标是把抽卡倍率压到 2.2x 以内。

## 五分钟决策树
1. 仅局部道具/文字瑕疵：SAM + ProPainter 或 Wan VACE 局部重绘，不整镜重来。
2. 动作构图好但脸飘：查侧脸是否超过 60°，回首帧 PuLID/Elements，或 Wan MoCha 换人。
3. 口型不对：先转 CFR、降噪、响度归一，再 LatentSync / InfiniteTalk。
4. 多指、走路穿模、打斗崩坏：停止盲抽，改规避剪辑或白模 + Pose/Depth 控制。
5. 闪烁、油画感、发灰：删 8k/HDR 词，单镜 ≤5s，时序超分，导出 bt709。

## 导演替代
跳过抓握、拥抱、坐下的接触瞬间；手部戏改中近景或独立手部特写；文字乱码一律后期贴。

数据库：`knowledge/assets/failure_cases_and_fixes_db.jsonl`
模型安全参数：`knowledge/assets/model_specific_pitfalls_and_safe_params.json`
检索：`python3 scripts/search_knowledge.py "闪烁" --in failures`
