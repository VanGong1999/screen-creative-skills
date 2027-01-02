---
name: style-painting-illustration
description: "绘画、版画与插画运动提示词与镜头配方。用户要油画、水彩、浮世绘、装饰艺术、包豪斯、波普、壁画、活画像或绘本风时使用。 覆盖 34 个细分风格。触发词：油画, 水彩, 浮世绘, 插画, 绘本, 版画, 壁画, 波普"
license: MIT
---

# 绘画、版画与插画运动

用户要油画、水彩、浮世绘、装饰艺术、包豪斯、波普、壁画、活画像或绘本风时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：油画, 水彩, 浮世绘, 插画, 绘本, 版画, 壁画, 波普
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`画种笔触 + 纸本/画布材质 + 有限动画 + 原作构图法则`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 先锁定画种，不要油画水彩同时出现。
- 运动幅度小，保持笔触连续。
- 活画像只做眨眼呼吸，不做大幅度转身。
- 模型建议：图像模型出画风首帧，视频模型只负责轻动。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`western_comic_moebius_halftone`, `woodcut_risograph_vintage_poster`, `watercolor_gouache_storybook`, `oil_impasto_classical_painting`, `surrealist_dali_magritte_dream`, `baroque_renaissance_caravaggio`, `art_nouveau_mucha_botanical_gold`, `art_deco_1920s_gold_geometry`, `ukiyoe_japanese_traditional`, `storybook_gouache_plush_fairytale`, `preraphaelite_romantic_mythic_oil`, `pop_art_warhol_benday_halftone`。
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
