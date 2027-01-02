---
name: prompting-ai-video
description: "AI 视频提示词写作技能。用户要写 Hailuo、Seedance、Kling、Veo、Wan、Runway 提示词，或把大白话扩写成可拍镜头时使用。触发词：提示词, prompt, 运镜词, I2V, T2V, 六层提示词。"
license: MIT
---

# 视频提示词工程

## 六层结构
1. 景别与焦段
2. 单一运镜与速度
3. 主体与一个可见动作
4. 环境美术与前中后景
5. 主光方向、色温、对比
6. 对白/环境声/节拍（仅音画同出模型）

## T2V 与 I2V
- T2V：静态外观 + 动态变化都要写。
- I2V：只写动作演化、运镜、微表情、环境动态，不重复首帧已有的衣服颜色长描述。

## 模型写法差异
- Hailuo/H3：主体 + 物理反馈 + 场景 + 单一运镜 + 光影。禁止同镜同时 zoom in 和 pan left。
- Seedance：长镜头按时间分段；多参考图每张只承担一个职责；对白用引号；一镜到底不要写“接着切到”。
- Kling：中式场景可用精炼中文；动作大时降低创意滑块；Elements 锁多主体。
- Veo：可写原生声景和对白，但仍保持单镜单动作。

## 必做
- 用 35mm、湿沥青反光、2800K 侧光这类可拍词，替换 masterpiece/8k。
- 否定意图改正向状态。
- 写完跑 `python3 scripts/lint_prompt.py`。
- 反例对照见 `knowledge/assets/prompt_antipatterns_before_after.json`。
