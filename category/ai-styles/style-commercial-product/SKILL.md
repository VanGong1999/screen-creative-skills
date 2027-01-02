---
name: style-commercial-product
description: "商业产品与奢侈品质感提示词与镜头配方。用户要产品英雄镜头、美妆液滴、腕表珠宝、球鞋、汽车广告或品牌静物运动时使用。 覆盖 14 个细分风格。触发词：产品广告, 奢侈品, 美妆, 腕表, 汽车广告, 静物, packshot"
license: MIT
---

# 商业产品与奢侈品质感

用户要产品英雄镜头、美妆液滴、腕表珠宝、球鞋、汽车广告或品牌静物运动时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：产品广告, 奢侈品, 美妆, 腕表, 汽车广告, 静物, packshot
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`产品英雄角度 + 材质高光 + 干净背景 + 微距或环绕 + 品牌色`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- Logo 和包装字后期贴，生成只出干净瓶身。
- 液体和玻璃先锁首帧折射。
- 一只产品一个主运动：旋转、滴落或开盖。
- 模型建议：Hero 用 Veo/Runway；批量用 Seedance；可控用 Wan V2V。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`commercial_luxury_product`, `commercial_product`, `cosmetic_skincare_droplet_macro_studio`, `luxury_fragrance_fluid_gold_silk`, `supercar_wet_asphalt_tunnel_tracking_shot`, `horology_jewelry_gemstone_refraction`, `automotive_windtunnel_rain_commercial`, `clockmaker_micro_gears_brass_tweezers_warm_loupe`, `corporate_glass_atrium_presenter_motion_graphics`, `mechanical_swiss_tourbillon_exploded_view_3d`, `highspeed_ballistic_glass_shatter`, `futuristic_electric_hypercar_battery_xray_cutaway`。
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
