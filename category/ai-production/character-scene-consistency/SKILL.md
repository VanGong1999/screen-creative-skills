---
name: character-scene-consistency
description: "角色与场景一致性技能。用户要解决变脸、串脸、换装崩脸、多集主角漂移或场景家具乱变时使用。触发词：一致性, 锁脸, 变脸, 串脸, 三视图, LoRA, 空景, Elements。"
license: MIT
---

# 角色与场景一致性

## 连载级方案
正面 + 45° + 侧面 + 全身四视图 → 角色 LoRA（强度 0.70–0.85）→ 每镜 PuLID/LoRA 定妆首帧 → I2V。
ArcFace 首中尾相似度低于 0.50 预警，低于 0.45 重抽。

## 选型
- 单条短片：PuLID-Flux 或 Kling Elements / Runway References。
- 10 集以上：必须训练角色 LoRA。
- 双人同框：服装和发型强对比；80% 对白拆正反打；需要同框时用区域 Mask 或 Phantom。
- 换装：只在图像阶段用 Flux Kontext / PuLID 完成，视频阶段禁止直接换衣服。
- 换昼夜：保留空景 Depth/Canny，只改灯光提示词，必要时 IC-Light 重打面部。

每条分镜提示词头部粘贴同一段锁定角色描述，不得改写发型、年龄、标志服装。
