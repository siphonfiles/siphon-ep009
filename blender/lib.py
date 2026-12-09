"""Shared helpers for Siphon Files 3D scenes, run headless: blender -b -P blender/ep006/<scene>.py
Render settings come from the environment (set by .github/workflows/blender.yml):
  SB_SAMPLES (Cycles samples, default 48), SB_RES (percent of 1920x1080, default 100), SB_OUT (frame path prefix).
"""
import math
import os

import bpy

BG = (0x0B / 255, 0x0E / 255, 0x13 / 255)
BLUE = (0.30, 0.61, 1.0)
RED = (1.0, 0.29, 0.31)
INK = (0.93, 0.94, 0.96)


def srgb_to_lin(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)


def reset(frames, fps=30):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.frame_start, sc.frame_end = 1, frames
    sc.render.fps = fps
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = int(os.environ.get("SB_SAMPLES", "48"))
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    sc.cycles.max_bounces = 6
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.render.resolution_percentage = int(os.environ.get("SB_RES", "100"))
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.render.filepath = os.environ.get("SB_OUT", "/tmp/sb/f_")
    sc.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in
                                                          sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
    sc.view_settings.look = "None"
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*srgb_to_lin(BG), 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    return sc


def glare(sc, size=8, threshold=0.6, mix=-0.6):
    """Soft bloom on bright emission (compositor, CPU)."""
    sc.use_nodes = True
    nt = sc.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    rl = nt.nodes.new("CompositorNodeRLayers")
    gl = nt.nodes.new("CompositorNodeGlare")
    gl.glare_type = "FOG_GLOW"
    gl.size = size
    gl.threshold = threshold
    gl.mix = mix
    out = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], gl.inputs["Image"])
    nt.links.new(gl.outputs["Image"], out.inputs["Image"])


def emission(name, color, strength=4.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (*srgb_to_lin(color), 1)
    em.inputs[1].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs[0], out.inputs[0])
    return m


def metal(name, color=(0.55, 0.58, 0.62), rough=0.28):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*srgb_to_lin(color), 1)
    p.inputs["Metallic"].default_value = 1.0
    p.inputs["Roughness"].default_value = rough
    return m


def matte(name, color, rough=0.6):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*srgb_to_lin(color), 1)
    p.inputs["Roughness"].default_value = rough
    return m


def camera(loc, target, lens=40):
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    bpy.context.scene.collection.objects.link(cam)
    cam.data.lens = lens
    cam.location = loc
    tgt = bpy.data.objects.new("target", None)
    bpy.context.scene.collection.objects.link(tgt)
    tgt.location = target
    c = cam.constraints.new("TRACK_TO")
    c.target = tgt
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    bpy.context.scene.camera = cam
    return cam, tgt


def area_light(loc, rot, size, power, color=(1, 1, 1)):
    L = bpy.data.lights.new("l", "AREA")
    L.size = size
    L.energy = power
    L.color = srgb_to_lin(color)
    o = bpy.data.objects.new("l", L)
    o.location = loc
    o.rotation_euler = rot
    bpy.context.scene.collection.objects.link(o)
    return o


def key(obj, path, frame, value, index=-1):
    setattr(obj, path, value) if index < 0 else getattr(obj, path).__setitem__(index, value)
    obj.keyframe_insert(data_path=path, frame=frame, index=index)


def smooth_all():
    for fc in [fc for a in bpy.data.actions for fc in a.fcurves]:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.easing = "AUTO"

# ep. 008 palette: steel-ink background, brass accent, red only for theft
BG8 = (0x0D / 255, 0x10 / 255, 0x14 / 255)
BRASS = (0.83, 0.66, 0.29)


def world_color(sc, color, strength=1.0):
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (*srgb_to_lin(color), 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = strength


def spot(loc, rot, power, size_deg=30, blend=0.35, color=(1, 1, 1)):
    L = bpy.data.lights.new("spot", "SPOT")
    L.energy = power
    L.spot_size = math.radians(size_deg)
    L.spot_blend = blend
    L.color = srgb_to_lin(color)
    o = bpy.data.objects.new("spot", L)
    o.location = loc
    o.rotation_euler = rot
    bpy.context.scene.collection.objects.link(o)
    return o


def floor(z=0.0, color=(0.05, 0.06, 0.08), rough=0.45, size=60):
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, z))
    f = bpy.context.active_object
    f.data.materials.append(matte("floor", color, rough))
    return f


def text(body, loc, size=0.5, mat=None, rot=(math.pi / 2, 0, 0), align="CENTER", extrude=0.02):
    cu = bpy.data.curves.new("t", "FONT")
    cu.body = body
    cu.size = size
    cu.align_x = align
    cu.align_y = "CENTER"
    cu.extrude = extrude
    o = bpy.data.objects.new("t", cu)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    if mat:
        o.data.materials.append(mat)
    return o


def show(obj, frames_on, frames_off=()):
    """keyframe hide_render (and viewport) visibility: visible from each frame in frames_on, hidden from frames_off"""
    ev = sorted([(f, False) for f in frames_on] + [(f, True) for f in frames_off])
    if ev and ev[0][0] > 1:
        ev = [(1, True)] + ev
    for f, hid in ev:
        obj.hide_render = hid
        obj.keyframe_insert("hide_render", frame=f)


def constant_interp(obj):
    ad = obj.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"
