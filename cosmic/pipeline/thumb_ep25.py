import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
OUT = os.path.join(R.HERE, "out/ep25"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP25: dashed outline of the real Earth (huge) on the right; inside it, a Moon-sized Earth and the Moon side by side, SAME size;
# bold "EARTH" / violet "×0.27" + red badge "THE MOON LEAVES"
img = R.background(0.0); W, H = img.size
d = ImageDraw.Draw(img)
cx, cy, re_ = 1400, 560, 470
for k in range(0, 360, 5):
    a0, a1 = math.radians(k), math.radians(k + 2.6)
    d.line([(cx + re_ * math.cos(a0), cy + re_ * math.sin(a0)), (cx + re_ * math.cos(a1), cy + re_ * math.sin(a1))], fill=(110, 170, 255), width=8)
rs = int(re_ * 0.2727)
R.paste_c(img, R.earth_sprite(rs, light=(-0.9, -0.3)), cx - 150, cy + 60)
R.paste_c(img, R.moon8(rs), cx + 170, cy + 60)
d = ImageDraw.Draw(img)
d.text((cx, cy - 300), "real Earth", font=F(44, "Bold"), fill=(150, 195, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
d.text((cx - 150, cy + 220), "Earth", font=F(40, "Bold"), fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
d.text((cx + 170, cy + 220), "Moon", font=F(40, "Bold"), fill=(255, 255, 255), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("EARTH", (255, 255, 255), 140, 150), ("×0.27", (190, 140, 255), 200, 335)]:
    d.text((48, y + 8), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=8, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 515, 620, 620], 20, fill=(240, 72, 60))
d.text((328, 568), "THE MOON LEAVES", font=F(58, "Black"), fill=(255, 255, 255), anchor="mm")
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
