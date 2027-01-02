---
name: directing-ai-films
description: "AI 影视总导演路由技能。用户要做短片、短剧、广告、分镜、选模型、写提示词或修片时先用本技能，再转到对应类型、风格或生产技能。触发词：AI电影, 分镜, 提示词, 短剧, TVC, 选模型。"
license: MIT
---

# AI 影视总导演

本技能和配套成片技能，整理自海外优质开源项目与公开数据集的真实提示词。完整底库 1,556,933 条，远超上万条；风格配方见各 `style-*` 技能的 catalog。

把用户需求拆成：内容类型、视觉风格、生产阶段。一次任务通常加载 1 个类型技能 + 1 个风格技能 + 必要的生产技能。

## 路由
完整技能名见 [references/skill-map.md](references/skill-map.md)。
1. 先加载 1 个内容类型技能，例如 `producing-vertical-shortdrama`、`producing-tvc-commercials`。
2. 再加载 1 个风格家族技能，例如 `style-chinese-guofeng`、`style-auteur-cinema`。
3. 生产阶段按需加载 `writing-ai-screenplays`、`prompting-ai-video`、`locking-first-frames`、`diagnosing-ai-video-failures` 等。

## 全片默认流水线
剧本/钩子 → Story Bible → 分镜表 → 角色与空景资产 → 首帧 → I2V → 失败分诊 → 剪辑声音调色 → 平台交付。

## 不可违背的生产铁律
- 六层提示词，正向描述，单镜单一运镜、单一核心动作。
- 先锁首帧再图生视频，禁止把成片质量赌在纯文生视频。
- 角色三视图 + 锁定描述块；对话戏优先正反打，遵守 180 度轴线。
- Logo、字幕、小字、UI 后期贴。
- 抽卡倍率目标 ≤ 2.2x：低分预演、局部重绘、白模控镜。
- 成片声音至少铺对白、环境、拟音、音乐四轨，社媒响度 -14 LUFS。

## 检索
- 技巧/风格/创作者：`python3 scripts/search_knowledge.py "关键词"`
- 全量提示词：`python3 scripts/search_corpus.py "关键词" --style sub_style`
- 提示词体检：`python3 scripts/lint_prompt.py "..."`
- 模型路由：`python3 scripts/route_model.py "镜头描述"`

完整 155 万条提示词留在本地 `prompts/`；技能包本身用 `knowledge/` 索引即可工作。
