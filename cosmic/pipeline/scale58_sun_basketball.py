# Scale Short #58 — Shrink the Sun to a Basketball. The Nearest Star Is 7,000 km Away (Cosmic Scale)
# Format: "shrink to an everyday object" (week 21/12 guideline queue #2).
# NASA: Sun diameter ~1,391,400 km; Earth 12,742 km; 1 AU 149.6 million km; Jupiter 142,984 km at 778.5 million km; Saturn 1,433.5,
# Uranus 2,872.5, Neptune 4,495.1 million km. Voyager 1 ~173 AU (late 2026). Proxima Centauri 4.2465 ly, radius 0.154 Sun.
# Size-7 basketball 23.9 cm; NBA court 94 ft = 28.65 m; US quarter 24.26 mm.
# Own calc (k = 0.239 m / 1,391,400 km): Earth 2.2 mm at 25.7 m; Jupiter 2.5 cm at 134 m; Saturn 246 m; Uranus 493 m; Neptune 772 m;
# Voyager 1 4.4 km; Proxima 3.7 cm at 6,900 km. New York -> Rome great circle 6,890 km (haversine).
# Visual NEW: "courtstar" (night globe limb NY -> Rome with a plane, top-down NBA court, log-scale road with posts).
# Theme NEW: basketball orange / lavender on deep violet.
TITLE = "Shrink the Sun to a Basketball. The Nearest Star Is 7,000 km Away"
THEME = {"accent": (255, 170, 60), "accent2": (190, 160, 255), "tint": (18, 10, 44)}
BIG = {"num": "6,900 KM", "top": "SUN = BASKETBALL. NEXT STAR:"}

BEATS = [
 {"say": "Shrink the Sun to a basketball. The nearest star is seven thousand kilometers away.", "vis": {"type": "courtstar", "mode": "hook"}},
 {"say": "One point four million kilometers of Sun, squeezed down to twenty four centimeters.",
  "vis": {"type": "courtstar", "mode": "shrink", "head": {"num": "24 CM", "top": "THE SUN, SHRUNK"}}},
 {"say": "Earth becomes a two millimeter speck, twenty six meters away. Almost the length of a basketball court.",
  "vis": {"type": "courtstar", "mode": "court", "head": {"num": "25.7 M", "top": "SUN TO EARTH"}}},
 {"say": "Jupiter, a coin, a hundred thirty four meters out. Voyager one, our farthest probe, four and a half kilometers.",
  "vis": {"type": "courtstar", "mode": "road", "head": {"num": "4.4 KM", "top": "OUR FARTHEST PROBE"}}},
 {"say": "And the nearest star? Smaller than a ping-pong ball, six thousand nine hundred kilometers away. New York to Rome.",
  "vis": {"type": "courtstar", "mode": "star", "head": {"num": "6,900 KM", "top": "NEW YORK TO ROME"}}},
 {"say": "Which star should we put next? Shrink the Sun to a basketball. The nearest star is seven thousand kilometers away.",
  "vis": {"type": "courtstar", "mode": "tail"}},
]

SOURCES = ["NASA Sun fact sheet: diameter about 1,391,400 km; NASA planetary fact sheets: Earth 12,742 km; Jupiter 142,984 km; mean distances from the Sun 149.6 (Earth), 778.5 (Jupiter), 1,433.5 (Saturn), 2,872.5 (Uranus), 4,495.1 (Neptune) million km",
           "NASA/JPL Voyager mission status: Voyager 1 is about 173 AU from the Sun (late 2026)",
           "Proxima Centauri: 4.2465 light-years away (Gaia parallax); radius about 0.154 of the Sun's",
           "Size-7 basketball about 23.9 cm across; NBA court 94 ft (28.65 m); US quarter 24.26 mm",
           "Own calculations at 23.9 cm per 1,391,400 km: Earth = 2.2 mm at 25.7 m; Jupiter = 2.5 cm at 134 m; Neptune at 772 m; Voyager 1 at 4.4 km; Proxima = 3.7 cm at 6,900 km",
           "Own calculation: New York to Rome great-circle distance about 6,890 km"]
