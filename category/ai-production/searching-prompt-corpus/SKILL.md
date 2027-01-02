---
name: searching-prompt-corpus
description: "提示词语料检索技能。用户要找某种风格、模型或题材的现成提示词样例，或在 155 万条本地库中搜索时使用。触发词：找提示词, 样例, 语料, 风格库, 搜 prompt。"
license: MIT
---

# 检索提示词语料

样例来自海外优质项目的真实提示词整理，完整底库 1,556,933 条。GitHub 发行包默认只带蒸馏索引。

## 先查蒸馏索引
`python3 scripts/search_knowledge.py "wong kar wai" --in styles`

每个 `sub_style` 含条数、配方和最多 3 条样例。风格家族技能的 `references/catalog.md` 已按 20 个家族列全 409 类。

## 再查全量库
本地存在 `prompts/all_prompts_merged.jsonl` 时：
`python3 scripts/search_corpus.py "雨夜 便利店" --style cinematic --limit 5`

没有全量库时，用 catalog 样例改写，不要假装检索过 155 万条。
样例只借结构、光影和运镜，替换人物身份与品牌。

检索、体检和模型路由请在本仓库根目录运行对应 `scripts/` 命令；知识索引位于 `knowledge/`。
