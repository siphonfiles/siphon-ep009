"""Scene templates for ep. 007 (forced sellers, Bitcoin crash 3-5 Dec 2026). No Thomas on screen.

leverage_bar   $10,000 of your money controls $100,000; a line under the bet; the price crosses it
cascade        price falling through stacked liquidation bands, each band adding to a running total
loan_gauge     loan-to-value meter: 74% start, 87% liquidation, a 12-hour clock when the call comes
etf_bars       daily spot-ETF flows as bars hanging below zero
wallet_arc     one wallet: bought in 2022, a paper gain at the top, every coin sent to an exchange
split_verdict  two readings of the same market that do not agree
"""
import math

from engine import (W, H, AMBER, INK, GREY, DIM, RED, MONO,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, source_tag)


def _label(ctx, s, x, y, a, col=GREY, size=26, align="left"):
    text(ctx, s, x, y, col, a, align=align, face=MONO, size=size, bold=False, tracking=6)


def _money(v):
    if v >= 1e9:
        return f"${v / 1e9:.2f}B"
    if v >= 1e6:
        return f"${v / 1e6:.0f}M"
    return f"${v:,.0f}"


# ---------------------------------------------------------------------------------------------------------
def leverage_bar(ctx, t, d, own=10_000, size=100_000, cross_at=None, source=None):
    a = fade_io(t, d)
    _label(ctx, "BORROWED MONEY · 10×", 200, 200, a, GREY, 26)
    q1 = ease_out(prog(t, 0.2, 0.6))
    q2 = ease_out(prog(t, 1.0, 1.0))
    x0, y0, full = 200, 330, W - 400
    rgba(ctx, AMBER, a * q1)
    ctx.rectangle(x0, y0, full * own / size, 110)
    ctx.fill()
    text(ctx, _money(own), x0, y0 - 24, AMBER, a * q1, size=56)
    _label(ctx, "YOUR MONEY", x0, y0 + 150, a * q1, AMBER, 22)
    rgba(ctx, INK, a * q2 * 0.25)
    ctx.rectangle(x0 + full * own / size, y0, (full - full * own / size) * q2, 110)
    ctx.fill()
    text(ctx, _money(size), x0 + full, y0 - 24, INK, a * q2, align="right", size=56)
    _label(ctx, "THE POSITION YOU CONTROL", x0 + full, y0 + 150, a * q2, GREY, 22, "right")
    # the line under the bet
    ca = cross_at if cross_at is not None else max(d - 2.4, 2.6)
    q3 = ease_out(prog(t, 2.2, 0.6))
    ly = 690
    rgba(ctx, RED, a * q3 * 0.9)
    ctx.set_line_width(3)
    ctx.set_dash([16, 12])
    ctx.move_to(x0, ly)
    ctx.line_to(x0 + full, ly)
    ctx.stroke()
    ctx.set_dash([])
    _label(ctx, "LIQUIDATION LINE · ABOUT 10% BELOW YOUR ENTRY", x0, ly - 22, a * q3, RED, 22)
    # the price
    qp = ease_in_out(prog(t, 2.6, max(ca - 2.6, 0.6)))
    py = 560 + qp * 200
    rgba(ctx, INK, a * q3)
    ctx.set_line_width(4)
    ctx.move_to(x0, 560)
    for i in range(1, 41):
        f = i / 40 * qp
        ctx.line_to(x0 + full * i / 40 * max(qp, 0.02), 560 + f * 200 + math.sin(i * 1.7) * 10 * (1 - f))
    ctx.stroke()
    if py >= ly:
        k = ease_out(prog(t, ca, 0.4))
        text(ctx, "CLOSED FOR YOU", W / 2, 880, RED, a * k, align="center", size=72)
    if source:
        source_tag(ctx, source, a)


# ---------------------------------------------------------------------------------------------------------
def cascade(ctx, t, d, start=47500, low=42000, total=2.36e9, people=448_000, label="FRIDAY 4 DECEMBER · ONE HOUR",
            source=None):
    """Price axis on the left, bands of liquidation orders stacked down it; the price falls and each band it
    crosses bursts and adds to the total on the right."""
    import random as _r
    a = fade_io(t, d)
    _label(ctx, label, 160, 170, a, GREY, 24)
    X0, X1, Y0, Y1 = 300, 1150, 240, 900
    rnd = _r.Random(7)
    bands = []
    for k in range(18):
        f = (k + 0.5) / 18
        bands.append((f, rnd.uniform(0.35, 1.0)))
    weights = sum(w for _, w in bands)
    q = ease_in_out(prog(t, 0.5, max(d - 2.2, 1.2)))
    for k, (f, w) in enumerate(bands):
        y = Y0 + f * (Y1 - Y0)
        crossed = q >= f
        since = (q - f) * 8 if crossed else 0
        if crossed:
            al = max(0.0, 1 - since) * 0.9
            col = RED
            wid = (X1 - X0) * w * (1 + since * 0.4)
        else:
            al, col, wid = 0.35, AMBER, (X1 - X0) * w
        rgba(ctx, col, a * al)
        ctx.rectangle(X0, y - 9, wid, 18)
        ctx.fill()
    # axis + price marker
    rgba(ctx, GREY, a * 0.6)
    ctx.rectangle(X0 - 6, Y0 - 20, 2, Y1 - Y0 + 40)
    ctx.fill()
    price = start + (low - start) * q
    py = Y0 + q * (Y1 - Y0)
    text(ctx, f"${price:,.0f}", X0 - 24, py + 12, INK, a, align="right", size=34)
    rgba(ctx, INK, a)
    ctx.set_line_width(3)
    ctx.move_to(X0 - 14, py)
    ctx.line_to(X1 + 40, py)
    ctx.stroke()
    done = sum(w for f, w in bands if q >= f) / weights
    text(ctx, _money(total * done), W - 160, 420, RED, a, align="right", size=110)
    _label(ctx, "BETS CLOSED BY THE EXCHANGES", W - 160, 470, a, GREY, 22, "right")
    text(ctx, f"{int(people * done):,}", W - 160, 640, INK, a, align="right", size=80)
    _label(ctx, "TRADERS", W - 160, 685, a, GREY, 22, "right")
    _label(ctx, "BAND SIZES ILLUSTRATIVE · TOTALS FROM COINGLASS", 160, H - 110, a * 0.8, GREY, 18)
    if source:
        source_tag(ctx, source, a)


# ---------------------------------------------------------------------------------------------------------
def loan_gauge(ctx, t, d, rise_at=1.0, call_at=None, source=None):
    """A loan-to-value meter rising from 74%; at the call a 12:00:00 clock starts; 87% marked as the line."""
    a = fade_io(t, d)
    _label(ctx, "BLOCKCHAIN.COM LOAN · TRUMP MEDIA · SEC FILING", W / 2, 180, a, GREY, 24, "center")
    cx, cy, R = W / 2 - 260, 600, 300
    lo, hi = 60.0, 100.0
    ang = lambda v: math.pi + (v - lo) / (hi - lo) * math.pi
    rgba(ctx, DIM, a)
    ctx.set_line_width(40)
    ctx.arc(cx, cy, R, math.pi, 2 * math.pi)
    ctx.stroke()
    for v, col, lab in ((74, AMBER, "74% START"), (87, RED, "87% LENDER MAY SELL")):
        th = ang(v)
        rgba(ctx, col, a)
        ctx.set_line_width(6)
        ctx.move_to(cx + (R - 40) * math.cos(th), cy + (R - 40) * math.sin(th))
        ctx.line_to(cx + (R + 40) * math.cos(th), cy + (R + 40) * math.sin(th))
        ctx.stroke()
        _label(ctx, lab, cx + (R + 60) * math.cos(th), cy + (R + 60) * math.sin(th), a, col, 22,
               "left" if math.cos(th) > -0.2 else "right")
    ca = call_at if call_at is not None else d * 0.55
    q = ease_in_out(prog(t, rise_at, max(ca - rise_at, 0.8)))
    val = 74 + q * 10
    th = ang(val)
    rgba(ctx, AMBER if val < 80 else RED, a)
    ctx.set_line_width(40)
    ctx.arc(cx, cy, R, math.pi, th)
    ctx.stroke()
    rgba(ctx, INK, a)
    ctx.set_line_width(6)
    ctx.move_to(cx, cy)
    ctx.line_to(cx + (R - 70) * math.cos(th), cy + (R - 70) * math.sin(th))
    ctx.stroke()
    text(ctx, f"{val:.0f}%", cx, cy + 110, INK, a, align="center", size=88)
    _label(ctx, "DEBT ÷ VALUE OF THE BITCOIN", cx, cy + 160, a, GREY, 20, "center")
    k = ease_out(prog(t, ca, 0.5))
    if k > 0:
        left = max(0.0, 12 * 3600 - (t - ca) * 900)
        hh, mm, ss = int(left // 3600), int(left % 3600 // 60), int(left % 60)
        _label(ctx, "MARGIN CALL · TIME TO CURE", W - 200, 470, a * k, RED, 24, "right")
        text(ctx, f"{hh:02d}:{mm:02d}:{ss:02d}", W - 200, 580, RED, a * k, align="right", face=MONO, size=96,
             bold=False)
        _label(ctx, "CLOCK SPED UP FOR THE VIDEO", W - 200, 630, a * k * 0.8, GREY, 18, "right")
    if source:
        source_tag(ctx, source, a)


# ---------------------------------------------------------------------------------------------------------
def etf_bars(ctx, t, d, rows, title="US SPOT BITCOIN FUNDS · NET FLOWS", source=None):
    """rows: [(label, musd, highlight)] negative bars hanging under a zero line."""
    a = fade_io(t, d)
    _label(ctx, title, W / 2, 200, a, GREY, 26, "center")
    n = len(rows)
    bw, gap = 300, 160
    x0 = W / 2 - (n * bw + (n - 1) * gap) / 2
    top = 330
    rgba(ctx, GREY, a * 0.7)
    ctx.rectangle(x0 - 60, top, n * bw + (n - 1) * gap + 120, 2)
    ctx.fill()
    _label(ctx, "0", x0 - 80, top + 8, a, GREY, 20, "right")
    for i, (lab, m, hl) in enumerate(rows):
        q = ease_out(prog(t, 0.4 + i * 0.7, 1.0))
        x = x0 + i * (bw + gap)
        h = 500 * abs(m) / 800 * q
        rgba(ctx, RED, a * (0.95 if hl else 0.7))
        ctx.rectangle(x, top + 4, bw, h)
        ctx.fill()
        text(ctx, f"−${abs(m) * q:,.0f}M", x + bw / 2, top + h + 72, RED if hl else INK, a * q, align="center", size=58)
        _label(ctx, lab, x + bw / 2, top - 26, a, INK, 26, "center")
    if source:
        source_tag(ctx, source, a)


# ---------------------------------------------------------------------------------------------------------
def wallet_arc(ctx, t, d, steps, source=None):
    """steps: [(t_at, label, value_text, colour, x_frac, y_frac)] points joined by a line, revealed in turn."""
    a = fade_io(t, d)
    _label(ctx, "ONE WALLET · 502 BTC", 200, 200, a, GREY, 26)
    X0, X1, Y0, Y1 = 260, W - 260, 300, 860
    pts = [(X0 + xf * (X1 - X0), Y1 - yf * (Y1 - Y0)) for *_, xf, yf in steps]
    for i, (at, lab, val, col, xf, yf) in enumerate(steps):
        q = ease_out(prog(t, at, 0.6))
        if q <= 0:
            continue
        x, y = pts[i]
        if i > 0:
            px, py = pts[i - 1]
            rgba(ctx, col, a * 0.9)
            ctx.set_line_width(4)
            ctx.move_to(px, py)
            ctx.line_to(px + (x - px) * q, py + (y - py) * q)
            ctx.stroke()
        rgba(ctx, col, a * q)
        ctx.arc(x, y, 12, 0, 2 * math.pi)
        ctx.fill()
        up = yf < 0.5
        text(ctx, val, x, y + (-40 if not up else 90), col, a * q, align="center", size=52)
        _label(ctx, lab, x, y + (-96 if not up else 130), a * q, GREY, 20, "center")
    _label(ctx, "VALUES APPROXIMATE · ON-CHAIN TRACKER", 200, H - 110, a * 0.8, GREY, 18)
    if source:
        source_tag(ctx, source, a)


# ---------------------------------------------------------------------------------------------------------
def split_verdict(ctx, t, d, left, right, at=1.2, source=None):
    """Two readings side by side: left=(kicker, big, sub), right=(kicker, big, sub); a '≠' between them."""
    a = fade_io(t, d)
    q1 = ease_out(prog(t, 0.3, 0.6))
    q2 = ease_out(prog(t, at, 0.6))
    for (k, big, sub), x, q, col in ((left, W * 0.28, q1, AMBER), (right, W * 0.72, q2, RED)):
        _label(ctx, k, x, 380, a * q, GREY, 24, "center")
        text(ctx, big, x, 520, col, a * q, align="center", size=96)
        _label(ctx, sub, x, 580, a * q, GREY, 22, "center")
    q3 = ease_out(prog(t, at + 0.8, 0.5))
    text(ctx, "≠", W / 2, 520, INK, a * q3, align="center", size=120)
    _label(ctx, "AS OF 5 DECEMBER 2026 · UNRESOLVED", W / 2, 780, a * q3, INK, 24, "center")
    if source:
        source_tag(ctx, source, a)
