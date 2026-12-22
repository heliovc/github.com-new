# Scale Short #57 — Shrink Earth to a Pool Ball. The Moon Is 1.7 Meters Away (Cosmic Scale)
# Format: "shrink to an everyday object" (week 21/12 guideline: the pool-ball molde that hit 1,025 views, now with distances instead of bumps).
# WPA: pool balls are 2¼ in = 57.15 mm. NASA: Earth mean diameter 12,742 km; Moon diameter 3,474.8 km, mean distance 384,400 km;
# ISS ~400 km; Kármán line 100 km; Sun diameter 1,391,400 km; 1 AU = 149.6 million km. Proxima Centauri 4.2465 ly (Gaia).
# Own calc (k = 57.15 mm / 12,742 km): Moon 15.6 mm at 1.724 m; ISS 1.8 mm; Kármán 0.45 mm; Sun 6.24 m wide at 671 m;
# Proxima 1.80e8 m = 180,000 km = 47% of the real Earth–Moon distance.
# Visual NEW: "marblemoon" (room side view with tape measure + adult, macro edge, house-sized Sun, real Earth–Moon line).
# Theme NEW: coral / mint on plum.
TITLE = "Shrink Earth to a Pool Ball. The Moon Is 1.7 Meters Away"
THEME = {"accent": (255, 140, 100), "accent2": (150, 255, 200), "tint": (34, 12, 40)}
BIG = {"num": "1.72 M", "top": "POOL-BALL EARTH TO MARBLE MOON"}

BEATS = [
 {"say": "Shrink Earth to a pool ball. The Moon is one point seven meters away.", "vis": {"type": "marblemoon", "mode": "hook"}},
 {"say": "Twelve thousand seven hundred kilometers, squeezed into fifty seven millimeters.",
  "vis": {"type": "marblemoon", "mode": "shrink", "head": {"num": "57 MM", "top": "EARTH, SHRUNK"}}},
 {"say": "The Moon becomes a marble, sixteen millimeters wide, floating one point seven meters up. About your height.",
  "vis": {"type": "marblemoon", "mode": "moon", "head": {"num": "1.72 M", "top": "TO A MARBLE MOON"}}},
 {"say": "The space station flies just under two millimeters above the ball. Apollo had to cross the whole one point seven meters.",
  "vis": {"type": "marblemoon", "mode": "iss", "head": {"num": "1.8 MM", "top": "THE SPACE STATION'S HEIGHT"}}},
 {"say": "The Sun? A ball six meters wide, as tall as a house, six hundred seventy meters down the road.",
  "vis": {"type": "marblemoon", "mode": "sun", "head": {"num": "6.2 M WIDE", "top": "THE SUN AT POOL-BALL SCALE"}}},
 {"say": "And the nearest star would sit a hundred eighty thousand kilometers away. Almost halfway to the real Moon.",
  "vis": {"type": "marblemoon", "mode": "star", "head": {"num": "180,000 KM", "top": "THE NEAREST STAR"}}},
 {"say": "What should we shrink next? Shrink Earth to a pool ball. The Moon is one point seven meters away.",
  "vis": {"type": "marblemoon", "mode": "tail"}},
]

SOURCES = ["World Pool-Billiard Association equipment specifications: balls are 2¼ inches (57.15 mm) across",
           "NASA Earth and Moon fact sheets: Earth's mean diameter 12,742 km; Moon diameter 3,474.8 km; mean Earth–Moon distance 384,400 km",
           "NASA: the International Space Station orbits about 400 km up; Kármán line (FAI) 100 km",
           "NASA Sun fact sheet: diameter about 1,391,400 km; mean Earth–Sun distance 149.6 million km",
           "Proxima Centauri: 4.2465 light-years away (Gaia parallax)",
           "Own calculations at 57.15 mm per 12,742 km: Moon = 15.6 mm at 1.72 m; ISS = 1.8 mm; edge of space = 0.45 mm; Sun = 6.24 m wide at 671 m; nearest star = 180,000 km (47% of the real Earth–Moon distance)"]
