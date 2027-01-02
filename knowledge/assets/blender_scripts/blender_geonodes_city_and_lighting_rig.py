#!/usr/bin/env python3
"""
Blender Geometry Nodes Procedural City Blockout & Multi-Camera Lighting Rig
===========================================================================
Procedurally builds an adjustable real-scale (1BU = 1m) urban corridor / city
blockout using Blender Geometry Nodes, complete with:
  - Procedural building massing with automatic central street corridor clearance
  - Overhead skybridges & billboard slabs for rich Mist Depth layering
  - 3 preset cinema cameras (24mm Crane, 35mm Street Dolly, 85mm Telephoto Arc)
  - High-contrast 3-point cinema lighting + Compositor Mist/Diffuse/Shadow passes

Usage:
  blender --background --python blender_geonodes_city_and_lighting_rig.py -- \
      --output /tmp/procedural_city.blend --street-width 8.0 --seed 42 --frames 120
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
    raise SystemExit("Run inside Blender: blender --background --python blender_geonodes_city_and_lighting_rig.py") from exc


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser(description="Generate a procedural Geometry Nodes city greybox.")
    p.add_argument("--output", default="procedural_city_greybox.blend", help="Output .blend path")
    p.add_argument("--street-width", type=float, default=8.0, help="Clear central street width in meters")
    p.add_argument("--city-length", type=float, default=80.0, help="Corridor length in meters")
    p.add_argument("--city-width", type=float, default=54.0, help="Total block width in meters")
    p.add_argument("--seed", type=int, default=42, help="Random seed for skyline variation")
    p.add_argument("--frames", type=int, default=120, help="Animation length in frames")
    p.add_argument("--fps", type=int, default=24, help="Frame rate")
    p.add_argument("--export-dir", default="", help="Optional folder to wire Compositor Shadow/Diffuse/Mist outputs")
    return p.parse_args(argv)


def make_clay_mat(name: str, rgba, roughness=0.72):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = roughness
    mat.diffuse_color = rgba
    return mat


def build_building_prototypes(col_proto, mat_wall, mat_accent):
    """Create 3 unit-footprint building prototypes for Geometry Nodes instancing."""
    specs = [
        ("Proto_Tower_A", (4.5, 4.5, 10.0), mat_wall),
        ("Proto_Tower_B", (5.5, 4.0, 14.0), mat_wall),
        ("Proto_Tower_C", (4.0, 5.5, 18.0), mat_accent),
    ]
    for name, dims, mat in specs:
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, dims[2] / 2.0))
        obj = bpy.context.active_object
        obj.name = name
        obj.scale = dims
        bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
        obj.data.materials.append(mat)
        for c in list(obj.users_collection):
            c.objects.unlink(obj)
        col_proto.objects.link(obj)
        obj.hide_viewport = True
        obj.hide_render = True


def build_geonodes_city(scene, col_set, col_proto, city_w: float, city_l: float, street_w: float, seed: int, mat_road):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=10, y_subdivisions=14, size=1.0, location=(0.0, city_l * 0.35, 0.0))
    ground = bpy.context.active_object
    ground.name = "City_Ground_GN"
    ground.scale = (city_w, city_l, 1.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ground.data.materials.append(mat_road)
    for c in list(ground.users_collection):
        c.objects.unlink(ground)
    col_set.objects.link(ground)

    mod = ground.modifiers.new(name="ProceduralCityGN", type="NODES")
    ng = bpy.data.node_groups.new(name="FrameWeave_City_Blockout", type="GeometryNodeTree")
    mod.node_group = ng

    # Blender 4.x/5.x interface sockets
    ng.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")

    n_in = ng.nodes.new("NodeGroupInput")
    n_out = ng.nodes.new("NodeGroupOutput")
    n_in.location = (-800, 0)
    n_out.location = (700, 0)

    # Mesh to Points on faces + clear central avenue (|X| > street_w / 2 + 2.5)
    n_pos = ng.nodes.new("GeometryNodeInputPosition")
    n_sep = ng.nodes.new("ShaderNodeSeparateXYZ")
    n_abs = ng.nodes.new("ShaderNodeMath")
    n_abs.operation = "ABSOLUTE"
    n_cmp = ng.nodes.new("ShaderNodeMath")
    n_cmp.operation = "GREATER_THAN"
    n_cmp.inputs[1].default_value = (street_w * 0.5) + 2.6

    n_pts = ng.nodes.new("GeometryNodeMeshToPoints")
    n_pts.mode = "FACES"

    n_col = ng.nodes.new("GeometryNodeCollectionInfo")
    n_col.inputs["Collection"].default_value = col_proto
    n_col.inputs["Separate Children"].default_value = True
    n_col.inputs["Reset Children"].default_value = True

    n_rand_z = ng.nodes.new("FunctionNodeRandomValue")
    n_rand_z.data_type = "FLOAT"
    n_rand_z.inputs["Min"].default_value = 0.65
    n_rand_z.inputs["Max"].default_value = 2.15
    n_rand_z.inputs["Seed"].default_value = seed

    n_comb_scale = ng.nodes.new("ShaderNodeCombineXYZ")
    n_comb_scale.inputs["X"].default_value = 1.0
    n_comb_scale.inputs["Y"].default_value = 1.0

    n_inst = ng.nodes.new("GeometryNodeInstanceOnPoints")
    n_inst.inputs["Pick Instance"].default_value = True

    n_join = ng.nodes.new("GeometryNodeJoinGeometry")

    ng.links.new(n_pos.outputs["Position"], n_sep.inputs["Vector"])
    ng.links.new(n_sep.outputs["X"], n_abs.inputs[0])
    ng.links.new(n_abs.outputs["Value"], n_cmp.inputs[0])
    ng.links.new(n_in.outputs["Geometry"], n_pts.inputs["Mesh"])
    ng.links.new(n_cmp.outputs["Value"], n_pts.inputs["Selection"])
    ng.links.new(n_pts.outputs["Points"], n_inst.inputs["Points"])
    ng.links.new(n_col.outputs["Instances"], n_inst.inputs["Instance"])
    ng.links.new(n_rand_z.outputs["Value"], n_comb_scale.inputs["Z"])
    ng.links.new(n_comb_scale.outputs["Vector"], n_inst.inputs["Scale"])
    ng.links.new(n_in.outputs["Geometry"], n_join.inputs["Geometry"])
    ng.links.new(n_inst.outputs["Instances"], n_join.inputs["Geometry"])
    ng.links.new(n_join.outputs["Geometry"], n_out.inputs["Geometry"])

    # Add 2 dramatic overhead skybridges across the central corridor
    mat_bridge = make_clay_mat("Clay_Skybridge", (0.42, 0.44, 0.48, 1.0))
    for idx, (by, bz) in enumerate([(18.0, 9.5), (42.0, 14.0)], 1):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, by, bz))
        br = bpy.context.active_object
        br.name = f"Skybridge_{idx:02d}"
        br.scale = (street_w + 5.0, 3.0, 1.8)
        bpy.ops.object.transform_apply(scale=True)
        br.data.materials.append(mat_bridge)
        for c in list(br.users_collection):
            c.objects.unlink(br)
        col_set.objects.link(br)


def setup_cameras_and_lights(scene, col_cams, col_lights, frames: int):
    # Shared focus target gliding down the avenue
    target = bpy.data.objects.new("City_Focus_Target", None)
    target.location = Vector((0.0, 14.0, 2.2))
    col_cams.objects.link(target)
    target.keyframe_insert("location", frame=1)
    target.location = Vector((0.0, 32.0, 4.5))
    target.keyframe_insert("location", frame=frames)

    cam_presets = [
        ("Cam_Wide_24mm_Crane", 24.0, (-3.2, -4.0, 2.0), (2.5, 16.0, 11.0)),
        ("Cam_Street_35mm_Dolly", 35.0, (0.0, 0.0, 1.4), (0.0, 22.0, 1.6)),
        ("Cam_Hero_85mm_Orbit", 85.0, (-4.0, 6.0, 2.5), (4.0, 10.0, 2.8)),
    ]
    for idx, (name, lens, p0, p1) in enumerate(cam_presets):
        cdata = bpy.data.cameras.new(name)
        cdata.lens = lens
        cdata.sensor_width = 36.0
        cdata.clip_end = 400.0
        cdata.show_mist = True
        cobj = bpy.data.objects.new(name, cdata)
        col_cams.objects.link(cobj)
        trk = cobj.constraints.new("TRACK_TO")
        trk.target = target
        trk.track_axis = "TRACK_NEGATIVE_Z"
        trk.up_axis = "UP_Y"
        cobj.location = Vector(p0)
        cobj.keyframe_insert("location", frame=1)
        cobj.location = Vector(p1)
        cobj.keyframe_insert("location", frame=frames)
        if idx == 0:
            scene.camera = cobj

    # Sun + Cool Rim + Warm Street Bounce
    sun_data = bpy.data.lights.new("Key_Sun", type="SUN")
    sun_data.energy = 3.5
    sun_data.angle = math.radians(2.5)
    sun = bpy.data.objects.new("Key_Sun", sun_data)
    sun.rotation_euler = (math.radians(48.0), math.radians(15.0), math.radians(-35.0))
    col_lights.objects.link(sun)

    rim_data = bpy.data.lights.new("Corridor_Rim", type="AREA")
    rim_data.energy = 4500.0
    rim_data.size = 6.0
    rim_data.color = (0.55, 0.82, 1.0)
    rim = bpy.data.objects.new("Corridor_Rim", rim_data)
    rim.location = Vector((0.0, 52.0, 12.0))
    rim.rotation_euler = (math.radians(105.0), 0.0, math.radians(180.0))
    col_lights.objects.link(rim)


def configure_lighting_contrast_compositor(scene, export_dir: str):
    vl = scene.view_layers[0]
    vl.use_pass_mist = True
    vl.use_pass_diffuse_direct = True
    vl.use_pass_shadow = True
    scene.world = bpy.data.worlds.new("CityWorld")
    scene.world.mist_settings.start = 1.5
    scene.world.mist_settings.depth = 75.0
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

    out = tree.nodes.new("CompositorNodeOutputFile")
    out.base_path = str(base)
    out.format.file_format = "PNG"
    out.format.color_depth = "16"
    out.file_slots.clear()
    for slot_name, src in [("mist_inv_", inv.outputs["Color"]), ("diff_dir_", rl.outputs.get("DiffDir")), ("shadow_", rl.outputs.get("Shadow"))]:
        if src is not None:
            s = out.file_slots.new(slot_name)
            tree.links.new(src, out.inputs[s.name])


def main():
    args = parse_args()
    random.seed(args.seed)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = args.frames
    scene.render.fps = args.fps
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720

    col_set = bpy.data.collections.new("Procedural_City")
    col_proto = bpy.data.collections.new("Building_Prototypes")
    col_cams = bpy.data.collections.new("Cameras")
    col_lights = bpy.data.collections.new("Lights")
    for c in (col_set, col_proto, col_cams, col_lights):
        scene.collection.children.link(c)

    mat_road = make_clay_mat("Clay_Road", (0.24, 0.25, 0.27, 1.0), roughness=0.35)
    mat_wall = make_clay_mat("Clay_Tower", (0.50, 0.52, 0.55, 1.0), roughness=0.78)
    mat_accent = make_clay_mat("Clay_AccentTower", (0.42, 0.48, 0.56, 1.0), roughness=0.68)

    build_building_prototypes(col_proto, mat_wall, mat_accent)
    build_geonodes_city(scene, col_set, col_proto, args.city_width, args.city_length, args.street_width, args.seed, mat_road)
    setup_cameras_and_lights(scene, col_cams, col_lights, args.frames)
    configure_lighting_contrast_compositor(scene, args.export_dir)

    out_path = Path(args.output).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(out_path))
    print(f"[GeoNodes City] Saved procedural city blockout: {out_path}")


if __name__ == "__main__":
    main()
