"""Scene templates for ep. 006 (the AI-cryptography scare, 2-5 Dec 2026). No Thomas on screen.

x_post         a captured X post (evidence/ep006/x/*.png) on a panel, slow push-in, optional caption
btc_history    Bitcoin's crashes on a log-scale chart of approximate key prices, revealed event by event
drawdowns      peak-to-trough falls compared as bars (2014, 2018, 2022, now)
one_way_door   private key -> public key, easy one way, blocked the other
sig_bytes      signature size: 64 bytes vs a hash-based signature
exposed_coins  21M coins as a grid; the share with a public key already on-chain lights up
death_counter  a tally of obituaries counting up
"""
import math
import os

import cairo

from engine import (W, H, AMBER, INK, GREY, DIM, RED, HEAD, MONO, SERIF,
                    clamp, ease_out, ease_in_out, prog, fade_io, rgba, text, text_width,
                    wrap, rrect, source_tag)
from scenes import _panel

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
X_DIR = os.path.join(ROOT, "evidence", "ep006", "x")
_IMGS = {}


def _label(ctx, s, x, y, a, col=GREY, size=26, align="left"):
    text(ctx, s, x, y, col, a, align=align, face=MONO, size=size, bold=False, tracking=6)


def _img(name):
    if name not in _IMGS:
        path = name if os.path.isabs(name) else os.path.join(X_DIR, name)
        _IMGS[name] = cairo.ImageSurface.create_from_png(path)
    return _IMGS[name]


# ---------------------------------------------------------------------------------------------------------
def x_post(ctx, t, d, img, kicker=None, caption=None, side="center", max_h=780, max_w=1120, source=None,
           mark=None):
    """A captured post. side: center|left|right (caption goes on the free side). mark=(y0,y1) fraction band
    of the image to underline with the accent after 1 s."""
    a = fade_io(t, d, 0.35, 0.3)
    s = _img(img)
    iw, ih = s.get_width(), s.get_height()
    sc = min(max_h / ih, max_w / iw)
    if side != "center":
        sc = min(sc, 860 / iw)
    push = 1.0 + 0.035 * ease_in_out(clamp(t / max(d, 0.1)))
    w, h = iw * sc * push, ih * sc * push
    cx = {"center": W / 2, "left": 560, "right": W - 560}[side]
    cy = H / 2 + (10 if kicker else 0)
    p = ease_out(prog(t, 0.0, 0.55))
    x0, y0 = cx - w / 2, cy - h / 2 + (1 - p) * 24
    ctx.save()
    rgba(ctx, (0, 0, 0), 0.55 * a)
    rrect(ctx, x0 - 6 + 14, y0 - 6 + 18, w + 12, h + 12, 22)
    ctx.fill()
    rgba(ctx, AMBER, 0.55 * a)
    ctx.set_line_width(2)
    rrect(ctx, x0 - 6, y0 - 6, w + 12, h + 12, 22)
    ctx.stroke()
    ctx.translate(x0, y0)
    ctx.scale(sc * push, sc * push)
    rrect(ctx, 0, 0, iw, ih, 16)
    ctx.clip()
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_BEST)
    ctx.paint_with_alpha(a * p)
    ctx.restore()
    if mark:
        q = ease_out(prog(t, 1.0, 0.8))
        my = y0 + h * mark[1] + 6
        rgba(ctx, AMBER, a * 0.9)
        ctx.rectangle(x0 + 40, my, (w - 80) * q, 4)
        ctx.fill()
    if kicker:
        _label(ctx, kicker, cx if side == "center" else x0, y0 - 34, a * p, AMBER, 26,
               "center" if side == "center" else "left")
    if caption and side != "center":
        tx = 1150 if side == "left" else 120
        lines = wrap(ctx, caption, 640, HEAD, 58)
        y = H / 2 - (len(lines) - 1) * 36
        q = ease_out(prog(t, 0.5, 0.6))
        for ln in lines:
            text(ctx, ln, tx, y + (1 - q) * 14, INK, a * q, size=58)
            y += 72
    if source:
        source_tag(ctx, source, a)


# ---------------------------------------------------------------------------------------------------------
# approximate key prices (USD), year as a float; enough to show the shape, not a full price history
BTC_KEYS = [
    (2013.92, 1150), (2013.97, 520), (2014.14, 600), (2015.04, 170), (2017.20, 1250),
    (2017.70, 4900), (2017.72, 3000), (2017.96, 19700), (2018.96, 3200), (2020.15, 9000),
    (2020.20, 3850), (2020.99, 29000), (2021.28, 64000), (2021.38, 31000), (2021.86, 69000),
    (2022.86, 15500), (2024.20, 73000), (2025.77, 126000), (2026.93, 41666),
]


def btc_history(ctx, t, d, steps, source=None, title="BITCOIN · USD · LOG SCALE · APPROXIMATE KEY POINTS"):
    """steps: [(t_at, upto_index, label, sub, red)] - the line grows to point upto_index at t_at; label
    appears as a callout on that point."""
    a = fade_io(t, d, 0.4, 0.4)
    X0, X1, Y0, Y1 = 170, W - 170, 210, 900
    yr0, yr1 = 2013.5, 2027.1
    lo, hi = math.log10(100), math.log10(200000)
    px = lambda yr: X0 + (yr - yr0) / (yr1 - yr0) * (X1 - X0)
    py = lambda v: Y1 - (math.log10(v) - lo) / (hi - lo) * (Y1 - Y0)
    _label(ctx, title, X0, 150, a, GREY, 24)
    # grid
    for v, lab in ((100, "$100"), (1000, "$1K"), (10000, "$10K"), (100000, "$100K")):
        rgba(ctx, DIM, a)
        ctx.rectangle(X0, py(v), X1 - X0, 1.5)
        ctx.fill()
        _label(ctx, lab, X0 - 20, py(v) + 8, a * 0.9, GREY, 20, "right")
    for yr in range(2014, 2027, 2):
        _label(ctx, str(yr), px(yr), Y1 + 44, a * 0.9, GREY, 20, "center")
    # reveal position
    pos = 0.0
    prev_t, prev_i = 0.0, 0
    for (ts, ui, *_rest) in steps:
        if t >= ts:
            pos = float(ui)
            prev_t, prev_i = ts, ui
        else:
            seg = clamp((t - prev_t) / max(min(ts - prev_t, 1.2), 0.01))
            pos = prev_i + (ui - prev_i) * ease_in_out(seg) if t > prev_t else prev_i
            break
    pts = [(px(x), py(v)) for x, v in BTC_KEYS]
    n = int(pos)
    rgba(ctx, AMBER, a)
    ctx.set_line_width(4)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    for i in range(1, n + 1):
        x, y = pts[i]
        dn = BTC_KEYS[i][1] < BTC_KEYS[i - 1][1]
        ctx.line_to(x, y)
    frac = pos - n
    if n + 1 < len(pts) and frac > 0:
        x0, y0 = pts[n]
        x1, y1 = pts[n + 1]
        ctx.line_to(x0 + (x1 - x0) * frac, y0 + (y1 - y0) * frac)
    ctx.stroke()
    # falls in red over the amber line
    for i in range(1, n + 1):
        if BTC_KEYS[i][1] < BTC_KEYS[i - 1][1] * 0.75:
            rgba(ctx, RED, a)
            ctx.set_line_width(5)
            ctx.move_to(*pts[i - 1])
            ctx.line_to(*pts[i])
            ctx.stroke()
    # callouts: the latest is bright, earlier ones dim dots
    shown = [s for s in steps if t >= s[0] and s[2]]
    for k, (ts, ui, lab, sub, red) in enumerate(shown):
        x, y = pts[ui]
        last = k == len(shown) - 1
        col = RED if red else AMBER
        rgba(ctx, col, a * (1.0 if last else 0.5))
        ctx.arc(x, y, 9 if last else 6, 0, 2 * math.pi)
        ctx.fill()
        if last:
            q = ease_out(prog(t, ts, 0.5))
            bw = max(text_width(ctx, lab, HEAD, 46), text_width(ctx, sub or "", MONO, 22, False) + 40) + 60
            bx = min(max(x - bw / 2, 60), W - 60 - bw)
            by = y - 190 if y > 420 else y + 50
            _panel(ctx, bx, by, bw, 130, a * q, 10)
            text(ctx, lab, bx + 30, by + 62, col if red else INK, a * q, size=46)
            if sub:
                _label(ctx, sub, bx + 30, by + 104, a * q, GREY, 22)
            rgba(ctx, col, a * q * 0.6)
            ctx.set_line_width(2)
            ctx.move_to(x, y)
            ctx.line_to(x, by + (130 if by < y else 0))
            ctx.stroke()
    if source:
        source_tag(ctx, source, a)


def drawdowns(ctx, t, d, rows, source=None, title="PEAK TO BOTTOM"):
    """rows: [(label, pct, sub, highlight)] bars hanging down from a zero line."""
    a = fade_io(t, d)
    _label(ctx, title, W / 2, 190, a, GREY, 26, "center")
    n = len(rows)
    bw, gap = 230, 120
    x0 = W / 2 - (n * bw + (n - 1) * gap) / 2
    top = 280
    rgba(ctx, GREY, a * 0.6)
    ctx.rectangle(x0 - 60, top, n * bw + (n - 1) * gap + 120, 2)
    ctx.fill()
    for i, (lab, pct, sub, hl) in enumerate(rows):
        q = ease_out(prog(t, 0.3 + i * 0.45, 0.9))
        x = x0 + i * (bw + gap)
        h = 560 * pct / 100 * q
        rgba(ctx, AMBER if hl else RED, a * (0.95 if hl else 0.8))
        ctx.rectangle(x, top + 4, bw, h)
        ctx.fill()
        text(ctx, f"−{round(pct * q)}%", x + bw / 2, top + h + 70, AMBER if hl else INK, a, align="center", size=64)
        _label(ctx, lab, x + bw / 2, top - 24, a, AMBER if hl else INK, 30, "center")
        if sub:
            _label(ctx, sub, x + bw / 2, top + h + 112, a * q, GREY, 20, "center")
    if source:
        source_tag(ctx, source, a)


# ---------------------------------------------------------------------------------------------------------
def one_way_door(ctx, t, d, back_at=2.5, source=None):
    """PRIVATE KEY --easy--> PUBLIC KEY; then the way back is tried and blocked."""
    a = fade_io(t, d)
    lx, rx, y = 520, W - 520, 520
    for x, lab, val, col in ((lx, "PRIVATE KEY", "a secret number", AMBER), (rx, "PUBLIC KEY", "shown to everyone", INK)):
        _panel(ctx, x - 250, y - 120, 500, 240, a, 14)
        _label(ctx, lab, x, y - 30, a, col, 34, "center")
        _label(ctx, val, x, y + 40, a, GREY, 22, "center")
    q = ease_out(prog(t, 0.4, 0.9))
    rgba(ctx, AMBER, a)
    ctx.set_line_width(5)
    ctx.move_to(lx + 270, y - 30)
    ctx.line_to(lx + 270 + (rx - lx - 540) * q, y - 30)
    ctx.stroke()
    if q > 0.95:
        ctx.move_to(rx - 270, y - 30)
        ctx.line_to(rx - 296, y - 46)
        ctx.line_to(rx - 296, y - 14)
        ctx.close_path()
        ctx.fill()
        _label(ctx, "EASY", W / 2, y - 56, a, AMBER, 26, "center")
    r = ease_out(prog(t, back_at, 0.9))
    if t > back_at:
        rgba(ctx, GREY, a)
        ctx.set_dash([14, 10])
        ctx.set_line_width(4)
        ctx.move_to(rx - 270, y + 50)
        ctx.line_to(rx - 270 - (rx - lx - 540) * 0.5 * r, y + 50)
        ctx.stroke()
        ctx.set_dash([])
        if r > 0.95:
            cx = W / 2
            rgba(ctx, RED, a)
            ctx.set_line_width(7)
            ctx.move_to(cx - 30, y + 20)
            ctx.line_to(cx + 30, y + 80)
            ctx.move_to(cx + 30, y + 20)
            ctx.line_to(cx - 30, y + 80)
            ctx.stroke()
            _label(ctx, "BELIEVED IMPOSSIBLE", W / 2, y + 140, a, RED, 26, "center")
    if source:
        source_tag(ctx, source, a)


def sig_bytes(ctx, t, d, small=64, big=7856, big_label="SLH-DSA-128s · HASH-BASED", source=None):
    a = fade_io(t, d)
    _label(ctx, "ONE SIGNATURE · BYTES", W / 2, 200, a, GREY, 26, "center")
    full = W - 400
    q1 = ease_out(prog(t, 0.3, 0.6))
    q2 = ease_out(prog(t, 1.4, 2.2))
    y1, y2 = 380, 640
    _label(ctx, "TODAY · SCHNORR", 200, y1 - 30, a, INK, 26)
    rgba(ctx, AMBER, a)
    ctx.rectangle(200, y1, max(full * small / big, 6) * q1, 90)
    ctx.fill()
    text(ctx, f"{small}", 200 + full * small / big + 30, y1 + 68, AMBER, a * q1, size=64)
    _label(ctx, big_label, 200, y2 - 30, a, INK, 26)
    rgba(ctx, RED, a * 0.85)
    ctx.rectangle(200, y2, full * q2, 90)
    ctx.fill()
    if q2 > 0.05:
        text(ctx, f"{round(big * q2):,}", 200 + full * q2 - 24, y2 + 68, INK, a, align="right", size=64)
    if t > 3.8:
        q = ease_out(prog(t, 3.8, 0.6))
        text(ctx, f"≈ {big // small}× larger", W / 2, 880, INK, a * q, align="center", size=72)
    if source:
        source_tag(ctx, source, a)


def exposed_coins(ctx, t, d, total=21.0, exposed=(6.5, 7.0), satoshi=1.1, sat_at=3.0, source=None):
    """21 columns x 10 rows = 210 cells of 100,000 BTC each."""
    a = fade_io(t, d)
    _label(ctx, "ALL 21 MILLION BITCOIN · EACH SQUARE = 100,000", W / 2, 170, a, GREY, 24, "center")
    cols, rows = 21, 10
    cs, gap = 58, 10
    x0 = W / 2 - (cols * (cs + gap) - gap) / 2
    y0 = 230
    n_exp = int(exposed[1] * 10)
    n_sat = int(round(satoshi * 10))
    q = ease_out(prog(t, 0.6, 1.8))
    qs = ease_out(prog(t, sat_at, 0.8))
    k = 0
    for c in range(cols):
        for r in range(rows):
            idx = c * rows + r
            x, y = x0 + c * (cs + gap), y0 + r * (cs + gap)
            lit = idx < n_exp * q
            sat = idx < n_sat and qs > 0
            if sat:
                rgba(ctx, RED, a * (0.35 + 0.6 * qs))
            elif lit:
                rgba(ctx, AMBER, a * (0.85 if idx >= n_exp - 5 and idx >= int(exposed[0] * 10) else 0.9))
            else:
                rgba(ctx, DIM, a)
            rrect(ctx, x, y, cs, cs, 6)
            ctx.fill()
            k += 1
    yb = y0 + rows * (cs + gap) + 70
    text(ctx, (f"{exposed[0]:g}–{exposed[1]:g}" if exposed[0] != exposed[1] else f"{exposed[0]:g}") + " million · public key already on-chain", W / 2, yb, AMBER, a * q,
         align="center", size=48)
    if qs > 0:
        text(ctx, f"≈ {satoshi:g} million attributed to Satoshi", W / 2, yb + 70, RED, a * qs, align="center", size=40)
    if source:
        source_tag(ctx, source, a)


def death_counter(ctx, t, d, n=486, count_for=2.2, caption="times Bitcoin has been declared dead",
                  sub="BITCOINDEATHS.COM · AS OF 1 DECEMBER 2026", source=None):
    a = fade_io(t, d)
    q = ease_out(prog(t, 0.2, count_for))
    v = int(round(n * q))
    text(ctx, f"{v}", W / 2, 560, INK, a, align="center", size=260)
    text(ctx, caption, W / 2, 680, AMBER, a, align="center", size=54)
    _label(ctx, sub, W / 2, 760, a, GREY, 24, "center")
    # tally marks drifting at the bottom
    for i in range(min(v, 120)):
        x = 140 + (i % 60) * 28
        y = 900 + (i // 60) * 50
        rgba(ctx, GREY, a * 0.35)
        ctx.rectangle(x, y, 4, 36 if (i + 1) % 5 else 0)
        ctx.fill()
        if (i + 1) % 5 == 0:
            ctx.set_line_width(3)
            ctx.move_to(x - 112, y + 30)
            ctx.line_to(x + 10, y + 6)
            ctx.stroke()
    if source:
        source_tag(ctx, source, a)


def price_drop(ctx, t, d, start=54000, low=41666, minutes=35, label="FRIDAY 4 DECEMBER · EVENING, NEW YORK",
               source=None):
    """A single fast fall drawn minute by minute (illustrative path between a start and the low)."""
    import random as _r
    a = fade_io(t, d)
    _label(ctx, label, 160, 180, a, GREY, 24)
    X0, X1, Y0, Y1 = 160, W - 160, 260, 860
    rnd = _r.Random(12)
    path = [start]
    for i in range(1, minutes + 1):
        f = i / minutes
        target = start + (low - start) * (f ** 0.8)
        path.append(target + rnd.uniform(-1, 1) * 600 * (1 - f))
    path[-1] = low
    vmax, vmin = start * 1.02, low * 0.97
    q = ease_in_out(prog(t, 0.4, max(d - 1.6, 1.0)))
    upto = q * minutes
    rgba(ctx, RED, a)
    ctx.set_line_width(5)
    for i in range(int(upto) + 1):
        x = X0 + i / minutes * (X1 - X0)
        y = Y0 + (vmax - path[i]) / (vmax - vmin) * (Y1 - Y0)
        (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.stroke()
    cur = path[min(int(upto), minutes)]
    text(ctx, f"${cur:,.0f}", X1, 220, RED if upto > 1 else INK, a, align="right", size=96)
    _label(ctx, f"{int(upto)} MIN", X1, 260, a, GREY, 24, "right")
    _label(ctx, "PATH ILLUSTRATIVE · START AND LOW FROM MARKET DATA", 160, H - 110, a * 0.8, GREY, 18)
    if source:
        source_tag(ctx, source, a)


def record_board(ctx, t, d, rows, title="ON THE RECORD", source=None):
    """rows: [(t_at, left, right, colour)] - a two-column record that fills as the lines are spoken."""
    a = fade_io(t, d)
    _label(ctx, title, 200, 220, a, AMBER, 30)
    rgba(ctx, GREY, a * 0.5)
    ctx.rectangle(200, 250, W - 400, 2)
    ctx.fill()
    for i, (at, left, right, col) in enumerate(rows):
        q = ease_out(prog(t, at, 0.5))
        y = 360 + i * 150
        _label(ctx, left, 200, y, a * q, GREY, 28)
        text(ctx, right, W - 200, y + 8 + (1 - q) * 10, col, a * q, align="right", size=64)
        rgba(ctx, DIM, a * q)
        ctx.rectangle(200, y + 50, W - 400, 2)
        ctx.fill()
    if source:
        source_tag(ctx, source, a)


# ---------------------------------------------------------------------------------------------------------
CLIP_DIR = os.path.join(ROOT, "blender", "frames")
_FRAME = {}


def _frame(name, i):
    key = (name, i)
    if _FRAME.get("key") != key:
        d = os.path.join(CLIP_DIR, name)
        n = len([f for f in os.listdir(d) if f.endswith(".png")])
        i = max(1, min(n, i))
        _FRAME.clear()
        _FRAME.update(key=key, surf=cairo.ImageSurface.create_from_png(os.path.join(d, f"f_{i:04d}.png")))
    return _FRAME["surf"]


def have_clip(name):
    d = os.path.join(CLIP_DIR, name)
    return os.path.isdir(d) and any(f.endswith(".png") for f in os.listdir(d))


def clip3d(ctx, t, d, name, start=0.0, kicker=None, line=None, statement=None, source=None, fi=0.35, fo=0.35):
    """A rendered Blender clip (blender/frames/<name>/f_0001.png ... at 30 fps) with the same captions as illus."""
    a = fade_io(t, d, fi, fo)
    s = _frame(name, int((t + start) * 30) + 1)
    ctx.save()
    sc = W / s.get_width()
    ctx.scale(sc, sc)
    ctx.set_source_surface(s, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(a)
    ctx.restore()
    if kicker or line:
        g = cairo.LinearGradient(0, H * 0.42, 0, H)
        g.add_color_stop_rgba(0, 0, 0, 0, 0)
        g.add_color_stop_rgba(0.55, 0.02, 0.03, 0.05, 0.66 * a)
        g.add_color_stop_rgba(1, 0.02, 0.03, 0.05, 0.92 * a)
        ctx.set_source(g)
        ctx.paint()
        p = ease_out(prog(t, 0.3, 0.8))
        y = H - 150
        if line:
            lines = wrap(ctx, line, 1300, HEAD, 64)
            y = H - 130 - (len(lines) - 1) * 76
            for i, ln in enumerate(lines):
                text(ctx, ln, 140, y + i * 76 + (1 - p) * 16, INK, a * p, size=64)
        if kicker:
            text(ctx, kicker, 142, y - 78, AMBER, a * p, face=MONO, size=32, bold=False, tracking=7)
    if statement:
        g = cairo.LinearGradient(0, H * 0.35, 0, H)
        g.add_color_stop_rgba(0, 0, 0, 0, 0)
        g.add_color_stop_rgba(0.6, 0.02, 0.03, 0.05, 0.62 * a)
        g.add_color_stop_rgba(1, 0.02, 0.03, 0.05, 0.92 * a)
        ctx.set_source(g)
        ctx.paint()
        p = ease_out(prog(t, 0.4, 0.9))
        lines = wrap(ctx, statement, W - 400, SERIF, 68, True)
        for i, ln in enumerate(lines):
            text(ctx, ln, W / 2, H - 150 - (len(lines) - 1 - i) * 86, INK, a * p, align="center",
                 face=SERIF, size=68, italic=True)
    if source:
        source_tag(ctx, source, a)


def price_floor(ctx, t, d, label="< $41,000", sub="", source=None):
    """A floor line that gives way: the price sinks below a marked level."""
    a = fade_io(t, d)
    lvl_y = 470
    q = ease_in_out(prog(t, 0.3, 1.2))
    # the floor line, breaking in the middle
    gap = 220 * q
    rgba(ctx, GREY, 0.6 * a)
    ctx.set_line_width(3)
    ctx.move_to(220, lvl_y); ctx.line_to(W / 2 - gap / 2, lvl_y)
    ctx.move_to(W / 2 + gap / 2, lvl_y); ctx.line_to(W - 220, lvl_y)
    ctx.stroke()
    _label(ctx, "$41,000", 220, lvl_y - 18, a, GREY, 24)
    # the marker dropping through the gap
    y = lvl_y - 90 + 260 * q
    rgba(ctx, RED, a)
    ctx.new_path(); ctx.arc(W / 2, y, 14, 0, 2 * math.pi); ctx.fill()
    text(ctx, label, W / 2, 360 - 40 * (1 - q), RED, a, align="center", face=MONO, size=120)
    if sub:
        _label(ctx, sub, W / 2, 860, a * prog(t, 0.8, 0.4), GREY, 26, "center")
    if source:
        source_tag(ctx, source, a)
