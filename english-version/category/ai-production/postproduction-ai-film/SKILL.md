---
name: postproduction-ai-film
description: "Edit AI footage, conform frame rates, grade in Resolve, mix four audio stems, and deliver with FFmpeg. Use for post, loudness, subtitles, or color match. Triggers: edit, grade, mix, LUFS, Resolve, post."
license: MIT
---

# AI Film Post

Conform mixed 16/24/25/30 fps sources to 24 fps for drama or 30 fps for ecommerce. Trim 0.3-0.5s of sluggish heads and drifting tails. Picture-lock before upscale.

Grade path: color-space unify, deflicker, exposure and white balance, shot match, skin, LUT at 40-70 percent, halation, shared grain, legal Rec.709.

Four stems: dialogue, ambience, Foley, music. Duck music 6-8 dB under dialogue. Keep room tone continuous across cuts. Social and short-drama delivery: -14 LUFS, true peak -1.0 dBTP.

Templates: `knowledge/assets/postprod_templates/`. Finish logos and subtitles here.
