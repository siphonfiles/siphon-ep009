"""g8-g9 · the closing image (7.6 s): a heavy steel padlock on a chain, at night in the rain, slowly turning
toward the camera. It stays shut."""
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import lib  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

F = 228
sc = lib.reset(F)
sc.frame_start = 1
lib.glare(sc, size=7, threshold=0.8, mix=-0.7)
from padlock_common import build_lock  # noqa: E402

lock, body = build_lock(sc)
lib.key(lock, "rotation_euler", 1, (0, 0, math.radians(-28)))
lib.key(lock, "rotation_euler", F, (0, 0, math.radians(6)))

# rain: thin streaks falling through the frame
bpy.ops.mesh.primitive_plane_add(size=9, location=(0, -1.5, 5.5))
em = bpy.context.active_object
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.006, location=(0, 0, -50))
drop = bpy.context.active_object
drop.scale = (1, 1, 22)
drop.data.materials.append(lib.emission("rain", (0.75, 0.85, 1.0), 1.4))
ps = em.modifiers.new("rain", "PARTICLE_SYSTEM").particle_system
st = ps.settings
st.count = 4500
st.frame_start = -60
st.frame_end = F
st.lifetime = 60
st.normal_factor = 0
st.object_align_factor = (0, 0, -9)
st.render_type = "OBJECT"
st.instance_object = drop
st.particle_size = 1.0
st.use_rotations = False
st.effector_weights.gravity = 0
em.show_instancer_for_render = False
sc.render.use_motion_blur = False

# light: cold blue rim from behind, a soft key from the front left
lib.area_light((1.6, 2.4, 1.6), (math.radians(-65), 0, math.radians(150)), 2.5, 380, (0.4, 0.62, 1.0))
lib.area_light((-2.2, -2.6, 1.2), (math.radians(70), 0, math.radians(-40)), 3, 90, (0.85, 0.9, 1.0))
lib.area_light((0, 1.5, 4), (math.radians(-20), 0, 0), 2, 120, (0.5, 0.7, 1.0))

cam, tgt = lib.camera((0.3, -6.0, 1.0), (0, 0, 0.8), lens=38)
lib.key(cam, "location", 1, (0.6, -6.6, 1.2))
lib.key(cam, "location", F, (0.2, -5.4, 0.9))
cam.data.dof.use_dof = True
cam.data.dof.focus_object = body
cam.data.dof.aperture_fstop = 2.2
lib.smooth_all()
