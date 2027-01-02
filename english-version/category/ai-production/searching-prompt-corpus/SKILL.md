---
name: searching-prompt-corpus
description: "Find distilled style recipes and sample prompts by genre, model, or subject. Use when looking up prompt examples or a sub_style ID. Triggers: find prompt, sample, style library, corpus."
license: MIT
---

# Prompt Corpus Search

Samples were distilled from real prompts in high-quality overseas projects. The full corpus has 1,556,933 entries. This GitHub repo ships the distilled index.

Start with the distilled index:
`python3 scripts/search_knowledge.py "wong kar wai" --in styles`

Each `sub_style` stores count, recipe, and up to three samples. Family catalogs cover all 409 styles.

If a local full corpus is mounted, use `python3 scripts/search_corpus.py`. If it is absent, rewrite catalog samples. Borrow structure, light, and camera; replace identity and brand.
