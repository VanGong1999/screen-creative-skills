---
name: diagnosing-ai-video-failures
description: "Diagnose and repair failed AI shots: face drift, extra fingers, lip-sync errors, flicker, physics breaks, or garbled text. Use when a take is unusable. Triggers: repair, flicker, extra fingers, lip sync, retake."
license: MIT
---

# Failure Triage

Repair before you retake. Keep the retake ratio near 2.2x.

1. Local prop or text defect: SAM plus ProPainter, or Wan VACE. Do not rebuild the shot.
2. Good action, drifting face: check profile angle over 60 degrees; rebuild the first frame or swap identity.
3. Lip-sync miss: convert to CFR, denoise, normalize loudness, then LatentSync or InfiniteTalk.
4. Extra fingers, skating walk, broken fight: stop blind retakes; skip contact frames or drive pose/depth from greybox.
5. Flicker, painterly mush, gray cast: drop 8k/HDR tokens, keep shots at or under 5s, temporally upscale, export bt709.

Database: `knowledge/assets/failure_cases_and_fixes_db.jsonl`.
