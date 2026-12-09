"""b2 · 'the one-way door' (8.4 s): the elliptic curve y^2 = x^3 + 7 as a glowing tube; a bright point hops along it,
each hop drawn as a short flash of light (easy). Then the camera pulls back and the trail dissolves: the way back
is not drawn (believed impossible). Text is added later in the montage."""
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

F = 252
sc = lib.reset(F)
lib.glare(sc, size=8, threshold=0.5, mix=-0.55)

S = 1.15


def cx(x, y):
    return (x * S, 0.0, y * S * 0.42)


# curve: lower branch from x=3 to the turning point, then the upper branch back to x=3
xs = [3.0 - i * 0.01 for i in range(int((3.0 + 1.9129) / 0.01))] + [-1.91293]
pts = [cx(x, -math.sqrt(max(x ** 3 + 7, 0))) for x in xs] + [cx(x, math.sqrt(max(x ** 3 + 7, 0))) for x in reversed(xs)]
cd = bpy.data.curves.new("ec", "CURVE")
cd.dimensions = "3D"
cd.bevel_depth = 0.025
cd.bevel_resolution = 4
sp = cd.splines.new("POLY")
sp.points.add(len(pts) - 1)
for p, (x, y, z) in zip(sp.points, pts):
    p.co = (x, y, z, 1)
ec = bpy.data.objects.new("ec", cd)
sc.collection.objects.link(ec)
ec.data.materials.append(lib.emission("ec", lib.BLUE, 1.6))

# faint grid floor under the curve
bpy.ops.mesh.primitive_grid_add(x_subdivisions=40, y_subdivisions=20, size=14, location=(0.6, 0, -2.6))
grid = bpy.context.active_object
grid.scale = (1, 0.6, 1)
mod = grid.modifiers.new("w", "WIREFRAME")
mod.thickness = 0.008
grid.data.materials.append(lib.emission("grid", (0.20, 0.28, 0.42), 0.35))

# hops
rnd = random.Random(7)
hop_x = [-1.2, 0.4, 2.2, -0.6, 1.3, 2.7, 0.0, 1.9]
hop_s = [1, -1, 1, 1, -1, -1, 1, -1]
H = [cx(x, s * math.sqrt(x ** 3 + 7)) for x, s in zip(hop_x, hop_s)]
dot = bpy.data.objects.new("dot", None)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=H[0])
dot = bpy.context.active_object
bpy.ops.object.shade_smooth()
dot.data.materials.append(lib.emission("dot", (1, 1, 1), 18.0))

t0, step = 34, 17
for i, p in enumerate(H):
    f = t0 + i * step
    lib.key(dot, "location", f, p)
    lib.key(dot, "location", f + 9, p) if i + 1 < len(H) else None
    if i + 1 < len(H):
        a, b = p, H[i + 1]
        mid = [(a[k] + b[k]) / 2 for k in range(3)]
        dx, dz = b[0] - a[0], b[2] - a[2]
        L = math.hypot(dx, dz)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.018, depth=L, location=mid)
        cyl = bpy.context.active_object
        cyl.rotation_euler = (0, math.atan2(dx, dz), 0)
        m = lib.emission(f"hop{i}", (0.75, 0.88, 1.0), 0.0)
        cyl.data.materials.append(m)
        s = m.node_tree.nodes["Emission"].inputs[1]
        for fr, v in ((f + 6, 0.0), (f + 10, 9.0), (f + 26, 2.5), (190, 2.5), (232, 0.0)):
            s.default_value = v
            s.keyframe_insert("default_value", frame=fr)
        for fr, hid in ((1, True), (f + 6, False), (233, True)):
            cyl.hide_render = hid
            cyl.keyframe_insert("hide_render", frame=fr)

# camera: slow push along the curve, then a pull back to show the whole thing
cam, tgt = lib.camera((-1.0, -10.5, 0.4), (0.4, 0, 0.4), lens=32)
lib.key(cam, "location", 1, (-2.0, -10.0, 0.6))
lib.key(cam, "location", 160, (1.0, -9.6, 0.3))
lib.key(cam, "location", F, (0.6, -13.0, 1.4))
lib.key(tgt, "location", 1, (-0.4, 0, 0.5))
lib.key(tgt, "location", 160, (1.0, 0, 0.4))
lib.key(tgt, "location", F, (0.6, 0, 0.3))
cam.data.dof.use_dof = True
cam.data.dof.focus_object = dot
cam.data.dof.aperture_fstop = 2.8
lib.smooth_all()
