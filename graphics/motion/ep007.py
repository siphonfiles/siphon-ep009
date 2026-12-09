"""Episode 007 (forced sellers: who had to sell Bitcoin, 3-5 Dec 2026) visuals, cut to the sound timeline from
sound/ep007/ep007_mix.py. No Thomas on screen (owner, 5 Dec 2026): code graphics + illustrations + captured X posts.

Usage:
  python3 ep006.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E]
No card design is used twice (owner rule, 24 Nov 2026): see check_unique().
"""
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402
import scenes_ep006 as X  # noqa: E402
import scenes_ep007 as Z  # noqa: E402


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep007", "img")
XD = os.path.join(ROOT, "evidence", "ep007", "x")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
OUTSIDE = {"c6_tow_truck", "c9_armored_van", "f6_megaphone_floor", "g6_cliff_markers"}
# light sources per image (x, y in the 1920x1080 frame, radius, mode): every light flickers (owner rule)
LIGHTS = {
    "t6_hydraulic_press": (912, 576, 160, "slow"), "a1_server_warning": (528, 456, 200, "slow"),
    "a4_receipts_floor": (960, 60, 220, "flicker"), "b1_borrowed_ladder": (792, 96, 260, "flicker"),
    "b3_tripwire": (912, 432, 120, "flicker"), "b7_stairs_down": (912, 105, 160, "flicker"),
    "b10_wallet_grid": (1368, 408, 220, "slow"), "c12_mountain_coins": (456, 72, 200, "flicker"),
    "c1_boardroom_night": (984, 120, 200, "flicker"), "c5_hourglass": (576, 62, 220, "flicker"),
    "c6_tow_truck": (854, 374, 120, "slow"), "c9_armored_van": (912, 206, 120, "slow"),
    "d2_bank_queue": (480, 60, 160, "flicker"), "d5_conveyor": (576, 288, 260, "slow"),
    "e2_old_photo_box": (960, 216, 220, "flicker"), "f1_empty_stage": (624, 96, 280, "flicker"),
    "f6_megaphone_floor": (576, 96, 220, "flicker"), "e4_open_door_light": (390, 354, 260, "slow"),
    "g6_cliff_markers": (696, 250, 80, "slow"),
}
RIPPLE = set()
REJECTED = set()   # c15 dropped at generation (faces / neon shape), see illustrations/ep007/README.md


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
    if name == "g6_cliff_markers":
        q["fog"] = dict(floor=0.5, speed=25, haze=0.15, density=0.35)
    if name in RIPPLE:
        q["ripple"] = dict(thr=70, guard=16, amp=4.0, wl=520.0, speed=1.0, drift=0.0)
    q.update(p)
    return q


def _off(fn, off):
    def g(ctx, t, d, **p):
        return fn(ctx, t + off, d + off, **p)
    g.base = getattr(fn, "base", fn)
    g.__name__ = getattr(fn, "__name__", "scene")
    return g


def punch(T, inserts):
    """Lay illustration inserts over the timeline: the scene underneath pauses visually and resumes where it
    would have been (its own clock keeps running); slivers under 1 s become the illustration's tail/head."""
    out = []
    for a, b, fn, p in T:
        pieces = [(a, b)]
        for ia, ib, *_ in inserts:
            nxt = []
            for pa, pb in pieces:
                if ib <= pa or ia >= pb:
                    nxt.append((pa, pb))
                    continue
                if pa < ia:
                    nxt.append((pa, ia))
                if ib < pb:
                    nxt.append((ib, pb))
            pieces = nxt
        for pa, pb in pieces:
            if pb - pa < 1.0 and (pa, pb) != (a, b):
                continue
            out.append((pa, pb, fn if pa == a else _off(fn, pa - a), p))
    for ia, ib, name, p in inserts:
        if p.pop("_clip", False):
            out.append((ia, ib, X.clip3d, p))
        else:
            out.append((ia, ib, S.illus, p))
    out.sort(key=lambda x: x[0])
    # close any gap a dropped sliver left by stretching the neighbour before it
    fixed = []
    for i, (a, b, fn, p) in enumerate(out):
        if i + 1 < len(out) and out[i + 1][0] - b > 0.02 and out[i + 1][0] - b < 1.0:
            b = out[i + 1][0]
        fixed.append((a, b, fn, p))
    return fixed


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop."""


def nxt_after(lst, after):
    return min(x for x in lst if x >= after - 0.05)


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

    def post(a, b, img, **p):
        add(a, b, X.x_post, img=os.path.join(XD, img), **p)

    INS = []

    def IL(a, b, name, move="in", fallback=None, **p):
        if _have(name):
            T.append((a, b, S.illus, il_params(name, move, **p)))
        else:
            add(a, b, S.statement, line=fallback or p.get("statement") or p.get("line") or " ", color=S.GREY)

    def ins(a, b, name, move="in", **p):
        if _have(name) and b - a >= 1.5:
            INS.append((a, b, name, il_params(name, move, **p)))

    # ---------------- TEASER ----------------
    IL(0.0, s("t2"), "t1_clock_night_desk", "in", fi=0.6, kicker="FRIDAY 4 DECEMBER 2026 · NIGHT",
       line="Bitcoin near $47,500.", source="[S1]")
    c = card(e("t2"))
    add(s("t2"), c, X.price_drop, start=47500, low=41700, minutes=35, label="FRIDAY 4 DECEMBER · NIGHT",
        source="[S1]")
    add(c, s("t3"), E.big_number_v, v=0, value=35, prefix="", suffix=" MIN", caption="$47,500 → UNDER $42,000",
        count_for=0.8, source="[S1]")
    IL(s("t3"), s("t4"), "t3_dominoes_falling", "left", statement="Closed. Not by the people who made the bets.")
    add(s("t4"), s("t5"), S.statement, line="Almost nobody chose to sell.")
    add(s("t5"), s("t6"), E.statement_v, v=0, line="They were forced.", color=S.AMBER)
    IL(s("t6"), s("t7"), "t6_hydraulic_press", "in", statement="Loans. Funds. Machines.")
    h = nxt_after(hits, e("t7"))
    add(s("t7"), h, E.statement_v, v=1, line="Who was forced to sell Bitcoin?")
    c = card(h)
    add(h, c, S.black)
    add(c, s("i3"), S.title_card, title="FORCED")
    c = card(e("i3"))
    add(s("i3"), c, E.explainer_v, v=0, name="AS OF 5 DECEMBER 2026",
        lines=[(0.4, "Every claim is sourced."), (1.2, "Sources in the description.")])

    # ---------------- ACT 1: THE SPARK ----------------
    add(c, s("a1"), E.chapter_v, v=0, title="The spark", kicker="CHAPTER 1 · 2–3 DECEMBER")
    add(s("a1"), s("a2"), E.quote_v, v=0,
        quote="…discoveries that impact the security of some cryptography currently in use.",
        who="NSA · CISA · ONCD · 2 DECEMBER 2026", source="[S16]")
    add(s("a2"), s("a3"), S.statement, line="Fear makes people want to sell.", color=S.GREY)
    add(s("a3"), s("a4"), E.statement_v, v=2, line="Something else makes them have to.", color=S.AMBER)
    add(s("a4"), s("a6"), X.drawdowns, title="REALISED LOSSES IN ONE DAY · GLASSNODE", source="[S2]",
        rows=[("JUNE 2022", 32, "$3.2B", False), ("3 DEC 2026", 40, "≈ $4B", True)])
    c = card(e("a6"))
    add(s("a6"), c, S.question, q="So who was selling?")

    # ---------------- ACT 2: THE MACHINES ----------------
    add(c, s("b1"), E.chapter_v, v=1, title="The machines", kicker="CHAPTER 2 · LEVERAGE")
    add(s("b1"), s("b4"), Z.leverage_bar, cross_at=s("b3") - s("b1") + 5.0)
    add(s("b4"), s("b6"), S.dominoes, labels=["A LINE", "A SALE", "A LOWER PRICE"])
    add(s("b6"), s("b7"), E.clock_card, time_s="00:05:00", label="≈ $1 BILLION LIQUIDATED",
        sub="FRIDAY AFTERNOON · BITCOIN THROUGH $50,000", source="[S3]")
    c = card(e("b8"))
    add(s("b7"), c, Z.cascade, start=47000, low=42000, total=2.36e9, people=448_000,
        label="ONE HOUR · FRIDAY NIGHT", source="[S3]")
    add(c, s("b9"), E.big_number_v, v=1, value=2.36, prefix="$", suffix="B", caption="LIQUIDATED IN ONE HOUR",
        count_for=0.8, decimals=2, source="[S3]")
    add(s("b9"), s("b10"), E.address_card, addr="BTCUSDT · LONG", label="BINANCE · LARGEST SINGLE LIQUIDATION",
        note="$52.4M · CLOSED AT $43,162.69", source="[S3]")
    add(s("b10"), s("b11"), E.big_number_v, v=2, value=53663, prefix="", suffix="", caption="HYPERLIQUID WALLETS LIQUIDATED",
        count_for=1.0, source="[S4]")
    add(s("b11"), s("b12"), S.checklist, title="TWO DAYS · 3–4 DECEMBER", source="[S4]",
        items=[(0.3, "More than $7 billion"), (1.6, "More than 800,000 positions")])
    c = card(e("b12"))
    add(s("b12"), c, E.statement_v, v=0, line="Each one was a line being crossed.")

    # ---------------- ACT 3: THE LOANS ----------------
    add(c, s("c1"), E.chapter_v, v=2, title="The loans", kicker="CHAPTER 3 · COMPANIES AND LENDERS")
    add(s("c1"), s("c2"), S.statement, line="The slower sellers: companies. And their lenders.", color=S.GREY)
    add(s("c2"), s("c3"), E.chain_bars, title="TRUMP MEDIA · LOANS AGAINST ITS BITCOIN · LATE NOVEMBER",
        total_line="$450M", source="[S5]", rows=[("COINBASE", 250, ""), ("BLOCKCHAIN.COM", 200, "")])
    add(s("c3"), s("c4"), E.statement_v, v=1, line="Bitcoin was near $60,000.")
    c = card(e("c5"))
    add(s("c4"), c, Z.loan_gauge, rise_at=0.6, call_at=s("c5") - s("c4") + 2.0, source="[S5]")
    add(c, s("c6"), E.countdown_v, v=0, label="12 HOURS", sub="TO BRING THE RATIO BACK TO 74% · SEC FILING")
    add(s("c6"), s("c7"), S.statement, line="At 87%, the lender can sell the Bitcoin.", color=S.RED)
    add(s("c7"), e("c8") + 0.4, S.dossier, stamp="MARGIN CALL\n$25 MILLION", source="[S6]",
        lines=[(0.3, "REUTERS · 4 DECEMBER"), (1.4, "Citing one source"), (frac("c7", 0.8) - s("c7"), "Paid")])
    add(e("c8") + 0.4, s("c10"), E.ledger_rows, title="ON-CHAIN · WALLETS LINKED TO TRUMP MEDIA", source="[S7]",
        rows=[("4 DEC", "MOVED", "575.5 BTC", "out"), ("4 DEC", "TO BINANCE", "150 BTC", "in")])
    add(s("c10"), s("c12"), E.statement_v, v=2, line="Moving coins is not selling them. The loan was five days old.")
    add(s("c12"), s("c13"), E.status_board, title="STRATEGY · AS OF 5 DECEMBER 2026", source="[S8]",
        rows=[("HOLDS", "852,500 BTC"), ("PAID", "≈ $64 billion")])
    add(s("c13"), s("c14"), S.kinetic, line="More than $25 billion down. On paper.", cut=False,
        highlight=("$25",), source="[S8]")
    add(s("c14"), s("c15"), S.explainer, name="Sold in 2026", source="[S8]",
        lines=[(0.4, "≈ $430 million of Bitcoin"), (frac("c14", 0.55) - s("c14"), "for dividends and buybacks")])
    add(s("c15"), s("c16"), S.timeline, title="METAPLANET · TOKYO · 4 DECEMBER", source="[S9]",
        points=[("1", "May sell ≈ 15%, in stages"), ("2", "100,000-coin goal dropped")])
    c = card(e("c16"))
    add(s("c16"), c, E.quote_v, v=1, quote="Margin calls are going out across the industry.",
        who="MAPLE FINANCE · TO COINDESK · IN SUBSTANCE", source="[S10]")

    # ---------------- ACT 4: THE FUNDS ----------------
    add(c, s("d1"), E.chapter_v, v=3, title="The funds", kicker="CHAPTER 4 · SPOT BITCOIN ETFS")
    add(s("d1"), s("d3"), S.flow_map, left="INVESTORS", mid="THE FUND", right="SELLS BITCOIN",
        lines=[(0.4, "A client asks for the money back"), (2.0, "The fund sells to pay")])
    add(s("d3"), s("d5"), Z.etf_bars, rows=[("THU 3 DEC", 715.6, False), ("FRI 4 DEC", 535.7, True)], source="[S11]")
    add(s("d5"), s("d6"), E.coin_stack, total=8057, addrs="BTC · BlackRock → Coinbase Prime · ≈ $418M", source="[S12]")
    add(s("d6"), s("d7"), S.statement, line="A transfer alone doesn't prove a sale.", color=S.GREY)
    c = card(e("d7"))
    add(s("d7"), c, X.price_floor, label="$60,000", sub="STANDARD CHARTERED · YEAR-END TARGET · WAS $100,000",
        source="[S13]")

    # ---------------- ACT 5: ONE WALLET ----------------
    add(c, s("e1"), E.chapter_v, v=4, title="One wallet", kicker="CHAPTER 5 · NO LENDER, NO CLIENTS")
    IL(s("e1"), s("e2"), "e2_old_photo_box", "in", statement="Just a price on a screen.")
    b0 = s("e2")
    add(b0, s("e5"), Z.wallet_arc, source="[S12]", steps=[
        (0.3, "2022 · BOUGHT", "502 BTC @ ≈ $15,404", S.AMBER, 0.05, 0.12),
        (s("e3") - b0, "AT THE TOP · ON PAPER", "+≈ $55M", S.AMBER, 0.55, 0.9),
        (s("e4") - b0, "4 DEC 2026 · ≈ $40,000", "ALL SENT TO BINANCE", S.RED, 0.95, 0.35)])
    IL(s("e5"), s("e6"), "e4_open_door_light", "in", statement="It bought one bottom. And let go near the next.")
    c = card(e("e6"))
    add(s("e6"), c, S.statement, line="Except the people who tell everyone else what to do.")

    # ---------------- ACT 6: THE VOICES ----------------
    add(c, s("f1"), E.chapter_scan, v=0, title="The voices", kicker="CHAPTER 6 · ON X")
    IL(s("f1"), s("f2"), "f6_megaphone_floor", "in", statement="For months: hold.")
    post(s("f2"), s("f3"), "01_woo_bottom_90pct_2100120751575843170.png", kicker="WILLY WOO · ON X · 16 SEPTEMBER",
         source="[S15]")
    post(s("f3"), s("f4"), "02_vanderchijs_woo_sold_80pct_2129056748950741266.png", kicker="MARC VAN DER CHIJS · ON X",
         source="[S15]")
    add(s("f4"), s("f5"), E.statement_v, v=0, line="As of this video: not confirmed by Woo.", color=S.GREY)
    post(s("f5"), s("f7"), "03_kiyoungju_apology_2128956280018546798.png", kicker="KI YOUNG JU · CRYPTOQUANT · ON X",
         source="[S15]", mark=(0.22, 0.42))
    post(s("f7"), s("f8"), "04_britishhodl_moved_to_etfs_2127721748258844821.png", kicker="BRITISH HODL · 1 DECEMBER",
         source="[S15]")
    post(s("f8"), s("f9"), "05_britishhodl_sold_0pct_2128393407772975386.png", kicker="3 DECEMBER · MORNING",
         source="[S15]", mark=(0.18, 0.3))
    post(s("f9"), s("f10"), "06_britishhodl_sold_my_bitcoin_title_2128563845878972459.png", side="left",
         caption="The title of his video.", source="[S15]")
    add(s("f10"), s("f11"), S.code_names, title="WHAT HIS POSTS SAY", source="[S15]",
        rows=[("FROM", "HIS OWN WALLETS"), ("TO", "IBIT · FBTC"), ("SOLD", "≈ 0%")])
    post(s("f11"), s("f12"), "07_kralow_divorced_2128947011970089217.png", kicker="THOMAS KRALOW · ON X · 4 DECEMBER",
         source="[S15]")
    add(s("f12"), s("f13"), E.statement_v, v=2, line="A viral clip: a $6.6 million position, liquidated. 300,000+ views.")
    add(s("f13"), s("f14"), E.statement_v, v=1, line="Demo account? His own platform? Not shown, either way.", color=S.GREY)
    c = card(e("f14"))
    post(s("f14"), c, "08_neuner_shorts_closed_2129229955477201080.png", kicker="RAN NEUNER · CRYPTO BANTER · ON X",
         source="[S15]")

    # ---------------- FINALE ----------------
    add(c, s("g1"), E.countdown_v, v=1, label="WHO SOLD?", sub="AS OF 5 DECEMBER 2026")
    add(s("g1"), s("g3"), X.record_board, title="FORCED TO SELL · 3–5 DECEMBER", source="[S2–S11]",
        rows=[(0.6, "MACHINES", "Lines crossed", S.RED),
              (frac("g2", 0.25) - s("g1"), "LENDERS", "A 12-hour clock", S.RED),
              (frac("g2", 0.55) - s("g1"), "FUNDS", "Clients paid back", S.INK),
              (frac("g2", 0.8) - s("g1"), "RECENT BUYERS", "A record loss", S.INK)])
    add(s("g3"), s("g4"), E.explainer_v, v=1, name="THE VOICES", source="[S15]",
        lines=[(0.9, "One apologised"), (2.0, "One was misread"), (3.2, "One had bet on the fall")])
    add(s("g4"), s("g6"), Z.split_verdict, at=s("g5") - s("g4"),
        left=("CRYPTOQUANT · LARGEST WALLETS", "+121,117 BTC", "LATE SEPT → LATE NOV"),
        right=("OTHER ON-CHAIN DATA", "SELLING", "SOME LARGE HOLDERS"), source="[S14]")
    IL(s("g6"), s("g7"), "g6_cliff_markers", "down", statement="Every price below this one has its own lines.")
    IL(s("g7"), s("g8"), "b7_stairs_down", "down", statement="Thirty-five minutes. Almost nobody chose to sell.")
    add(s("g8"), s("g9"), E.statement_v, v=1, line="Who will be forced next?", color=S.AMBER)
    add(s("g9"), e("g9") + .8, S.statement, line="This is Siphon Files.", color=S.GREY)
    add(e("g9") + .8, total, S.end_card)

    # ---------------- inserts ----------------
    ins(s("a1"), frac("a1", 0.45), "a1_server_warning", "in", kicker="2 DECEMBER 2026 · A WARNING", source="[S16]")
    ins(s("a5"), frac("a5", 0.45), "a4_receipts_floor", "in", kicker="COINS BOUGHT IN THE LAST TWO YEARS", source="[S2]")
    ins(frac("b3", 0.0), frac("b3", 0.35), "b3_tripwire", "in")
    ins(s("b5"), e("b5"), "b5_rope_cut", "in", statement="Toward the next line.")
    ins(s("b10"), frac("b10", 0.5), "b10_wallet_grid", "in", kicker="HYPERLIQUID", source="[S4]")
    ins(s("c1"), e("c1"), "c1_boardroom_night", "in")
    ins(s("c2"), frac("c2", 0.4), "c2_vault_chain", "in", kicker="LATE NOVEMBER · TRUMP MEDIA", source="[S5]")
    ins(s("c6"), e("c6"), "c6_tow_truck", "in")
    ins(s("c9"), frac("c9", 0.5), "c9_armored_van", "in", kicker="4 DECEMBER · ON THE BLOCKCHAIN", source="[S7]")
    ins(s("c12"), frac("c12", 0.55), "c12_mountain_coins", "up", kicker="STRATEGY · MICHAEL SAYLOR'S COMPANY", source="[S8]")
    ins(s("c5"), frac("c5", 0.35), "c5_hourglass", "in", kicker="THE FILING · IF A MARGIN CALL COMES", source="[S5]")
    ins(s("d2"), e("d2"), "d2_bank_queue", "in", statement="Clients want their money back.")
    ins(s("d5"), frac("d5", 0.45), "d5_conveyor", "in", kicker="4 DECEMBER · ON-CHAIN", source="[S12]")
    ins(s("g4"), frac("g4", 0.4), "g4_buyer_silhouette", "in", statement="Someone was buying.")
    T[:] = punch(T, INS)
    T.sort(key=lambda x: x[0])
    check_unique(T)
    check_no_flash(T)
    return T, total



def check_unique(T):
    seen, T0 = set(), []
    for a, b, fn, p in T:
        if id(p) not in seen:
            seen.add(id(p))
            T0.append((a, b, getattr(fn, "base", fn), p))
    designs = [(fn.__name__, p.get("v")) for a, b, fn, p in T0 if True
               and fn not in (S.statement, S.black, E.statement_v, X.x_post, blank, S.illus, X.clip3d)]
    names = [p["name"] for a, b, fn, p in T0 if fn is S.illus]
    dn = sorted({n for n in names if names.count(n) > 1})
    dd = sorted({d for d in designs if designs.count(d) > 1}, key=str)
    imgs = [p["img"] for a, b, fn, p in T0 if fn is X.x_post]
    di = sorted({i for i in imgs if imgs.count(i) > 1})
    if dd or di or dn:
        raise SystemExit(f"REPEAT: designs {dd} posts {di} illustrations {dn}")


def check_no_flash(T):
    bad = [(round(a, 2), round(b, 2), fn.__name__) for a, b, fn, p in T
           if b - a < 1.0 and fn is not S.black and fn is not blank]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad} - fix the cut before rendering")
    T2 = sorted(T, key=lambda x: x[0])
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T2, T2[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {f1.__name__} {a1:.2f}-{b1:.2f} and {f2.__name__} {a2:.2f}")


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
