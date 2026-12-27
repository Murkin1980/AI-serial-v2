"""Schematic camera test inspired by the historical corridor, not a reconstruction.
Run with Blender 4.x: blender -b -t 4 -P blender_baseline.py -- OUTPUT_DIR
"""
import bpy
import math
import sys
import time
from pathlib import Path
from mathutils import Vector

out = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
out.mkdir(parents=True, exist_ok=True)
started = time.perf_counter()
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 8
scene.cycles.use_denoising = False
scene.cycles.seed = 17
scene.render.resolution_x = 480
scene.render.resolution_y = 270
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "AgX"
scene.world.color = (0.24, 0.32, 0.45)

def material(name, color):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    return m

snow = material("Snow", (0.70, 0.78, 0.86))
road = material("Road", (0.075, 0.09, 0.11))
concrete = material("Concrete", (0.30, 0.32, 0.35))
steel = material("Rail", (0.12, 0.17, 0.19))
building = material("Buildings", (0.33, 0.37, 0.41))

def box(name, pos, scale, mat):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    o.data.materials.append(mat)
    return o

box("Snow plain", (0, 0, -2.2), (120, 130, 0.3), snow)
box("Bridge deck", (0, 0, -0.5), (9, 38, 0.8), concrete)
box("Road surface", (0, 0, -0.06), (7.7, 38, 0.1), road)
for side in (-1, 1):
    x = side * 4.25
    box("Parapet", (x, 0, 0.12), (0.35, 38, 0.35), concrete)
    box("Rail", (x, 0, 1.05), (0.12, 38, 0.12), steel)
    for y in range(-18, 19, 2):
        box("Post", (x, y, 0.57), (0.10, 0.10, 0.95), steel)
for y in range(-17, 18, 4):
    box("Road marking", (0, y, 0.001), (0.10, 1.6, 0.012), snow)
for i in range(9):
    h = 4 + ((i * 7) % 9)
    box("Schematic skyline", ((i-4)*5, 32+(i%3)*4, h/2-2), (3.8, 4, h), building)

bpy.ops.object.light_add(type="SUN", location=(0, 0, 15))
bpy.context.object.rotation_euler = (math.radians(30), math.radians(-25), math.radians(-25))
bpy.context.object.data.energy = 2.2
bpy.context.object.data.color = (1.0, 0.83, 0.68)
bpy.ops.object.camera_add()
camera = bpy.context.object
scene.camera = camera
camera.data.lens = 32

def pose(frame):
    camera.location = (2.8 - frame * 0.8, -15 + frame * 3, 2.0)
    camera.rotation_euler = (Vector((0, 8, 0.8)) - camera.location).to_track_quat("-Z", "Y").to_euler()

print("BASELINE_PREP_SECONDS", round(time.perf_counter() - started, 3), flush=True)
for frame in (0, 1, 2, 1):
    pose(frame)
    name = f"frame_{frame:02d}" if frame != 1 else ("frame_01_repeat" if (out / "frame_01.png").exists() else "frame_01")
    scene.render.filepath = str(out / (name + ".png"))
    t = time.perf_counter()
    bpy.ops.render.render(write_still=True)
    print("BASELINE_RENDER_SECONDS", name, round(time.perf_counter() - t, 3), flush=True)
