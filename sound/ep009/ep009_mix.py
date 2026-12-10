"""Ep. 009 (Uncle Nearest, alleged $250M fraud) sound plan, same engine as ep. 001-008. No Thomas on screen.
Usage: python3 sound/ep009/ep009_mix.py <voice_dir> <out.wav>   (writes <out>.timeline.json too)
Music only under the narration (never cut: in ~3 s, out ~4 s); bass hits on t3, t5, t7 and on the reveals;
a short silence before c10, d7 and g9 (visual plan, episodes/009-visual-plan.md)."""
import json, os, sys
import numpy as np
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import episode_mix as EM  # noqa: E402
from sting_design import SR  # noqa: E402

V = lambda i, p=0.5: [("voice", i), ("pause", p)]
H = lambda i, p=0.8: [("voice", i), ("hit",), ("pause", p)]
SECTION = 1.2
FADE = ("music", "fade:4.0", -2.8)

P = []
# TEASER
P += [("level", "teaser"), ("music", "full"), ("pause", 1.2)]
# t3: the take repeated "at all" after the line; the repeat is cut (fix4) and the same length is kept as silence,
# so the timeline and the picture do not move (T3_PAD = old duration - new duration, measured on the mix).
T3_PAD = float(os.environ.get("T3_PAD", "0"))
P += V("t1", .6) + V("t2", .5) + [("voice", "t3"), ("pause", T3_PAD), ("hit",), ("pause", .9)]
P += V("t4", .5) + H("t5", .8) + V("t6", .7) + [("voice", "t7"), ("pause", .25), ("hit",), ("music", "fade")]
P += [("pause", 1.0)] + V("t8", .4) + [("pause", 0.6), ("drop",), ("card", 3.6)]          # title
P += V("m1", .8) + V("i1", .4) + [("voice", "i2"), ("hit",), ("pause", SECTION)]
# ACT 1: THE STORY
P += [("card", 2.4), ("track", "memory_piano"), ("level", "narration"), ("music", "pulse@3")] \
    + V("a1", .6) + V("a2", .6) + V("a3", .7) + V("a4", .6) + V("a4b", .7) + V("a5", .6) + V("a6", .8) \
    + V("a7", .6) + V("a8", .5) + V("a8b", .7) + [("voice", "a9")] + [FADE] + [("pause", .9)] + H("a10", SECTION)
# ACT 2: DOUBLE IT
P += [("card", 2.4), ("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("b1", .3) + V("b1b", .7) + H("b2", .7) + V("b3", .7) + V("b4", .6) + V("b4b", .8) \
    + V("b5", .6) + V("b6", .8) + V("b7", .6) + V("b8", .8) + V("b9", .7) + [("voice", "b10")] + [FADE] \
    + [("pause", .6), ("hit",), ("pause", SECTION)]
# ACT 3: THE BARREL
P += [("card", 2.4), ("track", "vault_run"), ("level", "narration"), ("music", "drums@3")] \
    + V("c1", .6) + V("c2", .6) + V("c3", .6) + V("c4", .6) + V("c4b", .8) + V("c5", .6) + V("c6", .8) \
    + V("c7", .6) + V("c8", .7) + [("voice", "c9")] + [FADE] + [("pause", 1.1)] + H("c10", .9) + V("c11", SECTION)
# ACT 4: THE LENDER
P += [("card", 2.4), ("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("d1", .6) + V("d2", .6) + V("d3", .7) + V("d4", .6) + V("d5", .7) + [("voice", "d6")] + [FADE] \
    + [("pause", 1.1)] + H("d7", .8) + V("d8", .7) + H("d9", .7) \
    + V("r1", .6) + V("r2", SECTION)
# ACT 5: INVENTED
P += [("card", 2.4), ("track", "heist"), ("level", "narration"), ("music", "drums@3")] \
    + V("e1", .6) + V("e2", .6) + V("e3", .8) + H("e4", .7) + V("e5", .7) + [("voice", "e6")] + [FADE] \
    + [("pause", 1.0)] + H("e8", SECTION)
# ACT 6: TWENTY MILLION
P += [("card", 2.4), ("track", "vault_run"), ("level", "narration"), ("music", "pulse@3")] \
    + V("f1", .6) + V("f2", .7) + V("f3", .5) + H("f4", .6) + V("f5", .7) + H("f6", .7) + [("voice", "f7")] + [FADE] \
    + [("pause", SECTION)]
# ACT 7: THE COLLAPSE
P += [("card", 2.4), ("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("g1", .6) + V("g2", .7) + V("g3", .4) + V("g3b", .7) + V("g4", .7) + H("g5", .8) + V("g6", .7) \
    + H("g7", .5) + V("g8", .4) + [("voice", "g8b")] + [FADE] + [("pause", 1.1)] + H("g9", .6) \
    + V("g10", .5) + H("g11", .6) + V("g11b", .6) + V("g11c", SECTION)
# THE MISUNDERSTANDING
P += [("card", 2.2), ("level", "narration"), ("music", "clock@3")] \
    + V("h1", .6) + V("h2", .6) + H("h3", .6) + [("voice", "h4")] + [FADE] + [("pause", SECTION)]
# CLOSE
P += [("card", 2.2), ("track", "memory_piano"), ("level", "key"), ("music", "full@3")] \
    + V("k1", .7) + V("k2", .7) + V("k3", .9) + V("k4", .8) + V("k5", 1.0) + V("k6", .9) + V("k7", 1.2) \
    + V("k8", 1.0) + [("music", "fade"), ("pause", EM.END_FADE + 0.5)]
PLAN = P

if __name__ == "__main__":
    mix, total = EM.render(sys.argv[1], PLAN)
    wavfile.write(sys.argv[2], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    json.dump(EM.LAST_TIMELINE, open(os.path.splitext(sys.argv[2])[0] + ".timeline.json", "w"), indent=1)
    print("wrote", sys.argv[2], f"{total:.1f}s")
