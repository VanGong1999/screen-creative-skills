---
name: style-stopmotion-handmade
description: "定格、黏土与手作微缩提示词与镜头配方。用户要黏土定格、羊毛毡、皮影剪纸、提线木偶、乐高、移轴微缩或指纹手作痕迹时使用。 覆盖 24 个细分风格。触发词：定格, 黏土, 羊毛毡, 微缩, 移轴, 剪纸, 木偶, stop motion"
license: MIT
---

# 定格、黏土与手作微缩

用户要黏土定格、羊毛毡、皮影剪纸、提线木偶、乐高、移轴微缩或指纹手作痕迹时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：定格, 黏土, 羊毛毡, 微缩, 移轴, 剪纸, 木偶, stop motion
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`手作材料纹理 + 微缩布景 + 定格顿挫运动 + 微距光`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 必须写材料：黏土指纹、毛毡纤维、纸层厚度。
- 运动写成逐格停顿，不要丝滑 CGI 运镜。
- 移轴写焦平面和微缩景深。
- 模型建议：先出高细节首帧，再短 I2V；避免大幅环绕。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`stop_motion_claymation_felt`, `miniature_tiltshift_diorama`, `stopmotion_miniature`, `miniature_railway_warhammer_tabletop`, `tokusatsu_kaiju_miniature_pyrotechnics`, `handmade_felt_clay_origami`, `marionette_puppetry_supermarionation`, `paper_cutout_shadowbox_layered_3d`, `urban_graffiti_mural_stopmotion_paint`, `miniature_diorama_tiltshift`, `stopmotion_laika_coraline_dark_whimsy`, `white_architectural_origami_paper_light`。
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
