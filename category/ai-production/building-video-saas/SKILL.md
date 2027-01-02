---
name: building-video-saas
description: "AI 视频产品与工程技能。用户要做视频 SaaS、积分计费、多模型路由、分镜画布、GPU 队列或 FrameWeave 类产品时使用。触发词：视频SaaS, 积分, 多模型聚合, GPU队列, FrameWeave, 产品架构。"
license: MIT
---

# 视频产品与工程

## 产品
- 模板先行，把风格卡做成可选配方，降低空白提示词流失。
- 一键扩写：大白话转六层导演提示词。
- 分镜画布 + 角色资产锁定，比单次生成框更能留住工作室用户。
- 禁止无风控无限量套餐；用订阅 + 加餐包 + 慢速队列。

## 工程
- 按秒计量真实成本，把抽卡倍率算进毛利。
- 队列要能重试、限流、区分预演与精渲。
- 时间线导出、字幕烧录、C2PA/版权、对象存储与审核流要分开。
- 多模型路由复用 `selecting-video-models` 的镜头规则。

商业与架构手册：`business_and_webdev/`。检索 `python3 scripts/search_knowledge.py "计费" --in handbooks`。

检索、体检和模型路由请在本仓库根目录运行对应 `scripts/` 命令；知识索引位于 `knowledge/`。
