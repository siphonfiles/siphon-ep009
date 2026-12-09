"""Ep. 007 (forced sellers, Bitcoin crash 3-5 Dec 2026) sound plan, same engine as ep. 001-006. No Thomas on screen.
Usage: python3 sound/ep007/ep007_mix.py <voice_dir> <out.wav>   (writes <out>.timeline.json too)"""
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
P += H("t1", .9) + [("voice", "t2"), ("hit",), ("pause", .9), ("card", 1.6)]   # 47.5K -> 42K clock
P += H("t3", .9) + H("t4", .7) + H("t5", .9) + H("t6", .8)
P += [("voice", "t7"), ("pause", .25), ("hit",), ("music", "fade")]
P += [("pause", 1.4), ("drop",), ("card", 4.6)]                                    # title
P += [("voice", "i3"), ("hit",), ("pause", SECTION + .4)]
# ACT 1: THE SPARK
P += [("card", 2.4), ("level", "narration"), ("music", "pulse@3")] \
    + V("a1", .7) + V("a2", .6) + [("voice", "a3")] + [FADE] + [("pause", .9)] \
    + H("a4", .8) + V("a5", .9) + V("a6", SECTION)
# ACT 2: THE MACHINES
P += [("hit",), ("card", 2.8), ("track", "vault_run"), ("level", "narration"), ("music", "drums@3")] \
    + V("b1", .6) + V("b2", .6) + V("b3", .7) + V("b4", .6) + V("b5", .8) + H("b6", .8) \
    + V("b7", .7) + [("voice", "b8"), ("hit",), ("pause", .3), ("card", 2.2)] + V("b9", .7) \
    + V("b10", .7) + [("voice", "b11")] + [FADE] + [("pause", .9)] + H("b12", SECTION)
# ACT 3: THE LOANS
P += [("hit",), ("card", 3.0), ("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("c1", .7) + V("c2", .6) + V("c3", .6) + V("c4", .7) + [("voice", "c5"), ("hit",), ("pause", .3), ("card", 2.4)] \
    + V("c6", .8) + V("c7", .6) + H("c8", .9) + V("c9", .6) + V("c10", .7) + [("voice", "c11")] + [FADE] \
    + [("pause", 1.0)] + V("c12", .6) + H("c13", .8) + V("c14", .8) + V("c15", .8) + V("c16", SECTION)
# ACT 4: THE FUNDS
P += [("hit",), ("card", 2.6), ("level", "narration"), ("music", "drums@3")] \
    + V("d1", .7) + V("d2", .7) + H("d3", .7) + V("d4", .7) + V("d5", .7) + [("voice", "d6")] + [FADE] \
    + [("pause", .9)] + V("d7", SECTION)
# ACT 5: ONE WALLET
P += [("card", 2.4), ("track", "memory_piano"), ("level", "feature"), ("music", "full@3")] \
    + V("e1", .8) + V("e2", .7) + V("e3", .7) + [("voice", "e4"), ("hit",), ("pause", .9)] + [("voice", "e5")] \
    + [FADE] + [("pause", 1.0)] + V("e6", SECTION)
# ACT 6: THE VOICES
P += [("hit",), ("card", 3.0), ("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("f1", .9) + V("f2", .8) + V("f3", .8) + H("f4", .9) + V("f5", .7) + V("f6", .9) \
    + V("f7", .7) + V("f8", .7) + [("voice", "f9"), ("hit",), ("pause", .9)] + V("f10", .9) \
    + V("f11", .7) + V("f12", .7) + V("f13", .9) + [("voice", "f14")] + [FADE] + [("pause", .9), ("hit",), ("pause", SECTION)]
# FINALE
P += [("card", 2.4), ("track", "memory_piano"), ("level", "key"), ("music", "full@3")] \
    + V("g1", .9) + V("g2", .8) + V("g3", .9) + V("g4", .8) + V("g5", .9) + V("g6", 1.0) \
    + V("g7", 1.0) + V("g8", 1.2) + V("g9", 1.2) + [("music", "fade"), ("pause", EM.END_FADE + 0.5)]
PLAN = P

if __name__ == "__main__":
    mix, total = EM.render(sys.argv[1], PLAN)
    wavfile.write(sys.argv[2], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    json.dump(EM.LAST_TIMELINE, open(os.path.splitext(sys.argv[2])[0] + ".timeline.json", "w"), indent=1)
    print("wrote", sys.argv[2], f"{total:.1f}s")
