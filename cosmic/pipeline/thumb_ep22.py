import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
OUT = os.path.join(R.HERE, "out/ep22"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP22: the log speedometer pinned near 1.3 million km/h on the right with motion streaks; small Earth with a "YOU" tag;
# bold "SITTING" / "STILL?" + red badge "1.3M KM/H"
img = R.background(0.0); W, H = img.size
lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
for k in range(46):
    y = 60 + k * 22; L = 300 + (k * 137) % 500
    d.line([(820 - L, y), (820, y)], fill=(90, 170, 255, 40), width=3)
img.alpha_composite(lay)
R._dial22(img, 1420, 560, 430, 1331000, (255, 85, 70))
R.paste_c(img, R.earth_sprite(95, light=(-1, 0)), 860, 860)
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("SITTING", (255, 255, 255), 128, 160), ("STILL?", (255, 95, 75), 160, 320)]:
    d.text((46, y + 7), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=7, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 470, 520, 565], 18, fill=(255, 200, 70))
d.text((278, 518), "1.3M KM/H", font=F(76, "Black"), fill=(20, 14, 10), anchor="mm")
d.text((574, 618), "YOU", font=F(40, "Black"), fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
