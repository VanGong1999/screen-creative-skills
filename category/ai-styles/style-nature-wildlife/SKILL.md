---
name: style-nature-wildlife
description: "自然风光与野生动物提示词与镜头配方。用户要风光延时、水下、极光、雨林、动物长焦、微距昆虫或地质奇观时使用。 覆盖 35 个细分风格。触发词：自然, 野生动物, 水下, 极光, 风光, 延时, 微距昆虫"
license: MIT
---

# 自然风光与野生动物

用户要风光延时、水下、极光、雨林、动物长焦、微距昆虫或地质奇观时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：自然, 野生动物, 水下, 极光, 风光, 延时, 微距昆虫
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`物种或地貌准确特征 + 天气时刻 + 自然光 + 纪录片运镜`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 动物写清物种和毛发/羽毛，避免杂交脸。
- 水下给丁达尔光和悬浮颗粒。
- 延时写云或光的方向，主体保持稳定。
- 模型建议：风光 Veo；动物动作先短镜头测试。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`nature_landscape_timelapse`, `underwater_deepsea_caustics`, `macro_nature_timelapse`, `wildlife_equestrian_600mm_telephoto`, `macro_botanical_insect`, `japanese_bamboo_grove_arashiyama_sunbeams`, `tuscan_cypress_vineyard_golden_hill`, `bioluminescent_stalactite_limestone_cave`, `macro_insect_compound_eye_dewdrop`, `underwater_kelp_forest_sunlight_sea_lion`, `northern_lights_reindeer_herd_frozen_tundra`, `solar_eclipse_corona_desert_silhouette_timelapse`。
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
