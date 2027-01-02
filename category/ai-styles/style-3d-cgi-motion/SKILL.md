---
name: style-3d-cgi-motion
description: "三维 CGI 与动态设计提示词与镜头配方。用户要 UE5、Octane、C4D 玻璃、像素/体素、爆炸图、动态图形或超写实三维时使用。 覆盖 11 个细分风格。触发词：UE5, Octane, C4D, CGI, 三维, 动态设计, 爆炸图, 体素"
license: MIT
---

# 三维 CGI 与动态设计

用户要 UE5、Octane、C4D 玻璃、像素/体素、爆炸图、动态图形或超写实三维时使用。

本家族配方蒸馏自海外优质项目的真实提示词，可在 catalog 里按条数和样例核对。

## 何时启用
- 触发词：UE5, Octane, C4D, CGI, 三维, 动态设计, 爆炸图, 体素
- 先读本技能，再打开 [references/catalog.md](references/catalog.md) 选择具体 `sub_style`。
- 需要跨风格路由时回到 `directing-ai-films`。

## 提示词公式
`渲染器材质 + 全局光照 + 干净几何 + 产品级运镜`

同时遵守六层结构：景别、单一运镜、主体动作、环境美术、光影色温、声音时序。

## 本家族铁律
- 写清次表面、折射、粗糙度，不要只写 3D。
- UI/数据可视化文字后期做。
- 循环动画写起止姿态一致。
- 模型建议：首帧可用三维渲染或图像模型；视频用 Luma/Seedance。
- 用正向可见描述，Logo、字幕、招牌字后期贴。
- 先锁首帧，再 I2V；单镜只保留一个核心动作和一个主运镜。

## 工作步骤
1. 用用户原话匹配最接近的 `sub_style`。本家族高频 ID 包括：`ue5_octane_photoreal_cg`, `3d_cg_unreal`, `3d_ue5_cgi_render`, `c4d_octane_frosted_glass_motion`, `pixel_ps1_voxel_retro_game`, `mechanical_exploded_transparent_tech`, `photogrammetry_hyperreal_ruins_scan`, `abstract_liquid_glass_iridescent_3d`, `rube_goldberg_satisfying_3d_loop`, `cnc_milling_titanium_metal_coolant_sparks_macro`, `bauhaus_kinetic_3d_typography_title`。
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
