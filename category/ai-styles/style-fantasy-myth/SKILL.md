---
name: style-fantasy-myth
description: "奇幻神话与中世纪提示词与镜头配方。用户要史诗奇幻、龙、浮空岛、中世纪城堡、炼金、美人鱼、暗黑魂系或魔法森林时使用。 覆盖 20 个细分风格。触发词：奇幻, 魔法, 龙, 中世纪, 神话, fantasy, 浮空岛, 城堡"
license: MIT
---

# 奇幻神话与中世纪

用户要史诗奇幻、龙、浮空岛、中世纪城堡、炼金、美人鱼、暗黑魂系或魔法森林时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：奇幻, 魔法, 龙, 中世纪, 神话, fantasy, 浮空岛, 城堡
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`神话生物解剖锚点 + 世界观材质 + 体积光 + 尺度对比 + 单一奇观动作`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 巨物必须有人物或建筑作尺度参照。
- 魔法效果写光源和粒子方向，不写抽象“很炫”。
- 盔甲和翅膀关节先在首帧画对。
- 模型建议：奇观 Veo/Sora；角色戏 Kling；开源可用 Wan V2V。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`high_fantasy_epic_myth`, `surreal_fantasy`, `steampunk_dieselpunk_atompunk`, `dark_fantasy_soulsborne_gothic`, `fantasy_mythic_surreal`, `latin_magical_realism_dia_muertos`, `floating_sky_islands_cloud_waterfall`, `steampunk_brass_airship_skyport`, `medieval_tavern_hearth_wooden_tankard_mood`, `enchanted_crystal_dragon_cavern_glowing_gems`, `underwater_mermaid_biolum_coral_palace`, `scottish_highlands_misty_castle_drone`。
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
