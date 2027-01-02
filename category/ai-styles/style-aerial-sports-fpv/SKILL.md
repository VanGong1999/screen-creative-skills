---
name: style-aerial-sports-fpv
description: "航拍、FPV 与极限运动提示词与镜头配方。用户要无人机一镜到底、穿越机俯冲、翼装、滑翔、赛车、滑板或体育高速摄影时使用。 覆盖 25 个细分风格。触发词：航拍, FPV, 穿越机, 无人机, 极限运动, 俯冲, 一镜到底"
license: MIT
---

# 航拍、FPV 与极限运动

用户要无人机一镜到底、穿越机俯冲、翼装、滑翔、赛车、滑板或体育高速摄影时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：航拍, FPV, 穿越机, 无人机, 极限运动, 俯冲, 一镜到底
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`航线轨迹 + 高度速度 + 地平线稳定 + 主体相对运动`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 一镜到底只写一条连续航线，禁止中途切镜。
- FPV 写俯冲、擦过、拉起三段以内。
- 高速运动先 480p 预演轨迹再精渲。
- 模型建议：运镜 Seedance/Luma；复杂空间先 Blender 航线白模。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`aerial_fpv_onetake`, `aerial_fpv_drone_onetake`, `extreme_sports_phantom_1000fps`, `desert_rally_dakar_sand_rooster_tail_helicopter`, `grand_canyon_red_rock_helicopter_sunset`, `volcanic_obsidian_lava_flow_aerial_night_glow`, `abandoned_soviet_brutalist_monument_snow_drone`, `swiss_glacier_paraglider_mountain_pov`, `savanna_golden_dust_migration_aerial`, `hot_air_balloons_cappadocia_sunrise_aerial`, `fpv_drone_canyon_waterfall_dive_onetake`, `sunlit_lavender_fields_provence_drone_golden`。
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
