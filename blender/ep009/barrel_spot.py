"""t1 / k6 · one barrel alone in a dark rickhouse, a single amber spot, slow push-in (5 s)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import barrel_common as B  # noqa: E402
from barrel_common import lib  # noqa: E402

F = 150
sc = lib.reset(F)
lib.world_color(sc, B.OAK_BG, 0.6)
lib.glare(sc, size=7, threshold=0.8, mix=-0.75)
lib.floor(0.0, (0.06, 0.04, 0.03), 0.6)
oak = B.oak_mat()
B.barrel((0, 0, 0.45), 1.0, oak=oak)
for i in range(10):   # dim rows in the background
    for side in (-1, 1):
        B.barrel((side * (1.3 + (i % 2) * 0.7), 2.0 + i * 0.75, 0.45), 1.0, rot=(0, 0, i), oak=oak)
lib.spot((0.4, -0.8, 3.2), (math.radians(18), math.radians(5), 0), 900, 26, 0.5, B.AMBER)
lib.area_light((-3, 3, 2.5), (math.radians(60), 0, math.radians(-140)), 4, 30, (0.6, 0.45, 0.3))
cam, tgt = lib.camera((0.6, -3.4, 1.1), (0, 0, 0.5), lens=45)
lib.key(cam, "location", 1, (0.7, -3.6, 1.15))
lib.key(cam, "location", F, (0.25, -2.5, 0.9))
lib.smooth_all()
