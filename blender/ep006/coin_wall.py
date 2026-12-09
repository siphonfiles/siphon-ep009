"""f7-f8 · all 21 million coins (13 s): a wall of 210 dark cubes (each = 100,000 BTC); a wave lights up the 70 whose
public key is already on the blockchain (blue), then about 11 for the coins attributed to Satoshi turn red.
The camera drifts slowly across the wall."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

F = 392
sc = lib.reset(F)
lib.glare(sc, size=7, threshold=0.7, mix=-0.65)

# shared material: dark satin cube + emission from the object colour (keyframed per cube)
m = bpy.data.materials.new("cube")
m.use_nodes = True
nt = m.node_tree
p = nt.nodes["Principled BSDF"]
p.inputs["Base Color"].default_value = (0.015, 0.02, 0.03, 1)
p.inputs["Roughness"].default_value = 0.35
p.inputs["Metallic"].default_value = 0.6
oi = nt.nodes.new("ShaderNodeObjectInfo")
em_in = p.inputs.get("Emission Color") or p.inputs.get("Emission")
nt.links.new(oi.outputs["Color"], em_in)
p.inputs["Emission Strength"].default_value = 2.6

COLS, ROWS, GAP = 21, 10, 0.24
cubes = []
for c in range(COLS):
    for r in range(ROWS):
        x = (c - (COLS - 1) / 2) * GAP
        z = ((ROWS - 1) / 2 - r) * GAP
        bpy.ops.mesh.primitive_cube_add(size=0.19, location=(x, 0, z))
        o = bpy.context.active_object
        bv = o.modifiers.new("b", "BEVEL")
        bv.width = 0.018
        bv.segments = 3
        o.data.materials.append(m)
        cubes.append(o)

blue = lib.srgb_to_lin(lib.BLUE)
red = lib.srgb_to_lin(lib.RED)
off = (0, 0, 0, 1)
N_EXP, N_SAT = 70, 11
for i, o in enumerate(cubes):
    lib.key(o, "color", 1, off)
    if i < N_EXP:
        f = 36 + int(i * 1.7)
        lib.key(o, "color", f, off)
        lib.key(o, "color", f + 8, (*blue, 1))
    if i < N_SAT:
        f = 214 + i * 3
        lib.key(o, "color", f, (*blue, 1))
        lib.key(o, "color", f + 10, (*red, 1))

lib.area_light((0, -4, 3), (math.radians(55), 0, 0), 6, 220, (0.75, 0.85, 1.0))
lib.area_light((-4, 2, 2), (math.radians(70), 0, math.radians(-120)), 3, 120, (0.4, 0.6, 1.0))

cam, tgt = lib.camera((-3.4, -4.4, 0.9), (-0.8, 0, 0), lens=35)
lib.key(cam, "location", 1, (-3.6, -4.2, 1.0))
lib.key(cam, "location", F, (1.8, -5.0, 0.3))
lib.key(tgt, "location", 1, (-1.0, 0, 0.1))
lib.key(tgt, "location", F, (0.2, 0, 0))
lib.smooth_all()
