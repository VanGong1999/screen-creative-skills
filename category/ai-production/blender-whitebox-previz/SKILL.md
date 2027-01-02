---
name: blender-whitebox-previz
description: "Blender 白模预演技能。用户要用灰模锁定空间、导出 Depth/Normal、做动作戏控镜或 3D 到 AI 精渲时使用。触发词：白模, Blender, 灰模, Depth, 预演, previz, bpy。"
license: MIT
---

# Blender 白模到 AI 成片

复杂空间、多机位对话、车戏、武戏，先白模后生成。

## 八阶路径
1. 米制灰模、电影焦段、三点光、Workbench 预览
2. 导出 Depth/Mist、Normal、Canny、Cryptomatte
3. 图生 3D、动捕、3DGS、Blender MCP
4. Headless bpy 与坐标系转换
5. fSpy 反求、Grease Pencil 分镜、几何节点搭景
6. 破碎、布料、流体、OpenPose 骨架
7. 单图深度反建与纹理反投
8. glTF 轻量化与商业垂类

脚本在 `knowledge/assets/blender_scripts/`。
防闪烁：控制通道时间连续、权重稳定、同一空景多机位复用。
白模精渲提示词可检索语料 `whitebox`。
