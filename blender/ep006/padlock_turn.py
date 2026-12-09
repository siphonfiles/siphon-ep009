"""t3 · teaser (4.8 s): the same steel padlock, dry, under one hard spotlight, turning slowly a quarter turn while the
camera pushes in on the closed shackle. Rhymes with the closing shot in the rain."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from padlock_common import build_lock  # noqa: E402

F = 144
sc = lib.reset(F)
lib.glare(sc, size=7, threshold=0.85, mix=-0.75)
lock, body = build_lock(sc, chain=False)
lock.location = (0, 0, 0)
lib.key(lock, "rotation_euler", 1, (0, 0, math.radians(-70)))
lib.key(lock, "rotation_euler", F, (0, 0, math.radians(10)))

# floor it rests on: dark slate
bpy.ops.mesh.primitive_plane_add(size=20, location=(0, 0, -0.62))
bpy.context.active_object.data.materials.append(lib.matte("slate", (0.05, 0.06, 0.08), 0.45))

# one hard spot from above, a cold rim from behind
sp = bpy.data.lights.new("spot", "SPOT")
sp.energy = 2600
sp.spot_size = math.radians(32)
sp.spot_blend = 0.35
sp.color = lib.srgb_to_lin((0.85, 0.9, 1.0))
so = bpy.data.objects.new("spot", sp)
so.location = (0.6, -1.2, 4.2)
so.rotation_euler = (math.radians(16), math.radians(8), 0)
sc.collection.objects.link(so)
lib.area_light((1.4, 2.6, 1.4), (math.radians(-70), 0, math.radians(150)), 2.0, 420, (0.35, 0.6, 1.0))
lib.area_light((-2.4, -2.2, 1.6), (math.radians(65), 0, math.radians(-45)), 2.5, 160, (0.85, 0.9, 1.0))

cam, tgt = lib.camera((0.4, -5.0, 1.4), (0, 0, 0.35), lens=40)
lib.key(cam, "location", 1, (0.9, -5.6, 1.7))
lib.key(cam, "location", F, (0.25, -5.2, 0.9))
cam.data.dof.use_dof = True
cam.data.dof.focus_object = body
cam.data.dof.aperture_fstop = 2.0
lib.smooth_all()
