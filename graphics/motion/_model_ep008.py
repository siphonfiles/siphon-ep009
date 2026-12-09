"""Episode 008 ("Billions Stolen. Bitcoin Never Broke.") visuals, cut to the sound timeline from sound/ep008/ep008_mix.py.
Thomas (olive sweater) in 15 LongCat clips laid over his lines when their frames exist (presenter/clips/frames/
thomas_e8_*_720p, made by scripts/ep008_clip_frames.sh); nine Blender clips (blender/frames/<name>, from the renders
branch); illustrations (illustrations/ep008/img). No card design is used twice (owner rule): check_unique().

Usage: python3 ep008.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402
import scenes_ep006 as X  # noqa: E402
import scenes_ep007 as Z  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep008", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
THOMAS_REF = os.path.join(ROOT, "presenter", "reference", "thomas_ref_ep008_1920x1080.png")
CLIPS = os.path.join(ROOT, "presenter", "clips", "frames")
CLIP_PLAN = os.path.join(ROOT, "presenter", "clips", "inputs", "ep008_clip_plan.json")
CLOSE = (1.3, 960.0, 440.0)
FIT720 = dict(scale=1920 / 1312, ox=0.0, oy=25.0)

OUTSIDE = {"b1_tokyo_rain"}
LIGHTS = {}          # filled from illustrations/ep008/lights.json once the images exist (every light flickers)
_LJ = os.path.join(ROOT, "illustrations", "ep008", "lights.json")
if os.path.exists(_LJ):
    LIGHTS = {k: tuple(v) for k, v in json.load(open(_LJ)).items()}
REJECTED = {"d4_night_workbench"}   # a face in profile (people only from behind)


def _have(name):
    if name in REJECTED:
        return False
    return all(os.path.exists(os.path.join(_IMG, f)) for f in (f"{name}.jpg", f"{name}_depth.png"))


def il_params(name, move="in", **p):
    q = dict(name=name, move=move, warm=False)
    if name in OUTSIDE:
        q["motes"] = False
    if name in LIGHTS:
        x, y, r, mode = LIGHTS[name]
        q["flick"] = dict(lights=[dict(x=x, y=y, r=r, thr=0.55, amb=0.5)], mode=mode,
                          depth=0.3 if mode == "flicker" else 0.45, seed=sum(map(ord, name)) % 97)
    if name == "b1_tokyo_rain":
        q["fog"] = dict(floor=0.5, speed=25, haze=0.15, density=0.35)
    q.update(p)
    return q


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop."""


def _off(fn, off):
    def g(ctx, t, d, **p):
        return fn(ctx, t + off, d + off, **p)
    g.base = getattr(fn, "base", fn)
    g.__name__ = getattr(fn, "__name__", "scene")
    return g


def nxt_after(lst, after):
    return min(x for x in lst if x >= after - 0.05)


# ---------------- Thomas (from ep005.py) ----------------
def thomas(ctx, t, d, **p):
    """Thomas, pushed in 3.5% from the top so the front edge of the desk stays out of frame."""
    ctx.save()
    ctx.translate(E.W / 2, 0)
    ctx.scale(1.035, 1.035)
    ctx.translate(-E.W / 2, 0)
    S.presenter(ctx, t, d, **p)
    ctx.restore()


def thomas_shots(tl):
    if not os.path.exists(CLIP_PLAN):
        return []
    v = {e["id"]: (e["t"], e["t"] + e["dur"]) for e in tl["events"] if e["kind"] == "voice"}
    out = []
    for c in json.load(open(CLIP_PLAN))["clips"]:
        fr = os.path.join(CLIPS, c["name"])
        if not (os.path.isdir(fr) and any(f.endswith(".png") for f in os.listdir(fr))):
            continue
        if c["first"] not in v or c["last"] not in v:
            continue
        t0 = v[c["first"]][0] - c["lead"]
        a = v[c["first"]][0] - min(c["lead"], 0.35)
        b = v[c["last"]][1] + c.get("tail", 0.35)
        out.append((a, b, fr, t0, c.get("camera", "M")))
    out.sort(key=lambda x: x[0])
    for i in range(len(out) - 1):
        if out[i][1] > out[i + 1][0]:
            out[i] = (out[i][0], out[i + 1][0]) + out[i][2:]
    return out


def _clip_len(fr):
    return len([f for f in os.listdir(fr) if f.endswith(".png")]) / 30.0


def _absorb_slivers(T, shots):
    shots = [list(x) for x in shots]
    for a, b, fn, p in T:
        for sh in shots:
            sa, sb, fr, t0 = sh[0], sh[1], sh[2], sh[3]
            if a < sb < b and b - sb < 1.6 and not any(o[0] <= sb < o[1] for o in shots if o is not sh):
                n = _clip_len(fr)
                end = t0 + (n if n > 1 else 5.0) - 0.02
                if min(b, end) > sb:
                    sh[1] = min(b, end)
    return [tuple(x) for x in shots]


def overlay_thomas(T, shots):
    shots = _absorb_slivers(T, shots)
    out = []
    for a, b, fn, p in T:
        pieces = [(a, b)]
        for sa, sb, *_ in shots:
            nxt = []
            for pa, pb in pieces:
                if sb <= pa or sa >= pb:
                    nxt.append((pa, pb))
                    continue
                if pa < sa:
                    nxt.append((pa, sa))
                if sb < pb:
                    nxt.append((sb, pb))
            pieces = nxt
        for pa, pb in pieces:
            if pb - pa < 1.0 and (pa, pb) != (a, b):
                out.append((pa, pb, blank, {}))
            elif pa == a:
                out.append((pa, pb, fn, p))
            else:
                out.append((pa, pb, _off(fn, pa - a), p))
    first = min((x[0] for x in shots), default=None)
    for a, b, fr, t0, cam in shots:
        clip = dict(frames=fr, start=t0 - a, **FIT720)
        lt = 0.6 if a == first else 99
        out.append((a, b, thomas, dict(image_path=THOMAS_REF, lower_third_at=lt, clip=clip,
                                       zoom=CLOSE if cam == "C" else None)))
    out.sort(key=lambda x: x[0])
    return out


# ---------------- the cut ----------------
def build(tl):
    ev = tl["events"]
    v = {e["id"]: (e["t"], e["t"] + e["dur"]) for e in ev if e["kind"] == "voice"}
    hits = [e["t"] for e in ev if e["kind"] == "hit"]
    cards = [e["t"] for e in ev if e["kind"] == "card"]
    total = tl["total"]
    T = []

    def add(a, b, fn, **p):
        if b - a > 0.02:
            T.append((a, b, fn, p))

    s = lambda k: v[k][0]
    e = lambda k: v[k][1]
    frac = lambda k, f: v[k][0] + f * (v[k][1] - v[k][0])
    card = lambda after: nxt_after(cards, after)

    def IL(a, b, name, move="in", fallback=None, **p):
        if _have(name):
            T.append((a, b, S.illus, il_params(name, move, **p)))
        else:
            add(a, b, S.statement, line=fallback or p.get("statement") or p.get("line") or " ", color=S.GREY)

    def C3(a, b, name, fallback, start=0.0, **p):
        if X.have_clip(name):
            T.append((a, b, X.clip3d, dict(name=name, start=start, **p)))
        else:
            add(a, b, S.statement, line=fallback, color=S.GREY)

    def TH(k, fallback):  # under a Thomas line (covered by his clip once it exists)
        add(s(k) - 0.35, e(k) + 0.35, S.statement, line=fallback, color=S.GREY)

    # ---------------- TEASER ----------------
    c = card(e("t1"))
    C3(0.0, s("t3"), "vault_empty", "An open vault. Empty. The lock untouched.")
    add(s("t3"), s("t4"), E.big_number_v, v=0, value=6.3, prefix="$", suffix="B", decimals=1,
        caption="LEFT BINANCE · 29 OCTOBER 2026", count_for=0.9, source="[S7]")
    add(s("t4"), s("t5"), E.countdown_v, v=0, label="≈ 20 MINUTES", sub="MOST OF IT")
    add(s("t5"), s("t6"), E.statement_v, v=0, line="Nobody picked the lock.", color=S.AMBER)
    add(s("t6"), s("t7"), E.statement_v, v=2, line="In seventeen years, nobody ever has.")
    h = nxt_after(hits, e("t7"))
    add(s("t7"), h, E.statement_v, v=1, line="Where the money really got out.")
    c = card(h)
    add(h, c, S.black)
    add(c, s("i1") - 0.4, S.title_card, title="NEVER BROKE")
    # THOMAS intro
    TH("i1", "Thomas Archer · AI narrator")
    TH("i2", "Every claim comes with a source.")
    TH("i3", "As of 5 December 2026.")
    c = card(e("i3"))
    add(e("i3") + 0.35, c, E.explainer_v, v=0, name="AS OF 5 DECEMBER 2026",
        lines=[(0.3, "Every claim is sourced."), (1.0, "Sources in the description.")])

    # ---------------- ACT 1: TWENTY MINUTES ----------------
    add(c, s("a1"), E.chapter_v, v=0, title="Twenty minutes", kicker="CHAPTER 1 · BINANCE · 29 OCTOBER 2026")
    add(s("a1"), s("a2"), E.clock_card, time_s="20:05 UTC", label="TRANSFERS START",
        sub="BINANCE HOT WALLETS · 29 OCTOBER 2026", source="[S7]")
    C3(s("a2"), e("a3"), "coin_exodus", "Then more. Then more.")
    c = card(e("a3"))
    add(e("a3"), c, S.black)
    add(c, s("a4"), X.death_counter, n=10, count_for=0.8, caption="blockchains · ≈ $6.3 billion",
        sub="MOST OF IT IN ≈ 20 MINUTES", source="[S7][S8]")
    add(s("a4"), s("a4b"), E.countdown_v, v=1, label="23:56 UTC", sub="THE LAST TRANSFER")
    add(s("a4b"), s("a5"), S.explainer, name="The pause that didn't stop it", source="[S7]",
        lines=[(0.3, "Withdrawals paused"), (frac("a4b", 0.5) - s("a4b"), "On-chain delegations it could not reach")])
    add(s("a5"), s("a6"), S.dossier, stamp="BINANCE\nINITIAL FINDINGS", source="[S7]",
        lines=[(0.3, "3 NOVEMBER 2026"), (1.4, "The door had opened months before")])
    IL(s("a6"), s("a7"), "a6_laptop_installer", "in", kicker="JUNE 2026 · AN AI CODING TOOL", source="[S7]",
       statement="A modified installer.")
    add(s("a7"), s("a8"), S.code_names, title="ON THAT LAPTOP", source="[S7]",
        rows=[("TOKEN", "DEPLOY CONTAINERS"), ("REACH", "INSIDE THE EXCHANGE")])
    IL(s("a8"), s("a9"), "a8_fake_interview", "in", kicker="SEPTEMBER 2026 · A CODING TEST", source="[S7]",
       statement="The job was fake.")
    add(s("a9"), s("a10"), S.flow_map, left="3 LAPTOPS", mid="SIGNING SERVICE", right="TRANSACTIONS", source="[S7]",
        lines=[(0.4, "Three engineers' computers"), (frac("a9", 0.55) - s("a9"), "Outside the normal process")])
    add(s("a10"), frac("a10", 0.5), E.quote_v, v=0, quote="No evidence of a wallet private key leak.",
        who="BINANCE · UPDATE · 30 OCTOBER 2026, 02:23 UTC", source="[S7]")
    add(frac("a10", 0.5), s("a10b"), E.explainer_v, v=5, name="FBI · ATTRIBUTION", source="[S9]",
        lines=[(0.2, "TraderTraitor"), (0.9, "A North Korean hacking group")])
    add(s("a10b"), e("a10b") + 0.35, E.status_board, title="AS OF 3 NOVEMBER 2026", source="[S7]",
        rows=[("FROZEN OR CAUGHT", "≈ $2.85 billion"), ("TOKENS REPLACED", "98%")])
    TH("a11", "So was Bitcoin itself broken that night?")
    TH("a12", "Go back fifteen years.")

    # ---------------- ACT 2: THREE DOORS ----------------
    c = card(e("a12"))
    add(e("a12") + 0.35, c, S.black)
    add(c, s("b1"), E.chapter_v, v=1, title="Three doors", kicker="CHAPTER 2 · 2011 – 2025")
    IL(s("b1"), s("b2"), "b1_tokyo_rain", "in", kicker="TOKYO · FEBRUARY 2014 · MT. GOX", source="[S1]",
       statement="Mt. Gox collapsed.")
    add(s("b2"), s("b2b"), E.big_number_v, v=1, value=650000, prefix="", suffix=" BTC", caption="MISSING",
        count_for=1.0, source="[S1]")
    add(s("b2b"), s("b3"), S.checklist, title="MT. GOX · THE COUNT", source="[S1]",
        items=[(0.3, "First said: 850,000"), (frac("b2b", 0.5) - s("b2b"), "≈ 200,000 found later, in an old wallet")])
    add(s("b3"), s("b4"), S.timeline, title="WHERE IT STARTED", source="[S1][S2]",
        points=[("SEP 2011", "Hot-wallet keys stolen"), ("2011–2013", "Drained a little at a time")])
    C3(s("b4"), s("b5"), "copied_key", "Not cracked. Copied.")
    IL(s("b5"), s("b6"), "b5_hourglass_sand", "in", statement="Still open.")
    add(s("b6"), s("b7"), S.big_number, value=119754, prefix="", suffix=" BTC",
        caption="BITFINEX · AUGUST 2016", count_for=1.0, source="[S3]")
    add(s("b7"), s("b7b"), E.explainer_v, v=1, name="ILYA LICHTENSTEIN", source="[S3]",
        lines=[(0.4, "Into the exchange's network"), (1.6, "2,000+ fraudulent transactions"),
               (frac("b7", 0.7) - s("b7"), "Pleaded guilty · 60 months")])
    add(s("b7b"), s("b8"), E.coin_stack, total=94643, addrs="BTC recovered · from a single wallet", source="[S4]")
    add(s("b8"), s("b9"), E.big_number_v, v=2, value=1.5, prefix="$", suffix="B", decimals=1,
        caption="BYBIT · 21 FEBRUARY 2025 · IN ETHER", count_for=0.8, source="[S5]")
    IL(s("b9"), s("b9b"), "a9_signing_room", "in", kicker="4 FEBRUARY 2025 · A WORK LAPTOP AT SAFE{WALLET}", source="[S6]",
       statement="That was the way in.")
    add(s("b9b"), s("b9c"), E.countdown_v, v=2, label="17 DAYS LATER", sub="CODE ON SAFE'S WEBSITE · QUIETLY CHANGED")
    C3(s("b9c"), s("b9d"), "three_doors", "A signing system. A screen. A person.")
    add(s("b9d"), s("b10") - 0.35, Z.etf_bars, title="CRYPTO STOLEN IN 2025 · CHAINALYSIS",
        rows=[("ALL THEFTS", 3400, False), ("ATTRIBUTED TO NORTH KOREA", 2020, True)], source="[S12]")
    TH("b10", "Three doors. Not one broken lock.")

    # ---------------- ACT 3: THE WEAK KEY ----------------
    c = card(e("b10"))
    add(e("b10") + 0.35, c, S.black)
    add(c, s("c1"), E.chapter_scan, v=0, title="The weak key", kicker="CHAPTER 3 · COLDCARD · 2026")
    IL(s("c1"), s("c2"), "c2_snow_cabin_device", "in", statement="From inside the key itself.")
    add(s("c2"), s("c3"), E.waves, source="[S10]", total_at=frac("c2", 0.6) - s("c2"))
    add(s("c3"), s("c4"), E.wave_clock, start_min=10, end_min=51, n_total=1196, source="[S10]")
    add(s("c4"), frac("c4", 0.55), E.rng_switch, flip_at=0.8, source="[S10]")
    C3(frac("c4", 0.55), e("c5") + 0.35, "dial_rows", "About forty bits.")
    TH("c6", "The lock was fine. The key was weak from birth.")

    # ---------------- ACT 4: THE TWO REAL BREAKS ----------------
    c = card(e("c6"))
    add(e("c6") + 0.35, c, S.black)
    add(c, s("d1") - 0.35, E.chapter_v, v=2, title="Twice", kicker="CHAPTER 4 · BITCOIN'S OWN CODE")
    TH("d1", "Has Bitcoin itself ever broken? Twice.")
    add(e("d1") + 0.35, s("d3"), X.record_board, title="BLOCK 74,638 · 15 AUGUST 2010", source="[S13][S14]",
        rows=[(0.4, "ONE TRANSACTION", "184,467,440,737 BTC", S.RED),
              (frac("d2", 0.75) - e("d1") - 0.35, "LIMIT", "21,000,000 BTC", S.INK)])
    C3(s("d3"), s("d4"), "overflow_counter", "The number overflowed.")
    add(s("d4"), s("d4b"), S.statement, line="About five hours later: a fixed version, 0.3.10.")
    IL(s("d4b"), s("d5"), "d2_old_crt_2010", "in", kicker="SATOSHI NAKAMOTO · GAVIN ANDRESEN", source="[S13]")
    add(s("d5"), s("d6"), E.explainer_v, v=4, name="CVE-2018-17144", source="[S15][S16]",
        lines=[(0.4, "Bitcoin Core 0.15 – 0.16.2"), (frac("d5", 0.6) - s("d5"), "Could create coins from nothing")])
    add(s("d6"), s("d7") - 0.35, E.ledger_rows, title="BITCOIN CORE · SEPTEMBER 2018", source="[S15][S16]", every=0.5,
        rows=[("17 SEP", "REPORTED", "ANONYMOUSLY", "in"), ("18 SEP", "FIXED", "0.16.3", "in"),
              ("EVER", "USED ON THE REAL NETWORK", "NO", None)])
    TH("d7", "Both times, the code. Never the maths.")

    # ---------------- ACT 5: THE PUZZLE ----------------
    c = card(e("d7"))
    add(e("d7") + 0.35, c, S.black)
    add(c, s("e1") - 0.35, E.chapter_v, v=3, title="The puzzle", kicker="CHAPTER 5 · HOW HARD IS A GUESS?")
    TH("e1", "How hard is it to guess a real key?")
    add(e("e1") + 0.35, s("e1c"), E.explainer_v, v=2, name="A BITCOIN KEY",
        lines=[(0.4, "A number, picked at random"), (1.8, "Know it, and you control the coins"),
               (frac("e1b", 0.8) - e("e1") - 0.35, "No password reset")])
    add(s("e1c"), s("e2"), E.statement_v, v=2, line="Without the key, you would have to guess the number.")
    IL(s("e2"), s("e3"), "e2_treasure_boxes", "in", kicker="15 JANUARY 2015 · BLOCK 339,085", source="[S17]",
       statement="256 deliberately weakened keys.")
    C3(s("e3"), s("e5"), "doubling_blocks", "Every extra bit doubles the work.")
    add(s("e5"), s("e6"), E.statement_v, v=0, line="Puzzle 66. 6.6 BTC. September 2024.")
    add(s("e6"), s("e6b"), E.rbf_race, replace_at=3.0, source="[S17]")
    add(s("e6b"), s("e7"), E.statement_v, v=1, line="Puzzles 67 to 70: sent privately to miners.")
    IL(s("e7"), s("e8"), "e7_gpu_rack", "in", kicker="28 JULY 2026 · BLOCK 959,946 · PUZZLE 135", source="[S19]",
       statement="RetiredCoder.")
    add(s("e8"), s("e9"), E.quote_v, v=1, quote="it took about 5 months on 200GPUs… I quit, officially.",
        who="RETIREDCODER · BITCOINTALK · 28 JULY 2026, 08:39 UTC", source="[S19]")
    add(s("e9"), s("e10"), E.address_card, addr="PUBLIC KEY · VISIBLE", label="PUZZLE 135 · WHY IT COULD BE DONE",
        note="Pollard's kangaroo needs the public key", source="[S19][S20]")
    add(s("e10"), s("e11") - 0.35, S.kinetic, line="Puzzle 71, address only: about 422 years.", cut=False,
        highlight=("422",), source="[S18]")
    TH("e11", "A real key: 256 bits.")
    add(e("e11") + 0.35, e("e12") + 0.35, E.bits_compare, source="[S17][S18]")

    # ---------------- ACT 6: THE OPEN QUESTION ----------------
    c = card(e("e12"))
    add(e("e12") + 0.35, c, S.black)
    add(c, s("f1") - 0.35, E.chapter_v, v=4, title="The open question", kicker="CHAPTER 6 · QUANTUM")
    TH("f1", "Could anything break the maths itself?")
    IL(e("f1") + 0.35, s("f3"), "f2_quantum_chandelier", "in", statement="A quantum computer.")
    C3(s("f3"), s("f4"), "quantum_locks", "15 bits broken. Bitcoin uses 256.", kicker="24 APRIL 2026 · PROJECT ELEVEN",
       source="[S21][S22]")
    add(s("f4"), s("f5"), E.statement_v, v=2, line="Estimated resources for the attack: down 86%.")
    add(s("f5"), s("f6"), X.exposed_coins, total=21.0, exposed=(6.9, 6.9), satoshi=1.1, sat_at=99, source="[S21]")
    IL(s("f6"), s("f7") - 0.35, "f6_drafting_table", "in", kicker="BIP-360 · NEW SIGNATURES BEING DRAFTED",
       source="[S16]", statement="First drafts by the end of January.")
    TH("f7", "Not a break. But no longer zero.")
    add(e("f7") + 0.35, e("f8") + 0.3, S.statement,
        line="As of 5 December 2026: no Bitcoin key in use has been broken by a quantum computer.", color=S.INK)

    # ---------------- FINALE ----------------
    c = card(e("f8"))
    add(e("f8") + 0.3, c, S.black)
    add(c, s("g1"), S.question, q="So where did it break?")
    add(s("g1"), s("g2"), Z.split_verdict, at=frac("g1", 0.5) - s("g1"),
        left=("MT. GOX · 2011", "A COPIED FILE", "THE KEYS"), right=("BINANCE · 2026", "A MODIFIED INSTALLER", "THE KEYS"),
        source="[S1][S7]")
    add(s("g2"), s("g3"), S.statement, line="Fifteen years apart. The same kind of door.")
    IL(s("g3"), s("g4"), "c4_dice_rigged", "in", statement="Weak from the day it was made.")
    add(s("g4"), s("g5"), E.explainer_v, v=3, name="BITCOIN'S OWN CODE", source="[S13][S15]",
        lines=[(0.3, "2010 · fixed in hours"), (1.2, "2018 · fixed in a day")])
    C3(s("g5"), s("g8") - 0.35, "lock_final", "Nobody picked it. They took the keys.")
    TH("g8", "This is Siphon Files.")
    add(e("g8") + 0.35, total, S.end_card)

    T.sort(key=lambda x: x[0])
    T[:] = _fill_gaps(T, total)
    out = overlay_thomas(T, thomas_shots(tl))
    check_unique(out)
    check_no_flash(out)
    return out, total


def _fill_gaps(T, total):
    """Stretch a scene over a short gap after it, so nothing flashes to an empty backdrop for less than 1 s."""
    out = []
    for i, (a, b, fn, p) in enumerate(T):
        if i + 1 < len(T):
            na = T[i + 1][0]
            if b < na - 0.02 and na - b < 1.5:
                b = na
            elif b > na:
                b = na
        out.append((a, b, fn, p))
    return [x for x in out if x[1] - x[0] > 0.02]


def check_unique(T):
    seen, T0 = set(), []
    for a, b, fn, p in T:
        if id(p) not in seen:
            seen.add(id(p))
            T0.append((a, b, getattr(fn, "base", fn), p))
    looks = {"big_number_v": 2, "countdown_v": 2, "chapter_scan": 0, "statement_v": 2}
    designs = [(fn.__name__, min(p.get("v") or 0, looks.get(fn.__name__, 9))) for a, b, fn, p in T0
               if fn not in (S.statement, S.black, E.statement_v, blank, S.illus, X.clip3d, thomas)]
    dd = sorted({d for d in designs if designs.count(d) > 1}, key=str)
    names = [p["name"] for a, b, fn, p in T0 if fn in (S.illus, X.clip3d)]
    dn = sorted({n for n in names if names.count(n) > 1})
    if dd or dn:
        raise SystemExit(f"REPEAT: designs {dd} pictures {dn}")


def check_no_flash(T):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a < 1.0 and fn is not S.black and fn is not blank and fn is not thomas]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad} - fix the cut before rendering")
    T2 = sorted(T, key=lambda x: x[0])
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T2, T2[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {getattr(f1, '__name__', '?')} {a1:.2f}-{b1:.2f} and "
                             f"{getattr(f2, '__name__', '?')} {a2:.2f}")


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    if "--still" in args:
        i = args.index("--still")
        for k in range(i + 1, len(args), 2):
            if args[k].startswith("--"):
                break
            engine.still(T, float(args[k]), args[k + 1])
            print("still", args[k], args[k + 1])
        return
    if "--check" in args:
        for a, b, fn, p in T:
            print(f"{a:7.2f} {b:7.2f} {getattr(fn, '__name__', '?'):16s} {p.get('name', p.get('title', p.get('line', '')))!s:.60}")
        return
    frames = None
    if "--from" in args:
        a = float(args[args.index("--from") + 1])
        b = float(args[args.index("--to") + 1])
        frames = range(int(a * engine.FPS), int(min(b, total) * engine.FPS))
    audio = None if args[1] == "none" else args[1]
    engine.render(T, total, args[2], audio=audio, frames=frames)
    print("wrote", args[2])


if __name__ == "__main__":
    main()
