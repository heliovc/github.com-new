import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import render as R
OUT = os.path.join(R.HERE, "out/ep23"); os.makedirs(OUT, exist_ok=True)
F = R.F
R.init()
# EP23: big Venus crossed out in red on the right, small glowing Mercury with a gold "#1" ring in front, Earth bottom-right;
# bold "NOT" / "VENUS" (struck through) + gold badge "IT'S MERCURY"
img = R.background(0.0); W, H = img.size
R.paste_c(img, R.sun_sprite(60), 1880, 80, 0.8)
R.paste_c(img, R.planet_sprite(300, (240, 205, 120), light=(-1, -0.2)), 1450, 470)
lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
d.line([(1190, 230), (1710, 710)], fill=(255, 60, 50, 235), width=44); d.line([(1710, 230), (1190, 710)], fill=(255, 60, 50, 235), width=44)
img.alpha_composite(lay)
R.paste_c(img, R.radial(380, [(0, (255, 255, 255, 230)), (0.25, (255, 220, 120, 160)), (1, (255, 200, 90, 0))]), 1120, 830)
R.paste_c(img, R.planet_sprite(95, (190, 180, 168), light=(-1, -0.3)), 1120, 830)
d = ImageDraw.Draw(img); d.ellipse([1120 - 130, 830 - 130, 1120 + 130, 830 + 130], outline=(255, 200, 70), width=12)
R.paste_c(img, R.earth_sprite(70, light=(-1, 0)), 1820, 960)
img = img.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(img)
for txt, col, sz, y in [("NOT", (255, 255, 255), 150, 170), ("VENUS", (240, 205, 120), 170, 350)]:
    d.text((48, y + 8), txt, font=F(sz, "Black"), fill=(0, 0, 0), anchor="lm")
    d.text((38, y), txt, font=F(sz, "Black"), fill=col, anchor="lm", stroke_width=8, stroke_fill=(8, 10, 22))
d.rounded_rectangle([36, 495, 600, 600], 20, fill=(255, 200, 70))
d.text((318, 548), "IT'S MERCURY", font=F(70, "Black"), fill=(20, 14, 10), anchor="mm")
d.text((746, 670), "#1", font=F(60, "Black"), fill=(255, 210, 90), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
img.convert("RGB").save(os.path.join(OUT, "thumbnail.jpg"), quality=92)
print("ok")
