---
name: directing-ai-films
description: "Route AI film work across format, style, and production skills. Use for shorts, dramas, ads, storyboards, prompts, model choice, or repair. Triggers: AI film, storyboard, prompt, short drama, TVC."
license: MIT
---

# AI Film Director

This skill and the companion production skills were distilled from real prompts in high-quality overseas open-source projects and public datasets. The source corpus contains 1,556,933 prompts, well above ten thousand. Style recipes live in each `style-*` catalog.

Split every request into content format, visual style, and production stage. Load one format skill, one style skill, and only the production skills the shot needs.

## Routing
See [references/skill-map.md](references/skill-map.md).
1. Load a format skill such as `producing-vertical-shortdrama` or `producing-tvc-commercials`.
2. Load a style family such as `style-chinese-guofeng` or `style-auteur-cinema`.
3. Add production skills such as `prompting-ai-video`, `locking-first-frames`, or `diagnosing-ai-video-failures`.

## Default pipeline
Script or hook → story bible → shot list → character and empty-set assets → first frame → image-to-video → failure triage → edit, sound, grade → delivery.

## Hard rules
- Six-layer prompts, positive visible language, one camera move and one core action per shot.
- Lock the first frame before image-to-video.
- Character turnaround plus a locked description block; dialogue prefers shot/reverse-shot and the 180-degree rule.
- Logos, subtitles, tiny text, and UI are finished in post.
- Target retake ratio at or below 2.2x through cheap previz, local repair, and greybox control.
- Deliver dialogue, ambience, Foley, and music. Social loudness is -14 LUFS.

## Search
Run from the repository root:
- `python3 scripts/search_knowledge.py "keyword"`
- `python3 scripts/lint_prompt.py "..."`
- `python3 scripts/route_model.py "shot description"`
