"""Episode 009 (Uncle Nearest, alleged $250M fraud) visuals, cut to the sound timeline from sound/ep009/ep009_mix.py.
No Thomas on screen. Dark illustrated documentary: Z-Image illustrations with 2.5D parallax + code graphics + 3D.

Usage:
  python3 ep009.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
Guards (stop the render): no design used twice (check_unique), no scene under 1 s (check_no_flash),
no scene over 5 s (check_max_scene; owner rule 9 Dec 2026). Long beats are cut into <=5 s shots by split5():
every later shot of the same beat is a 'second camera' (a slight punch-in that alternates).
"""
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402
import scenes_ep006 as X  # noqa: E402
import scenes_ep009 as N  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep009", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0
OUTSIDE = {"x04_old_hills_distillery", "x14_silos_dusk", "x20_vineyard_barn", "x24_border_trucks",
           "x30_padlocked_gate", "x34_courthouse_columns_night", "t4_airport_gate", "t6_georgia_house_night", "a9_billion_tower", "d2_farmland_bank", "d6_truck_yard_empty",
           "g1_courthouse_tn", "g9_manhattan_court", "k7_old_farm_field"}
# light sources per image (x, y in the 1920x1080 frame, radius, mode): every light flickers (owner rule)
LIGHTS = {  # image pixels (2048x1152): the lamp / the brightest light pool of each still
    "a4_archive_boxes": (904, 778, 260, "flicker"), "b1_late_office": (563, 240, 200, "flicker"),
    "d9_red_stamp_desk": (586, 40, 260, "flicker"), "c8_two_stacks": (1068, 581, 240, "flicker"),
    "e4_ghost_company_door": (875, 260, 200, "slow"), "f4_bank_vault_door": (1001, 161, 220, "slow"),
    "g1_courthouse_tn": (1321, 537, 160, "slow"), "g9_manhattan_court": (1036, 381, 200, "slow"),
    "t6_georgia_house_night": (912, 682, 160, "slow"), "k6_barrels_aging": (166, 62, 240, "flicker"),
    "t7_empty_witness_chair": (909, 414, 260, "flicker"), "a8_bar_glow": (1126, 190, 220, "flicker"),
    "d4_empty_rack": (818, 227, 240, "flicker"), "h2_still_room_modern": (592, 722, 220, "slow"),
    "c2_rickhouse_rows": (1007, 233, 240, "slow"), "t4_airport_gate": (1016, 135, 220, "slow"),
    # set2 alternates (10 Dec 2026)
    "x01_sealed_barrel_dust": (900, 530, 260, "slow"), "x04_old_hills_distillery": (1230, 760, 120, "slow"),
    "x05_distillery_brick_wall": (820, 150, 200, "flicker"), "x07_chalk_arrow": (450, 40, 220, "flicker"),
    "x08_barrel_pyramid": (1025, 90, 160, "flicker"), "x09_finance_office": (1065, 195, 180, "flicker"),
    "x13_red_ink_ledger": (1190, 40, 200, "flicker"), "x14_silos_dusk": (1105, 740, 140, "slow"),
    "x15_vault_door": (880, 370, 140, "flicker"), "x18_loading_dock": (900, 60, 220, "slow"),
    "x19_sealed_envelope": (880, 30, 200, "flicker"), "x20_vineyard_barn": (1475, 430, 160, "slow"),
    "x21_letters_table": (900, 57, 240, "flicker"), "x22_empty_suite": (1005, 713, 80, "slow"),
    "x24_border_trucks": (1515, 795, 140, "slow"), "x25_new_checkbook": (1270, 20, 240, "flicker"),
    "x26_cash_stacks": (985, 40, 240, "flicker"), "x27_lender_desk": (1065, 40, 240, "flicker"),
    "x28_legal_stack": (960, 40, 140, "slow"), "x29_press_mics": (530, 60, 200, "slow"),
    "x31_signature_line": (840, 150, 220, "flicker"), "x33_box_on_desk": (1310, 80, 220, "flicker"),
    "x34_courthouse_columns_night": (1150, 470, 100, "slow"), "x38_bottling_line": (1065, 700, 200, "slow"),
    "x39_three_ledgers": (1150, 165, 200, "flicker"),
    "x02_three_objects_table": (1230, 30, 220, "flicker"), "x06_office_night_calendar": (533, 615, 120, "flicker"),
    "x11_pawn_counter": (1190, 265, 200, "flicker"), "x16_rack_tags": (780, 480, 160, "slow"),
    "x17_clipboard_racks": (655, 520, 120, "slow"), "x36_empty_boardroom": (820, 170, 200, "flicker"),
    "x37_laptop_glow": (550, 560, 260, "slow"), "x41_kitchen_statements": (880, 160, 220, "flicker"),
    "x43_law_office_door": (575, 385, 260, "slow"),
}
FOG = {"k7_old_farm_field": dict(floor=0.45, speed=25, haze=0.15, density=0.35),
       "t6_georgia_house_night": dict(floor=0.5, speed=22, haze=0.12, density=0.3)}


def _have(name):
    return all(os.path.exists(os.path.join(_IMG, f)) for f in (f"{name}.jpg", f"{name}_depth.png"))


def il_params(name, move="in", **p):
    q = dict(name=name, move=move, warm=True)
    if name in OUTSIDE:
        q["motes"] = False
    if name in LIGHTS:
        x, y, r, mode = LIGHTS[name]
        q["flick"] = dict(lights=[dict(x=x, y=y, r=r, thr=0.55, amb=0.5)], mode=mode,
                          depth=0.3 if mode == "flicker" else 0.45, seed=sum(map(ord, name)) % 97)
    if name in FOG:
        q["fog"] = FOG[name]
    q.update(p)
    return q


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop."""


def _off(fn, off, z=1.0, cx=0.5, cy=0.5):
    """The same beat, later: continue the scene's own clock from `off`, seen through a second camera (zoom z)."""
    def g(ctx, t, d, **p):
        if z != 1.0:
            px, py = engine.W * cx, engine.H * cy
            ctx.translate(px, py)
            ctx.scale(z, z)
            ctx.translate(-px, -py)
        return fn(ctx, t + off, d + off, **p)
    g.base = getattr(fn, "base", fn)
    g.__name__ = getattr(fn, "__name__", "scene")
    return g


# Owner rule (10 Dec 2026): a shot lasts at most 5 s AND the next shot must be a graphically different picture,
# never the same scene again with a zoom. Every beat longer than 5 s gets its own new illustration(s), in order:
# (scene the beat must be, [(image, camera move, kicker, statement), ...]).
ALTS = [
    ("barrel_card", [("x01_sealed_barrel_dust", "in", "PER PROSECUTORS", None)]),
    ("episode_map", [("x02_three_objects_table", "right", "IN THE NEXT FEW MINUTES", None)]),
    ("illus", [("x03_city_window_dusk", "left", "JUNE 2016 · SINGAPORE", None)]),
    ("illus", [("x04_old_hills_distillery", "right", "THE STORY, AS TOLD", None)]),
    ("explainer_v", [("x05_distillery_brick_wall", "in", "2016", "Honoured as its first master distiller.")]),
    ("explainer_v", [("x06_office_night_calendar", "in", "THE THIRD QUARTER", "No clear plan.")]),
    ("count_up", [("x07_chalk_arrow", "up", "THE GOAL · PER PROSECUTORS", "A 100% increase.")]),
    ("doubling_stairs", [("x08_barrel_pyramid", "up", None, "Doubling, every single year.")]),
    ("dossier", [("x09_finance_office", "in", "THE FINANCE CHIEF", "Told them it was wrong.")]),
    ("streak_dots", [("x10_stamp_ledger", "in", "PER PROSECUTORS", None)]),
    ("loan_loop", [("x11_pawn_counter", "left", None, "A loan, not a sale.")]),
    ("ledger_compare", [("x12_two_ledgers", "in", "2023 · TOLD TO INVESTORS", "About $77 million.")]),
    ("ledger_compare", [("x13_red_ink_ledger", "in", "2024 · PER THE INDICTMENT", "$35M in sales. Investors told $81M+.")]),
    ("illus", [("x14_silos_dusk", "right", None, "Owned by its own borrowers.")]),
    ("credit_line", [("x15_vault_door", "in", "END OF 2023", "Credit line: more than $100M.")]),
    ("illus", [("x16_rack_tags", "left", None, "Lent against barrels.")]),
    (("rack_outline", "clip3d"), [("x17_clipboard_racks", "in", "PER THE INDICTMENT", "Only a fraction were ever bought.")]),
    ("quote_v", [("x18_loading_dock", "right", None, "The distributor never came close.")]),
    ("illus", [("x19_sealed_envelope", "in", "END OF 2023 · TO THE LENDER", None)]),
    ("illus", [("x20_vineyard_barn", "right", None, "A new cognac business.")]),
    ("paper_note", [("x21_letters_table", "in", "PER PROSECUTORS", "The Weavers' personal debts.")]),
    ("silhouettes", [("x22_empty_suite", "in", None, "A company that did not exist.")]),
    ("clock_card", [("x23_study_armchair", "left", "A WEALTHY INVESTOR", "Asked for $20 million.")]),
    ("illus", [("x24_border_trucks", "right", None, "It has to move fast.")]),
    ("money_flow", [("x25_new_checkbook", "in", "A NEW ACCOUNT", "The head of finance, cut off.")]),
    ("money_flow", [("x26_cash_stacks", "in", None, "$7.5 million."),
                    ("x27_lender_desk", "left", "SHOWN TO THE LENDER", None)]),
    ("illus", [("x28_legal_stack", "in", None, "Three loans. About $108 million.")]),
    ("explainer_v", [("x29_press_mics", "in", "SHE SAYS PUBLICLY", "$20 million of barrels.")]),
    ("explainer_v", [("x30_padlocked_gate", "in", "A RECEIVER", "To protect the people owed money.")]),
    ("code_names", [("x31_signature_line", "in", "WHAT THE WEAVERS SAY", "Hidden bills. A forged signature.")]),
    ("stamp_timeline", [("x32_judge_bench", "in", None, "He agrees to cooperate.")]),
    ("statement_v", [("x33_box_on_desk", "left", None, None)]),
    ("counts_board", [("x34_courthouse_columns_night", "up", "MANHATTAN FEDERAL COURT", "Six counts each.")]),
    ("record_board", [("x35_archive_boxes", "right", "THE SEC CASE", "A second case."),
                      ("x36_empty_boardroom", "in", None, "Money back. Bans on running companies.")]),
    ("illus", [("x37_laptop_glow", "in", "ONLINE", "One claim, over and over.")]),
    ("fact_split", [("x38_bottling_line", "right", None, "Common in whiskey. And legal.")]),
    ("timeline", [("x39_three_ledgers", "in", None, "Sold. Borrowed. Told.")]),
    ("chain_bars", [("x40_long_empty_aisle", "in", None, "From investors and lenders.")]),
    ("count_up", [("x41_kitchen_statements", "in", "PER THE SEC", "Many small, everyday investors.")]),
    ("statement_v", [("x42_torn_certificate", "in", None, None)]),
    ("statement_v", [("x43_law_office_door", "in", "AS OF 9 DECEMBER 2026", None)]),
]


def _alt(name, move, kicker, statement):
    kw = {k: v for k, v in (("kicker", kicker), ("statement", statement)) if v}
    if _have(name):
        return S.illus, il_params(name, move, **kw)
    return S.statement, dict(line=statement or kicker or " ", color=S.GREY)   # local check before the images exist


def split5(T):
    """Cut every beat longer than MAX_SHOT into <=5 s shots; every shot after the first is a NEW picture (ALTS)."""
    out, i = [], 0
    for a, b, fn, p in T:
        d = b - a
        if d <= MAX_SHOT + 1e-6:
            out.append((a, b, fn, p))
            continue
        k = math.ceil(d / (MAX_SHOT - 0.2))
        want, alts = ALTS[i] if i < len(ALTS) else (None, [])
        name = getattr(fn, "__name__", "?")
        if name not in ((want,) if isinstance(want, str) else want) or len(alts) != k - 1:
            raise SystemExit(f"ALTS out of step at beat {i} ({name} {a:.1f}-{b:.1f}, {k} shots): {want} {len(alts)}")
        i += 1
        step = d / k
        out.append((a, a + step, fn, p))
        for j, spec in enumerate(alts, 1):
            g, q = _alt(*spec)
            out.append((a + j * step, a + (j + 1) * step, g, q))
    if i != len(ALTS):
        raise SystemExit(f"ALTS has {len(ALTS)} entries but only {i} long beats")
    return out


def build(tl):
    ev = tl["events"]
    v = {e["id"]: (e["t"], e["t"] + e["dur"]) for e in ev if e["kind"] == "voice"}
    total = tl["total"]
    T = []

    def add(a, b, fn, **p):
        if b - a > 0.02:
            T.append((a, b, fn, p))

    s = lambda k: v[k][0]
    e = lambda k: v[k][1]
    frac = lambda k, f: v[k][0] + f * (v[k][1] - v[k][0])

    def IL(a, b, name, move="in", **p):
        if _have(name):
            T.append((a, b, S.illus, il_params(name, move, **p)))
        else:
            add(a, b, S.statement, line=p.get("statement") or p.get("line") or p.get("kicker") or " ", color=S.GREY)

    def CLIP(a, b, name, **p):
        if X.have_clip(name):
            add(a, b, X.clip3d, name=name, **p)
            return True
        return False

    # ---------------- TEASER ----------------
    if not CLIP(0.0, s("t2"), "barrel_spot", kicker="53 GALLONS · ONE BARREL"):
        IL(0.0, s("t2"), "t1_single_barrel", "in", fi=0.6, kicker="53 GALLONS · ONE BARREL")
    add(s("t2"), s("t4"), N.barrel_card, label="SOLD", after="NEVER SOLD", after_at=s("t3") - s("t2") + 1.2,
        caption="Prosecutors say.", source="[S1]")
    IL(s("t4"), s("t5"), "t4_airport_gate", "in", kicker="FRIDAY · 4 DECEMBER 2026", line="Dallas Fort Worth airport.",
       source="[S2]")
    add(s("t5"), frac("t5", 0.55), N.count_up, value=1.1, prefix="$", suffix="B", caption="ONCE VALUED AT · FORBES, 2024",
        count_for=0.9)
    add(frac("t5", 0.55), s("t6"), E.statement_v, v=1, line="The founder is arrested.", color=S.AMBER)
    IL(s("t6"), s("t7"), "t6_georgia_house_night", "in", kicker="THAT EVENING · GEORGIA", line="Her husband too.",
       source="[S2]")
    add(s("t7"), frac("t7", 0.5), E.statement_v, v=3, line="The man they blamed for everything?")
    IL(frac("t7", 0.5), s("t8"), "t7_empty_witness_chair", "in", statement="Now working with the government.")
    add(s("t8"), frac("t8", 0.52), S.statement, line="This is the story of Uncle Nearest.")
    add(frac("t8", 0.52), e("t8") + 0.6, E.statement_v, v=2, line="And of the barrels that only existed in the books.",
        color=S.AMBER)
    t_title = e("t8") + 0.6 + 0.4
    add(e("t8") + 0.6, t_title, blank)
    add(t_title, s("m1"), S.title_card, title="THE BARRELS")

    # ---------------- MAP + STATUS ----------------
    m0 = s("m1")
    add(m0, e("m1") + 0.4, N.episode_map,
        rows=[("DOUBLED", "HOW THE NUMBERS WERE MADE TO DOUBLE"), ("BORROWED", "HOW A BARREL BECAME A LOAN"),
              ("MOVED", "WHERE $20 MILLION WENT")],
        ticks=[frac("m1", 0.32) - m0, frac("m1", 0.62) - m0, frac("m1", 0.88) - m0])
    add(e("m1") + 0.4, s("i2"), E.explainer_v, v=0, name="AS OF 9 DECEMBER 2026",
        lines=[(0.4, "Every claim is sourced."), (1.5, "Sources in the description.")])
    add(s("i2"), e("i2") + 0.2, E.statement_v, v=1, line="Charged, not convicted. Presumed innocent.", color=S.AMBER)
    add(e("i2") + 0.2, s("a1"), E.chapter_v, v=0, title="The story", kicker="CHAPTER 1 · 2016")

    # ---------------- ACT 1: THE STORY ----------------
    IL(s("a1"), s("a2"), "a1_newspaper_singapore", "in", kicker="JUNE 2016 · SINGAPORE",
       line="The New York Times, front page.", source="[S5]")
    add(s("a2"), s("a3"), S.kinetic, line="A name she had never heard: Nearest Green.", highlight=("Nearest", "Green."),
        source="[S5]")
    IL(s("a3"), s("a4"), "a3_copper_still_1800s", "in", kicker="THE STORY, AS TOLD",
       line="He taught a young Jack Daniel to make whiskey.", source="[S5]")
    IL(s("a4"), frac("a4", 0.45), "a4_archive_boxes", "left", kicker="A YEAR OF RESEARCH")
    add(frac("a4", 0.45), s("a4b"), S.checklist, title="SHE CHASES HIS STORY",
        items=[(0.2, "Archives"), (0.9, "Descendants"), (1.6, "Old land records")])
    add(s("a4b"), s("a5"), E.explainer_v, v=1, name="2016 · JACK DANIEL'S",
        lines=[(0.3, "Honours Nearest Green publicly"), (1.6, "as its first master distiller")], source="[S5]")
    add(s("a5"), s("a6"), S.location_card, when="LATE 2016", where="Fawn and Keith Weaver found a company",
        source="[S1]")
    IL(s("a6"), s("a7"), "a6_bottles_line", "right", statement="Uncle Nearest.")
    add(s("a7"), s("a8"), E.quote_v, v=0, quote="The fastest-growing American whiskey in history.",
        who="THE BRAND'S OWN CLAIM", source="[S1]")
    IL(s("a8"), s("a8b"), "a8_bar_glow", "in", statement="Bars. Awards. Investors.")
    add(s("a8b"), s("a9"), E.statement_v, v=2, line="The story becomes part of what investors buy.")
    IL(s("a9"), frac("a9", 0.45), "a9_billion_tower", "up", kicker="2024")
    add(frac("a9", 0.45), s("a10"), N.count_up, v=1, value=1.1, prefix="$", suffix=" BILLION",
        caption="ONE MAGAZINE'S VALUATION · 2024", count_for=0.8)
    add(s("a10"), e("a10") + 0.6, S.statement, line="But the growth had started to bend. Years earlier.",
        color=S.AMBER)
    add(e("a10") + 0.6, s("b1"), E.chapter_v, v=1, title="Double it", kicker="CHAPTER 2 · 2018")

    # ---------------- ACT 2: DOUBLE IT ----------------
    IL(s("b1"), frac("b1", 0.45), "b1_late_office", "in", kicker="JUNE 2018", source="[S1]")
    add(frac("b1", 0.45), s("b2"), E.explainer_v, v=2, name="HER MESSAGE · PER THE INDICTMENT",
        lines=[(0.3, "Concerned about the second quarter"), (s("b1b") - frac("b1", 0.45) + 0.2, "No clear plan for the third")],
        source="[S1]")
    add(s("b2"), s("b3"), N.count_up, v=2, value=100, prefix="+", suffix="%", caption="THE GOAL · SEPTEMBER 2018",
        count_for=1.4, source="[S1]")
    add(s("b3"), s("b4"), N.doubling_stairs, source="[S1]")
    IL(s("b4"), s("b4b"), "b3_growth_staircase", "up", statement="So the numbers were made to double.")
    add(s("b4b"), frac("b4b", 0.55), S.flow_map, left="SALES ×2", mid="VALUATION", right="ASK FOR MORE",
        lines=[(0.4, "A young company is valued on its growth")])
    IL(frac("b4b", 0.55), s("b5"), "b5_order_slips", "in", kicker="FIRST TRICK · PER THE INDICTMENT", source="[S1]")
    add(s("b5"), s("b6"), N.order_slips, source="[S1]")
    add(s("b6"), s("b7"), S.dossier, stamp="IN THE\nINDICTMENT", source="[S1]",
        lines=[(0.3, "MICHAEL SENZAKI · FINANCE CHIEF"), (1.6, "Told them it was wrong")])
    IL(s("b7"), s("b8"), "b7_calendar_tear", "in", kicker="SECOND TRICK", statement="Sales moved between quarters.")
    add(s("b8"), frac("b8", 0.62), N.calendar_move, source="[S1]")
    add(frac("b8", 0.62), s("b9"), E.statement_v, v=0, line="One text, per prosecutors: July 1 and 2 into Q2.")
    IL(s("b9"), frac("b9", 0.5), "b9_email_glow", "in", kicker="MAY 2021 · EMAIL TO INVESTORS", kicker_top=True, source="[S1]")
    add(frac("b9", 0.5), e("b10") + 0.7, N.streak_dots, source="[S1]")
    add(e("b10") + 0.7, s("c1"), E.chapter_v, v=2, title="The barrel", kicker="CHAPTER 3 · 2021")

    # ---------------- ACT 3: THE BARREL ----------------
    IL(s("c1"), frac("c2", 0.4), "c2_rickhouse_rows", "in", kicker="FROM 2021 · BARREL SALES", source="[S1]")
    IL(frac("c2", 0.4), s("c3"), "c3_barrel_handshake", "in", statement="A deal on a barrel.")
    add(s("c3"), frac("c4", 0.2), N.loan_loop, source="[S1]")
    add(frac("c4", 0.2), s("c4b"), N.barrel_card, v=1, label="SALE", after="LOAN", after_at=0.9,
        caption="Whiskey as the deposit.")
    IL(s("c4b"), frac("c4b", 0.55), "c4_pawn_watch", "in", kicker="THINK OF A PAWN SHOP")
    add(frac("c4b", 0.55), s("c5"), E.explainer_v, v=3, name="THE PAWN SHOP",
        lines=[(0.2, "Watch in, cash out"), (1.2, "Buy it back later"), (2.0, "Not a sale")])
    IL(s("c5"), s("c6"), "t2_ledger_barrel", "in", kicker="IN THE BOOKS · PER PROSECUTORS", statement="Revenue.")
    add(s("c6"), frac("c6", 0.5), S.dominoes, labels=["A LOAN", "REVENUE", "CASES SOLD"])
    add(frac("c6", 0.5), s("c7"), E.statement_v, v=3, line="The retail numbers looked far bigger.")
    add(s("c7"), s("c8"), E.countdown_v, v=1, label="2023", sub="HERE IS WHERE IT LANDS")
    l0 = s("c8")
    add(l0, s("c10"), N.ledger_compare, rows=[("2023", 25, 77)], times=[(0.3, s("c9") - l0 + 0.1)], source="[S1]")
    add(s("c10"), s("c11"), E.big_number_v, v=0, value=3, prefix="×", suffix="", caption="THE REAL NUMBER",
        count_for=0.4)
    IL(s("c11"), frac("c11", 0.42), "c8_two_stacks", "in", kicker="2024 · PER THE INDICTMENT", source="[S1]")
    l1 = frac("c11", 0.42)
    add(l1, e("c11") + 1.2, N.ledger_compare, v=1, rows=[("2024", 35, 81)], times=[(0.2, 1.4)], source="[S1]")
    add(e("c11") + 1.2, s("d1"), E.chapter_v, v=3, title="The lender", kicker="CHAPTER 4 · THE LOANS")

    # ---------------- ACT 4: THE LENDER ----------------
    add(s("d1"), s("d2"), S.statement, line="A company that looks that good can borrow on it.")
    IL(s("d2"), s("d3"), "d2_farmland_bank", "in", kicker="THE MAIN LENDER", line="A farm credit cooperative.",
       source="[S4]")
    add(s("d3"), s("d4"), N.credit_line, points=[("2022", 55), ("END 2023", 100)], source="[S1]")
    IL(s("d4"), s("d5"), "d4_empty_rack", "in", kicker="THE COLLATERAL · PER PROSECUTORS", source="[S1]")
    if not CLIP(s("d5"), s("d6"), "barrel_invented", kicker="AT LEAST $16 MILLION OF BARRELS",
                line="Only a fraction ever bought.", source="[S1]"):
        add(s("d5"), s("d6"), N.rack_outline, caption="At least $16M of barrels. Only a fraction ever bought.",
            source="[S1]")
    IL(s("d6"), frac("d6", 0.5), "d6_truck_yard_empty", "in", kicker="DECEMBER 2023 · TO THE LENDER", source="[S1]")
    add(frac("d6", 0.5), s("d7"), E.big_number_v, v=1, value=250000, prefix="", suffix="+",
        caption="CASES 'COMMITTED' BY A DISTRIBUTOR", count_for=0.9, source="[S1]")
    add(s("d7"), s("d8"), E.quote_v, v=3, quote="Her own target.", who="PROSECUTORS · THE DISTRIBUTOR NEVER CAME CLOSE",
        source="[S1]")
    IL(s("d8"), s("d9"), "d9_red_stamp_desk", "in", kicker="END OF 2023", statement="The balance sheet too.",
       source="[S1]")
    add(s("d9"), s("r1"), N.paper_note, v=1, title="THE LOAN · FARM CREDIT LENDER", stamp="DEFAULT\nJAN 2024",
        stamp_at=0.9, source="[S1]")
    add(s("r1"), s("r2"), N.count_up, v=3, value=100, prefix="$", suffix="M+", caption="OF DEBT · BEHIND ON IT",
        count_for=1.0, source="[S1]")
    add(s("r2"), e("r2") + 0.5, S.statement, line="And about to raise even more. From people who have no idea.")
    add(e("r2") + 0.5, s("e1"), E.chapter_v, v=4, title="Invented", kicker="CHAPTER 5 · 2023")

    # ---------------- ACT 5: INVENTED ----------------
    IL(s("e1"), s("e2"), "e1_cognac_glass", "in", kicker="SUMMER 2023 · A NEW COGNAC BUSINESS",
       line="About $45 million raised.", source="[S1]")
    add(s("e2"), s("e3"), S.explainer, name="Where it went, per prosecutors",
        lines=[(0.3, "Most of it"), (1.4, "kept the whiskey company running")], source="[S1]")
    add(s("e3"), s("e4"), N.paper_note, v=0, title="≈ $1.6 MILLION · PERSONAL DEBTS, PER PROSECUTORS",
        items=[(1.6, "An old government loan"), (4.0, "Back taxes")], source="[S1]")
    IL(s("e4"), s("e5"), "e4_ghost_company_door", "in", kicker="A NAME IN THE PAPERWORK", statement="Quill and Cask.")
    add(s("e5"), frac("e5", 0.55), E.ledger_rows, title="QUILL AND CASK · ON PAPER",
        rows=[("2023", "BUYS BARRELS", "≈ $23M", "in")], source="[S1]")
    add(frac("e5", 0.55), s("e6"), E.statement_v, v=2, line="Prosecutors say those sales were fake.", color=S.RED)
    add(s("e6"), s("e8"), S.silhouettes, caption="Four investors. Shares from a seller that did not exist.",
        source="[S1]")
    add(s("e8"), e("e8") + 0.9, N.three_barrels)
    add(e("e8") + 0.9, s("f1"), N.chapter_label, v=0, title="Twenty million", kicker="CHAPTER 6 · 2024–2025")

    # ---------------- ACT 6: TWENTY MILLION ----------------
    add(s("f1"), s("f2"), E.clock_card, time_s="DEC 2024", label="A WEALTHY INVESTOR", sub="ASKED FOR $20 MILLION",
        source="[S1]")
    IL(s("f2"), s("f3"), "f1_glass_bottles_crates", "in", kicker="THE PITCH · PER THE INDICTMENT",
       line="Glass bottles from Mexico. Before the tariffs.", source="[S1]")
    IL(s("f3"), s("f4"), "f4_bank_vault_door", "in", kicker="FEBRUARY 2025", statement="The money arrives.")
    f0 = s("f4")
    add(f0, s("f5"), N.money_flow, stage_at=(0.1, 0.6, 99, 99), source="[S1]")
    IL(s("f5"), frac("f5", 0.5), "f5_money_channel", "in", kicker="ALMOST ALL OF IT", source="[S1]")
    add(frac("f5", 0.5), e("f6") + 0.3, N.money_flow, v=1, stage_at=(0.0, 0.0, 0.3, s("f6") - frac("f5", 0.5) + 0.3),
        source="[S1]")
    add(e("f6") + 0.3, e("f7") + 0.6, E.statement_v, v=3, line="The heart of the money laundering charge.")
    add(e("f7") + 0.6, s("g1"), N.chapter_label, v=1, title="The collapse", kicker="CHAPTER 7 · 2025–2026")

    # ---------------- ACT 7: THE COLLAPSE ----------------
    IL(s("g1"), s("g2"), "g1_courthouse_tn", "up", kicker="JULY 2025 · THE LENDER SUES",
       line="About $108 million, three loans.", source="[S4]")
    add(s("g2"), s("g3"), E.explainer_v, v=4, name="THAT SAME MONTH · SHE SAYS PUBLICLY",
        lines=[(0.3, "She personally bought"), (1.5, "$20 million of barrels")])
    IL(s("g3"), s("g3b"), "g3_padlock_gate", "in", kicker="AUGUST 2025", statement="A receiver takes over.",
       source="[S4]")
    add(s("g3b"), s("g4"), E.explainer_v, v=5, name="A RECEIVER",
        lines=[(0.3, "An outside manager the court puts in charge"), (2.2, "to protect the people owed money")])
    add(s("g4"), s("g5"), S.code_names, title="WHAT THE WEAVERS SAID", source="[S4]",
        rows=[("WHO", "THEIR FINANCE CHIEF"), ("CLAIM", "HID BILLS"), ("CLAIM", "FORGED HER SIGNATURE")])
    add(s("g5"), s("g6"), E.statement_v, v=1, line="They fire him.", color=S.AMBER)
    add(s("g6"), s("g7"), E.status_board, title="JUNE 2026", rows=[("THE RECEIVER", "ENDS THE WEAVERS' CONTRACTS")])
    g0 = s("g7")
    add(g0, s("g8b"), N.stamp_timeline, title="MANHATTAN FEDERAL COURT", every=s("g8") - g0,
        items=[("30 NOV 2026", "SENZAKI PLEADS GUILTY", False), ("SAME CASE", "COOPERATING", False)], source="[S2]")
    add(s("g8b"), s("g9"), E.statement_v, v=0, line="By pleading guilty, he admitted his own part.")
    add(s("g9"), s("g10"), E.countdown_v, v=0, label="4 DAYS LATER", sub="BOTH FOUNDERS ARRESTED")
    c0 = s("g10")
    add(c0, s("g11"), N.counts_board, rows=[(frac("g10", 0.42) - c0, "Securities fraud"),
                                           (frac("g10", 0.62) - c0, "Wire fraud"),
                                           (frac("g10", 0.8) - c0, "Money laundering conspiracy")], source="[S1]")
    add(s("g11"), s("g11b"), S.statement, line="Up to 30 years. On a single count.", color=S.AMBER)
    IL(s("g11b"), s("g11c"), "g9_manhattan_court", "in", kicker="NEXT · MANHATTAN", line="Judge P. Kevin Castel.",
       source="[S2]")
    r0 = s("g11c")
    add(r0, e("g11c") + 0.5, X.record_board, title="THE SEC CASE", source="[S3]",
        rows=[(0.6, "THE COMPANY", "Sued", S.RED), (frac("g11c", 0.2) - r0, "BOTH FOUNDERS", "Sued", S.RED),
              (frac("g11c", 0.33) - r0, "FORMER FINANCE CHIEF", "Sued", S.RED),
              (frac("g11c", 0.6) - r0, "IT WANTS", "Money back · bans", S.INK)])
    add(e("g11c") + 0.5, s("h1"), N.chapter_label, v=2, title="The misunderstanding", kicker="ONLINE")

    # ---------------- THE MISUNDERSTANDING ----------------
    IL(s("h1"), s("h2"), "h2_still_room_modern", "in", kicker="ONLINE, OVER AND OVER",
       statement="The whiskey was made by someone else.")
    h0 = s("h2")
    add(h0, s("h4"), N.fact_split, left=("SOURCED WHISKEY", "The early bottles", "LEGAL"),
        right=("THE CASE", "The books", "THE CHARGES"), at=s("h3") - h0 + 0.2)
    add(s("h4"), e("h4") + 1.0, S.timeline, title="THE CASE IS ABOUT THE BOOKS",
        points=[("1", "What was sold"), ("2", "What was borrowed"), ("3", "Who was told what")])
    add(e("h4") + 1.0, s("k1"), E.chapter_scan, v=0, title="Where the money went", kicker="AS OF 9 DECEMBER 2026")

    # ---------------- CLOSE ----------------
    add(s("k1"), s("k2"), E.chain_bars, title="PROSECUTORS · FROM INVESTORS AND LENDERS",
        rows=[("TOTAL", 250, "MORE THAN")], total_line="$250M+", source="[S2]")
    add(s("k2"), s("k3"), N.count_up, v=4, value=136, prefix="$", suffix="M+",
        caption="FROM INVESTORS · MANY SMALL, EVERYDAY INVESTORS · SEC", count_for=1.0, source="[S3]")
    add(s("k3"), s("k4"), E.statement_v, v=3, line="Most of them lost the full value of their investment.")
    add(s("k4"), s("k5"), E.statement_v, v=2,
        line="As of this video: no public response from the Weavers' lawyers.", color=S.GREY)
    add(s("k5"), s("k6"), E.statement_v, v=1, line="Nothing here has been proven in court.", color=S.AMBER)
    IL(s("k6"), s("k7"), "k6_barrels_aging", "in", kicker="TENNESSEE", statement="Real barrels. Real whiskey.")
    IL(s("k7"), s("k8"), "k7_old_farm_field", "in", statement="Nearest Green.")
    add(s("k8"), e("k8") + 2.05, S.statement, line="This is Siphon Files.", color=S.GREY)
    add(e("k8") + 2.05, total, S.end_card)

    T.sort(key=lambda x: x[0])
    fill_gaps(T)
    check_unique(T)
    T[:] = split5(T)
    check_unique(T)
    check_no_flash(T)
    check_max_scene(T, total)
    return T, total


def fill_gaps(T):
    """Stretch a scene over a gap of < 1 s to the next one (no black flash between beats)."""
    for i in range(len(T) - 1):
        a, b, fn, p = T[i]
        na = T[i + 1][0]
        if 0.02 < na - b < 1.0:
            T[i] = (a, na, fn, p)


def check_unique(T):
    seen, T0 = set(), []
    for a, b, fn, p in T:
        if id(p) not in seen:
            seen.add(id(p))
            T0.append((a, b, getattr(fn, "base", fn), p))
    free = (S.statement, S.black, E.statement_v, blank, S.illus, X.clip3d)
    designs = [(fn.__name__, p.get("v")) for a, b, fn, p in T0 if fn not in free]
    names = [p["name"] for a, b, fn, p in T0 if fn in (S.illus, X.clip3d)]
    dn = sorted({n for n in names if names.count(n) > 1})
    dd = sorted({d for d in designs if designs.count(d) > 1}, key=str)
    if dd or dn:
        raise SystemExit(f"REPEAT: designs {dd} illustrations {dn}")


def check_no_flash(T):
    bad = [(round(a, 2), round(b, 2), fn.__name__) for a, b, fn, p in T if b - a < 1.0 and fn is not blank]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad}")
    T2 = sorted(T, key=lambda x: x[0])
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T2, T2[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {f1.__name__} {a1:.2f}-{b1:.2f} and {f2.__name__} {a2:.2f}")
        if a2 - b1 > 0.05:
            raise SystemExit(f"GAP: {b1:.2f}-{a2:.2f} after {f1.__name__}")


def check_max_scene(T, total):
    bad = [(round(a, 2), round(b, 2), fn.__name__) for a, b, fn, p in T if b - a > MAX_SHOT + 1e-3]
    if bad:
        raise SystemExit(f"TOO LONG (> {MAX_SHOT} s): {bad}")
    if T[0][0] > 0.05 or T[-1][1] < total - 0.05:
        raise SystemExit("timeline does not cover the whole episode")


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    if "--list" in args:
        for a, b, fn, p in T:
            print(f"{a:7.2f} {b:7.2f} {b - a:4.1f}  {fn.__name__:16s} {p.get('name') or p.get('line') or p.get('title') or ''}")
        print(len(T), "shots ·", f"{total:.1f}s")
        return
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
