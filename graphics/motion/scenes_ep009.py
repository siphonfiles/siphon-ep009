"""Scene templates for ep. 009 (Uncle Nearest, alleged $250M fraud). No Thomas on screen.

The episode's symbol is the barrel: sold -> borrowed -> invented (episodes/009-visual-plan.md).

barrel_card     one drawn barrel with a paper label that changes (SOLD / NEVER SOLD / LOAN ...), the label peels
episode_map     the episode map (m1): three rows tick in turn: DOUBLED · BORROWED · MOVED
doubling_stairs bars that must double every year: 1, 2, 4, 8 ...
order_slips     purchase orders stamped SOLD; the cancellable ones fade back out
calendar_move   1 and 2 July dragged by hand into Q2
streak_dots     ten quarters in a row; the last ones welded by hand
loan_loop       a barrel leaves on a belt and comes back on a rubber band: LOAN, not SALE
ledger_compare  two columns: IN THE BOOKS (cream) vs TOLD TO INVESTORS (red), the red bar outgrows the cream one
credit_line     a credit line climbing from $55M to more than $100M
rack_outline    a rack of barrels the bank lent against; most of them are only dashed outlines
three_barrels   SOLD -> BORROWED -> INVENTED (the last barrel is an outline)
money_flow      investor -> new account (finance chief cut off) -> Grant Sidney -> $7.5M shown to the lender
stamp_timeline  dated rubber stamps across 2025-2026
counts_board    six counts, one maximum sentence
fact_split      what the internet says vs what the case is about
"""
import math

from engine import (text_width, W, H, AMBER, INK, GREY, DIM, RED, BG, MONO, HEAD, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, source_tag)

OAK = (0x6B / 255, 0x45 / 255, 0x27 / 255)
OAK_D = (0x3A / 255, 0x25 / 255, 0x16 / 255)
HOOP = (0x2A / 255, 0x24 / 255, 0x20 / 255)


def _label(ctx, s, x, y, a, col=GREY, size=26, align="left", maxw=None):
    if maxw:
        while size > 12 and text_width(ctx, s, MONO, size, False) + 6 * len(s) > maxw:
            size -= 1
    text(ctx, s, x, y, col, a, align=align, face=MONO, size=size, bold=False, tracking=6)


def _fit(ctx, s, face, size, maxw, bold=True):
    while size > 14 and text_width(ctx, s, face, size, bold) > maxw:
        size -= 1
    return size


def _src(ctx, source, a):
    if source:
        source_tag(ctx, source, a)


def _back(x, k=1.70158):
    x = clamp(x)
    return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2


def barrel(ctx, cx, cy, h, a=1.0, outline=False, glow=0.0):
    """A barrel seen from the front: bulging staves, three dark hoops, bung hole."""
    w = h * 0.68
    bulge = w * 0.09
    ctx.save()
    ctx.new_path()
    top, bot = cy - h / 2, cy + h / 2
    ctx.move_to(cx - w / 2 + bulge, top)
    ctx.curve_to(cx - w / 2 - bulge * 0.6, cy - h * 0.2, cx - w / 2 - bulge * 0.6, cy + h * 0.2, cx - w / 2 + bulge, bot)
    ctx.line_to(cx + w / 2 - bulge, bot)
    ctx.curve_to(cx + w / 2 + bulge * 0.6, cy + h * 0.2, cx + w / 2 + bulge * 0.6, cy - h * 0.2, cx + w / 2 - bulge, top)
    ctx.close_path()
    path = ctx.copy_path()
    if outline:
        rgba(ctx, INK, a * 0.55)
        ctx.set_line_width(3)
        ctx.set_dash([14, 10])
        ctx.stroke()
        ctx.set_dash([])
        ctx.restore()
        return
    if glow > 0:
        rgba(ctx, AMBER, a * 0.10 * glow)
        ctx.arc(cx, cy, h * 0.75, 0, 2 * math.pi)
        ctx.fill()
        ctx.append_path(path)
    rgba(ctx, OAK, a)
    ctx.fill_preserve()
    ctx.clip()
    n = 7
    for i in range(n + 1):     # stave lines
        x = cx - w / 2 + i * w / n
        rgba(ctx, OAK_D, a * 0.6)
        ctx.set_line_width(2)
        ctx.move_to(x, top)
        ctx.curve_to(x + (x - cx) * 0.12, cy - h * 0.2, x + (x - cx) * 0.12, cy + h * 0.2, x, bot)
        ctx.stroke()
    rgba(ctx, AMBER, a * 0.18)    # warm key light on the left
    ctx.rectangle(cx - w / 2, top, w * 0.35, h)
    ctx.fill()
    for fy in (0.12, 0.5, 0.88):   # hoops
        y = top + fy * h
        rgba(ctx, HOOP, a)
        ctx.rectangle(cx - w, y - h * 0.025, 2 * w, h * 0.05)
        ctx.fill()
    ctx.restore()
    rgba(ctx, OAK_D, a)            # bung
    ctx.new_path()
    ctx.arc(cx + w * 0.05, cy - h * 0.3, h * 0.025, 0, 2 * math.pi)
    ctx.fill()
    ctx.new_path()
    ctx.append_path(path)
    rgba(ctx, (0, 0, 0), a * 0.6)
    ctx.set_line_width(3)
    ctx.stroke()


def paper_label(ctx, cx, cy, w, hgt, s, a, col=INK, ink=(0.1, 0.08, 0.06), rot=0.0, peel=0.0, strike=0.0):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(rot)
    rgba(ctx, (0, 0, 0), a * 0.35)
    ctx.rectangle(-w / 2 + 6, -hgt / 2 + 8, w, hgt)
    ctx.fill()
    rgba(ctx, col, a)
    ctx.new_path()
    ctx.move_to(-w / 2, -hgt / 2)
    ctx.line_to(w / 2 - peel * w * 0.5, -hgt / 2)
    ctx.line_to(w / 2, -hgt / 2 + peel * hgt)
    ctx.line_to(w / 2, hgt / 2)
    ctx.line_to(-w / 2, hgt / 2)
    ctx.close_path()
    ctx.fill()
    if peel > 0:     # curled corner
        rgba(ctx, (0.75, 0.70, 0.60), a)
        ctx.move_to(w / 2 - peel * w * 0.5, -hgt / 2)
        ctx.line_to(w / 2, -hgt / 2 + peel * hgt)
        ctx.line_to(w / 2 - peel * w * 0.42, -hgt / 2 + peel * hgt * 0.9)
        ctx.close_path()
        ctx.fill()
    sz = hgt * 0.5
    text(ctx, s, 0, sz * 0.36, ink, a, align="center", face=HEAD, size=sz, bold=True, tracking=4)
    if strike > 0:
        rgba(ctx, RED, a)
        ctx.set_line_width(hgt * 0.09)
        ctx.move_to(-w * 0.42, 0)
        ctx.line_to(-w * 0.42 + w * 0.84 * clamp(strike), 0)
        ctx.stroke()
    ctx.restore()


# ---------------------------------------------------------------------------------------------------------
def barrel_card(ctx, t, d, label="SOLD", after=None, after_at=1.5, caption=None, v=0, source=None):
    """One barrel, a paper label; at after_at the label is struck through and a second one slaps on."""
    a = fade_io(t, d, 0.3, 0.3)
    cx = W / 2 if v == 0 else W * 0.36
    s = 1 + 0.03 * t / max(d, 1)
    ctx.save()
    ctx.translate(cx, H / 2 + 30)
    ctx.scale(s, s)
    ctx.translate(-cx, -(H / 2 + 30))
    rgba(ctx, AMBER, a * 0.07)
    ctx.arc(cx, H / 2 + 30, 420, 0, 2 * math.pi)
    ctx.fill()
    barrel(ctx, cx, H / 2 + 30, 560, a, glow=1.0)
    q = _back(prog(t, 0.25, 0.45))
    strike = ease_out(prog(t, after_at - 0.35, 0.35)) if after else 0.0
    paper_label(ctx, cx, H / 2 + 10, 300 * (0.6 + 0.4 * q), 110, label, a * q, rot=-0.05, strike=strike)
    if after:
        q2 = _back(prog(t, after_at, 0.4))
        if q2 > 0:
            paper_label(ctx, cx + 30, H / 2 + 120, 330 * (1.4 - 0.4 * q2), 110, after, a * clamp(q2 * 3),
                        col=RED, ink=INK, rot=0.06)
    ctx.restore()
    if caption:
        if v == 0:
            text(ctx, caption, W / 2, H - 90, INK, a * ease_out(prog(t, 0.6, 0.5)), align="center",
                 face=SERIF, size=40, bold=False, italic=True)
        else:
            text(ctx, caption, W * 0.62, H / 2, INK, a * ease_out(prog(t, 0.6, 0.5)), face=HEAD, size=72)
    _src(ctx, source, a)


def episode_map(ctx, t, d, rows, ticks, title="IN THE NEXT FEW MINUTES"):
    a = fade_io(t, d, 0.3, 0.3)
    _label(ctx, title, 240, 260, a, AMBER, 28)
    for i, (big, small) in enumerate(rows):
        y = 400 + i * 190
        q = ease_out(prog(t, 0.15 + i * 0.25, 0.4))
        x = 240 + (1 - q) * 60
        rgba(ctx, INK, a * q * 0.35)
        ctx.set_line_width(3)
        ctx.rectangle(x, y - 62, 70, 70)
        ctx.stroke()
        tk = ease_out(prog(t, ticks[i], 0.3))
        if tk > 0:
            rgba(ctx, AMBER, a * q)
            ctx.set_line_width(9)
            ctx.move_to(x + 12, y - 28)
            ctx.line_to(x + 12 + 18 * min(1, tk * 2), y - 28 + 18 * min(1, tk * 2))
            if tk > 0.5:
                k = (tk - 0.5) * 2
                ctx.line_to(x + 30 + 34 * k, y - 10 - 46 * k)
            ctx.stroke()
        on = tk > 0
        text(ctx, big, x + 120, y, AMBER if on else INK, a * q * (1 if on else 0.55), size=96)
        _label(ctx, small, x + 122, y + 50, a * q * 0.9, GREY, 24)


def doubling_stairs(ctx, t, d, years=("2018", "2019", "2020", "2021", "2022"), source=None):
    a = fade_io(t, d)
    _label(ctx, "THE GOAL · +100% · EVERY YEAR", 200, 190, a, AMBER, 26)
    base_y, x0 = H - 170, 260
    bw = 220
    for i, y in enumerate(years):
        q = ease_out(prog(t, 0.2 + i * 0.45, 0.5))
        h = 34 * (2 ** i) * q
        x = x0 + i * (bw + 50)
        rgba(ctx, AMBER if i < 2 else RED, a * (0.9 if i < 2 else 0.55 + 0.1 * i))
        ctx.rectangle(x, base_y - h, bw, h)
        ctx.fill()
        _label(ctx, y, x + bw / 2, base_y + 46, a * q, GREY, 24, "center")
        if q > 0.6:
            text(ctx, f"×{2 ** i}", x + bw / 2, base_y - h - 24, INK, a * clamp((q - 0.6) * 3), align="center",
                 face=MONO, size=40)
    _src(ctx, source, a)


def order_slips(ctx, t, d, n=6, cancel=(1, 3, 4), source=None):
    a = fade_io(t, d)
    _label(ctx, "ORDERS THAT COULD STILL BE CANCELLED", W / 2, 180, a, GREY, 26, "center")
    for i in range(n):
        q = _back(prog(t, 0.1 + i * 0.12, 0.35))
        x = 260 + i * 240
        y = 520 + (i % 2) * 40
        fade = 1.0
        if i in cancel:
            fade = 1 - ease_in_out(prog(t, 2.4 + 0.2 * cancel.index(i), 0.6)) * 0.85
        rgba(ctx, INK, a * clamp(q) * fade)
        ctx.rectangle(x - 90, y - 150, 180, 280)
        ctx.fill()
        for k in range(5):
            rgba(ctx, GREY, a * clamp(q) * fade * 0.6)
            ctx.rectangle(x - 66, y - 110 + k * 30, 132 - (k % 3) * 24, 6)
            ctx.fill()
        st = _back(prog(t, 0.9 + i * 0.15, 0.25))
        if st > 0:
            ctx.save()
            ctx.translate(x, y + 70)
            ctx.rotate(-0.18)
            ctx.scale(1.5 - 0.5 * st, 1.5 - 0.5 * st)
            rgba(ctx, RED, a * clamp(st * 2) * fade)
            ctx.set_line_width(5)
            ctx.rectangle(-72, -30, 144, 60)
            ctx.stroke()
            text(ctx, "SOLD", 0, 16, RED, a * clamp(st * 2) * fade, align="center", face=HEAD, size=44)
            ctx.restore()
    q = ease_out(prog(t, 2.9, 0.5))
    text(ctx, "Counted as sales.", W / 2, H - 120, INK, a * q, align="center", face=SERIF, size=44, bold=False,
         italic=True)
    _src(ctx, source, a)


def calendar_move(ctx, t, d, source=None):
    """A Q2 column and a Q3 column; the 1st and 2nd of July lift out of Q3 and drop into Q2."""
    a = fade_io(t, d)
    cols = [("Q2 · APR–JUN", 340), ("Q3 · JUL–SEP", 1100)]
    for name, x in cols:
        rgba(ctx, DIM, a)
        ctx.rectangle(x, 260, 480, 600)
        ctx.fill()
        _label(ctx, name, x + 240, 230, a, GREY, 26, "center")
    for k in range(12):        # filler days
        for (name, x) in cols:
            rgba(ctx, INK, a * 0.08)
            ctx.rectangle(x + 30 + (k % 4) * 110, 300 + (k // 4) * 110, 90, 90)
            ctx.fill()
    for j, day in enumerate(("1", "2")):
        q = ease_in_out(prog(t, 0.9 + j * 0.35, 0.9))
        sx, sy = 1130 + j * 110, 300
        ex, ey = 370 + (2 + j) * 110, 300 + 3 * 110 + 120
        x = sx + (ex - sx) * q
        y = sy + (ey - sy) * q - math.sin(q * math.pi) * 120
        rgba(ctx, AMBER, a)
        ctx.rectangle(x, y, 90, 90)
        ctx.fill()
        text(ctx, day, x + 45, y + 64, BG, a, align="center", face=MONO, size=48)
        _label(ctx, "JUL", x + 45, y - 12, a, AMBER, 18, "center")
    q = ease_out(prog(t, 2.2, 0.4))
    text(ctx, "Into the second quarter.", W / 2, H - 70, INK, a * q, align="center", face=SERIF, size=42,
         bold=False, italic=True)
    _src(ctx, source, a)


def streak_dots(ctx, t, d, n=10, hand_from=6, label="TRIPLE-DIGIT GROWTH · QUARTERS IN A ROW", source=None):
    a = fade_io(t, d)
    _label(ctx, label, W / 2, 330, a, GREY, 26, "center")
    r, gap = 54, 150
    x0 = W / 2 - (n - 1) * gap / 2
    for i in range(n):
        q = _back(prog(t, 0.2 + i * 0.18, 0.3))
        x = x0 + i * gap
        if q <= 0:
            continue
        hand = i >= hand_from
        rgba(ctx, RED if hand else AMBER, a * clamp(q))
        ctx.new_path()
        ctx.arc(x, H / 2 + 20, r * q, 0, 2 * math.pi)
        ctx.fill()
        text(ctx, str(i + 1), x, H / 2 + 36, BG, a * clamp(q), align="center", face=MONO, size=40)
        if hand and q > 0.9:     # weld marks
            rgba(ctx, INK, a * 0.8)
            ctx.set_line_width(3)
            for k in range(3):
                ctx.move_to(x - gap / 2 + 18 + k * 12, H / 2 + 4)
                ctx.line_to(x - gap / 2 + 26 + k * 12, H / 2 + 36)
            ctx.stroke()
    q = ease_out(prog(t, 0.2 + n * 0.18 + 0.2, 0.4))
    text(ctx, "Partly built by hand.", W / 2, H - 230, INK, a * q, align="center", face=SERIF, size=44, bold=False,
         italic=True)
    _src(ctx, source, a)


def loan_loop(ctx, t, d, source=None):
    a = fade_io(t, d)
    ly = H / 2 + 120
    rgba(ctx, DIM, a)
    ctx.rectangle(140, ly + 130, W - 280, 26)
    ctx.fill()
    _label(ctx, "UNCLE NEAREST", 300, ly + 220, a, GREY, 24, "center")
    _label(ctx, "BUYER", W - 300, ly + 220, a, GREY, 24, "center")
    out = ease_in_out(prog(t, 0.4, 1.3))
    back = ease_in_out(prog(t, 2.2, 1.3))
    x = 300 + (W - 600) * (out - back)
    # rubber band from the company to the barrel
    rgba(ctx, AMBER, a * 0.8)
    ctx.set_line_width(5)
    ctx.move_to(300, ly - 20)
    ctx.curve_to((300 + x) / 2, ly + 40 * (out - back), (300 + x) / 2, ly + 40 * (out - back), x, ly - 20)
    ctx.stroke()
    barrel(ctx, x, ly - 20, 260, a)
    cash = ease_out(prog(t, 1.6, 0.4)) * (1 - ease_out(prog(t, 3.2, 0.4)))
    if cash > 0:
        text(ctx, "$", 300, ly - 210, AMBER, a * cash, align="center", face=MONO, size=120)
    q = ease_out(prog(t, 3.3, 0.4))
    if q > 0:
        paper_label(ctx, W / 2 - 220, 230, 300, 100, "SALE", a * q, strike=ease_out(prog(t, 3.6, 0.3)))
        paper_label(ctx, W / 2 + 220, 230, 300, 100, "LOAN", a * ease_out(prog(t, 3.9, 0.3)), col=AMBER,
                    ink=BG, rot=0.04)
    _src(ctx, source, a)


def ledger_compare(ctx, t, d, rows, source=None, ratio_at=None, times=None, v=0):
    """rows: [(year, books $M, told $M)]. Cream = in the books, red = told to investors."""
    a = fade_io(t, d)
    _label(ctx, "SALES · $ MILLIONS", 200, 190, a, GREY, 24)
    _label(ctx, "IN THE BOOKS", 200, 240, a, INK, 24)
    _label(ctx, "TOLD TO INVESTORS", 520, 240, a, RED, 24)
    scale = 9.0
    for i, (yr, books, told) in enumerate(rows):
        y0 = (360 if v == 0 else 470) + i * 300
        text(ctx, yr, 200, y0 + 70, GREY, a, face=MONO, size=44)
        tb, tt = times[i] if times else (0.3 + i * 1.2, 0.9 + i * 1.2)
        q1 = ease_out(prog(t, tb, 0.6))
        q2 = ease_out(prog(t, tt, 0.9))
        rgba(ctx, INK, a)
        ctx.rectangle(420, y0, books * scale * q1, 70)
        ctx.fill()
        text(ctx, f"${books:g}M", 430 + books * scale * q1, y0 + 54, INK, a * q1, face=MONO, size=40)
        rgba(ctx, RED, a)
        ctx.rectangle(420, y0 + 90, told * scale * q2, 70)
        ctx.fill()
        if q2 > 0.05:
            text(ctx, f"${told:g}M", 430 + told * scale * q2, y0 + 144, RED, a * q2, face=MONO, size=40)
    if ratio_at is not None:
        q = _back(prog(t, ratio_at, 0.4))
        if q > 0:
            text(ctx, "×3", W - 230, 520, AMBER, a * clamp(q), align="center", face=HEAD, size=220 * (0.7 + 0.3 * q))
    _src(ctx, source, a)


def credit_line(ctx, t, d, points, source=None):
    """points: [(label, $M)] -> a rising line with labelled steps."""
    a = fade_io(t, d)
    _label(ctx, "CREDIT LINE · FARM CREDIT LENDER", 200, 190, a, GREY, 26)
    x0, x1, yb = 260, W - 300, H - 200
    mx = max(v for _, v in points) * 1.15
    pts = [(x0 + (x1 - x0) * i / (len(points) - 1), yb - (yb - 300) * v / mx) for i, (_, v) in enumerate(points)]
    q = ease_in_out(prog(t, 0.2, 2.2))
    rgba(ctx, INK, a * 0.25)
    ctx.set_line_width(2)
    ctx.move_to(x0, yb)
    ctx.line_to(x1, yb)
    ctx.stroke()
    rgba(ctx, AMBER, a)
    ctx.set_line_width(8)
    total = len(pts) - 1
    ctx.move_to(*pts[0])
    for i in range(1, len(pts)):
        f = clamp(q * total - (i - 1))
        if f <= 0:
            break
        px, py = pts[i - 1]
        ctx.line_to(px + (pts[i][0] - px) * f, py + (pts[i][1] - py) * f)
    ctx.stroke()
    for i, ((lab, v), (px, py)) in enumerate(zip(points, pts)):
        qq = ease_out(prog(t, 0.2 + 2.2 * i / max(total, 1), 0.3))
        if qq <= 0:
            continue
        rgba(ctx, AMBER, a * qq)
        ctx.new_path()
        ctx.arc(px, py, 14, 0, 2 * math.pi)
        ctx.fill()
        text(ctx, f"${v:g}M" + ("+" if i == len(points) - 1 else ""), px, py - 36, INK, a * qq, align="center",
             face=MONO, size=46)
        _label(ctx, lab, px, yb + 50, a * qq, GREY, 22, "center")
    _src(ctx, source, a)


def rack_outline(ctx, t, d, n=12, real=2, caption="Lent against barrels it said it had bought.", source=None):
    a = fade_io(t, d)
    cols, rows = 6, 2
    for i in range(n):
        cx = 330 + (i % cols) * 252
        cy = 380 + (i // cols) * 330
        q = ease_out(prog(t, 0.1 + i * 0.06, 0.3))
        rgba(ctx, DIM, a * q)
        ctx.rectangle(cx - 120, cy + 140, 240, 16)
        ctx.fill()
        is_real = i in (2, 9)[:real]
        if is_real:
            barrel(ctx, cx, cy, 280, a * q)
        else:
            vanish = ease_in_out(prog(t, 1.2 + (i % 5) * 0.12, 0.7))
            if vanish < 1:
                barrel(ctx, cx, cy, 280, a * q * (1 - vanish))
            barrel(ctx, cx, cy, 280, a * q * vanish, outline=True)
    qc = ease_out(prog(t, 2.2, 0.4))
    text(ctx, caption, W / 2, H - 80, INK, a * qc, align="center", face=SERIF, size=40, bold=False, italic=True)
    _src(ctx, source, a)


def three_barrels(ctx, t, d, labels=("SOLD", "BORROWED", "INVENTED"), source=None):
    a = fade_io(t, d, 0.3, 0.5)
    for i, lab in enumerate(labels):
        cx = 420 + i * 540
        q = _back(prog(t, 0.2 + i * 0.7, 0.45))
        if q <= 0:
            continue
        last = i == len(labels) - 1
        barrel(ctx, cx, H / 2 - 20, 440 * (0.85 + 0.15 * clamp(q)), a * clamp(q), outline=last, glow=0 if last else 0.6)
        paper_label(ctx, cx, H / 2 + 280, 330, 96, lab, a * clamp(q), col=RED if last else INK,
                    ink=INK if last else BG, rot=(-0.04, 0.03, -0.02)[i])
        if i:
            qa = ease_out(prog(t, 0.2 + i * 0.7 - 0.25, 0.3))
            rgba(ctx, GREY, a * qa)
            ctx.set_line_width(4)
            x = cx - 270
            ctx.move_to(x - 30, H / 2 - 20)
            ctx.line_to(x + 30, H / 2 - 20)
            ctx.line_to(x + 14, H / 2 - 36)
            ctx.move_to(x + 30, H / 2 - 20)
            ctx.line_to(x + 14, H / 2 - 4)
            ctx.stroke()
    _src(ctx, source, a)


def _node(ctx, x, y, w, h, title, sub, a, col=INK, lock=False):
    rgba(ctx, DIM, a)
    ctx.rectangle(x - w / 2, y - h / 2, w, h)
    ctx.fill()
    rgba(ctx, col, a)
    ctx.set_line_width(3)
    ctx.rectangle(x - w / 2, y - h / 2, w, h)
    ctx.stroke()
    text(ctx, title, x, y + 8, col, a, align="center", face=HEAD, size=_fit(ctx, title, HEAD, 46, w - 70))
    if sub:
        _label(ctx, sub, x, y + 52, a, GREY, 20, "center", maxw=w - 30)
    if lock:
        lx, ly = x + w / 2 - 40, y - h / 2 + 34
        rgba(ctx, AMBER, a)
        ctx.rectangle(lx - 16, ly - 4, 32, 26)
        ctx.fill()
        ctx.set_line_width(5)
        ctx.new_path()
        ctx.arc(lx, ly - 6, 11, math.pi, 2 * math.pi)
        ctx.stroke()


def money_flow(ctx, t, d, stage_at=(0.3, 1.4, 2.6, 3.8), source=None, v=0):
    """Investor $20M -> new account (head of finance cut off) -> Grant Sidney -> $7.5M shown to the lender."""
    a = fade_io(t, d)
    xs = [260, 760, 1260, 1700]
    y = H / 2 - 40
    nodes = [("INVESTOR", "$20M · FEB 2025", INK, False), ("NEW ACCOUNT", "FINANCE CHIEF CUT OFF", AMBER, True),
             ("GRANT SIDNEY", "THE COUPLE'S COMPANY", RED, False), ("THE LENDER", "SHOWN $7.5M", INK, False)]
    for i, (ti, su, col, lk) in enumerate(nodes):
        q = ease_out(prog(t, stage_at[i] if i < len(stage_at) else 9, 0.4))
        if q <= 0:
            continue
        _node(ctx, xs[i], y + (1 - q) * 30, 340 if i else 300, 170, ti, su, a * q, col, lk)
        if i:
            qa = ease_in_out(prog(t, stage_at[i] - 0.2, 0.6))
            x0, x1 = xs[i - 1] + (150 if i > 1 else 150), xs[i] - 170
            rgba(ctx, AMBER if i < 3 else GREY, a)
            ctx.set_line_width(6)
            if i == 3:
                ctx.set_dash([12, 10])
            ctx.move_to(x0, y)
            ctx.line_to(x0 + (x1 - x0) * qa, y)
            ctx.stroke()
            ctx.set_dash([])
            # money pulse running along the arrow
            px = x0 + (x1 - x0) * ((t * 0.8) % 1.0)
            if qa >= 1 and i < 3:
                rgba(ctx, AMBER, a)
                ctx.new_path()
                ctx.arc(px, y, 9, 0, 2 * math.pi)
                ctx.fill()
    q = ease_out(prog(t, stage_at[-1] + 0.6, 0.4))
    text(ctx, "As the Weavers' own money.", W / 2, H - 170, INK, a * q, align="center", face=SERIF, size=44,
         bold=False, italic=True)
    _src(ctx, source, a)


def stamp_timeline(ctx, t, d, items, title=None, source=None, every=0.9):
    """items: [(date, text, red?)] stamped one after another along a line."""
    a = fade_io(t, d)
    if title:
        _label(ctx, title, 200, 200, a, GREY, 26)
    n = len(items)
    x0, x1, y = 260, W - 260, H / 2 + 40
    rgba(ctx, INK, a * 0.25)
    ctx.set_line_width(3)
    ctx.move_to(x0 - 40, y)
    ctx.line_to(x1 + 40, y)
    ctx.stroke()
    for i, (date, s, red) in enumerate(items):
        x = x0 + (x1 - x0) * (i / max(n - 1, 1))
        q = _back(prog(t, 0.3 + i * every, 0.3))
        if q <= 0:
            continue
        col = RED if red else AMBER
        rgba(ctx, col, a * clamp(q))
        ctx.new_path()
        ctx.arc(x, y, 12, 0, 2 * math.pi)
        ctx.fill()
        up = i % 2 == 0
        ctx.save()
        ctx.translate(x, y - 150 if up else y + 150)
        ctx.rotate((-0.05, 0.04, -0.03, 0.05)[i % 4])
        sc = 1.6 - 0.6 * clamp(q)
        ctx.scale(sc, sc)
        rgba(ctx, col, a * clamp(q))
        ctx.set_line_width(4)
        ctx.rectangle(-170, -52, 340, 104)
        ctx.stroke()
        text(ctx, date, 0, -10, col, a * clamp(q), align="center", face=MONO, size=28)
        text(ctx, s, 0, 32, INK, a * clamp(q), align="center", face=HEAD, size=_fit(ctx, s, HEAD, 34, 300))
        ctx.restore()
    _src(ctx, source, a)


def counts_board(ctx, t, d, rows, n=6, source=None):
    a = fade_io(t, d)
    _label(ctx, "MANHATTAN FEDERAL COURT · THE INDICTMENT", W / 2, 200, a, GREY, 26, "center")
    for i in range(n):
        q = _back(prog(t, 0.15 + i * 0.12, 0.3))
        x = W / 2 - (n - 1) * 70 + i * 140
        rgba(ctx, AMBER, a * clamp(q))
        ctx.rectangle(x - 50, 280, 100, 130)
        ctx.fill()
        text(ctx, str(i + 1), x, 370, BG, a * clamp(q), align="center", face=MONO, size=60)
    _label(ctx, "COUNTS", W / 2, 470, a * ease_out(prog(t, 1.0, 0.3)), AMBER, 24, "center")
    for i, (at, s) in enumerate(rows):
        q = ease_out(prog(t, at, 0.4))
        text(ctx, s, W / 2, 620 + i * 100, INK, a * q, align="center", face=HEAD, size=64)
    _src(ctx, source, a)


def fact_split(ctx, t, d, left, right, at=1.5, source=None):
    """Two halves. left = (kicker, line, verdict), right = (kicker, line, verdict)."""
    a = fade_io(t, d)
    for i, (kick, line, verdict) in enumerate((left, right)):
        q = ease_out(prog(t, 0.2 if i == 0 else at, 0.5))
        x = W / 4 if i == 0 else 3 * W / 4
        rgba(ctx, DIM, a * q)
        ctx.rectangle(x - 400, 220, 800, 640)
        ctx.fill()
        _label(ctx, kick, x, 300, a * q, GREY, 24, "center")
        text(ctx, line, x, 470, INK, a * q, align="center", face=HEAD, size=60)
        col = AMBER if i == 1 else GREY
        qv = _back(prog(t, (0.9 if i == 0 else at + 0.7), 0.3))
        if qv > 0:
            paper_label(ctx, x, 680, 400, 110, verdict, a * clamp(qv), col=col, ink=BG, rot=(-0.04, 0.03)[i])
    _src(ctx, source, a)


def count_up(ctx, t, d, value, prefix="$", suffix="M", caption="", count_for=1.0, color=None, source=None, v=0):
    """Big number in DM Mono counting up; v changes the layout (left / centre / under a rule)."""
    a = fade_io(t, d)
    col = color or AMBER
    q = ease_out(prog(t, 0.15, count_for))
    val = value * q
    s = f"{prefix}{val:,.1f}{suffix}" if value < 10 and value != int(value) else f"{prefix}{val:,.0f}{suffix}"
    if v == 0:
        text(ctx, s, W / 2, H / 2 + 60, col, a, align="center", face=MONO, size=200)
        _label(ctx, caption, W / 2, H / 2 + 160, a * ease_out(prog(t, 0.5, 0.4)), GREY, 28, "center")
    elif v == 1:
        text(ctx, s, 200, H / 2 + 40, col, a, face=MONO, size=220)
        rgba(ctx, col, a)
        ctx.rectangle(200, H / 2 + 90, 520 * q, 6)
        ctx.fill()
        _label(ctx, caption, 200, H / 2 + 160, a, GREY, 28)
    elif v == 4:     # caption column on the left, the number on the right, a cream rule between
        for j, ln in enumerate(caption.split(" · ")):
            _label(ctx, ln, 200, H / 2 - 60 + j * 44, a, GREY if j else AMBER, 26, maxw=720)
        rgba(ctx, INK, a * 0.4)
        ctx.rectangle(200, H / 2 + 60, 620 * q, 3)
        ctx.fill()
        text(ctx, s, W - 180, H / 2 + 80, col, a, align="right", face=MONO, size=190)
    elif v == 3:     # the number over a crowd of small investors
        text(ctx, s, W / 2, 380, col, a, align="center", face=MONO, size=170)
        _label(ctx, caption, W / 2, 470, a, GREY, 26, "center")
        for i in range(60):
            qi = ease_out(prog(t, 0.4 + i * 0.03, 0.3))
            x = 330 + (i % 20) * 66
            y = 620 + (i // 20) * 120
            rgba(ctx, INK, a * qi * 0.8)
            ctx.new_path()
            ctx.arc(x, y, 14, 0, 2 * math.pi)
            ctx.fill()
            ctx.rectangle(x - 18, y + 22, 36, 50)
            ctx.fill()
    else:
        _label(ctx, caption, W / 2, H / 2 - 160, a, GREY, 28, "center")
        rgba(ctx, INK, a * 0.3)
        ctx.rectangle(W / 2 - 400, H / 2 - 120, 800, 3)
        ctx.fill()
        text(ctx, s, W / 2, H / 2 + 100, col, a, align="center", face=MONO, size=190)
    _src(ctx, source, a)


def chapter_label(ctx, t, d, title, kicker, v=0):
    """Three more chapter cards: a bottle label, a ledger heading, a rubber stamp."""
    a = fade_io(t, d, 0.25, 0.3)
    q = _back(prog(t, 0.1, 0.45))
    if v == 0:      # a bottle label, cream, with a thin double border
        w, h = 1000, 440
        ctx.save()
        ctx.translate(W / 2, H / 2)
        ctx.scale(0.9 + 0.1 * clamp(q), 0.9 + 0.1 * clamp(q))
        rgba(ctx, INK, a)
        ctx.rectangle(-w / 2, -h / 2, w, h)
        ctx.fill()
        rgba(ctx, BG, a)
        ctx.set_line_width(3)
        ctx.rectangle(-w / 2 + 20, -h / 2 + 20, w - 40, h - 40)
        ctx.stroke()
        ctx.rectangle(-w / 2 + 30, -h / 2 + 30, w - 60, h - 60)
        ctx.stroke()
        _label(ctx, kicker, 0, -90, a, OAK, 26, "center")
        text(ctx, title, 0, 50, BG, a, align="center", face=HEAD, size=110)
        ctx.restore()
    elif v == 1:    # a ledger heading: ruled lines, the title written in, a red margin
        for k in range(9):
            rgba(ctx, INK, a * 0.12)
            ctx.rectangle(160, 260 + k * 70, W - 320, 2)
            ctx.fill()
        rgba(ctx, RED, a * 0.5)
        ctx.rectangle(330, 220, 3, 640)
        ctx.fill()
        _label(ctx, kicker, 380, 400, a, AMBER, 28)
        reveal = ease_out(prog(t, 0.2, 0.9))
        ctx.save()
        ctx.rectangle(370, 420, (W - 600) * reveal, 200)
        ctx.clip()
        text(ctx, title, 380, 560, INK, a, face=HEAD, size=130, italic=True)
        ctx.restore()
    else:           # a rubber stamp hitting the page
        ctx.save()
        ctx.translate(W / 2, H / 2)
        ctx.rotate(-0.06)
        sc = 1.8 - 0.8 * clamp(q)
        ctx.scale(sc, sc)
        rgba(ctx, AMBER, a * clamp(q * 2))
        ctx.set_line_width(8)
        ctx.rectangle(-560, -150, 1120, 300)
        ctx.stroke()
        _label(ctx, kicker, 0, -70, a * clamp(q * 2), AMBER, 26, "center")
        tsz = _fit(ctx, title.upper(), HEAD, 110, 1000)
        text(ctx, title.upper(), 0, 70, AMBER, a * clamp(q * 2), align="center", face=HEAD, size=tsz)
        ctx.restore()


def paper_note(ctx, t, d, title, items=(), stamp=None, stamp_at=1.0, v=0, source=None):
    """A cream sheet on the desk. v=0: a list written in, line by line; v=1: a loan page a red stamp lands on."""
    a = fade_io(t, d)
    rot = -0.03 if v == 0 else 0.025
    ctx.save()
    ctx.translate(W / 2, H / 2 + 10)
    ctx.rotate(rot)
    rgba(ctx, (0, 0, 0), a * 0.4)
    ctx.rectangle(-440 + 14, -380 + 18, 880, 760)
    ctx.fill()
    rgba(ctx, INK, a)
    ctx.rectangle(-440, -380, 880, 760)
    ctx.fill()
    _label(ctx, title, 0, -300, a, OAK, 24, "center", maxw=800)
    for k in range(9):
        rgba(ctx, OAK, a * 0.18)
        ctx.rectangle(-380, -220 + k * 64, 760, 2)
        ctx.fill()
    for i, (at, s) in enumerate(items):
        q = ease_out(prog(t, at, 0.5))
        ctx.save()
        ctx.rectangle(-380, -230 + i * 128, 760 * q, 110)
        ctx.clip()
        text(ctx, s, -360, -150 + i * 128, BG, a, face=HEAD, size=58, italic=True)
        ctx.restore()
    if stamp:
        q = _back(prog(t, stamp_at, 0.3))
        if q > 0:
            ctx.save()
            ctx.rotate(-0.2)
            sc = 1.7 - 0.7 * clamp(q)
            ctx.scale(sc, sc)
            rgba(ctx, RED, a * clamp(q * 2) * 0.9)
            ctx.set_line_width(9)
            ctx.rectangle(-300, -95, 600, 190)
            ctx.stroke()
            for j, line in enumerate(stamp.split("\n")):
                text(ctx, line, 0, -10 + j * 80, RED, a * clamp(q * 2) * 0.9, align="center", face=HEAD, size=72)
            ctx.restore()
    ctx.restore()
    _src(ctx, source, a)
