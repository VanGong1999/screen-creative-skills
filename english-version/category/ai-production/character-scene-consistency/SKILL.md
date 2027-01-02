---
name: character-scene-consistency
description: "Keep faces, wardrobe, and locations consistent across shots and episodes. Use for face drift, identity swaps, outfit changes, or set continuity. Triggers: consistency, face lock, turnaround, LoRA."
license: MIT
---

# Character and Scene Consistency

Series pipeline: front / 45 / profile / full-body views → character LoRA at 0.70-0.85 → PuLID or LoRA first frame → I2V. Warn if ArcFace similarity drops below 0.50; retake below 0.45.

- One short: PuLID-Flux, Kling Elements, or Runway References.
- Ten or more episodes: train a character LoRA.
- Two-shots: separate wardrobe and silhouette; shoot 80 percent of dialogue as shot/reverse-shot.
- Wardrobe changes happen in stills with Flux Kontext or PuLID, never as a video prompt.
- Day-to-night changes keep the empty-set depth and only rewrite lighting.

Paste the same locked character block at the top of every shot prompt.
