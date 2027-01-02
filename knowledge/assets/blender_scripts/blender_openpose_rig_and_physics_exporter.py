#!/usr/bin/env python3
"""
Blender OpenPose 18-Joint Colored 3D Rig & Rigid-Body Fracture Physics Exporter
===============================================================================
Procedurally creates:
  1. Standard OpenPose BODY_18 colored emissive 3D skeleton rig with a martial-arts
     lunge/strike animation (pure Emission shaders, exact OpenPose RGB encoding)
  2. Rigid-Body fractured stone wall (N active shards, Start Deactivated) struck by
     an animated kinetic impactor for 100% Newtonian AI VFX guidance
  3. Compositor wiring for inverted 16-bit Mist Depth, Cycles Vector Optical Flow,
     and OpenPose/Greybox RGB frames

Usage:
  blender --background --python blender_openpose_rig_and_physics_exporter.py -- \
      --output /tmp/openpose_physics_demo.blend --shards 36 --frames 96
"""

import argparse
import math
import random
import sys
from pathlib import Path

try:
    import bpy
    from mathutils import Vector
except ImportError as exc:
    raise SystemExit("Run inside Blender: blender --background --python blender_openpose_rig_and_physics_exporter.py") from exc


# Standard OpenPose BODY_18 joint coordinates (1.75m human, Blender Z-up)
BODY18_JOINTS = {
    "Nose":      ( 0.00, -0.09, 1.62),
    "Neck":      ( 0.00,  0.00, 1.46),
    "RShoulder": (-0.19,  0.00, 1.44),
    "RElbow":    (-0.34, -0.05, 1.18),
    "RWrist":    (-0.46, -0.18, 0.96),
    "LShoulder": ( 0.19,  0.00, 1.44),
    "LElbow":    ( 0.34,  0.04, 1.18),
    "LWrist":    ( 0.44, -0.10, 0.98),
    "RHip":      (-0.11,  0.00, 0.94),
    "RKnee":     (-0.13, -0.04, 0.50),
    "RAnkle":    (-0.14,  0.00, 0.07),
    "LHip":      ( 0.11,  0.00, 0.94),
    "LKnee":     ( 0.13, -0.02, 0.50),
    "LAnkle":    ( 0.14,  0.02, 0.07),
    "REye":      (-0.04, -0.08, 1.66),
    "LEye":      ( 0.04, -0.08, 1.66),
    "REar":      (-0.09, -0.01, 1.65),
    "LEar":      ( 0.09, -0.01, 1.65),
}

# Exact OpenPose limb pairs and canonical RGB colors (normalized 0..1)
BODY18_LIMBS = [
    ("Neck", "RShoulder", (1.00, 0.33, 0.00)),
    ("Neck", "LShoulder", (1.00, 0.67, 0.00)),
    ("RShoulder", "RElbow", (1.00, 1.00, 0.00)),
    ("RElbow", "RWrist", (0.67, 1.00, 0.00)),
    ("LShoulder", "LElbow", (0.33, 1.00, 0.00)),
    ("LElbow", "LWrist", (0.00, 1.00, 0.00)),
    ("Neck", "RHip", (0.00, 1.00, 0.33)),
    ("RHip", "RKnee", (0.00, 1.00, 0.67)),
    ("RKnee", "RAnkle", (0.00, 1.00, 1.00)),
    ("Neck", "LHip", (0.00, 0.67, 1.00)),
    ("LHip", "LKnee", (0.00, 0.33, 1.00)),
    ("LKnee", "LAnkle", (0.00, 0.00, 1.00)),
    ("Neck", "Nose", (1.00, 0.00, 0.00)),
    ("Nose", "REye", (0.67, 0.00, 1.00)),
    ("REye", "REar", (1.00, 0.00, 1.00)),
    ("Nose", "LEye", (1.00, 0.00, 0.67)),
    ("LEye", "LEar", (1.00, 0.00, 0.33)),
]


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser(description="Build OpenPose 3D rig + Rigid Body fracture scene.")
    p.add_argument("--output", default="openpose_physics_demo.blend", help="Output .blend path")
    p.add_argument("--shards", type=int, default=36, help="Number of stone wall fracture shards")
    p.add_argument("--frames", type=int, default=96, help="Total frames (96 = 4s @ 24fps)")
    p.add_argument("--fps", type=int, default=24, help="Frame rate")
    p.add_argument("--export-dir", default="", help="Optional Compositor export directory")
    return p.parse_args(argv)


def make_emissive_mat(name: str, rgb):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    nodes.clear()
    em = nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (rgb[0], rgb[1], rgb[2], 1.0)
    em.inputs["Strength"].default_value = 1.0
    out = nodes.new("ShaderNodeOutputMaterial")
    mat.node_tree.links.new(em.outputs["Emission"], out.inputs["Surface"])
    mat.diffuse_color = (rgb[0], rgb[1], rgb[2], 1.0)
    return mat


def make_clay_mat(name: str, rgba):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = 0.75
    mat.diffuse_color = rgba
    return mat


def build_openpose_rig(col_pose, frames: int):
    root = bpy.data.objects.new("OpenPose_Actor_Root", None)
    root.location = Vector((-1.6, 0.0, 0.0))
    col_pose.objects.link(root)

    # Animate forward martial-arts dash toward the stone wall
    root.keyframe_insert("location", frame=1)
    root.location = Vector((-0.2, 0.0, 0.0))
    root.keyframe_insert("location", frame=int(frames * 0.35))
    root.location = Vector((0.35, 0.0, 0.0))
    root.keyframe_insert("location", frame=frames)

    joint_mat = make_emissive_mat("OP_Joint_White", (1.0, 1.0, 1.0))
    for jname, coords in BODY18_JOINTS.items():
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=0.032, location=coords)
        sp = bpy.context.active_object
        sp.name = f"OP_Joint_{jname}"
        sp.data.materials.append(joint_mat)
        for c in list(sp.users_collection):
            c.objects.unlink(sp)
        col_pose.objects.link(sp)
        sp.parent = root

    for a, b, rgb in BODY18_LIMBS:
        pa = Vector(BODY18_JOINTS[a])
        pb = Vector(BODY18_JOINTS[b])
        diff = pb - pa
        mid = (pa + pb) * 0.5
        bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.022, depth=diff.length, location=mid)
        cyl = bpy.context.active_object
        cyl.name = f"OP_Limb_{a}_{b}"
        cyl.rotation_mode = "QUATERNION"
        cyl.rotation_quaternion = diff.to_track_quat("Z", "Y")
        cyl.data.materials.append(make_emissive_mat(f"OP_Mat_{a}_{b}", rgb))
        for c in list(cyl.users_collection):
            c.objects.unlink(cyl)
        col_pose.objects.link(cyl)
        cyl.parent = root
    return root


def build_rigid_body_fracture_wall(scene, col_phys, shard_count: int, frames: int):
    if scene.rigidbody_world is None:
        bpy.ops.rigidbody.world_add()
    scene.rigidbody_world.substeps_per_frame = 20
    scene.rigidbody_world.solver_iterations = 20

    mat_stone = make_clay_mat("Clay_FractureStone", (0.52, 0.50, 0.48, 1.0))
    mat_floor = make_clay_mat("Clay_Floor", (0.28, 0.29, 0.30, 1.0))

    # Passive floor
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, -0.15))
    floor = bpy.context.active_object
    floor.name = "Physics_Floor"
    floor.scale = (16.0, 12.0, 0.3)
    bpy.ops.object.transform_apply(scale=True)
    floor.data.materials.append(mat_floor)
    bpy.ops.rigidbody.object_add(type="PASSIVE")
    for c in list(floor.users_collection):
        c.objects.unlink(floor)
    col_phys.objects.link(floor)

    # Grid of jittered active stone shards forming a 2.6m x 2.4m breakable wall at X=1.2
    cols = max(3, int(math.sqrt(shard_count)))
    rows = max(3, math.ceil(shard_count / cols))
    rng = random.Random(108)
    idx = 0
    for r in range(rows):
        for k in range(cols):
            if idx >= shard_count:
                break
            sy = 2.6 / cols
            sz = 2.4 / rows
            py = -1.3 + (k + 0.5) * sy + rng.uniform(-0.02, 0.02)
            pz = (r + 0.5) * sz + 0.01
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(1.2, py, pz))
            sh = bpy.context.active_object
            sh.name = f"Wall_Shard_{idx:03d}"
            sh.scale = (0.36 + rng.uniform(-0.04, 0.05), sy * 0.94, sz * 0.94)
            bpy.ops.object.transform_apply(scale=True)
            sh.data.materials.append(mat_stone)
            bpy.ops.rigidbody.object_add(type="ACTIVE")
            sh.rigid_body.mass = 18.0
            sh.rigid_body.use_deactivation = True
            sh.rigid_body.use_start_deactivated = True
            for c in list(sh.users_collection):
                c.objects.unlink(sh)
            col_phys.objects.link(sh)
            idx += 1

    # Invisible kinetic impactor smashing through the wall at frame ~30
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.42, location=(0.1, 0.0, 1.25))
    imp = bpy.context.active_object
    imp.name = "Kinetic_Impactor_Hidden"
    imp.hide_render = True
    bpy.ops.rigidbody.object_add(type="PASSIVE")
    imp.rigid_body.kinematic = True
    imp.keyframe_insert("location", frame=1)
    imp.location = Vector((0.4, 0.0, 1.25))
    imp.keyframe_insert("location", frame=24)
    imp.location = Vector((2.8, 0.0, 1.35))
    imp.keyframe_insert("location", frame=36)
    for c in list(imp.users_collection):
        c.objects.unlink(imp)
    col_phys.objects.link(imp)


def setup_camera_and_passes(scene, col_cam, export_dir: str):
    cdata = bpy.data.cameras.new("Action_35mm_Cam")
    cdata.lens = 35.0
    cdata.sensor_width = 36.0
    cdata.show_mist = True
    cobj = bpy.data.objects.new("Action_35mm_Cam", cdata)
    cobj.location = Vector((0.2, -5.8, 1.55))
    cobj.rotation_euler = (math.radians(86.0), 0.0, 0.0)
    col_cam.objects.link(cobj)
    scene.camera = cobj

    # Enable Cycles Vector (Optical Flow) + Mist Depth passes
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 8
    scene.cycles.use_denoising = True
    vl = scene.view_layers[0]
    vl.use_pass_mist = True
    vl.use_pass_vector = True

    scene.world = bpy.data.worlds.new("PureBlackOpenPoseWorld")
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs["Color"].default_value = (0.0, 0.0, 0.0, 1.0)
        bg.inputs["Strength"].default_value = 0.0
    scene.world.mist_settings.start = 1.5
    scene.world.mist_settings.depth = 14.0
    scene.world.mist_settings.falloff = "LINEAR"

    if not export_dir:
        return
    base = Path(export_dir).resolve()
    scene.use_nodes = True
    tree = scene.node_tree
    tree.nodes.clear()
    rl = tree.nodes.new("CompositorNodeRLayers")
    inv = tree.nodes.new("CompositorNodeInvert")
    tree.links.new(rl.outputs["Mist"], inv.inputs["Color"])

    out_png = tree.nodes.new("CompositorNodeOutputFile")
    out_png.base_path = str(base / "passes_png")
    out_png.format.file_format = "PNG"
    out_png.format.color_depth = "16"
    out_png.file_slots.clear()
    s1 = out_png.file_slots.new("openpose_rgb_")
    s2 = out_png.file_slots.new("mist_inv_")
    tree.links.new(rl.outputs["Image"], out_png.inputs[s1.name])
    tree.links.new(inv.outputs["Color"], out_png.inputs[s2.name])

    out_flow = tree.nodes.new("CompositorNodeOutputFile")
    out_flow.base_path = str(base / "optical_flow_exr")
    out_flow.format.file_format = "OPEN_EXR"
    out_flow.format.color_depth = "32"
    out_flow.file_slots[0].path = "vector_"
    if "Vector" in rl.outputs:
        tree.links.new(rl.outputs["Vector"], out_flow.inputs[0])


def main():
    args = parse_args()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = args.frames
    scene.render.fps = args.fps
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720

    col_pose = bpy.data.collections.new("OpenPose_BODY18_Rig")
    col_phys = bpy.data.collections.new("RigidBody_Fracture")
    col_cam = bpy.data.collections.new("Cameras")
    for c in (col_pose, col_phys, col_cam):
        scene.collection.children.link(c)

    build_openpose_rig(col_pose, args.frames)
    build_rigid_body_fracture_wall(scene, col_phys, args.shards, args.frames)
    setup_camera_and_passes(scene, col_cam, args.export_dir)

    out_path = Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out_path))
    print(f"[OpenPose & Physics] Saved demo scene: {out_path}")


if __name__ == "__main__":
    main()
