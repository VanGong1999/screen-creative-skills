---
name: style-vintage-analog
description: "复古胶片与模拟影像提示词与镜头配方。用户要 35mm、Kodachrome、VHS、Super 8、家用摄像机、Y2K、蒸汽波或港风录像带质感时使用。 覆盖 21 个细分风格。触发词：胶片, 35mm, VHS, Super8, 复古, 蒸汽波, Y2K, kodachrome, 录像带"
license: MIT
---

# 复古胶片与模拟影像

用户要 35mm、Kodachrome、VHS、Super 8、家用摄像机、Y2K、蒸汽波或港风录像带质感时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：胶片, 35mm, VHS, Super8, 复古, 蒸汽波, Y2K, kodachrome, 录像带
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`年代介质 + 颗粒/漏光/色偏 + 当时服装道具 + 克制运镜`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 颗粒和漏光写具体介质，不要只写 vintage。
- VHS 要有 tracking、色度溢、日期戳后期贴，生成阶段不写可读文字。
- 年代道具必须统一，禁止混入现代手机和 LED 屏。
- 模型建议：首帧用摄影模型锁年代，视频用 Seedance/Runway。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`analog_35mm_kodak_retro`, `synthwave_vaporwave_outrun_80s`, `y2k_vaporwave_synthwave`, `vintage_1950s_kodachrome_midcentury`, `vintage_film_vhs_hk`, `silent_era_1920s_iris_film`, `y2k_acid_chrome_avantgarde`, `american_1950s_neon_diner_night`, `retro_80s_vhs_synthwave_arcade_cabinet_glow`, `studio54_1970s_disco_mirrorball_velvet`, `neon_arcade_pinball_macro_chrome_reflection`, `vintage_vinyl_record_store_warm_tungsten`。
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
