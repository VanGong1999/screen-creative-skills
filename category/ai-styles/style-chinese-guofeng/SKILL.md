---
name: style-chinese-guofeng
description: "国风、武侠与水墨提示词与镜头配方。用户要水墨、武侠、敦煌、唐宋宫殿、江南园林、山海经、非遗刺绣或古风镜头时使用。 覆盖 20 个细分风格。触发词：国风, 武侠, 水墨, 敦煌, 古风, 山海经, 非遗, 汉服, 江湖"
license: MIT
---

# 国风、武侠与水墨

用户要水墨、武侠、敦煌、唐宋宫殿、江南园林、山海经、非遗刺绣或古风镜头时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：国风, 武侠, 水墨, 敦煌, 古风, 山海经, 非遗, 汉服, 江湖
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`朝代器物锚点 + 衣纹材质 + 山水空间 + 留白或烟雨光 + 单一武戏动作`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 先定朝代，禁止唐风建筑配清装。
- 武戏写兵器轨迹和衣袂，不写连续十招。
- 汉字匾额后期贴，生成阶段只写空白木匾。
- 模型建议：中文提示词优先 Seedance/Kling；开源 Wan + 国风 LoRA。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`chinese_guofeng_ink`, `shadow_puppet_lacquer_cloisonne`, `chinese_guofeng_wuxia`, `sumi_e_zen_calligraphy_minimal`, `dunhuang_song_wuxia_folk`, `republic_era_shanghai_rainy_noir`, `kintsugi_porcelain_ceramic_glaze`, `tang_dynasty_changan_palace_gold`, `dunhuang_feitian_mineral_mural`, `song_dynasty_blue_green_shan_shui`, `thangka_tibetan_mineral_gold`, `chinese_mythology_shanhaijing_celestial_beast`。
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
