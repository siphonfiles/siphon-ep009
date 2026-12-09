"""Episode 005 (the 10 October 2025 crash and the account that bet 28 hours before) visuals, cut to the sound
timeline from sound/ep005/ep005_mix.py.

Usage:
  python3 ep004.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E]
Scenes are anchored on the voice-line ids, so a new audio mix re-times the picture automatically.

Thomas: only ever as moving video (rule 18b). Every Thomas line has a non-Thomas picture underneath; the LongCat
clips in presenter/clips/inputs/ep005_clip_plan.json are laid over it when their frames exist
(presenter/clips/frames/<name>/*.png at 30 fps, made by scripts/ep005_clip_frames.sh).
No illustration and no card design is used twice (owner rule, 24 Nov 2026): see check_unique().
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
THOMAS_REF = os.path.join(ROOT, "presenter", "reference", "thomas_ref_ep005_1920x1080.png")
_IMG = os.path.join(ROOT, "illustrations", "ep005", "img")
S.ILL_DIR = _IMG
CLIPS = os.path.join(ROOT, "presenter", "clips", "frames")
CLIP_PLAN = os.path.join(ROOT, "presenter", "clips", "inputs", "ep005_clip_plan.json")
CLOSE = (1.3, 960.0, 440.0)
FIT720 = dict(scale=1920 / 1312, ox=0.0, oy=25.0)

COPPER = (0.88, 0.48, 0.25)
PALE = (1.0, 0.86, 0.70)
REDL = (1.0, 0.15, 0.2)


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop (used where a leftover of a card would only flash)."""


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
                if min(b, end) > sb:          # hold Thomas (silent, still moving) instead of a leftover of the card
                    sh[1] = min(b, end)
    return [tuple(x) for x in shots]


def _off(fn, off):
    def g(ctx, t, d, **p):
        return fn(ctx, t + off, d + off, **p)
    g.base = getattr(fn, "base", fn)
    return g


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
                out.append((pa, pb, blank, {}))          # a sliver would flash: plain backdrop instead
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
    return out


def _have(name):
    return all(os.path.exists(os.path.join(_IMG, f)) for f in (f"{name}.jpg", f"{name}_depth.png"))


def nxt_after(lst, after):
    return min(x for x in lst if x >= after - 1e-6)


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

    def IL(a, b, name, move="in", **p):
        if _have(name):
            T.append((a, b, S.illus, dict(name=name, move=move, **p)))
        else:
            add(a, b, S.statement, line=p.get("statement") or p.get("line") or p.get("kicker") or " ", color=S.GREY)

    s = lambda k: v[k][0]
    e = lambda k: v[k][1]
    frac = lambda k, f: v[k][0] + f * (v[k][1] - v[k][0])
    card = lambda after: nxt_after(cards, after)
    OUT = dict(motes=False)                                  # exterior: no dust
    fl = lambda x, y, r=300, mode="flicker", depth=0.3, seed=1: dict(
        lights=[dict(x=x, y=y, r=r, thr=0.55, amb=0.5)], mode=mode, depth=depth, seed=seed)
    RIP = dict(thr=70, guard=16, amp=4.0, wl=520.0, speed=1.0, drift=0.0)
    ADDR = "0xb317…83ae"

    # ---------------- TEASER ----------------
    c = card(e("t1"))
    IL(0.0, c, "t1_deposit_desk", "in", fi=0.6, fo=0.0, warm=False, kicker="THURSDAY · 9 OCTOBER 2025",
       line="$80 million lands in a trading account.", source="[S1]", flick=fl(740, 424, 260, "slow", 0.45, 1))
    add(c, s("t2"), E.ledger_rows, title="HYPERLIQUID · PUBLIC LEDGER · " + ADDR,
        rows=[("16:39:54", "DEPOSIT", "+80,000,000 USDC", "in")], highlight=0, source="[S1]")
    IL(s("t2"), s("t3"), "t2_blank_nameplate", "right", fo=0.0, warm=False, kicker="NO NAME", line=ADDR, source="[S1]")
    IL(s("t3"), s("t4"), "c3_trader_back", "in", fo=0.0, warm=False, kicker="A SHORT", line="A bet that Bitcoin will fall.",
       source="[S5]", ripple=RIP)
    IL(s("t4"), s("t5"), "t4_phone_marble", "in", fo=0.0, warm=False, kicker="28 HOURS LATER", line="One post.",
       source="[S3]", flick=fl(780, 560, 240, "slow", 0.45, 2))
    c = card(e("t5"))
    IL(s("t5"), c, "t5_screens_going_dark", "out", fo=0.0, warm=False, statement="One day. $19 billion of bets wiped out.",
       flick=fl(1120, 328, 520, "slow", 0.5, 3))
    add(c, s("t6"), E.big_number_v, v=0, value=19, prefix="$", suffix=" BILLION+", caption="liquidated in 24 hours · CoinGlass",
        count_for=0.9, source="[S6]")
    IL(s("t6"), s("t7"), "t6_cases_corridor", "in", fo=0.0, warm=False, statement="The account takes out $150 million.",
       flick=fl(640, 68, 260, "flicker", 0.3, 4))
    h = nxt_after(hits, e("t7"))
    IL(s("t7"), h, "t7_hearing_room", "in", fo=0.0, warm=False, statement="A year later, Congress asked who it was.",
       flick=fl(920, 492, 220, "slow", 0.45, 5),
       glows=[dict(kind="beam", poly=[(820, 0), (1060, 0), (1000, 470), (840, 470)], color=PALE, base=0.06)])
    c = card(h)
    add(h, c, S.black)
    add(c, s("i1"), S.title_card, title="TWENTY-EIGHT HOURS")

    # ---------------- THOMAS (intro) ----------------
    add(s("i1"), s("i2"), E.statement_v, v=1, line="Thomas Archer · the AI narrator of Siphon Files", color=S.GREY)
    add(s("i2"), s("i3"), E.statement_v, v=2, line="Every claim has a source. They're all in the description.", color=S.GREY)
    c = card(e("i3"))
    add(s("i3"), c, E.statement_v, v=0, line="We won't name the trader. Nobody has proved who it is.")

    # ---------------- ACT 1: THE DEPOSIT ----------------
    add(c, s("a1"), E.chapter_v, v=0, title="The deposit", kicker="9 OCTOBER 2025")
    add(s("a1"), s("a2"), E.clock_card, time_s="16:39", label="THURSDAY 9 OCTOBER 2025 · UTC",
        sub="TWENTY-ONE MINUTES TO FIVE", source="[S1]")
    IL(s("a2"), s("a3"), "a2_token_tray", "in", kicker="ONE DEPOSIT · HYPERLIQUID", line="$80 million in stablecoins.",
       source="[S1]", warm=False)
    IL(s("a3"), s("a4"), "a3_glass_server_hall", "in", kicker="HYPERLIQUID", line="Every order is public. The people behind them are not.",
       source="[S16]", warm=False, flick=fl(960, 70, 300, "slow", 0.4, 6))
    IL(s("a4"), s("a5"), "a4_wallet_laptop", "left", kicker="NO PASSPORT", line="You connect a wallet.", source="[S11]",
       warm=False)
    add(s("a5"), s("a6"), E.explainer_v, v=0, name="A SHORT",
        lines=[(0.4, "Pays if the price goes down"), (frac("a5", 0.6) - s("a5"), "First Bitcoin. Then Ether.")], source="[S5]")
    IL(s("a6"), s("a7"), "a6_long_lever", "right", kicker="LEVERAGE", line="Borrowed size. Every move counts many times over.",
       source="[S5][S11]", warm=False)
    h = nxt_after(hits, e("a7"))
    add(s("a7"), s("a8"), E.big_number_v, v=1, value=1.1, prefix="≈ $", suffix=" BILLION", decimals=1,
        caption="the position by the next afternoon · on-chain trackers", count_for=1.0, source="[S5][S11]")
    IL(s("a8"), s("a9"), "a8_dam_crack", "up", statement="A bet that size needs a very big fall.",
       flick=fl(960, 108, 260, "flicker", 0.3, 7), **OUT)
    add(s("a9"), s("a10"), S.statement, line="So what was about to break?")
    c = card(e("a10"))
    add(s("a10"), c, E.statement_v, v=3, line="Start with a notice posted three days earlier.")

    # ---------------- ACT 2: THE NOTICE ----------------
    add(c, s("b1"), E.chapter_v, v=1, title="The notice", kicker="CHAPTER 1 · 6 OCTOBER 2025")
    IL(s("b1"), s("b2"), "b1_pinned_notice", "in", kicker="6 OCTOBER · BINANCE", line="A routine announcement.",
       source="[S7]", warm=False, flick=fl(580, 48, 260, "flicker", 0.3, 8))
    IL(s("b2"), s("b2b"), "b2_resin_tokens", "in", kicker="TWO COLLATERAL TOKENS", line="WBETH · BNSOL", source="[S7]",
       warm=False)
    IL(s("b2b"), s("b3"), "b2b_pawn_counter", "in", kicker="COLLATERAL", line="What you put down so the exchange lets you borrow.",
       warm=False, flick=fl(940, 352, 300, "flicker", 0.28, 9))
    IL(s("b3"), s("b4"), "a5_brass_scale", "in", statement="Each should be worth about as much as its coin.", warm=False)
    c = card(e("b4"))
    IL(s("b4"), c, "b4_glass_shelves", "in", kicker="BUT PART OF THE PRICE", line="Came from Binance's own order book.",
       source="[S7]", warm=False, flick=fl(920, 40, 300, "flicker", 0.3, 10))
    add(c, s("b5"), E.price_mix, rows=[("WBETH", 20, 0.2), ("BNSOL", 30, 0.7)], source="[S7]")
    IL(s("b5"), s("b6"), "b5_melting_ice", "in", statement="Dump them on Binance alone, and the collateral shrinks.",
       warm=False, flick=fl(960, 12, 300, "slow", 0.4, 11))
    add(s("b6"), s("b7"), E.quote_v, v=1, quote="…to minimise the risk of depegging.",
        who="BINANCE · 6 OCTOBER 2025 · ON REMOVING ITS ORDER BOOK FROM THE FORMULA", source="[S7]")
    c = card(e("b7"))
    IL(s("b7"), c, "b7_wall_calendar", "in", kicker="THE CHANGE", line="Scheduled for 14 October.", source="[S12]",
       warm=False, flick=fl(660, 36, 260, "flicker", 0.3, 12))
    add(c, s("b8"), E.explainer_v, v=1, name="BINANCE · THE FIX",
        lines=[(0.3, "Announced: 6 October"), (0.9, "Effective: 14 October")], source="[S7][S12]")
    add(s("b8"), s("b9"), S.statement, line="The fix was announced. The date was public.")
    add(s("b9"), s("b10"), E.statement_v, v=3, line="And the crash came four days before it.")
    c = card(e("b10"))
    IL(s("b10"), c, "b10_glass_banknote", "in", kicker="USDe · A SYNTHETIC DOLLAR BY ETHENA",
       line="Not in the notice.", source="[S7][S8]", warm=False, flick=fl(880, 768, 300, "slow", 0.45, 13))

    # ---------------- ACT 3: THE COUNTDOWN ----------------
    add(c, s("c1"), E.countdown_v, v=1, label="5H 53M", sub="TO 20:50 UTC · 10 OCTOBER 2025")
    add(s("c1"), s("c2"), S.kinetic, line="Friday. Three minutes to three.", highlight=("Friday.",), cut=False, source="[S2]")
    add(s("c2"), s("c3"), E.post_card, v=0, when="10 OCT 2025 · 14:57 UTC",
        lines=[(0.4, "“China is becoming very hostile.”"), (frac("c2", 0.55) - s("c2"), "A massive increase of tariffs is being calculated.")],
        source="[S2]")
    add(s("c3"), s("c3b"), E.big_number_v, v=2, value=27, prefix="$", suffix="M+", caption="ON PAPER · ONE TRACKER'S COUNT",
        count_for=1.0, source="[S5]")
    add(s("c3b"), s("c4"), E.explainer_v, v=2, name="THE SHORT, BY THEN",
        lines=[(0.3, "≈ 6,200 Bitcoin"), (frac("c3b", 0.6) - s("c3b"), "≈ 91,000 Ether")], source="[S5]")
    c = card(e("c4"))
    add(s("c4"), c, S.statement, line="The account doesn't close. It adds.")
    add(c, s("c5"), E.countdown_v, v=2, label="1 MIN", sub="10 OCTOBER 2025 · 20:49 UTC")
    add(s("c5"), s("c6"), E.explainer_v, v=3, name="GALAXY RESEARCH",
        lines=[(0.3, "20:49 UTC"), (frac("c5", 0.5) - s("c5"), "The Bitcoin short: finished building")], source="[S4]")
    c = card(e("c6"))
    add(s("c6"), c, E.statement_v, v=1, line="One minute later, the second post.")
    add(c, s("c7"), E.countdown_v, v=0, label="20:50", sub="UTC · 10 OCTOBER 2025")
    k = frac("c7", 0.62)
    add(s("c7"), k, E.post_card, v=1, when="20:50 UTC",
        lines=[(0.3, "From 1 November: a 100% tariff on China."), (2.2, "Over and above any tariff already in place.")],
        source="[S3]")
    IL(k, s("c8"), "c7_port_barrier", "in", kicker="1 NOVEMBER", line="100%. On top of what's already there.",
       source="[S3]", flick=fl(620, 60, 200, "flicker", 0.3, 14), **OUT)
    add(s("c8"), s("c9"), E.explainer_v, v=4, name="KEEP TWO THINGS APART",
        lines=[(0.3, "Recorded: the deposit, on-chain"), (frac("c8", 0.55) - s("c8"), "Counted: the one-minute gap, by one firm")],
        source="[S1][S4]")
    add(s("c9"), s("d1"), S.statement, line="The deposit is on-chain. The one-minute gap is one firm's count.")

    # ---------------- ACT 4: THE FALL ----------------
    IL(s("d1"), s("d2"), "d1_stairwell_down", "in", kicker="BITCOIN", line="The worst of it within thirty minutes.",
       source="[S4][S8]", warm=False, flick=fl(940, 520, 300, "flicker", 0.3, 15))
    add(s("d2"), s("d3"), S.dominoes, labels=["BORROWED", "PRICE FALLS", "LIQUIDATED", "COLLATERAL KEPT"])
    IL(s("d3"), s("d4"), "d3_stalled_conveyor", "left", kicker="21:18 UTC · BINANCE",
       line="Transfers between a user's own accounts slow down. 33 minutes.", source="[S8]", warm=False,
       flick=fl(1200, 104, 220, "flicker", 0.3, 16))
    IL(s("d4"), s("d5"), "d4_phone_sofa", "in", statement="Some users see a balance of zero.", warm=False,
       flick=fl(1500, 124, 260, "flicker", 0.28, 17))
    IL(s("d5"), s("d6"), "d2_shutters", "in", kicker="21:36 UTC", line="The second failure. The one the notice was about.",
       source="[S8]", warm=False, flick=fl(700, 120, 220, "flicker", 0.3, 18))
    add(s("d6"), s("d7"), E.depeg_compare, name="USDe", binance=0.65, elsewhere=1.00, source="[S4][S14]")
    IL(s("d7"), s("d8"), "d6_two_shelves", "in", kicker="WBETH · ON BINANCE", line="As low as $430.", source="[S4]",
       warm=False, flick=fl(1520, 444, 260, "slow", 0.45, 19))
    IL(s("d8"), s("d9"), "d8_robot_arm", "in", statement="On paper, almost empty. The machine sells them out.",
       warm=False, flick=fl(860, 404, 260, "flicker", 0.3, 20))
    IL(s("d9"), s("d9b"), "d9_drained_pool", "in", kicker="COSMOS · ATOM", line="Briefly, a price near zero.", source="[S8]",
       flick=fl(960, 708, 380, "slow", 0.4, 21), **OUT)
    IL(s("d9b"), s("d10"), "d9b_engine_room", "in", kicker="HYPERLIQUID · NOTHING WENT OFFLINE",
       line="But for the first time in two years, winners were closed to cover losers.", source="[S16]", warm=False,
       flick=fl(1080, 68, 260, "flicker", 0.3, 22))
    add(s("d10"), s("d11"), S.statement, line="Nothing was hacked. No key was stolen.")
    h = nxt_after(hits, e("d11"))
    add(s("d11"), s("d12"), E.statement_v, v=2, line="The exchange believed its own order book.")
    c = card(e("d12"))
    IL(s("d12"), c, "d12_floor_aftermath", "in", kicker="24 HOURS · COINGLASS", line="The largest such day on record.",
       source="[S6]", warm=False, flick=fl(1280, 120, 300, "flicker", 0.3, 23))
    add(c, s("d14"), E.explainer_v, v=5, name="IN 24 HOURS",
        lines=[(0.3, "More than $19 billion closed by force"), (s("d13") - c + 0.2, "About 1.6 million accounts")], source="[S6]")
    c = card(e("d14"))
    add(s("d14"), c, E.statement_v, v=3, line="Hours earlier, one account had been standing on the other side.")

    # ---------------- ACT 5: THE EXIT ----------------
    add(c, s("e1"), E.chapter_v, v=2, title="The exit", kicker="CHAPTER 2 · 10 OCTOBER 2025")
    IL(s("e1"), s("e2"), "e7_empty_chair", "in", statement="And the account from Thursday?", warm=False,
       flick=fl(900, 172, 260, "flicker", 0.3, 24))
    IL(s("e2"), s("e3"), "e2_counting_machine", "in", kicker="22:32 UTC · THAT NIGHT", line="It starts to withdraw.",
       source="[S1]", warm=False)
    c = card(e("e3"))
    IL(s("e3"), c, "e4_case_row", "left", kicker="ONE WITHDRAWAL", line="$9,999,999.", source="[S1]", warm=False,
       flick=fl(960, 48, 300, "flicker", 0.3, 25))
    add(c, s("e5"), E.withdraw_burst, source="[S1]")
    add(s("e5"), s("e6"), S.timeline, title="10 OCTOBER 2025 · UTC", source="[S1][S3]",
        points=[("20:50", "The post"), ("22:32", "First withdrawal"), ("22:34", "≈ $150M gone · 1 h 42 min after")])
    add(s("e6"), s("e7"), E.quote_v, v=3, quote="$150 million to $200 million.", who="ESTIMATED PROFIT · DEPENDS ON WHO COUNTED",
        source="[S5][S11]")
    c = card(e("e7"))
    add(s("e7"), c, S.statement, line="So who was it?")

    # ---------------- ACT 6: THE NAME ----------------
    add(c, s("f1"), E.chapter_v, v=3, title="The name", kicker="CHAPTER 3 · AN ALLEGATION")
    IL(s("f1"), s("f2"), "f1_pinboard", "in", kicker="11 OCTOBER · ON X · EYE", line="An alleged identity: Garrett Jin.",
       source="[S10]", warm=False, flick=fl(700, 172, 300, "flicker", 0.3, 26))
    IL(s("f2"), s("f3"), "f2_reply_typing", "in", kicker="GARRETT JIN · ON X", line="“The fund isn't mine. It's my clients'.”",
       source="[S9]", warm=False, ripple=RIP)
    add(s("f3"), s("f4"), E.quote_v, v=4, quote="A partial hedge.", who="GARRETT JIN · ON X · OCTOBER 2025", source="[S9]")
    IL(s("f4"), s("f5"), "f4_mask", "in", kicker="14 OCTOBER · EYE", line="“Probably just a frontman.” Anonymous sources.",
       source="[S10]", warm=False)
    IL(s("f5"), s("f6"), "f6_missing_link", "in", statement="Not proof. Other researchers doubted the link.", warm=False)
    add(s("f6"), s("f7"), E.quote_v, v=5, quote="No way to prove the insider story.",
        who="GALAXY RESEARCH · IN SUBSTANCE", source="[S4]")
    add(s("f7"), s("f8"), S.statement, line="A short before bad news is not, by itself, a crime.")
    c = card(e("f8"))
    IL(s("f8"), c, "f8_newspapers", "in", kicker="9 OCTOBER · CHINA · NEW EXPORT CONTROLS",
       line="The first post was public for almost six hours.", source="[S18][S2]",
       flick=fl(860, 48, 260, "flicker", 0.3, 27), **OUT)

    # ---------------- ACT 7: THE BILL ----------------
    add(c, s("g1"), E.chapter_v, v=4, title="The bill", kicker="CHAPTER 4 · BINANCE")
    IL(s("g1"), s("g1b"), "g1_teller_tray", "in", kicker="BINANCE PAID", line="More than $328 million to affected users.",
       source="[S8]", warm=False, flick=fl(940, 144, 260, "flicker", 0.3, 28))
    add(s("g1b"), s("g2"), E.chain_bars, title="BINANCE · AFTER THE CRASH",
        rows=[("PAID OUT", 328, "to users hit by the broken prices"), ("RELIEF", 300, "a programme"), ("LOANS", 100, "")],
        total_line="Announced in October 2025", source="[S8]")
    IL(s("g2"), s("g3"), "g2_night_repair", "in", kicker="THE FIX, MOVED FORWARD", line="From 14 October to 11 October.",
       source="[S7][S12]", warm=False, flick=fl(700, 236, 220, "flicker", 0.3, 29))
    IL(s("g3"), s("g4"), "g3_report_binder", "in", kicker="BINANCE'S OWN REPORT",
       line="About three quarters of liquidations came before the prices broke.", source="[S8]", warm=False,
       flick=fl(780, 60, 300, "flicker", 0.3, 30))
    c = card(e("g4"))
    add(s("g4"), c, S.dossier, stamp="AS OF THE DATE\nTHIS VIDEO WAS MADE", source="[S17]",
        lines=[(0.3, "RIVAL EXCHANGES: dispute it"), (frac("g4", 0.5) - s("g4"), "THE ARGUMENT: still open")])

    # ---------------- ACT 8: THE LETTER ----------------
    add(c, s("h1"), E.chapter_scan, v=0, title="The letter", kicker="CHAPTER 5 · CONGRESS")
    IL(s("h1"), s("h2"), "h1_sealed_letter", "in", kicker="29 SEPTEMBER 2026", line="Almost a year later.", source="[S11]",
       warm=False, flick=fl(1280, 120, 260, "flicker", 0.3, 31))
    IL(s("h2"), s("h3"), "h2_domed_building", "up", kicker="HOUSE OVERSIGHT COMMITTEE",
       line="Chairman James Comer writes to Hyperliquid's co-founder.", source="[S11]",
       flick=fl(960, 640, 420, "slow", 0.4, 32), **OUT)
    add(s("h3"), s("h3b"), E.statement_v, v=2, line="A large short. Before a tariff decision that was not yet public.")
    add(s("h3b"), s("h4"), E.quote_v, v=0, quote="Precisely timed to a nonpublic government decision.",
        who="REP. JAMES COMER · LETTER TO HYPERLIQUID · 29 SEPTEMBER 2026", source="[S11]")
    add(s("h4"), s("h5"), S.checklist, title="THE LETTER", source="[S11]",
        items=[(0.3, "Names no trader"), (frac("h4", 0.35) - s("h4"), "Accuses Hyperliquid of no wrongdoing"),
               (frac("h4", 0.68) - s("h4"), "Asks for records by 13 October")])
    h = nxt_after(hits, e("h5"))
    IL(s("h5"), s("h6"), "h5_empty_tray", "in", statement="As of the date this video was made: no public reply.", warm=False)
    IL(s("h6"), s("h7"), "h6_gavel_chair", "in", kicker="NOVEMBER 2026 ELECTIONS",
       line="The House passes to the Democrats. A new chairman in January.", source="[S15]", warm=False)
    c = card(e("h7"))
    add(s("h7"), c, S.statement, line="Whether anyone keeps asking, we don't know.")

    # ---------------- FINALE ----------------
    add(c, s("k1"), E.chapter_scan, v=1, title="The ledger", kicker="WHAT IS RECORDED")
    IL(s("k1"), s("k2"), "k1_paper_ledger", "in", statement="So here is what the ledger says.", warm=False, fi=0.6,
       flick=fl(680, 184, 260, "flicker", 0.3, 33))
    add(s("k2"), s("k5"), S.code_names, rows=[("+$80M", "IN · THURSDAY AFTERNOON"), ("−$150M", "OUT · FRIDAY NIGHT"),
                                              ("15 ×", "EACH ONE DOLLAR SHORT OF $10M")], source="[S1]",
        title="THE LEDGER · " + ADDR)
    IL(s("k5"), s("k6"), "k5_desk_dark", "in", kicker=ADDR, line="Still no name.", warm=False,
       flick=fl(560, 924, 260, "slow", 0.45, 34))
    add(s("k6"), s("k7"), S.statement, line="If that changes, we'll update the description below.")
    add(s("k7"), e("k7") + .6, S.statement, line="This was Siphon Files.", color=S.GREY)
    add(e("k7") + .6, total, S.end_card)

    check_unique(T)
    out = overlay_thomas(T, thomas_shots(tl))
    check_no_flash(out)
    return out, total


def check_unique(T):
    """Owner rule: no illustration twice; no card design twice (statement under Thomas excepted)."""
    names = [p["name"] for a, b, fn, p in T if fn is S.illus]
    dup = sorted({n for n in names if names.count(n) > 1})
    designs = [(fn.__name__, p.get("v")) for a, b, fn, p in T
               if fn not in (S.illus, S.statement, S.black) and fn is not E.statement_v]
    dd = sorted({d for d in designs if designs.count(d) > 1 and d[0] != "address_card"}, key=str)
    if dup or dd:
        raise SystemExit(f"REPEAT: illustrations {dup} designs {dd}")


def check_no_flash(T):
    bad = [(round(a, 2), round(b, 2)) for a, b, fn, p in T
           if b - a < 1.0 and fn is not S.black and fn is not blank and fn is not thomas]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad} - fix the cut before rendering")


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
