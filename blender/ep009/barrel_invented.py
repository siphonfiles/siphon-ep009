"""e8 / d5 · a row of barrels; one by one the ones that were never bought fade into glowing wireframe (5 s)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402
import barrel_common as B  # noqa: E402
from barrel_common import lib  # noqa: E402

F = 150
sc = lib.reset(F)
lib.world_color(sc, B.OAK_BG, 0.5)
lib.glare(sc, size=7, threshold=0.7, mix=-0.6)
lib.floor(0.0, (0.06, 0.04, 0.03), 0.6)
oak = B.oak_mat()
ghost = B.ghost_mat()
REAL = {1, 5}
for i in range(7):
    body, hoops = B.barrel((-2.4 + i * 0.8, 0, 0.45), 1.0, rot=(0, 0, i * 0.7), oak=oak)
    if i in REAL:
        continue
    w = B.wire_copy(body, ghost)
    w.parent = None
    f = 30 + i * 12
    lib.show(w, [f])
    for o in [body] + hoops:
        lib.show(o, [1], [f + 4])
lib.spot((0, -2.5, 3.5), (math.radians(35), 0, 0), 1200, 50, 0.6, B.AMBER)
cam, tgt = lib.camera((-1.2, -4.2, 1.3), (0, 0, 0.45), lens=38)
lib.key(cam, "location", 1, (-1.6, -4.4, 1.4))
lib.key(cam, "location", F, (0.9, -4.0, 1.1))
lib.smooth_all()
