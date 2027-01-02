---
name: style-auteur-cinema
description: "作者电影影调提示词与镜头配方。用户点名王家卫、库布里克、塔可夫斯基、韦斯·安德森、黑泽明、昆汀、维伦纽瓦、IMAX、新浪潮或抽帧霓虹时使用。 覆盖 17 个细分风格。触发词：王家卫, 库布里克, 韦斯安德森, 塔可夫斯基, 黑泽明, IMAX, 作者电影, step printing"
license: MIT
---

# 作者电影影调

用户点名王家卫、库布里克、塔可夫斯基、韦斯·安德森、黑泽明、昆汀、维伦纽瓦、IMAX、新浪潮或抽帧霓虹时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：王家卫, 库布里克, 韦斯安德森, 塔可夫斯基, 黑泽明, IMAX, 作者电影, step printing
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`导演签名运镜 + 固定构图语法 + 专属色温/快门 + 单一表演节拍`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 先复述该导演的构图铁律，再写镜头，禁止只堆导演名字。
- 王家卫：抽帧拖影、荧光青红、手持贴身；库布里克：一点透视、冷对称。
- 韦斯·安德森：正面平视、粉彩对称、道具居中。
- 模型建议：Runway/Veo 适合胶片质感；Seedance 适合运镜签名。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`monochrome_bw_silver_darkroom`, `villeneuve_brutalist_monolith_amber`, `wes_anderson_symmetrical_pastel`, `kubrick_onepoint_cold_precision`, `tarkovsky_poetic_slow_cinema`, `imax_70mm_practical_epic_scale`, `tarantino_70mm_grindhouse_trunk`, `german_expressionism_chiaroscuro`, `french_newwave_italian_neorealism`, `kurosawa_edo_samurai_rain_monochrome`, `wong_kar_wai_step_printing_neon`, `hk_1980s_johnwoo_action_cinema`。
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
