---
name: locking-first-frames
description: "Lock still first frames, keyframes, and start/end frames before image-to-video. Use for lookdev, character stills, or I2V mother frames. Triggers: first frame, keyframe, lookdev, start end frame."
license: MIT
---

# Lock the First Frame

A still is far cheaper than a video retake. Video stability starts with the mother frame.

1. Generate a first frame whose composition, face, wardrobe, hands, and landmarks already pass.
2. For complex transitions, also lock an end frame.
3. If the model accepts one image, stitch key boards into a 3x3 grid as multi-reference.
4. Do not send bad hands, teeth, or eyelines into I2V.
5. The I2V prompt describes motion only.

Reject frames with cropped heads, broken hands, or garbled text. Those defects almost never recover in video.
