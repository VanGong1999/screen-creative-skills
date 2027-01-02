---
name: scoring-ai-video
description: "Score and gate AI shots with hard vetoes before they enter the timeline. Use for QC, VBench-style review, or accept/reject decisions. Triggers: QC, score, veto, reject, VBench."
license: MIT
---

# Picture Score and Gates

Composite = 0.35 objective + 0.25 VLM + 0.40 director review.

Hard vetoes: identity collapse, extra limbs or broken joints, floating or clipping physics, lip-sync offset over 120 ms.

- 85+: hero, archive
- 75-85: shippable drama, optional upscale
- 65-75: short inserts or repair-only
- Below 65 or any veto: reject and reroute

Scorer: `knowledge/assets/eval_scripts/frameweave_eval_scorer.py`
Rubric: `knowledge/assets/frameweave_eval_rubric.json`
Slow motion can inflate consistency scores and still be uncuttable.
