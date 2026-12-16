import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
OUT = os.path.join(R.HERE, "out/ep27"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP27: big Earth on the right at night side lit, the Moon's empty dashed outline with a red cross; text "NO MOON" / "NO 24-HOUR DAY"
img = R.background(0.0); W, H = img.size
cx, cy = 1460, 470
R.paste_c(img, R.radial(1100, [(0, (90, 150, 255, 120)), (1, (40, 80, 200, 0))]), cx, cy)
R.paste_c(img, R.earth24(380), cx, cy)
d = ImageDraw.Draw(img)
mx, my, mr = 1180, 900, 110
R._dashcircle25(d, mx, my, mr, (200, 215, 240), 6, 10)
d.line([(mx - 80, my - 80), (mx + 80, my + 80)], fill=(255, 90, 80), width=22); d.line([(mx - 80, my + 80), (mx + 80, my - 80)], fill=(255, 90, 80), width=22)
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("NO MOON", (255, 255, 255), 150, 250), ("= NO 24H DAY", (255, 190, 90), 104, 420)]:
    d.text((48, y + 8), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=8, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 545, 640, 640], 20, fill=(150, 120, 255))
d.text((338, 593), "50× DARKER NIGHTS", font=F(50, "Black"), fill=(12, 10, 30), anchor="mm")
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
