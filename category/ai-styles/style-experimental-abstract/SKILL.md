---
name: style-experimental-abstract
description: "实验影像与抽象动态提示词与镜头配方。用户要梦核、故障艺术、双重曝光、流体抽象、激光投影、磁流体或实验 MV 段落时使用。 覆盖 10 个细分风格。触发词：实验影像, 梦核, 故障艺术, 抽象, 流体, glitch, dreamcore"
license: MIT
---

# 实验影像与抽象动态

用户要梦核、故障艺术、双重曝光、流体抽象、激光投影、磁流体或实验 MV 段落时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：实验影像, 梦核, 故障艺术, 抽象, 流体, glitch, dreamcore
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`单一视觉规则 + 材料或光学过程 + 循环或渐变运动`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 一条镜头只执行一条实验规则。
- 抽象不等于无主体，仍要有可追踪的形态变化。
- 故障和闪烁控制在可观看范围，避免整段频闪。
- 模型建议：先出风格首帧；视频只推动形态变化。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`surreal_dreamcore_abstract`, `double_exposure_prism_long_exposure`, `stained_glass_kaleidoscope_cathedral`, `dreamcore_weirdcore_liminal_nostalgia`, `concert_stage_laser_projection_mapping`, `ferrofluid_liquid_mercury_macro_lab`, `experimental_glitch_kinetic_fluid`, `crystal_geode_opal_prism_caustics`, `sand_glass_ink_kinetic_animation`, `vox_editorial_paper_cutout_finance_infographic`。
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
