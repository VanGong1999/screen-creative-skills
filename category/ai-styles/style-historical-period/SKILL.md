---
name: style-historical-period
description: "历史年代与史诗场面提示词与镜头配方。用户要古埃及、罗马、玛雅、维京、二战、宫廷史诗、年代群像或历史文物微距时使用。 覆盖 19 个细分风格。触发词：历史, 年代, 史诗, 古罗马, 古埃及, 二战, 宫廷, 文物"
license: MIT
---

# 历史年代与史诗场面

用户要古埃及、罗马、玛雅、维京、二战、宫廷史诗、年代群像或历史文物微距时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：历史, 年代, 史诗, 古罗马, 古埃及, 二战, 宫廷, 文物
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`年代考证锚点 + 服化道 + 史诗尺度 + 自然光或火光`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 先列不可出现的现代物件。
- 群戏用远景建立，近景只留少数人。
- 文物微距突出铜锈、石纹、金箔，不写博物馆说明牌文字。
- 模型建议：史诗空镜 Veo；人物年代戏 Kling/Seedance。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`historical_period_costume_epic`, `ancient_egypt_sandstone_torchlight`, `venetian_masquerade_candle_canal`, `ww2_vintage_warbird_dogfight_clouds_film`, `kabuki_noh_japanese_theatrical`, `ancient_egyptian_temple_hieroglyphs_torch_flicker`, `museum_bronze_terracotta_patina`, `nordic_viking_fjord_mist_epic`, `roman_colosseum_gladiator_arena_dust_epic`, `latin_american_colonial_plaza_carnival_dusk_steadicam`, `middle_eastern_desert_palace_lantern_courtyard_epic`, `ancient_mayan_jungle_pyramid_golden_sunrise`。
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
