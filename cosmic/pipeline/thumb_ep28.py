import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
import render as R
OUT = os.path.join(R.HERE, "out/ep28"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP28: dusk harbour, a giant Jupiter rising behind the skyline, the real Moon at the SAME scale (41× narrower) circled; "JUPITER" /
# "AS OUR MOON" + badge "41 MOONS WIDE"
W, H = 1920, 1080; hy = 820
g = np.linspace(0, 1, H)[:, None, None]
sky = np.array((10, 12, 40), np.float32) * (1 - g) + np.array((150, 80, 110), np.float32) * g
img = Image.fromarray(np.broadcast_to(sky, (H, W, 3)).astype(np.uint8)).convert("RGBA")
cx, cy, r = 1330, 600, 480
R.paste_c(img, R.radial(1500, [(0, (255, 210, 160, 90)), (1, (255, 160, 120, 0))]), cx, cy)
R.paste_c(img, R.gas28(r, "jupiter"), cx, cy)
img.alpha_composite(R.city28())
d = ImageDraw.Draw(img); d.rectangle([0, hy, W, H], fill=(14, 10, 24))
mr = r / 41.4; mx, my = 860, 250
R.paste_c(img, R.moon8(max(4, int(mr * 1.6))), mx, my)
d = ImageDraw.Draw(img); d.ellipse([mx - 46, my - 46, mx + 46, my + 46], outline=(120, 240, 160), width=8)
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
d.text((573 * 1280 / 1920, 250 * 720 / 1080 + 55), "THE MOON", font=F(34, "Black"), fill=(120, 240, 160), anchor="mm", stroke_width=5, stroke_fill=(8, 10, 22))
for txt, col, sz, y in [("JUPITER", (255, 255, 255), 150, 330), ("AS OUR MOON", (255, 200, 110), 88, 455)]:
    d.text((48, y + 8), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=8, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 560, 520, 650], 20, fill=(230, 80, 170))
d.text((278, 605), "41 MOONS WIDE", font=F(52, "Black"), fill=(255, 255, 255), anchor="mm")
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
