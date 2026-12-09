"""Ep. 008: aceeași imagine (hoțul care pleacă), patru texte diferite. Doar CPU."""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else "thumbnails/ep008"
FONT = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
W, H = 1280, 720
WHITE = (245, 242, 235)
GOLD = (232, 178, 64)

VARIANTS = {
    "A_lock_held": [("THE LOCK", WHITE), ("HELD.", GOLD)],
    "B_didnt_need": [("THEY", WHITE), ("DIDN'T", WHITE), ("NEED TO.", GOLD)],
    "C_15b_no_hack": [("$1.5B.", GOLD), ("NO HACK.", WHITE)],
    "D_wrong_door": [("WRONG", WHITE), ("DOOR.", GOLD)],
}


def base():
    img = Image.open(SRC).convert("RGB").resize((W, H), Image.LANCZOS)
    grad = Image.new("L", (W, H))
    gd = ImageDraw.Draw(grad)
    for x in range(W):
        t = max(0.0, (x - W * 0.45) / (W * 0.55))
        gd.line([(x, 0), (x, H)], fill=int(190 * t ** 1.3))
    dark = Image.new("RGB", (W, H), (0, 0, 0))
    return Image.composite(dark, img, grad)


def fit_size(lines, max_w, max_h):
    for size in range(220, 60, -4):
        f = ImageFont.truetype(FONT, size)
        ws = [f.getbbox(t)[2] for t, _ in lines]
        h = len(lines) * size * 1.02
        if max(ws) <= max_w and h <= max_h:
            return f, size
    return ImageFont.truetype(FONT, 64), 64


for name, lines in VARIANTS.items():
    img = base()
    f, size = fit_size(lines, 560, 600)
    step = int(size * 1.02)
    y0 = (H - step * len(lines)) // 2
    right = W - 60
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    for i, (t, _) in enumerate(lines):
        w = f.getbbox(t)[2]
        sd.text((right - w + 6, y0 + i * step + 8), t, font=f, fill=(0, 0, 0, 200))
    shadow = shadow.filter(ImageFilter.GaussianBlur(8))
    img = Image.alpha_composite(img.convert("RGBA"), shadow).convert("RGB")
    d = ImageDraw.Draw(img)
    for i, (t, c) in enumerate(lines):
        w = f.getbbox(t)[2]
        d.text((right - w, y0 + i * step), t, font=f, fill=c,
               stroke_width=3, stroke_fill=(10, 10, 12))
    img.save(f"{OUT}/ep008_thumb_thief_{name}.jpg", quality=92)
    print(name, size)
