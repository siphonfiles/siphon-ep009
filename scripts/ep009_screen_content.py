"""Draw the investor email on the blank phone screen of b9_email_glow (rule: no empty screens).
Flat content rendered with PIL, warped onto the screen quad with OpenCV. Original kept as *_blank.jpg."""
import os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

IMG = sys.argv[1] if len(sys.argv) > 1 else "illustrations/ep009/img"
FONTS = "fonts"
name = "b9_email_glow"
src = os.path.join(IMG, name + ".jpg")
blank = os.path.join(IMG, name + "_blank.jpg")
if not os.path.exists(blank):
    os.rename(src, blank)
im = cv2.imread(blank)
k = 1.024
quad = np.float32([[798, 692], [1232, 806], [957, 861], [572, 737]]) * k   # far-left, far-right, near-right, near-left

Wf, Hf = 1300, 560
flat = Image.new("RGB", (Wf, Hf), (236, 241, 244))
d = ImageDraw.Draw(flat)
def F(n, s):
    try:
        return ImageFont.truetype(os.path.join(FONTS, n), s)
    except OSError:
        return ImageFont.load_default()
d.rectangle([0, 0, Wf, 70], fill=(40, 62, 92))
d.text((30, 14), "Inbox", font=F("DMMono-Medium.ttf", 38), fill=(240, 240, 240))
d.text((Wf - 330, 20), "MAY 2021", font=F("DMMono-Regular.ttf", 32), fill=(200, 210, 220))
d.text((30, 95), "To: Investors", font=F("DMMono-Regular.ttf", 34), fill=(90, 100, 110))
d.text((30, 150), "Another record quarter", font=F("CormorantGaramond.ttf", 70), fill=(20, 24, 30))
d.text((30, 240), "Triple-digit growth, again.", font=F("CormorantGaramond.ttf", 52), fill=(60, 66, 72))
for i in range(4):
    d.rectangle([30, 330 + i * 42, 30 + (1120 if i < 3 else 620), 346 + i * 42], fill=(185, 192, 198))
d.text((Wf - 330, Hf - 60), "ILLUSTRATIVE", font=F("DMMono-Regular.ttf", 30), fill=(150, 80, 70))
flat = cv2.GaussianBlur(np.array(flat)[:, :, ::-1], (0, 0), 2.2)

M = cv2.getPerspectiveTransform(np.float32([[0, 0], [Wf, 0], [Wf, Hf], [0, Hf]]), quad)
warp = cv2.warpPerspective(flat, M, (im.shape[1], im.shape[0]), flags=cv2.INTER_LINEAR)
mask = np.zeros(im.shape[:2], np.uint8)
inset = quad.mean(0) + (quad - quad.mean(0)) * 0.985
cv2.fillConvexPoly(mask, inset.astype(np.int32), 255)
mask = cv2.GaussianBlur(mask, (5, 5), 0).astype(np.float32)[..., None] / 255
glow = warp.astype(np.float32) * 0.92 + 18
out = im.astype(np.float32) * (1 - mask) + glow * mask
cv2.imwrite(src, np.clip(out, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 90])
print("wrote", src)
