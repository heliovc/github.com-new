import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
OUT = os.path.join(R.HERE, "out/ep24"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP24: a giant Earth (Jupiter-sized) rising on the right with a dashed Jupiter outline, the real Earth as a small marble at its foot;
# bold "EARTH" / gold "×11" + red badge "YOU WEIGH 11×"
img = R.background(0.0); W, H = img.size
d = ImageDraw.Draw(img)
cx, cy, rj = 1430, 600, 470
for k in range(0, 360, 5):
    a0, a1 = math.radians(k), math.radians(k + 2.6)
    d.line([(cx + (rj + 22) * math.cos(a0), cy + (rj + 22) * math.sin(a0)), (cx + (rj + 22) * math.cos(a1), cy + (rj + 22) * math.sin(a1))], fill=(226, 178, 118), width=8)
R.paste_c(img, R.earth_sprite(rj, light=(-0.9, -0.3)), cx, cy)
R.paste_c(img, R.earth_sprite(43, light=(-0.9, -0.3)), 860, 960)
d = ImageDraw.Draw(img)
d.text((860, 1035), "real Earth", font=F(36, "Bold"), fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("EARTH", (255, 255, 255), 140, 150), ("×11", (255, 200, 80), 230, 345)]:
    d.text((48, y + 8), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=8, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 520, 560, 625], 20, fill=(240, 72, 60))
d.text((298, 573), "YOU WEIGH 11×", font=F(62, "Black"), fill=(255, 255, 255), anchor="mm")
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
