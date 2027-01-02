---
name: finding-ai-creators
description: "AI 影视创作者检索技能。用户要找可灵、即梦、海螺、ComfyUI、短剧或工作流方向的创作者、对标账号或学习来源时使用。触发词：创作者, 博主, 对标账号, 谁在做, 工作流作者。"
license: MIT
---

# 创作者检索

索引收录影视向创作者的用户名、简介、模型方向和主页，已去掉明显垃圾与成人引流账号。

运行：
`python3 scripts/search_knowledge.py "可灵 工作流" --in creators`

用法：
- 先按模型或题材过滤，再看粉丝与简介是否匹配。
- 只把创作者当方法来源，不编造未出现的合作关系。
- 需要其公开技巧时，再检索 tips 索引。

完整名录在 `knowledge/creators_index.jsonl`。

检索、体检和模型路由请在本仓库根目录运行对应 `scripts/` 命令；知识索引位于 `knowledge/`。
