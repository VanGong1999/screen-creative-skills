---
name: style-documentary-science
description: "纪录片与科学可视化提示词与镜头配方。用户要纪录片手持、科学显微、医学可视化、红外热成像、极地考察或知识影像时使用。 覆盖 10 个细分风格。触发词：纪录片, 科学可视化, 显微, 医学动画, 热成像, 考察"
license: MIT
---

# 纪录片与科学可视化

用户要纪录片手持、科学显微、医学可视化、红外热成像、极地考察或知识影像时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：纪录片, 科学可视化, 显微, 医学动画, 热成像, 考察
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`观察视角 + 真实瑕疵或科学结构 + 说明性构图 + 克制表演`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 纪录片保留呼吸感对焦，但主体仍要可识别。
- 科学结构先求准确，再求炫。
- 标注和分子名称后期加。
- 模型建议：观察镜头 documentary 首帧；科学结构图像模型更稳。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`nature_wildlife_aerial_doc`, `documentary_bodycam_cctv_space`, `infrared_thermal_xray_microscopy`, `winter_blizzard_aurora_polar_expedition`, `bioluminescent_cellular_nano_science`, `medical_endoscopy_3d_bio_molecular`, `handheld_16mm_documentary_imperfect_focus_breathing`, `microscopic_dna_helix_bioluminescent_science`, `medical_bloodstream_red_blood_cells_3d_macro`, `polarized_microscopic_mineral_crystal`。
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
