---
name: style-architecture-travel
description: "建筑、室内与旅行场所提示词与镜头配方。用户要建筑可视化、室内空间、城市街巷、寺院、市集、旅行空镜或场所气质片时使用。 覆盖 25 个细分风格。触发词：建筑, 室内, 旅行, 城市空镜, 寺院, 市集, archviz, 场所"
license: MIT
---

# 建筑、室内与旅行场所

用户要建筑可视化、室内空间、城市街巷、寺院、市集、旅行空镜或场所气质片时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：建筑, 室内, 旅行, 城市空镜, 寺院, 市集, archviz, 场所
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`地标材质 + 时刻天气 + 人尺度 + 稳定运镜 + 场所声景`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 建筑横平竖直，优先锁定机位或缓慢横移。
- 室内先出空景基准图，再加人。
- 旅行镜头保留当地材质，避免万能滤镜。
- 模型建议：空镜 Veo/Hunyuan；可控建筑 Wan+Depth。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`architecture_interior_brutalist`, `architecture_brutalist_wabisabi_cutaway`, `archviz_bluehour_glass_minimalism`, `asian_night_market_bazaar_handheld`, `dark_academia_oxford_candle_library`, `santorini_whitewash_cobalt_aegean_noon`, `moroccan_marrakech_zellige_courtyard`, `modern_minimalist_office_glass_dialogue_drama`, `rainy_london_red_doubledecker_bus_bokeh`, `japanese_onsen_snowy_steam_lantern_night`, `brutalist_soviet_monumental_concrete`, `paris_rainy_bistro_terrace_eiffel_dusk`。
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
