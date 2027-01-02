---
name: style-cinematic-realism
description: "写实电影与剧情镜头提示词与镜头配方。用户要真人剧情、公路片、动作戏、都市对白、写实空镜或默认电影感镜头时使用。 覆盖 25 个细分风格。触发词：写实, 电影感, cinematic, live action, 剧情片, 公路片, 动作戏"
license: MIT
---

# 写实电影与剧情镜头

用户要真人剧情、公路片、动作戏、都市对白、写实空镜或默认电影感镜头时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：写实, 电影感, cinematic, live action, 剧情片, 公路片, 动作戏
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`景别+焦段 + 可见表演动作 + 真实场景材质 + 单一运镜 + 动机光 + 胶片/数字质感`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 默认 I2V：先锁首帧人脸、服装、空间，再写动作。
- 对白戏用 50/85mm 中近景，单镜一个情绪变化。
- 动作戏拆接触瞬间，落地、拔剑、上车分开拍。
- 模型建议：文戏 Kling/Seedance/Hailuo；动作 Kling/Wan；预演 LTX。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`cinematic_live_action_drama`, `general_cinematic_mixed`, `cinematic_realism`, `general_creative`, `general_cinematic_scene`, `western_desert_roadmovie`, `cinematic_drama_liveaction`, `cinematic_action_choreography`, `madmax_rust_wasteland_convoy`, `bollywood_maximalist_color_epic`, `vintage_boxing_ring_smoke_overhead_light`, `chess_grandmaster_clock_mahogany_tension`。
2. 读取 catalog 中该 ID 的配方和样例，改写成用户题材，不要整段照抄名人脸或品牌。
3. 输出：风格 ID、首帧提示词、I2V 提示词、负面风险、推荐模型。
4. 需要更多样例时运行：`python3 scripts/search_corpus.py --style <sub_style> --limit 5`
5. 交付前运行：`python3 scripts/lint_prompt.py "..."` 

## 输出模板
```text
sub_style:
first_frame:
i2v:
camera:
lighting:
model:
risks:
```

检索、体检和模型路由请在本仓库根目录运行对应 `scripts/` 命令；知识索引位于 `knowledge/`。
