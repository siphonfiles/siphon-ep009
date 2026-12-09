"""Ep. 006 thumbnail options, drawn entirely in code (no illustration today, no logos, no faces).
A: the crash line falling + UNDER $41K + IS THIS TIME DIFFERENT?
B: an open padlock over the elliptic curve + AI vs BITCOIN / THE LOCK
C: 486 TIMES DECLARED DEAD + IS THIS #487?
Usage: ANTON=/path/Anton-Regular.ttf python3 thumbnails/make_ep006_options.py
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
BG = (11, 14, 19)
BLUE = (76, 155, 255)
RED = (255, 74, 79)
INK = (236, 239, 244)
GREY = (132, 142, 156)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ep006")
ANTON = os.environ.get("ANTON", "/tmp/Anton-Regular.ttf")
MONO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "NotoSansMono-Bold.ttf")


def font(size, mono=False):
    return ImageFont.truetype(MONO if mono or not os.path.exists(ANTON) else ANTON, size)


def base():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # faint curve y^2 = x^3 + 7
    for sign in (1, -1):
        pts = []
        x = -1.91
        while x < 4.0:
            y = sign * math.sqrt(max(x ** 3 + 7, 0))
            pts.append((900 + x * 70, 360 - y * 44))
            x += 0.01
        d.line(pts, fill=(30, 46, 70), width=4)
    # vignette
    v = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(v)
    vd.ellipse((-300, -250, W + 300, H + 250), fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160))
    return Image.composite(im, Image.new("RGB", (W, H), (4, 5, 8)), v)


def glow_text(im, xy, s, f, fill, glow=None, anchor="la"):
    if glow:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).text(xy, s, font=f, fill=glow + (200,), anchor=anchor)
        g = g.filter(ImageFilter.GaussianBlur(18))
        im.paste(g, (0, 0), g)
    ImageDraw.Draw(im).text(xy, s, font=f, fill=fill, anchor=anchor)


def option_a():
    im = base()
    d = ImageDraw.Draw(im)
    rnd = random.Random(4)
    pts, y = [], 150.0
    for i in range(36):
        x = 880 + i * 11
        y += rnd.uniform(-6, 22) if i < 30 else 40
        pts.append((x, y))
    d.line(pts, fill=RED, width=10, joint="curve")
    d.ellipse((pts[-1][0] - 14, pts[-1][1] - 14, pts[-1][0] + 14, pts[-1][1] + 14), fill=RED)
    glow_text(im, (60, 70), "BITCOIN", font(96), INK)
    glow_text(im, (60, 170), "UNDER $41K", font(170), RED, glow=RED)
    glow_text(im, (60, 450), "IS THIS TIME", font(104), INK)
    glow_text(im, (60, 570), "DIFFERENT?", font(120), BLUE, glow=BLUE)
    return im


def padlock(d, cx, cy, s, col, open_=True):
    bw, bh = 220 * s, 180 * s
    d.rounded_rectangle((cx - bw / 2, cy, cx + bw / 2, cy + bh), 22 * s, fill=col)
    sh = 34 * s
    left = cx - bw / 2 + 40 * s
    right = cx + bw / 2 - 40 * s
    lift = 70 * s if open_ else 0
    d.arc((left, cy - 150 * s - lift, right, cy + 60 * s - lift), 180, 360, fill=col, width=int(sh))
    d.line((left + sh / 2, cy - 45 * s - lift, left + sh / 2, cy + 10 * s), fill=col, width=int(sh)) if not open_ else \
        d.line((left + sh / 2, cy - 45 * s - lift, left + sh / 2, cy - 30 * s), fill=col, width=int(sh))
    d.line((right - sh / 2, cy - 45 * s - lift, right - sh / 2, cy + 10 * s), fill=col, width=int(sh))
    d.ellipse((cx - 22 * s, cy + 60 * s, cx + 22 * s, cy + 104 * s), fill=BG)
    d.rectangle((cx - 9 * s, cy + 90 * s, cx + 9 * s, cy + 140 * s), fill=BG)


def option_b():
    im = base()
    d = ImageDraw.Draw(im)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    padlock(ImageDraw.Draw(g), 940, 330, 1.25, BLUE + (255,), open_=True)
    gb = g.filter(ImageFilter.GaussianBlur(24))
    im.paste(gb, (0, 0), gb)
    im.paste(g, (0, 0), g)
    glow_text(im, (60, 90), "AI vs.", font(120), INK)
    glow_text(im, (60, 230), "BITCOIN", font(170), BLUE, glow=BLUE)
    glow_text(im, (60, 470), "DID THE", font(96), INK)
    glow_text(im, (60, 575), "LOCK BREAK?", font(110), RED, glow=RED)
    return im


def option_c():
    im = base()
    d = ImageDraw.Draw(im)
    for i in range(80):
        x = 700 + (i % 20) * 26
        y = 470 + (i // 20) * 50
        d.line((x, y, x, y + 36), fill=(70, 78, 92), width=5)
        if (i + 1) % 5 == 0:
            d.line((x - 110, y + 30, x + 8, y + 6), fill=(70, 78, 92), width=5)
    glow_text(im, (60, 40), "486", font(300), INK)
    glow_text(im, (60, 380), "TIMES DECLARED DEAD", font(78), GREY)
    glow_text(im, (60, 500), "IS THIS #487?", font(120), RED, glow=RED)
    return im


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for k, fn in (("A_crash_41666_different", option_a), ("B_ai_vs_bitcoin_lock", option_b),
                  ("C_486_dead", option_c)):
        im = fn()
        im.save(os.path.join(OUT, f"ep006_thumb_{k}.jpg"), quality=92)
        print("wrote", k)
