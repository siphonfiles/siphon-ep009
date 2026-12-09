"""Shared padlock model for the ep. 006 3D scenes (body, keyhole, shackle, five chain links)."""
import math

import bpy

import lib


def build_lock(sc, chain=True):
    steel = lib.metal("steel", (0.78, 0.80, 0.84), 0.18)

    # body
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0))
    body = bpy.context.active_object
    body.scale = (1.25, 0.5, 1.0)
    bpy.ops.object.transform_apply(scale=True)
    b = body.modifiers.new("b", "BEVEL")
    b.width = 0.12
    b.segments = 6
    body.data.materials.append(steel)
    bpy.ops.object.shade_smooth()
    # keyhole (dark inset)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.07, depth=0.06, location=(0, -0.25, -0.05), rotation=(math.pi / 2, 0, 0))
    kh = bpy.context.active_object
    kh.data.materials.append(lib.matte("hole", (0.01, 0.01, 0.01), 0.9))
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -0.25, -0.2))
    ks = bpy.context.active_object
    ks.scale = (0.05, 0.03, 0.18)
    ks.data.materials.append(kh.data.materials[0])

    # shackle: a bent bar (U), closed into the body
    cd = bpy.data.curves.new("sh", "CURVE")
    cd.dimensions = "3D"
    cd.bevel_depth = 0.1
    cd.bevel_resolution = 6
    sp = cd.splines.new("POLY")
    pts = [(-0.42, 0, 0.3), (-0.42, 0, 0.95)]
    for k in range(1, 24):
        a = math.pi - math.pi * k / 24
        pts.append((0.42 * math.cos(a), 0, 0.95 + 0.42 * math.sin(a)))
    pts += [(0.42, 0, 0.95), (0.42, 0, 0.3)]
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts):
        p.co = (*c, 1)
    sh = bpy.data.objects.new("sh", cd)
    sc.collection.objects.link(sh)
    sh.data.materials.append(steel)

    # chain links above, through the shackle
    for i in range(5 if chain else 0):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.22, minor_radius=0.05,
                                         location=(0, 0, 1.45 + i * 0.36),
                                         rotation=(math.pi / 2, 0, (math.pi / 2) * (i % 2)))
        lk = bpy.context.active_object
        lk.scale = (1, 1.45, 1)
        lk.data.materials.append(steel)
        bpy.ops.object.shade_smooth()

    lock = bpy.data.objects.new("lock", None)
    sc.collection.objects.link(lock)
    for o in [o for o in sc.objects if o.type in ("MESH", "CURVE")]:
        o.parent = lock

    return lock, body
