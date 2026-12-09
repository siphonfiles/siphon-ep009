"""Ep. 009 (Uncle Nearest): thumbnail-uri din ilustrațiile episodului, doar CPU (PIL).
Un punct focal (butoiul), 2-4 cuvinte, un singur accent roșu."""
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

IMG = "illustrations/ep009/img"
OUT = sys.argv[1] if len(sys.argv) > 1 else "thumbnails/ep009"
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
MONO = "fonts/DMMono-Medium.ttf"
W, H = 1280, 720
WHITE = (245, 240, 230)
RED = (226, 58, 46)
AMBER = (217, 142, 50)

# name: (image, lines [(text, color)], kicker, side)
VARIANTS = {
    "A_never_sold": ("t1_single_barrel", [("$250M", RED), ("NEVER", WHITE), ("SOLD?", WHITE)], "UNCLE NEAREST", "right"),
    "B_only_on_paper": ("t2_ledger_barrel", [("ONLY ON", WHITE), ("PAPER?", RED)], "UNCLE NEAREST · $250M", "top"),
    "D_billion_on_paper": ("t1_single_barrel", [("$1.1B", WHITE), ("WHISKEY", WHITE), ("ON PAPER?", RED)], "UNCLE NEAREST", "right"),
    "C_where_barrels": ("t1_single_barrel", [("WHERE ARE", WHITE), ("THE", WHITE), ("BARRELS?", RED)], "UNCLE NEAREST · $250M", "right"),
}


def shade(img, side):
    g = Image.new("L", (W, H))
    d = ImageDraw.Draw(g)
    if side == "right":
        for x in range(W):
            t = max(0.0, (x - W * 0.42) / (W * 0.58))
            d.line([(x, 0), (x, H)], fill=int(205 * t ** 1.2))
    else:
        for y in range(H):
            t = max(0.0, 1 - y / (H * 0.55))
            d.line([(0, y), (W, y)], fill=int(215 * t ** 1.1))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, g)


def fit(lines, max_w, max_h):
    for size in range(240, 60, -4):
        f = ImageFont.truetype(FONT, size)
        ws = [f.getbbox(t)[2] for t, _ in lines]
        if max(ws) <= max_w and len(lines) * size * 1.0 <= max_h:
            return f, size
    return ImageFont.truetype(FONT, 64), 64


os.makedirs(OUT, exist_ok=True)
for name, (src, lines, kicker, side) in VARIANTS.items():
    img = Image.open(f"{IMG}/{src}.jpg").convert("RGB")
    if side == "right":   # push the barrel to the left third so the text never covers it
        z = 1.25
        img = img.resize((int(W * z), int(H * z)), Image.LANCZOS)
        img = img.crop((380, int(H * (z - 1) * 0.6), 380 + W, int(H * (z - 1) * 0.6) + H))
    else:
        img = img.resize((W, H), Image.LANCZOS)
    img = shade(img, side)
    if side == "right":
        f, size = fit(lines, 560, 520)
        step = int(size * 1.0)
        y0 = (H - step * len(lines)) // 2 + 30
        xs = [W - 60 - f.getbbox(t)[2] for t, _ in lines]
        ky, kx_right = y0 - 50, W - 64
    else:
        f, size = fit(lines, 1100, 300)
        step = int(size * 1.0)
        y0 = 70
        xs = [(W - f.getbbox(t)[2]) // 2 for t, _ in lines]
        ky, kx_right = None, None
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    for (t, _), x, i in zip(lines, xs, range(len(lines))):
        sd.text((x + 6, y0 + i * step + 8), t, font=f, fill=(0, 0, 0, 210))
    img = Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(9))).convert("RGB")
    d = ImageDraw.Draw(img)
    for (t, c), x, i in zip(lines, xs, range(len(lines))):
        d.text((x, y0 + i * step), t, font=f, fill=c, stroke_width=3, stroke_fill=(10, 8, 6))
    kf = ImageFont.truetype(MONO, 30)
    if side == "right":
        kw = kf.getbbox(kicker)[2]
        d.text((kx_right - kw, ky), kicker, font=kf, fill=AMBER)
    else:
        kw = kf.getbbox(kicker)[2]
        d.text(((W - kw) // 2, H - 70), kicker, font=kf, fill=AMBER, stroke_width=2, stroke_fill=(0, 0, 0))
    img.save(f"{OUT}/ep009_thumb_{name}.jpg", quality=92)
    print(name, size)
