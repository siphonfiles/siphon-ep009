"""Ep. 006 thumbnails with Thomas (HF assets in presenter/thumb_ep006): 1280x720, Anton.
Usage: ANTON=/path/Anton-Regular.ttf python3 thumbnails/make_ep006_thomas.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = "presenter/thumb_ep006"; OUT = "thumbnails/ep006"; os.makedirs(OUT, exist_ok=True)
ANTON = os.environ.get("ANTON", "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf")
W, H = 1280, 720
RED, WHITE, GOLD, BLUE = (235, 40, 40), (255, 255, 255), (255, 196, 60), (76, 155, 255)

def font(s): return ImageFont.truetype(ANTON, s)

def bg(name, flip=False, dark=0.85):
    im = Image.open(f"{D}/bg_{name}.png").convert("RGB").resize((W, H), Image.LANCZOS)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return ImageEnhance.Brightness(im).enhance(dark)

def thomas(name, h, flip=False):
    im = Image.open(f"{D}/cut/thomas_{name}_cut.png").convert("RGBA")
    bbox = im.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox(); im = im.crop(bbox)
    im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def glow_paste(canvas, fg, xy, color=(0, 0, 0), radius=18, alpha=200):
    sh = Image.new("RGBA", fg.size, color + (0,)); sh.putalpha(fg.getchannel("A").point(lambda a: min(alpha, a)))
    sh = sh.filter(ImageFilter.GaussianBlur(radius))
    canvas.alpha_composite(sh, (xy[0] - 6, xy[1] + 6)); canvas.alpha_composite(fg, xy)

def text(d, xy, s, size, fill, stroke=8, sc=(0, 0, 0), anchor="la"):
    d.text(xy, s, font=font(size), fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor)

def tag(d, x, y, s, size, bgc, fg=WHITE, pad=14):
    f = font(size); l, t, r, b = d.textbbox((x, y), s, font=f)
    d.rectangle((l - pad, t - pad // 2, r + pad, b + pad // 2), fill=bgc); d.text((x, y), s, font=f, fill=fg)

def vignette(c, strength=150):
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    dm.ellipse((-W * 0.25, -H * 0.35, W * 1.25, H * 1.35), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(120)).point(lambda v: 255 - v)
    dark = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dark.putalpha(m.point(lambda v: v * strength // 255))
    c.alpha_composite(dark)

# E: coin shattering (left) + stunned Thomas (right) + CRASH bottom-left
c = bg("coin_shatter").convert("RGBA"); vignette(c)
t = thomas("stunned", 690); glow_paste(c, t, (W - t.width + 40, H - t.height + 10))
d = ImageDraw.Draw(c)
text(d, (40, 380), "BITCOIN", 92, WHITE, 6)
text(d, (30, 455), "CRASH", 190, RED, 10)
tag(d, 455, 395, "$41K", 76, (12, 14, 18), GOLD)
c.convert("RGB").save(f"{OUT}/ep006_thumb_E_coin_crash_stunned.jpg", quality=92)

# F: red arrow through glass (left) + skeptic Thomas (right) + "CRASH #487?"
c = bg("red_candle").convert("RGBA"); vignette(c, 120)
t = thomas("skeptic", 700); glow_paste(c, t, (W - t.width + 30, H - t.height + 10))
d = ImageDraw.Draw(c)
text(d, (36, 24), "BITCOIN", 90, WHITE, 6)
text(d, (30, 110), "CRASH", 200, RED, 10)
text(d, (36, 360), "AGAIN?", 116, WHITE, 8)
tag(d, 420, 60, "$41K", 64, RED, WHITE)
c.convert("RGB").save(f"{OUT}/ep006_thumb_F_arrow_crash_again_skeptic.jpg", quality=92)

print("ok")
