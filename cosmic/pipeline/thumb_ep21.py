import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
OUT = os.path.join(R.HERE, "out/ep21"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP21: the violet observable-universe sphere on the right packed with Earth discs (2-D slice), one big Earth breaking out in front;
# bold "HOW MANY" / "EARTHS?" + amber "A 60-DIGIT NUMBER"
img = R.background(0.0); W, H = img.size
cx, cy, r = 1420, 560, 470
R.paste_c(img, R._web21spr().resize((2 * r + 80, 2 * r + 80)), cx, cy)
lay = R._packlayer21(26.0, r - 30, "thumb")
img.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))
R.paste_c(img, R.earth_sprite(170), 980, 800)
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("HOW MANY", (255, 255, 255), 112, 170), ("EARTHS?", (120, 240, 200), 150, 320)]:
    d.text((46, y + 7), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=7, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 470, 560, 560], 18, fill=(255, 190, 80))
d.text((298, 515), "60 DIGITS", font=F(70, "Black"), fill=(20, 14, 10), anchor="mm")
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
