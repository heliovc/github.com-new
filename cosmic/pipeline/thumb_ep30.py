import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
OUT = os.path.join(R.HERE, "out/ep30"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP30: dusk street, a 2.18 m glowing Sun beside a person, a big magnified grape-Earth; "SHRINK THE UNIVERSE" + badge "EARTH = A GRAPE"
W, H = 1920, 1080
img = R._street30().copy()
gy = 1000; k = 400; sr = 2.18 / 2 * k; sx = 1330
R.paste_c(img, R.radial(int(sr * 4.4), [(0, (255, 200, 120, 120)), (1, (255, 160, 60, 0))]), sx, gy - sr)
R.paste_c(img, R.sun_sprite(int(sr)), sx, gy - sr)
d = ImageDraw.Draw(img); R._person24(d, 1770, gy, 1.75 / 1.75 * k * 1.0, (235, 238, 250))
# magnified grape + Earth in a lens
mx, my, mr = 860, 760, 210
lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
dl.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(16, 14, 28, 240), outline=(255, 255, 255, 255), width=10)
dl.line([(mx + mr * 0.7, my + mr * 0.7), (mx + mr * 1.1, my + mr * 1.1)], fill=(220, 220, 235, 255), width=26)
img.alpha_composite(lay)
R.paste_c(img, R._grape30(110), mx - 55, my + 10); R.paste_c(img, R.earth_sprite(70, glow=(120, 180, 255)), mx + 105, my + 30)
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("SHRINK THE", (255, 255, 255), 112, 110), ("UNIVERSE", (255, 160, 60), 128, 225)]:
    d.text((44, y + 8), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((36, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=8, stroke_fill=(10, 8, 18))
d.rounded_rectangle([36, 320, 470, 410], 20, fill=(130, 60, 170))
d.text((253, 365), "EARTH = A GRAPE", font=F(46, "Black"), fill=(255, 255, 255), anchor="mm")
d.text((885, 470), "SUN", font=F(64, "Black"), fill=(120, 50, 10), anchor="mm")
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
