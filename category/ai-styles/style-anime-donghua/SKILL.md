---
name: style-anime-donghua
description: "动漫、吉卜力与国漫提示词与镜头配方。用户要日漫、吉卜力、新海诚、90 年代 OVA、今敏、大友、国漫仙侠、三渲二或赛璐璐时使用。 覆盖 18 个细分风格。触发词：动漫, 吉卜力, 新海诚, 国漫, 仙侠, 二次元, OVA, 赛璐璐, anime"
license: MIT
---

# 动漫、吉卜力与国漫

用户要日漫、吉卜力、新海诚、90 年代 OVA、今敏、大友、国漫仙侠、三渲二或赛璐璐时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：动漫, 吉卜力, 新海诚, 国漫, 仙侠, 二次元, OVA, 赛璐璐, anime
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`画风锚点 + 角色设定块 + 有限动作 + 背景美术 + 镜头语言`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 画风词只保留一套，禁止写实胶片词和二次元词混用。
- 国漫仙侠先出角色三视图和法器设定，再 I2V。
- 作画运动写预备-发力-缓冲，不要写复杂手指结印特写。
- 模型建议：Seedance 中文漫剧；专用动漫 LoRA；首尾帧锁画风。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`anime_2d_general`, `anime_2d`, `ghibli_handpainted_pastoral_clouds`, `shinkai_twilight_clouds_lensflare`, `retro_90s_anime_ova`, `pixar_disney_3d_stylized`, `pixar_illumination_subsurface_character`, `ghibli_makoto_shinkai_anime`, `anime_sakuga_ghibli`, `satoshi_kon_psychological_matchcut`, `cyberpunk_90s_cel_akira_gits`, `manga_blackwhite_screentone_ink`。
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
