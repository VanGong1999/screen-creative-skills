---
name: blender-whitebox-previz
description: "Block space in Blender greybox, export depth and normals, and drive AI renders from 3D previz. Use for complex sets, fights, or multi-camera dialogue. Triggers: greybox, Blender, depth, previz."
license: MIT
---

# Blender Greybox to AI Picture

Complex space, multi-camera dialogue, cars, and fights should be blocked before generation.

1. Metric greybox, film lenses, three-point light, Workbench preview
2. Export depth/mist, normal, canny, cryptomatte
3. Image-to-3D, mocap, 3DGS
4. Headless bpy and coordinate conversion
5. fSpy, grease pencil boards, geometry-node sets
6. Fracture, cloth, fluid, OpenPose
7. Single-image depth rebuild and texture projection
8. Lightweight glTF delivery

Scripts: `knowledge/assets/blender_scripts/`.
Keep control passes temporally stable and reuse one empty set across cameras.
