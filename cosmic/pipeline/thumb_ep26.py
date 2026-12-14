import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
OUT = os.path.join(R.HERE, "out/ep26"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP26: dashed outline of the real Sun (huge, faint orange) on the right; at its centre a black hole with an ultraviolet photon ring;
# Earth on its orbit arc at left-bottom, still lit; text "SUN →" / "5.9 KM" + amber badge "EARTH STAYS PUT"
img = R.background(0.0); W, H = img.size
d = ImageDraw.Draw(img)
cx, cy, rs = 1420, 540, 480
R.paste_c(img, R.sun_sprite(rs), cx, cy, 0.22)
d = ImageDraw.Draw(img)
for k in range(0, 360, 5):
    a0, a1 = math.radians(k), math.radians(k + 2.6)
    d.line([(cx + rs * math.cos(a0), cy + rs * math.sin(a0)), (cx + rs * math.cos(a1), cy + rs * math.sin(a1))], fill=(255, 170, 70), width=8)
R._bhdot26(img, cx, cy, 120, 0.8)
d = ImageDraw.Draw(img)
d.text((cx, cy + rs - 60), "the Sun's real size", font=F(44, "Bold"), fill=(255, 200, 130), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("THE SUN =", (255, 255, 255), 120, 150), ("5.9 KM", (190, 140, 255), 210, 335)]:
    d.text((48, y + 8), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=8, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 515, 610, 620], 20, fill=(255, 176, 60))
d.text((323, 568), "EARTH STAYS PUT", font=F(58, "Black"), fill=(20, 12, 30), anchor="mm")
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
