---
name: writing-ai-screenplays
description: "AI 影视编剧技能。用户要写短片大纲、短剧分集、漫剧剧本、Story Bible、Logline、救猫咪节拍或分镜脚本时使用。触发词：剧本, 大纲, 短剧分集, 人设, story bible, 分镜脚本。"
license: MIT
---

# AI 编剧与故事圣经

先锁故事，再写镜头。没有 Story Bible 就不要批量出分镜提示词。

## 步骤
1. 写 3 条高概念 Logline：缺陷主角 + 激励事件 + 紧迫目标 + 代价。
2. 建只读 Story Bible：世界规则、色彩灯光圣经、场景平面锚点、角色欲望/缺陷/口头禅/锁定外观、禁止漂移项。
3. 长片用三幕 + 救猫咪；3 分钟短片把 15 节拍压进 180 秒；60–90 秒竖屏短剧用黄金 3 秒钩子。
4. 输出分集或分场表，每场只保留一个戏剧任务。
5. 再交给分镜：每镜写景别、动作、时长、声音。

## 竖屏短剧单集节奏
- 0–3 秒冲突钩子
- 3–35 秒压迫拉扯
- 35–65 秒反转爽点
- 结尾强悬念卡点
- 75 秒通常 25–35 镜；对白 1.8–3 秒/镜，情绪特写 3.5–5 秒/镜

## 模板
系统提示词模板见 `knowledge/assets/screenwriting_system_prompts.json`。
角色圣经见 `knowledge/assets/templates/character_bible_template.json`。
分镜表见 `knowledge/assets/templates/storyboard_template.json`。

需要原文案例时检索 `python3 scripts/search_knowledge.py "短剧 编剧" --in articles`。
