#!/usr/bin/env python3
"""
Blender Quick Greybox Scene Builder (AI Filmmaking Starter)
===========================================================
Procedurally generates a real-scale (1BU = 1m) cinematic greybox .blend scene with:
  - Architectural blockout (alley buildings, skybridges, neon sign slabs)
  - Two 1.75m human proportion mannequins in distinct low-sat semantic colors
  - 3-Point Cinema Area Lighting (Key / Fill / Rim)
  - 28mm Full-Frame Camera with Track-To focus target + 120-frame @24fps push-in & arc move
  - Pre-calibrated linear Mist Pass ready for ControlNet / Wan VACE / Seedance V2V

Usage:
  blender --background --python blender_quick_greybox_scene_builder.py -- \
      --output /tmp/cyber_alley_greybox.blend --frames 120 --fps 24
"""

import argparse
import math
import sys
from pathlib import Path

try:
    import bpy
    from mathutils import Vector
except ImportError as exc:
    raise SystemExit(
        "Run this script via Blender: blender --background --python blender_quick_greybox_scene_builder.py -- --output demo.blend"
    ) from exc


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="Generate a ready-to-render AI greybox .blend scene.")
    parser.add_argument("--output", default="cyber_alley_greybox.blend", help="Output .blend path")
    parser.add_argument("--frames", type=int, default=120, help="Total frames (120 = 5s @ 24fps)")
    parser.add_argument("--fps", type=int, default=24, help="Frame rate")
    parser.add_argument("--render-mp4", default="", help="Optional path to render a quick Workbench greybox MP4")
    return parser.parse_args(argv)


def make_material(name: str, rgba, roughness=0.72):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = roughness
    mat.diffuse_color = rgba
    return mat


def add_box(name: str, loc, size, mat, collection):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def add_mannequin(name: str, base_loc, mat, collection, facing_deg=0.0):
    """Build a clean 1.75m human proportion stand-in parented to an Empty root."""
    root = bpy.data.objects.new(f"{name}_Root", None)
    root.location = Vector(base_loc)
    root.rotation_euler = (0.0, 0.0, math.radians(facing_deg))
    collection.objects.link(root)

    parts = [
        ("LegL", (-0.11, 0.0, 0.45), (0.14, 0.16, 0.90)),
        ("LegR", (0.11, 0.0, 0.45), (0.14, 0.16, 0.90)),
        ("Torso", (0.0, 0.0, 1.18), (0.40, 0.22, 0.56)),
        ("ArmL", (-0.28, 0.0, 1.16), (0.11, 0.12, 0.56)),
        ("ArmR", (0.28, 0.0, 1.16), (0.11, 0.12, 0.56)),
        ("Head", (0.0, 0.0, 1.62), (0.20, 0.22, 0.25)),
    ]
    for part_name, rel_loc, dims in parts:
        obj = add_box(f"{name}_{part_name}", rel_loc, dims, mat, collection)
        obj.parent = root
    return root


def add_area_light(name: str, loc, rot_deg, energy, size, color, collection):
    ldata = bpy.data.lights.new(name=name, type="AREA")
    ldata.energy = energy
    ldata.size = size
    ldata.color = color
    lobj = bpy.data.objects.new(name=name, object_data=ldata)
    lobj.location = Vector(loc)
    lobj.rotation_euler = tuple(math.radians(a) for a in rot_deg)
    collection.objects.link(lobj)
    return lobj


def build_scene(frames: int, fps: int):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = frames
    scene.render.fps = fps
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720

    # Clean semantic collections
    col_set = bpy.data.collections.new("Greybox_Set")
    col_chars = bpy.data.collections.new("Characters")
    col_lights = bpy.data.collections.new("Lights")
    col_cams = bpy.data.collections.new("Cameras")
    for c in (col_set, col_chars, col_lights, col_cams):
        scene.collection.children.link(c)

    mat_ground = make_material("Clay_Ground", (0.28, 0.29, 0.31, 1.0), roughness=0.35)
    mat_wall = make_material("Clay_Building", (0.50, 0.51, 0.53, 1.0), roughness=0.78)
    mat_sign = make_material("Clay_NeonBlock", (0.85, 0.52, 0.22, 1.0), roughness=0.45)
    mat_hero = make_material("Semantic_Hero_Blue", (0.28, 0.52, 0.82, 1.0), roughness=0.65)
    mat_rival = make_material("Semantic_Rival_Red", (0.78, 0.30, 0.28, 1.0), roughness=0.65)

    # Ground alley (5m walkable width, 36m deep)
    add_box("Alley_Road", (0.0, 12.0, -0.1), (14.0, 42.0, 0.2), mat_ground, col_set)

    # Left & Right building massing
    building_specs = [
        (-5.5,  0.0, 12.0, 5.0, 7.0),
        (-5.8,  8.5, 18.0, 5.5, 8.0),
        (-5.4, 17.5, 15.0, 5.0, 8.5),
        (-5.6, 26.5, 22.0, 5.5, 8.0),
        ( 5.5,  1.0, 14.0, 5.0, 7.5),
        ( 5.7,  9.5, 20.0, 5.5, 8.0),
        ( 5.4, 18.5, 16.0, 5.0, 8.5),
        ( 5.6, 27.0, 24.0, 5.5, 8.0),
    ]
    for idx, (bx, by, bh, bw, bd) in enumerate(building_specs, start=1):
        add_box(f"Building_{idx:02d}", (bx, by, bh / 2.0), (bw, bd, bh), mat_wall, col_set)

    # Overhead skybridges & hanging neon sign slabs for strong foreground/midground depth
    add_box("Skybridge_01", (0.0, 11.0, 7.5), (6.5, 2.2, 1.4), mat_wall, col_set)
    add_box("Skybridge_02", (0.0, 23.0, 10.5), (6.5, 2.6, 1.6), mat_wall, col_set)
    for i, (sx, sy, sz) in enumerate([(-2.3, 4.0, 4.2), (2.2, 7.0, 5.0), (-2.1, 14.0, 4.6), (2.3, 18.0, 5.8)], 1):
        add_box(f"NeonSign_{i:02d}", (sx, sy, sz), (1.2, 0.25, 2.4), mat_sign, col_set)

    # Hero walks forward along alley; Rival waits ahead
    hero = add_mannequin("Hero", (0.0, 3.0, 0.0), mat_hero, col_chars, facing_deg=0.0)
    hero.keyframe_insert(data_path="location", frame=1)
    hero.location = Vector((0.0, 8.5, 0.0))
    hero.keyframe_insert(data_path="location", frame=frames)

    add_mannequin("Rival", (0.6, 14.5, 0.0), mat_rival, col_chars, facing_deg=180.0)

    # 3-Point Cinema Lighting
    add_area_light("Key_Warm", (-2.6, 4.5, 4.2), (55.0, 0.0, -35.0), 650.0, 2.0, (1.0, 0.90, 0.78), col_lights)
    add_area_light("Fill_Cool", (2.8, 3.0, 3.2), (65.0, 0.0, 40.0), 180.0, 2.5, (0.72, 0.85, 1.0), col_lights)
    add_area_light("Rim_Backlight", (0.0, 19.0, 4.8), (110.0, 0.0, 180.0), 1200.0, 3.2, (0.55, 0.88, 1.0), col_lights)

    # Cinema 28mm Camera + Track-To Target
    target = bpy.data.objects.new("Cam_Target", None)
    target.location = Vector((0.0, 3.5, 1.35))
    col_cams.objects.link(target)
    target.keyframe_insert(data_path="location", frame=1)
    target.location = Vector((0.15, 9.2, 1.35))
    target.keyframe_insert(data_path="location", frame=frames)

    cam_data = bpy.data.cameras.new("Main_Cinema_28mm")
    cam_data.lens = 28.0
    cam_data.sensor_width = 36.0
    cam_data.clip_start = 0.1
    cam_data.clip_end = 300.0
    cam_data.show_mist = True

    cam_obj = bpy.data.objects.new("Main_Cinema_28mm", cam_data)
    col_cams.objects.link(cam_obj)
    track = cam_obj.constraints.new(type="TRACK_TO")
    track.target = target
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"

    # Smooth low-angle push-in + subtle horizontal arc
    cam_obj.location = Vector((-1.3, -2.5, 0.95))
    cam_obj.keyframe_insert(data_path="location", frame=1)
    cam_obj.location = Vector((0.8, 4.2, 1.30))
    cam_obj.keyframe_insert(data_path="location", frame=frames)
    scene.camera = cam_obj

    # Pre-calibrate linear Mist pass
    scene.world = bpy.data.worlds.new("AlleyWorld")
    scene.world.mist_settings.start = 1.0
    scene.world.mist_settings.depth = 34.0
    scene.world.mist_settings.falloff = "LINEAR"
    return scene


def main():
    args = parse_args()
    scene = build_scene(args.frames, args.fps)
    out_blend = Path(args.output).resolve()
    out_blend.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out_blend))
    print(f"[Greybox Builder] Saved ready-to-render scene: {out_blend}")

    if args.render_mp4:
        mp4_path = Path(args.render_mp4).resolve()
        mp4_path.parent.mkdir(parents=True, exist_ok=True)
        scene.render.engine = "BLENDER_WORKBENCH"
        scene.display.shading.show_cavity = True
        scene.display.shading.show_shadows = True
        scene.render.image_settings.file_format = "FFMPEG"
        scene.render.ffmpeg.format = "MPEG4"
        scene.render.ffmpeg.codec = "H264"
        scene.render.filepath = str(mp4_path)
        bpy.ops.render.render(animation=True)
        print(f"[Greybox Builder] Rendered Workbench preview: {mp4_path}")


if __name__ == "__main__":
    main()
