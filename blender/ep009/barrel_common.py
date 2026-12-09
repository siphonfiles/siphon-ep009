"""Shared barrel model for ep. 009 3D shots (charred oak + bourbon amber)."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402

OAK_BG = (0x12 / 255, 0x0D / 255, 0x0A / 255)
AMBER = (0.85, 0.56, 0.20)


def oak_mat():
    m = bpy.data.materials.new("oak")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    noise = nt.nodes.new("ShaderNodeTexWave")      # vertical staves: thin bands around the barrel, soft grain
    noise.wave_type = "BANDS"
    noise.bands_direction = "X"
    noise.inputs["Scale"].default_value = 14.0
    noise.inputs["Distortion"].default_value = 1.2
    noise.inputs["Detail"].default_value = 4.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = (*lib.srgb_to_lin((0.27, 0.15, 0.07)), 1)
    ramp.color_ramp.elements[1].color = (*lib.srgb_to_lin((0.38, 0.22, 0.10)), 1)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.7
    return m


def ghost_mat():
    return lib.emission("ghost", AMBER, 3.0)


def barrel(loc, scale=1.0, rot=(0, 0, 0), oak=None, hoop=None):
    """Upright barrel ~0.9 tall, bulging staves, 4 dark hoops. Returns (body, hoops)."""
    seg, rings = 40, 14
    verts, faces = [], []
    for r in range(rings + 1):
        z = -0.45 + 0.9 * r / rings
        k = 0.3 * (1 + 0.16 * (1 - (z / 0.45) ** 2))
        for i in range(seg):
            ang = 2 * math.pi * i / seg
            verts.append((k * math.cos(ang), k * math.sin(ang), z))
    for r in range(rings):
        for i in range(seg):
            a0, a1 = r * seg + i, r * seg + (i + 1) % seg
            faces.append((a0, a1, a1 + seg, a0 + seg))
    faces.append(tuple(range(seg - 1, -1, -1)))
    faces.append(tuple(rings * seg + i for i in range(seg)))
    me = bpy.data.meshes.new("barrel")
    me.from_pydata(verts, [], faces)
    me.update()
    b = bpy.data.objects.new("barrel", me)
    bpy.context.scene.collection.objects.link(b)
    for poly in me.polygons:
        poly.use_smooth = True
    b.data.materials.append(oak or oak_mat())
    hoops = []
    hm = hoop or lib.metal("hoop", (0.08, 0.07, 0.06), 0.45)
    for z in (-0.36, -0.14, 0.14, 0.36):
        r = 0.3 * (1 + 0.16 * (1 - (z / 0.45) ** 2)) + 0.006
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.012, location=(0, 0, z))
        h = bpy.context.active_object
        h.scale = (1, 1, 1.6)
        h.data.materials.append(hm)
        h.parent = b
        hoops.append(h)
    b.location = loc
    b.scale = (scale, scale, scale)
    b.rotation_euler = rot
    return b, hoops


def wire_copy(body, mat):
    """A glowing wireframe twin of a barrel (the 'invented' barrel)."""
    w = body.copy()
    w.data = body.data.copy()
    bpy.context.scene.collection.objects.link(w)
    w.data.materials.clear()
    w.data.materials.append(mat)
    mod = w.modifiers.new("wf", "WIREFRAME")
    mod.thickness = 0.008
    return w
