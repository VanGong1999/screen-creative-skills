---
name: style-architecture-travel
description: "Architecture, interiors, and travel places prompt and shot recipes. Use for architecture, interior, travel, temple, market. Covers the distilled corpus styles in references/catalog.md."
license: MIT
---

# Architecture, interiors, and travel places

Use this family when the request matches: architecture, interior, travel, temple, market. Then open [references/catalog.md](references/catalog.md) and choose one `sub_style`.

Recipes in this family were distilled from real prompts in high-quality overseas projects. Check the catalog counts and samples.

## Workflow
1. Match the request to the closest catalog ID.
2. Reuse recipe structure; replace identity, brand, and copyrighted likeness.
3. Output style ID, first-frame prompt, I2V prompt, camera, lighting, model, and risks.
4. Search more samples with `python3 scripts/search_corpus.py --style <sub_style> --limit 5` when a local corpus exists.
5. Lint with `python3 scripts/lint_prompt.py "..."`.

## Hard rules
- Six-layer prompt: shot size, one camera move, one action, design, motivated light, sound.
- Positive visible language. Logos and small text go to post.
- Lock the first frame, then image-to-video.
- One shot, one core action, one primary camera move.

## Output
```text
sub_style:
first_frame:
i2v:
camera:
lighting:
model:
risks:
```
