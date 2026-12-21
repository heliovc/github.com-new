import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import numpy as np
import render as R
OUT = os.path.join(R.HERE, "out/ep29"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP29: hollow Earth cut open (granite shell, black cavity) on blueprint blue; a tiny person floating inside; "HOLLOW EARTH" / "YOU'D WEIGH"
# + orange badge "250 GRAMS"
W, H = 1920, 1080
img = R._grid29().copy()
cx, cy, r = 1380, 560, 470
R.paste_c(img, R.radial(1300, [(0, (255, 170, 80, 70)), (1, (255, 170, 80, 0))]), cx, cy)
pl = R.earth_sprite(r, light=(-0.8, -0.3))
# cut the right-facing half open: keep the earth sprite, punch a dark cavity and show the rock ring in the cut
img.alpha_composite(pl, (int(cx - pl.width / 2), int(cy - pl.height / 2)))
lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
d.pieslice([cx - r, cy - r, cx + r, cy + r], -60, 60, fill=(150, 118, 92, 255))
d.pieslice([cx - r + 46, cy - r + 46, cx + r - 46, cy + r - 46], -60, 60, fill=(6, 8, 16, 255))
img.alpha_composite(lay)
d = ImageDraw.Draw(img)
for ang in (-60, 60):
    a = math.radians(ang); d.line([(cx + (r - 46) * math.cos(a), cy + (r - 46) * math.sin(a)), (cx + r * math.cos(a), cy + r * math.sin(a))], fill=(200, 170, 140), width=4)
p = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); R._person24(ImageDraw.Draw(p), 150, 260, 120, (255, 255, 255))
p = p.rotate(28, resample=Image.BICUBIC); R.paste_c(img, p, cx + 230, cy - 20)
d = ImageDraw.Draw(img); d.text((cx + 240, cy + 140), "0 kg", font=F(70, "Black"), fill=(110, 230, 140), anchor="mm", stroke_width=6, stroke_fill=(6, 8, 16))
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("HOLLOW", (255, 255, 255), 150, 190), ("EARTH?", (255, 170, 80), 150, 335)]:
    d.text((48, y + 8), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=8, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 470, 520, 570], 20, fill=(230, 70, 60))
d.text((278, 520), "YOU'D WEIGH 250 g", font=F(44, "Black"), fill=(255, 255, 255), anchor="mm")
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
