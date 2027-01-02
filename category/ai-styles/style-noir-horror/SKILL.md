---
name: style-noir-horror
description: "黑色电影与恐怖惊悚提示词与镜头配方。用户要黑色电影、民俗恐怖、洛夫克拉夫特、铅黄、韩式惊悚、伪纪录或悬疑夜戏时使用。 覆盖 20 个细分风格。触发词：黑色电影, 恐怖, 惊悚, noir, 民俗恐怖, 伪纪录, 悬疑"
license: MIT
---

# 黑色电影与恐怖惊悚

用户要黑色电影、民俗恐怖、洛夫克拉夫特、铅黄、韩式惊悚、伪纪录或悬疑夜戏时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：黑色电影, 恐怖, 惊悚, noir, 民俗恐怖, 伪纪录, 悬疑
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`低调光比 + 遮挡构图 + 单一惊吓或压迫节拍 + 环境声暗示`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 恐怖靠遮挡和声画，不靠血腥堆砌。
- 夜戏给轮廓光，避免死黑一片模型乱补。
- 正反打守 180 度轴线。
- 模型建议：表演压迫感 Hailuo/Kling；胶片悬疑 Runway。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`gothic_lovecraft_dark_horror`, `dark_noir_suspense`, `film_noir_neo_noir`, `nightvision_found_footage_camcorder`, `gothic_liminal_analog_horror`, `noir_crime_suspense`, `fincher_clinical_green_thriller`, `giallo_italian_neon_horror`, `victorian_gaslamp_fog_detective`, `gothic_werewolf_moonlit_mansion_fog_overseas_drama`, `gothic_abandoned_greenhouse_overgrown_vines`, `jazz_speakeasy_saxophone_spotlight_monochrome_noir`。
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
