# Scale Short #77 — Shrink Earth to a Grape. The Moon Is a Peppercorn at Arm's Length (Cosmic Scale)
# Format: grape-scale series (28/12 guideline: the title ends on the viewer's body). Scale: Earth 12,742 km -> 2.0 cm (1 cm = 6,371 km).
# NASA: Moon diameter 3,474.8 km -> 5.45 mm; mean distance 384,400 km -> 60.3 cm (perigee 363,300 -> 57.0 cm; apogee 405,500 -> 63.6 cm);
# 384,400 / 12,742 = 30.2 Earths. ISS altitude ~400–420 km -> 0.63–0.66 mm (ISO/IEC 7810 ID-1 card: 0.76 mm thick). Apollo 11: launch
# 16 Jul 1969, lunar orbit 19 Jul (~76 h = 3 days). Angles: peppercorn 5.45 mm at 603 mm = 0.518°; Sun 1,391,400 km at 1 AU = 0.533°.
# Visual NEW: "armlength" (side silhouette with outstretched arm, grapes rolling along the arm, giant grape limb with ISS ring and card
# edge, figure-8 path with day counter, eye view with fingertips sliding the peppercorn over the Sun ball). Theme NEW: peach + ice on violet.
TITLE = "Shrink Earth to a Grape. The Moon Is a Peppercorn at Arm's Length"
THEME = {"accent": (255, 190, 130), "accent2": (150, 225, 255), "tint": (30, 14, 44)}
BIG = {"num": "60 CM", "top": "IF EARTH WERE A GRAPE"}

BEATS = [
 {"say": "Shrink Earth to a grape. The Moon is a peppercorn, at arm's length.", "vis": {"type": "armlength", "mode": "hook"}},
 {"say": "Sixty centimeters. Line up thirty grapes, and they fill the gap.",
  "vis": {"type": "armlength", "mode": "row", "head": {"num": "30 EARTHS", "top": "BETWEEN EARTH AND MOON"}}},
 {"say": "The space station? It flies less than a millimeter above the grape. Thinner than a credit card.",
  "vis": {"type": "armlength", "mode": "iss", "head": {"num": "ORBIT", "top": "AT GRAPE SCALE"}}},
 {"say": "Apollo astronauts needed three days to cross that one arm.",
  "vis": {"type": "armlength", "mode": "apollo", "head": {"num": "3 DAYS", "top": "TO THE PEPPERCORN"}}},
 {"say": "Now hold the peppercorn up to the Sun, a two meter ball two hundred thirty five meters away. It covers it almost exactly. That's a total eclipse.",
  "vis": {"type": "armlength", "mode": "cover", "head": {"num": "ECLIPSE", "top": "IN YOUR FINGERTIPS"}}},
 {"say": "Which fruit should we hold up next? Shrink Earth to a grape. The Moon is a peppercorn, at arm's length.", "vis": {"type": "armlength", "mode": "tail"}},
]

SOURCES = ["NASA Moon fact sheet: diameter 3,474.8 km; mean distance 384,400 km (perigee 363,300 km, apogee 405,500 km); Earth's diameter 12,742 km",
           "NASA: the International Space Station orbits about 400–420 km up",
           "ISO/IEC 7810 ID-1: a standard bank card is 0.76 mm thick",
           "NASA: Apollo 11 launched 16 July 1969 and entered lunar orbit 19 July, about 3 days later",
           "Own calculations at 2 cm per 12,742 km: Moon 5.5 mm, 60.3 cm away (57 to 64 cm); 30.2 Earths fit in the gap; ISS 0.63–0.66 mm up; the peppercorn spans 0.52° at 60 cm and the 2.18 m Sun ball 0.53° at 235 m"]
