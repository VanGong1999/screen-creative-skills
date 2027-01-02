---
name: style-cyberpunk-scifi
description: "赛博朋克与硬科幻提示词与镜头配方。用户要赛博雨夜、机甲、太空歌剧、戴森球、生物朋克、全息界面或未来都市时使用。 覆盖 36 个细分风格。触发词：赛博朋克, 科幻, 机甲, 太空, 霓虹雨夜, cyberpunk, mecha, sci-fi"
license: MIT
---

# 赛博朋克与硬科幻

用户要赛博雨夜、机甲、太空歌剧、戴森球、生物朋克、全息界面或未来都市时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：赛博朋克, 科幻, 机甲, 太空, 霓虹雨夜, cyberpunk, mecha, sci-fi
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`未来材料 + 实用光源霓虹 + 潮湿反射 + 尺度参照 + 单一运镜`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 霓虹要写光源位置和地面反射，不要只写 neon city。
- 机甲驾驶舱 HUD 文字后期贴。
- 太空镜头给地球/舰体尺度参照，避免比例漂移。
- 模型建议：奇观空镜 Veo/Sora；人物赛博戏 Seedance/Kling。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`hard_scifi_space_mecha`, `cyberpunk_scifi`, `astrophotography_deep_space_nebula`, `cyberpunk_neon_dystopia`, `cyberpunk_neon_megacity`, `scifi_space_mecha`, `cassette_futurism_retro_scifi`, `solarpunk_biopunk_ecofuturism`, `aviation_aerospace_mach_vapor_cone`, `afrofuturism_tribal_metallic_neon`, `hologram_lidar_pointcloud_wireframe`, `cybernetic_samurai_cherry_blossom_duel_moonlight`。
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
