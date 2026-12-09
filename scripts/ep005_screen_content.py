"""Draw content on the blank screens of the ep. 005 illustrations (owner rule: no blank screen).

Each screen: flat content rendered with PIL, warped into the screen quad (perspective), and pasted only where the
original pixels look like the blank screen (low saturation, close to the screen's own colour), so fingers and
frames stay on top. The untouched original is kept as <name>_blank.jpg; re-running starts from it.
Usage: python3 scripts/ep005_screen_content.py
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG = os.path.join(ROOT, "illustrations", "ep005", "img")
FB = os.path.join(ROOT, "fonts", "NotoSansMono-Bold.ttf")
FR = os.path.join(ROOT, "fonts", "NotoSansMono-Regular.ttf")
COP = (224, 122, 63)
INK = (232, 236, 240)
GREY = (140, 150, 160)


def f(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size)


def coeffs(dst, src):
    """PIL PERSPECTIVE coefficients mapping output (dst quad) back to input (src rectangle)."""
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); b.append(v)
    return np.linalg.solve(np.array(A, float), np.array(b, float)).tolist()


def lock_screen(w, h):
    im = Image.new("RGB", (w, h), (18, 24, 34)); d = ImageDraw.Draw(im)
    d.text((w / 2, h * 0.13), "Fri 10 October", font=f(int(w * 0.07), False), fill=GREY, anchor="mm")
    d.text((w / 2, h * 0.24), "20:50", font=f(int(w * 0.26)), fill=INK, anchor="mm")
    y = h * 0.42
    d.rounded_rectangle((w * 0.06, y, w * 0.94, y + h * 0.13), radius=int(w * 0.05), fill=(44, 52, 64))
    d.text((w * 0.11, y + h * 0.035), "TRUTH SOCIAL · now", font=f(int(w * 0.05), False), fill=GREY, anchor="lm")
    d.text((w * 0.11, y + h * 0.085), "New post", font=f(int(w * 0.07)), fill=INK, anchor="lm")
    d.text((w / 2, h * 0.94), "ILLUSTRATIVE", font=f(int(w * 0.045), False), fill=(90, 98, 108), anchor="mm")
    return im


def lock_landscape(w, h):
    im = Image.new("RGB", (w, h), (18, 24, 34)); d = ImageDraw.Draw(im)
    d.text((w * 0.06, h * 0.22), "Fri 10 October", font=f(int(h * 0.09), False), fill=GREY, anchor="lm")
    d.text((w * 0.06, h * 0.5), "20:50", font=f(int(h * 0.28)), fill=INK, anchor="lm")
    y = h * 0.34
    d.rounded_rectangle((w * 0.52, y, w * 0.92, y + h * 0.36), radius=int(h * 0.06), fill=(44, 52, 64))
    d.text((w * 0.55, y + h * 0.11), "TRUTH SOCIAL · now", font=f(int(h * 0.07), False), fill=GREY, anchor="lm")
    d.text((w * 0.55, y + h * 0.25), "New post", font=f(int(h * 0.1)), fill=INK, anchor="lm")
    d.text((w * 0.06, h * 0.88), "ILLUSTRATIVE", font=f(int(h * 0.055), False), fill=(90, 98, 108), anchor="lm")
    return im


def balance_app(w, h):
    im = Image.new("RGB", (w, h), (14, 18, 24)); d = ImageDraw.Draw(im)
    d.text((w * 0.08, h * 0.08), "FUTURES ACCOUNT", font=f(int(w * 0.06), False), fill=GREY, anchor="lm")
    d.text((w * 0.08, h * 0.2), "Balance", font=f(int(w * 0.07), False), fill=GREY, anchor="lm")
    d.text((w * 0.08, h * 0.3), "0.00", font=f(int(w * 0.22)), fill=(240, 70, 75), anchor="lm")
    d.text((w * 0.08, h * 0.39), "USDT", font=f(int(w * 0.07)), fill=INK, anchor="lm")
    for i in range(4):
        y = h * (0.5 + i * 0.09)
        d.rounded_rectangle((w * 0.08, y, w * 0.92, y + h * 0.06), radius=8, fill=(30, 36, 46))
        d.text((w * 0.12, y + h * 0.03), "LIQUIDATED", font=f(int(w * 0.05)), fill=(240, 70, 75), anchor="lm")
    d.text((w / 2, h * 0.95), "ILLUSTRATIVE", font=f(int(w * 0.045), False), fill=(90, 98, 108), anchor="mm")
    return im


def connect_page(w, h):
    im = Image.new("RGB", (w, h), (16, 20, 28)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, h * 0.08), fill=(26, 32, 42))
    d.text((w * 0.04, h * 0.04), "TRADE", font=f(int(h * 0.04)), fill=GREY, anchor="lm")
    d.rounded_rectangle((w * 0.62, h * 0.015, w * 0.96, h * 0.065), radius=10, fill=COP)
    d.text((w * 0.79, h * 0.04), "0xb317…83ae", font=f(int(h * 0.032)), fill=(20, 16, 12), anchor="mm")
    d.text((w * 0.5, h * 0.33), "Wallet connected", font=f(int(h * 0.07)), fill=INK, anchor="mm")
    d.text((w * 0.5, h * 0.44), "No account form. No ID.", font=f(int(h * 0.045), False), fill=GREY, anchor="mm")
    d.text((w * 0.5, h * 0.9), "ILLUSTRATIVE", font=f(int(h * 0.03), False), fill=(90, 98, 108), anchor="mm")
    return im


def deposit_screen(w, h):
    im = Image.new("RGB", (w, h), (16, 21, 30)); d = ImageDraw.Draw(im)
    d.text((w * 0.06, h * 0.12), "ACCOUNT 0xb317…83ae", font=f(int(h * 0.055), False), fill=GREY, anchor="lm")
    d.text((w * 0.06, h * 0.3), "DEPOSIT", font=f(int(h * 0.07)), fill=COP, anchor="lm")
    d.text((w * 0.06, h * 0.5), "+$80,000,000", font=f(int(h * 0.16)), fill=INK, anchor="lm")
    d.text((w * 0.06, h * 0.68), "9 OCT 2025 · 16:39 UTC", font=f(int(h * 0.06), False), fill=GREY, anchor="lm")
    d.text((w * 0.94, h * 0.9), "ILLUSTRATIVE", font=f(int(h * 0.04), False), fill=(90, 98, 108), anchor="rm")
    return im


def trade_screen(kind):
    def build(w, h):
        import random
        rnd = random.Random(hash(kind) % 1000)
        im = Image.new("RGB", (w, h), (14, 19, 27)); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, w, h * 0.12), fill=(24, 30, 40))
        d.text((w * 0.03, h * 0.06), kind, font=f(int(h * 0.07)), fill=INK, anchor="lm")
        d.text((w * 0.97, h * 0.06), "ILLUSTRATIVE", font=f(int(h * 0.045), False), fill=(90, 98, 108), anchor="rm")
        if kind.startswith("POSITION"):
            for i, (k, v, c) in enumerate([("SIDE", "SHORT", (240, 70, 75)), ("ASSET", "BTC", INK),
                                            ("MARGIN", "CROSS", INK), ("PnL", "+", (120, 210, 150))]):
                y = h * (0.26 + i * 0.17)
                d.text((w * 0.06, y), k, font=f(int(h * 0.07), False), fill=GREY, anchor="lm")
                d.text((w * 0.94, y), v, font=f(int(h * 0.1)), fill=c, anchor="rm")
            return im
        if kind.startswith("ORDER"):
            for i in range(9):
                y = h * (0.2 + i * 0.085)
                bw = w * (0.15 + rnd.random() * 0.55)
                col = (120, 50, 52) if i < 4 else (40, 90, 70)
                d.rectangle((w - bw, y, w * 0.97, y + h * 0.06), fill=col)
            return im
        # falling price line
        n = 60; pts = []; v = 0.25
        for i in range(n):
            v += rnd.uniform(-0.006, 0.012) * (1 if i < n * 0.55 else 2.6)
            pts.append((w * (0.04 + 0.92 * i / (n - 1)), h * (0.2 + min(0.72, v))))
        for gy in range(4):
            yy = h * (0.25 + gy * 0.18); d.line((0, yy, w, yy), fill=(30, 38, 50), width=2)
        d.line(pts, fill=COP, width=max(3, int(h * 0.012)))
        return im
    return build


def lcd(w, h):
    im = Image.new("RGB", (w, h), (20, 26, 22)); d = ImageDraw.Draw(im)
    d.text((w * 0.94, h * 0.55), "9,999,999", font=f(int(h * 0.62)), fill=(150, 220, 170), anchor="rm")
    return im


def post_compose(w, h):
    im = Image.new("RGB", (w, h), (232, 238, 244)); d = ImageDraw.Draw(im)
    for i in range(5):
        y = h * (0.15 + i * 0.1)
        d.rectangle((w * 0.1, y, w * (0.9 if i < 4 else 0.55), y + h * 0.04), fill=(120, 130, 142))
    d.rounded_rectangle((w * 0.55, h * 0.8, w * 0.9, h * 0.88), radius=6, fill=(40, 60, 90))
    return im


# name: (quad TL,TR,BR,BL in image pixels, content builder, content size)
SCREENS = {
    "c3_trader_back": None,
    "t1_deposit_desk": ([(492, 226), (1294, 226), (1294, 650), (492, 650)], deposit_screen, (1000, 530), 60, 90, (730, 408, 1050, 448)),
    "t4_phone_marble": ([(410, 636), (1210, 436), (1530, 544), (680, 800)], lock_landscape, (820, 340)),
    "d4_phone_sofa": ([(826, 302), (1012, 326), (842, 722), (690, 698)], balance_app, (360, 760)),
    "a4_wallet_laptop": ([(660, 0), (1920, 0), (1920, 300), (784, 524)], connect_page, (1400, 560)),
    "e2_counting_machine": ([(612, 398), (940, 368), (956, 444), (632, 482)], lcd, (600, 150)),
    "f2_reply_typing": ([(928, 466), (972, 458), (1036, 572), (994, 580)], post_compose, (100, 210), 120, 160),
}


def apply(name, quad, build, size, smax=40, dmax=70, clear=None):
    src = os.path.join(IMG, name + ".jpg")
    blank = os.path.join(IMG, name + "_blank.jpg")
    if not os.path.exists(blank):
        os.rename(src, blank)
    base = Image.open(blank).convert("RGB")
    W, H = base.size
    w, h = size
    content = build(w, h)
    warped = content.transform((W, H), Image.PERSPECTIVE, coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)]),
                               Image.BICUBIC)
    poly = Image.new("L", (W, H), 0)
    ImageDraw.Draw(poly).polygon(quad, fill=255)
    if clear:  # paint over a bright placeholder mark on the screen before measuring it
        x0, y0, x1, y1 = clear
        a = np.array(base); a[y0:y1, x0:x1] = np.median(a[y0 - 30:y0 - 10, x0:x1].reshape(-1, 3), axis=0)
        base = Image.fromarray(a)
    arr = np.asarray(base, dtype=np.float32)
    pm = np.asarray(poly) > 0
    sat = arr.max(axis=2) - arr.min(axis=2)
    ref = np.median(arr[pm], axis=0)
    dist = np.sqrt(((arr - ref) ** 2).sum(axis=2))
    screen = pm & (sat < smax) & (dist < dmax)
    m = Image.fromarray((screen * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))
    m = np.asarray(m, dtype=np.float32)[..., None] / 255.0 * 0.92
    # keep the original glass sheen on top: screen-lit content, then a little of the old highlights
    out = arr * (1 - m) + np.asarray(warped, dtype=np.float32) * m
    out = out + np.clip(arr - ref, 0, None) * m * 0.35
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(src, quality=93)
    print(name, f"{screen.sum()} px")


def red_monitors(name="d12_floor_aftermath"):
    """Row of small uniform red monitors: each gets a falling price line and a LIQUIDATED tag (auto-detected boxes)."""
    from scipy import ndimage
    src = os.path.join(IMG, name + ".jpg"); blank = os.path.join(IMG, name + "_blank.jpg")
    if not os.path.exists(blank):
        os.rename(src, blank)
    base = Image.open(blank).convert("RGB")
    arr = np.asarray(base, dtype=np.float32)
    r, g, b = arr[..., 0], arr[..., 1], arr[..., 2]
    red = (r > 140) & (r - g > 60) & (r - b > 50)
    red[:200] = False; red[480:] = False
    lab, n = ndimage.label(ndimage.binary_opening(red, iterations=2))
    out = arr.copy(); k = 0
    for i, sl in enumerate(ndimage.find_objects(lab)):
        ys, xs = sl
        w, h = xs.stop - xs.start, ys.stop - ys.start
        if w < 60 or h < 40:
            continue
        k += 1
        reg = arr[ys, xs]; m = (lab[ys, xs] == i + 1)
        col = np.median(reg[m], axis=0)
        im = Image.new("RGB", (w, h), tuple(int(c) for c in col)); d = ImageDraw.Draw(im)
        dark = tuple(int(c * 0.45) for c in col); lite = (255, 225, 215)
        for gx in range(0, w, max(12, w // 6)):
            d.line([(gx, 0), (gx, h)], fill=tuple(int(c * 0.85) for c in col))
        pts, y = [], h * 0.22
        rng = np.random.default_rng(k)
        for j in range(9):
            x = int(w * 0.08 + j * w * 0.84 / 8)
            y = y + (h * 0.02 if j < 5 else h * 0.12) + rng.uniform(-h * 0.03, h * 0.03)
            pts.append((x, int(min(y, h * 0.78))))
        d.line(pts, fill=lite, width=max(2, h // 30))
        d.rectangle([int(w * .08), int(h * .82), int(w * .62), int(h * .95)], fill=dark)
        ft = f(max(8, h // 9))
        d.text((int(w * .1), int(h * .82)), "LIQ", font=ft, fill=lite)
        im = im.filter(ImageFilter.GaussianBlur(0.8))
        mm = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
        mm = np.asarray(mm, dtype=np.float32)[..., None] / 255.0 * 0.85
        out[ys, xs] = reg * (1 - mm) + np.asarray(im, dtype=np.float32) * mm
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(src, quality=93)
    print(name, k, "monitors")


def notice_sheet(w, h):
    im = Image.new("RGB", (w, h), (236, 234, 226)); d = ImageDraw.Draw(im)
    ink = (60, 62, 66); soft = (160, 160, 158)
    d.text((60, 110), "ANNOUNCEMENT", font=f(54), fill=ink)
    d.text((60, 190), "6 OCTOBER 2025", font=f(30, False), fill=(150, 80, 40))
    d.text((60, 245), "Collateral pricing update", font=f(34, False), fill=ink)
    y = 340
    for j in range(16):
        d.rectangle([60, y, 60 + int((w - 120) * (0.55 + 0.45 * ((j * 37) % 10) / 10)), y + 12], fill=soft)
        y += 44 if j % 5 != 4 else 70
    d.text((60, h - 70), "ILLUSTRATIVE", font=f(24, False), fill=soft)
    return im


def shade_like_blank(name, quad):
    """Re-apply the lamp falloff of the original paper on top of the drawn content."""
    src = os.path.join(IMG, name + ".jpg"); blank = os.path.join(IMG, name + "_blank.jpg")
    a = np.asarray(Image.open(blank).convert("RGB"), dtype=np.float32)
    o = np.asarray(Image.open(src).convert("RGB"), dtype=np.float32)
    poly = Image.new("L", a.shape[1::-1], 0); ImageDraw.Draw(poly).polygon(quad, fill=255)
    pm = np.asarray(poly) > 0
    lum = a.mean(axis=2); ref = np.percentile(lum[pm], 95)
    k = np.clip(lum / ref, 0.3, 1.05)[..., None]
    k = np.where(pm[..., None], k, 1.0)
    Image.fromarray(np.clip(o * k, 0, 255).astype(np.uint8)).save(src, quality=93)


MULTI = {"c3_trader_back": [
    ([(30, 22), (600, 22), (600, 296), (30, 296)], trade_screen("BTC-PERP · 1H"), (900, 430)),
    ([(680, 22), (1252, 22), (1252, 296), (680, 296)], trade_screen("ORDER BOOK"), (900, 430)),
    ([(1332, 22), (1908, 22), (1908, 296), (1332, 296)], trade_screen("ETH-PERP · 1H"), (900, 430)),
    ([(22, 402), (600, 402), (600, 684), (22, 684)], trade_screen("POSITION"), (900, 440)),
    ([(670, 400), (1252, 400), (1252, 684), (670, 684)], trade_screen("BTC-PERP · 5M"), (900, 440)),
    ([(1330, 400), (1908, 400), (1908, 684), (1330, 684)], trade_screen("ORDER BOOK · ETH"), (900, 440))]}


def apply_multi(name, screens, smax=70, dmax=230):
    src = os.path.join(IMG, name + ".jpg")
    blank = os.path.join(IMG, name + "_blank.jpg")
    if not os.path.exists(blank):
        os.rename(src, blank)
    base = Image.open(blank).convert("RGB")
    W, H = base.size
    arr = np.asarray(base, dtype=np.float32)
    out = arr.copy()
    for quad, build, (w, h) in screens:
        content = build(w, h)
        warped = np.asarray(content.transform((W, H), Image.PERSPECTIVE,
                                              coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)]), Image.BICUBIC),
                            dtype=np.float32)
        poly = Image.new("L", (W, H), 0)
        ImageDraw.Draw(poly).polygon(quad, fill=255)
        pm = np.asarray(poly) > 0
        sat = arr.max(axis=2) - arr.min(axis=2)
        ref = np.median(arr[pm], axis=0)
        dist = np.sqrt(((arr - ref) ** 2).sum(axis=2))
        screen = pm & (sat < smax) & (dist < dmax) & (arr.mean(axis=2) > 45)
        m = Image.fromarray((screen * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(
            ImageFilter.GaussianBlur(1.5))
        m = np.asarray(m, dtype=np.float32)[..., None] / 255.0 * 0.9
        out = out * (1 - m) + warped * m + np.clip(arr - ref, 0, None) * m * 0.25
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(src, quality=93)
    print(name, "multi")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        only = sys.argv[1:]
        if "d12_floor_aftermath" in only: red_monitors()
        if "b1_pinned_notice" in only: apply("b1_pinned_notice", [(290,128),(742,222),(808,958),(304,990)], notice_sheet, (900, 1400), smax=60, dmax=120); shade_like_blank("b1_pinned_notice", [(290,128),(742,222),(808,958),(304,990)])
        sys.exit()
    red_monitors()
    apply("b1_pinned_notice", [(290,128),(742,222),(808,958),(304,990)], notice_sheet, (900, 1400), smax=60, dmax=120); shade_like_blank("b1_pinned_notice", [(290,128),(742,222),(808,958),(304,990)])
    for n, args in SCREENS.items():
        if n in MULTI:
            apply_multi(n, MULTI[n])
        else:
            apply(n, *args)
