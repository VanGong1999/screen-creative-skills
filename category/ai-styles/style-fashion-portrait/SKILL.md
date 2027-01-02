---
name: style-fashion-portrait
description: "时尚肖像与高定提示词与镜头配方。用户要时尚大片、美妆特写、秀场、芭蕾、伦勃朗肖像或影棚魅力光时使用。 覆盖 13 个细分风格。触发词：时尚, 高定, 肖像, 美妆, 秀场, 芭蕾, portrait, editorial"
license: MIT
---

# 时尚肖像与高定

用户要时尚大片、美妆特写、秀场、芭蕾、伦勃朗肖像或影棚魅力光时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：时尚, 高定, 肖像, 美妆, 秀场, 芭蕾, portrait, editorial
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`妆造锚点 + 85mm 眼神光 + 面料动态 + 影棚或秀场光`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 眼睛对焦，皮肤保留纹理，禁止塑料磨皮词。
- 秀场闪光和慢门拖影只选一种。
- 手部尽量出画或持固定道具。
- 模型建议：人像 Kling/Seedance；换装只在图像阶段完成。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`portrait_cinematic_closeup`, `portrait_beauty_cinematic`, `portrait_fashion`, `haute_couture_editorial_fashion`, `haute_couture_editorial_macro`, `hollywood_1940s_glamour_butterfly_light`, `ballerina_stage_backlit_dust_motes_slow_motion`, `street_dancer_rain_puddle_mirror_neon_slowmo`, `grand_ballroom_waltz_chandelier_silk_gown`, `haute_couture_runway_flashbulb_slowmo`, `ballet_rehearsal_studio_tutu_backlit_dust`, `rembrandt_triangle_chiaroscuro_portrait_dramatic_key`。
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
