---
name: prompting-ai-video
description: "Write shootable prompts for Hailuo, Seedance, Kling, Veo, Wan, and Runway. Use when expanding a plain idea into a camera-ready shot. Triggers: prompt, camera move, I2V, T2V."
license: MIT
---

# Video Prompt Craft

## Six layers
Shot size and lens; one camera move; one visible action; production design; key-light direction and color temperature; dialogue and ambience only for native audio models.

## T2V vs I2V
T2V must describe both the still world and the change. I2V should describe motion, camera, micro-expression, and environment change, without rewriting the locked wardrobe.

## Model notes
- Hailuo: subject, physical feedback, scene, one camera move, light. Do not combine zoom-in and pan-left in one shot.
- Seedance: write long takes in timed stages; give each reference image one job; quote dialogue; do not write "then cut to" for a oner.
- Kling: concise Chinese works well for Chinese settings; lock multi-subject shots with Elements.
- Veo: native sound is allowed, still one action per shot.

Replace masterpiece/8k with lens, wet asphalt, and motivated light. Convert negative requests into positive visible states. Lint with `python3 scripts/lint_prompt.py`.
