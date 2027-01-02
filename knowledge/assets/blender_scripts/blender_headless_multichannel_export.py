#!/usr/bin/env python3
"""
Blender Headless Multichannel Control Pass & Camera Matrix Exporter
===================================================================
Batch-exports aligned frame sequences for AI Video / Image Rendering
(Flux ControlNet, Wan 2.1/2.2 VACE & Fun Control, Kling/Seedance V2V, Uni3C):
  - rgb/              : 8-bit PNG greybox / clay render
  - mist_depth/       : 16-bit BW PNG normalized linear depth (near=white, far=black)
  - normal/           : 16-bit RGB PNG surface normals
  - freestyle_canny/  : 8-bit BW PNG clean silhouette/crease lineart
  - cryptomatte/      : 32-bit Multilayer EXR object/material semantic masks
  - camera_poses.json : Per-frame intrinsics + extrinsics in Blender Z-up & Three.js Y-up

Usage:
  blender --background --disable-autoexec --python blender_headless_multichannel_export.py -- \
      --input /path/to/scene.blend --output /path/to/out_dir \
      --width 1280 --height 720 --fps 24 --start 1 --end 81
"""

import argparse
import json
import math
import os
import sys
from pathlib import Path

try:
    import bpy
    from mathutils import Matrix, Vector
except ImportError as exc:
    raise SystemExit(
        "This script must be executed inside Blender (blender --background --python ...) or with `pip install bpy`."
    ) from exc


def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []

    parser = argparse.ArgumentParser(description="Export multichannel AI control passes from Blender.")
    parser.add_argument("--input", required=True, help="Path to .blend, .glb/.gltf, or .fbx file")
    parser.add_argument("--output", required=True, help="Output directory for passes and camera_poses.json")
    parser.add_argument("--camera", default="", help="Optional camera object name (defaults to active scene camera)")
    parser.add_argument("--start", type=int, default=None, help="Start frame (defaults to scene frame_start)")
    parser.add_argument("--end", type=int, default=None, help="End frame (defaults to scene frame_end)")
    parser.add_argument("--width", type=int, default=1280, help="Render width in pixels")
    parser.add_argument("--height", type=int, default=720, help="Render height in pixels")
    parser.add_argument("--fps", type=int, default=24, help="Output FPS metadata")
    parser.add_argument("--mist-start", type=float, default=None, help="Mist start distance in meters (auto if omitted)")
    parser.add_argument("--mist-depth", type=float, default=None, help="Mist depth range in meters (auto if omitted)")
    parser.add_argument("--engine", default="AUTO", choices=["AUTO", "EEVEE", "CYCLES"], help="Render engine")
    parser.add_argument("--cycles-samples", type=int, default=8, help="Samples when using Cycles")
    parser.add_argument("--skip-render", action="store_true", help="Only export camera_poses.json without rendering frames")
    return parser.parse_args(argv)


def load_scene(input_path: str):
    ext = Path(input_path).suffix.lower()
    if ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=input_path)
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        if ext in (".glb", ".gltf"):
            bpy.ops.import_scene.gltf(filepath=input_path)
        elif ext == ".fbx":
            bpy.ops.import_scene.fbx(filepath=input_path)
        elif ext == ".obj":
            bpy.ops.wm.obj_import(filepath=input_path)
        else:
            raise ValueError(f"Unsupported input format: {ext}")


def ensure_camera(scene, cam_name: str):
    if cam_name and cam_name in bpy.data.objects:
        cam = bpy.data.objects[cam_name]
        scene.camera = cam
        return cam
    if scene.camera is not None:
        return scene.camera
    for obj in bpy.data.objects:
        if obj.type == "CAMERA":
            scene.camera = obj
            return obj
    # Create fallback 35mm cinema camera if imported mesh had none
    cam_data = bpy.data.cameras.new("AutoCinemaCam")
    cam_data.lens = 35.0
    cam_data.sensor_width = 36.0
    cam_obj = bpy.data.objects.new("AutoCinemaCam", cam_data)
    scene.collection.objects.link(cam_obj)
    cam_obj.location = Vector((0.0, -8.0, 2.0))
    cam_obj.rotation_euler = (math.radians(80.0), 0.0, 0.0)
    scene.camera = cam_obj
    return cam_obj


def auto_estimate_mist_range(scene, cam_obj):
    """Estimate tight [mist_start, mist_depth] from mesh bounding boxes relative to camera."""
    cam_loc = cam_obj.matrix_world.translation
    dists = []
    for obj in bpy.data.objects:
        if obj.type != "MESH" or obj.hide_render:
            continue
        for corner in obj.bound_box:
            world_pt = obj.matrix_world @ Vector(corner)
            dists.append((world_pt - cam_loc).length)
    if not dists:
        return 0.5, 40.0
    near = max(0.1, min(dists) - 0.5)
    far = max(near + 5.0, max(dists) + 2.0)
    return round(near, 3), round(far - near, 3)


def configure_render_engine(scene, engine_choice: str, cycles_samples: int):
    available = [e.identifier for e in scene.render.bl_rna.properties["engine"].enum_items]
    if engine_choice == "CYCLES":
        scene.render.engine = "CYCLES"
        scene.cycles.samples = cycles_samples
        scene.cycles.use_denoising = True
        scene.cycles.max_bounces = 2
        return
    # Prefer EEVEE Next (Blender 4.2+/5.x) or EEVEE, fallback to CYCLES
    for candidate in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "CYCLES"):
        if candidate in available:
            scene.render.engine = candidate
            break
    if scene.render.engine == "CYCLES":
        scene.cycles.samples = cycles_samples
        scene.cycles.use_denoising = True


def configure_passes_and_compositor(scene, out_dir: Path, mist_start: float, mist_depth: float):
    view_layer = scene.view_layers[0]
    view_layer.use_pass_mist = True
    view_layer.use_pass_normal = True
    view_layer.use_pass_cryptomatte_object = True
    view_layer.use_pass_cryptomatte_material = True
    view_layer.pass_cryptomatte_depth = 6

    if scene.world is None:
        scene.world = bpy.data.worlds.new("WhiteboxWorld")
    scene.world.mist_settings.start = mist_start
    scene.world.mist_settings.depth = mist_depth
    scene.world.mist_settings.falloff = "LINEAR"

    # Enable clean Freestyle silhouette & crease lineart
    scene.render.use_freestyle = True
    view_layer.use_freestyle = True
    if len(view_layer.freestyle_settings.linesets) == 0:
        ls = view_layer.freestyle_settings.linesets.new("AI_LineArt")
    else:
        ls = view_layer.freestyle_settings.linesets[0]
    ls.select_silhouette = True
    ls.select_border = True
    ls.select_crease = True
    ls.linestyle.thickness = 1.25
    ls.linestyle.color = (1.0, 1.0, 1.0)
    view_layer.freestyle_settings.as_render_pass = True

    # Build Compositor graph
    scene.use_nodes = True
    tree = scene.node_tree
    tree.nodes.clear()

    rl = tree.nodes.new("CompositorNodeRLayers")
    rl.location = (-400, 0)

    # 1) RGB Greybox output (8-bit PNG)
    rgb_dir = out_dir / "rgb"
    rgb_dir.mkdir(parents=True, exist_ok=True)
    out_rgb = tree.nodes.new("CompositorNodeOutputFile")
    out_rgb.name = "Out_RGB"
    out_rgb.base_path = str(rgb_dir)
    out_rgb.format.file_format = "PNG"
    out_rgb.format.color_mode = "RGBA"
    out_rgb.format.color_depth = "8"
    out_rgb.file_slots[0].path = "frame_"
    out_rgb.location = (300, 320)
    tree.links.new(rl.outputs["Image"], out_rgb.inputs[0])

    # 2) Mist Depth output: Invert (near=white, far=black) + 16-bit Linear BW PNG
    depth_dir = out_dir / "mist_depth"
    depth_dir.mkdir(parents=True, exist_ok=True)
    invert = tree.nodes.new("CompositorNodeInvert")
    invert.invert_rgb = True
    invert.invert_alpha = False
    invert.location = (-50, 120)
    tree.links.new(rl.outputs["Mist"], invert.inputs["Color"])

    out_depth = tree.nodes.new("CompositorNodeOutputFile")
    out_depth.name = "Out_MistDepth"
    out_depth.base_path = str(depth_dir)
    out_depth.format.file_format = "PNG"
    out_depth.format.color_mode = "BW"
    out_depth.format.color_depth = "16"
    out_depth.format.color_management = "OVERRIDE"
    out_depth.format.view_settings.view_transform = "Raw"
    out_depth.file_slots[0].path = "depth_"
    out_depth.location = (300, 120)
    tree.links.new(invert.outputs["Color"], out_depth.inputs[0])

    # 3) Normal output (16-bit RGB PNG, Raw color management)
    normal_dir = out_dir / "normal"
    normal_dir.mkdir(parents=True, exist_ok=True)
    out_normal = tree.nodes.new("CompositorNodeOutputFile")
    out_normal.name = "Out_Normal"
    out_normal.base_path = str(normal_dir)
    out_normal.format.file_format = "PNG"
    out_normal.format.color_mode = "RGB"
    out_normal.format.color_depth = "16"
    out_normal.format.color_management = "OVERRIDE"
    out_normal.format.view_settings.view_transform = "Raw"
    out_normal.file_slots[0].path = "normal_"
    out_normal.location = (300, -80)
    if "Normal" in rl.outputs:
        tree.links.new(rl.outputs["Normal"], out_normal.inputs[0])

    # 4) Freestyle LineArt / Canny-equivalent output (8-bit BW PNG)
    line_dir = out_dir / "freestyle_canny"
    line_dir.mkdir(parents=True, exist_ok=True)
    out_line = tree.nodes.new("CompositorNodeOutputFile")
    out_line.name = "Out_Freestyle"
    out_line.base_path = str(line_dir)
    out_line.format.file_format = "PNG"
    out_line.format.color_mode = "BW"
    out_line.format.color_depth = "8"
    out_line.file_slots[0].path = "line_"
    out_line.location = (300, -280)
    if "Freestyle" in rl.outputs:
        tree.links.new(rl.outputs["Freestyle"], out_line.inputs[0])

    # 5) Cryptomatte Multilayer EXR for exact semantic masking / IC-Light
    crypto_dir = out_dir / "cryptomatte"
    crypto_dir.mkdir(parents=True, exist_ok=True)
    out_crypto = tree.nodes.new("CompositorNodeOutputFile")
    out_crypto.name = "Out_Cryptomatte"
    out_crypto.base_path = str(crypto_dir)
    out_crypto.format.file_format = "OPEN_EXR_MULTILAYER"
    out_crypto.format.color_depth = "32"
    out_crypto.location = (300, -480)
    out_crypto.file_slots.clear()
    for pass_name in ("CryptoObject00", "CryptoObject01", "CryptoMaterial00", "CryptoMaterial01"):
        if pass_name in rl.outputs:
            slot = out_crypto.file_slots.new(pass_name)
            tree.links.new(rl.outputs[pass_name], out_crypto.inputs[slot.name])


def matrix_to_list(mat: Matrix):
    return [[round(float(v), 6) for v in row] for row in mat]


def export_camera_poses(scene, cam_obj, start: int, end: int, width: int, height: int, fps: int, out_path: Path):
    """
    Export per-frame camera intrinsics & extrinsics in:
      - Blender Z-up right-handed world space
      - Three.js / glTF 2.0 Y-up right-handed world space (M_b2t @ C_blender)
    """
    # Exact rotation -90 deg around X: (x, y, z)_blender -> (x, z, -y)_threejs
    m_b2t = Matrix((
        (1.0,  0.0,  0.0, 0.0),
        (0.0,  0.0,  1.0, 0.0),
        (0.0, -1.0,  0.0, 0.0),
        (0.0,  0.0,  0.0, 1.0),
    ))

    aspect = width / float(height)
    frames = []
    for f in range(start, end + 1):
        scene.frame_set(f)
        cam_data = cam_obj.data
        lens_mm = float(cam_data.lens)
        sensor_w = float(cam_data.sensor_width)
        fov_x_rad = 2.0 * math.atan(sensor_w / (2.0 * lens_mm))
        fov_y_rad = 2.0 * math.atan(math.tan(fov_x_rad / 2.0) / aspect)
        fx = (lens_mm / sensor_w) * width
        fy = fx
        cx = width / 2.0
        cy = height / 2.0

        c2w_blender = cam_obj.matrix_world.copy()
        c2w_three = m_b2t @ c2w_blender
        pos_t = c2w_three.to_translation()
        quat_t = c2w_three.to_quaternion()  # Blender (w, x, y, z) -> Three.js [x, y, z, w]

        frames.append({
            "frame": f,
            "time_sec": round((f - start) / float(fps), 4),
            "focal_length_mm": round(lens_mm, 3),
            "sensor_width_mm": round(sensor_w, 3),
            "fov_x_deg": round(math.degrees(fov_x_rad), 4),
            "fov_y_deg_threejs": round(math.degrees(fov_y_rad), 4),
            "intrinsics_K": [
                [round(fx, 4), 0.0, round(cx, 4)],
                [0.0, round(fy, 4), round(cy, 4)],
                [0.0, 0.0, 1.0],
            ],
            "matrix_world_blender": matrix_to_list(c2w_blender),
            "matrix_world_threejs": matrix_to_list(c2w_three),
            "position_threejs": [round(pos_t.x, 6), round(pos_t.y, 6), round(pos_t.z, 6)],
            "quaternion_threejs_xyzw": [
                round(quat_t.x, 6),
                round(quat_t.y, 6),
                round(quat_t.z, 6),
                round(quat_t.w, 6),
            ],
        })

    payload = {
        "camera_name": cam_obj.name,
        "width": width,
        "height": height,
        "fps": fps,
        "frame_start": start,
        "frame_end": end,
        "coordinate_convention": {
            "blender": "Right-handed Z-up, camera looks along -Z, up +Y",
            "threejs": "Right-handed Y-up (glTF 2.0), camera looks along -Z, up +Y",
            "transform": "C_three = M_b2t @ C_blender where (x,y,z)_b -> (x,z,-y)_t",
        },
        "frames": frames,
    }
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main():
    args = parse_args()
    out_dir = Path(args.output).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    load_scene(args.input)
    scene = bpy.context.scene
    cam_obj = ensure_camera(scene, args.camera)

    scene.render.resolution_x = args.width
    scene.render.resolution_y = args.height
    scene.render.resolution_percentage = 100
    scene.render.fps = args.fps
    scene.frame_start = args.start if args.start is not None else scene.frame_start
    scene.frame_end = args.end if args.end is not None else scene.frame_end

    # Disable DoF on depth/control passes so edges stay mathematically sharp
    if cam_obj.data.dof.use_dof:
        cam_obj.data.dof.use_dof = False

    auto_start, auto_depth = auto_estimate_mist_range(scene, cam_obj)
    mist_start = args.mist_start if args.mist_start is not None else auto_start
    mist_depth = args.mist_depth if args.mist_depth is not None else auto_depth

    configure_render_engine(scene, args.engine, args.cycles_samples)
    configure_passes_and_compositor(scene, out_dir, mist_start, mist_depth)

    poses_path = out_dir / "camera_poses.json"
    export_camera_poses(
        scene, cam_obj, scene.frame_start, scene.frame_end, args.width, args.height, args.fps, poses_path
    )
    print(f"[FrameWeave Exporter] Wrote camera poses: {poses_path}")
    print(f"[FrameWeave Exporter] Engine={scene.render.engine}, Mist=({mist_start}m .. +{mist_depth}m)")

    if not args.skip_render:
        scene.render.filepath = str(out_dir / "tmp_main_")
        bpy.ops.render.render(animation=True)
        print(f"[FrameWeave Exporter] Finished rendering frames {scene.frame_start}..{scene.frame_end} -> {out_dir}")


if __name__ == "__main__":
    main()
