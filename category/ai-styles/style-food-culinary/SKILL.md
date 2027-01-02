---
name: style-food-culinary
description: "美食与饮品镜头提示词与镜头配方。用户要拉面热气、咖啡油脂、巧克力流心、烘焙、鸡尾酒或分子料理微距时使用。 覆盖 12 个细分风格。触发词：美食, 拉面, 咖啡, 巧克力, 烘焙, 鸡尾酒, food, 食欲"
license: MIT
---

# 美食与饮品镜头

用户要拉面热气、咖啡油脂、巧克力流心、烘焙、鸡尾酒或分子料理微距时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：美食, 拉面, 咖啡, 巧克力, 烘焙, 鸡尾酒, food, 食欲
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`食材质地 + 热气/油脂/汁水物理 + 微距焦平面 + 暖侧光`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 食欲来自蒸汽、油光和切开截面，不写 delicious。
- 筷子夹起只拍已夹稳状态，跳过夹取瞬间。
- 蒸汽方向与光源一致。
- 模型建议：微距首帧 + I2V；慢动作可用高帧模型再后期。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`luxury_product_macro_food`, `commercial_food_beverage`, `cottagecore_sunlit_botanical_bakery`, `michelin_molecular_culinary_macro`, `espresso_crema_milk_swirl_macro_1000fps`, `craft_cocktail_smoked_glass_ice_cube_drop`, `ramen_broth_boiling_steam_chopsticks_lift`, `melting_chocolate_caramel_drizzle_studio_slowmo`, `french_patisserie_croissant_morning_steam`, `champagne_cork_pop_golden_bubbles_macro`, `cyber_neon_ramen_alley_steam_rain`, `steaming_ramen_shop_midnight_shinjuku_rain_window`。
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
