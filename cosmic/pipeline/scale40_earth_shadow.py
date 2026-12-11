# Scale Short #40 — Earth's Shadow Is 1.4 Million km Long (Cosmic Scale)
# Format: "X inside Y" (the Moon inside Earth's shadow). Own geometry with NASA radii (Earth 6,371 km, Moon 1,737.4 km, Sun 696,000 km)
# and 1 AU = 149.6 million km: Earth's umbra L = 6,371 × 149.6M / (696,000 − 6,371) = 1.38 million km (3.6 × the Moon's mean distance,
# 384,400 km); width at the Moon 2 × 6,371 × (1 − 384,400 / L) = 9,200 km = 2.65 Moon diameters (about 9,000 km and 2.6 Moons in
# Ohio State astronomy lecture notes on eclipses). The Moon's umbra: 1,737.4 × 149.6M / (696,000 − 1,737.4) = 374,000 km, while Earth's
# surface is 350,000–400,000 km from the Moon (closest ~356,500 / farthest ~406,700 km centre to centre, minus 6,371 km).
# Visual NEW: "shadow" (vertical shadow cone, width stretched 10×, cross-section with copper Moons, Moon's cone vs the month's distance band).
# Theme NEW: copper / eclipse teal on near-black violet.
TITLE = "Earth's Shadow Is 1.4 Million km Long"
THEME = {"accent": (255, 140, 80), "accent2": (110, 225, 210), "tint": (24, 8, 30)}
BIG = {"num": "1.4 MILLION KM", "top": "EARTH'S SHADOW"}

BEATS = [
 {"say": "Earth's shadow is a cone in space.", "vis": {"type": "shadow", "mode": "hook"}},
 {"say": "The Sun is bigger than Earth, so the shadow narrows to a point. It ends one point four million kilometers away. Three and a half times past the Moon.",
  "vis": {"type": "shadow", "mode": "cone", "head": {"num": "3.6×", "top": "THE MOON'S DISTANCE"}}},
 {"say": "Where the Moon crosses it, the shadow is still nine thousand two hundred kilometers wide. Two and a half Moons fit inside. That's a total lunar eclipse.",
  "vis": {"type": "shadow", "mode": "cross", "head": {"num": "2.6 MOONS", "top": "FIT INSIDE EARTH'S SHADOW"}}},
 {"say": "The Moon's shadow is much shorter. About three hundred seventy four thousand kilometers. Just barely long enough to touch Earth, and only some of the time.",
  "vis": {"type": "shadow", "mode": "moonshadow", "head": {"num": "374,000 KM", "top": "THE MOON'S SHADOW"}}},
 {"say": "Which shadow should we measure next? Earth's shadow is a cone in space.", "vis": {"type": "shadow", "mode": "tail"}},
]

SOURCES = ["NASA fact sheets: Earth mean radius 6,371 km, Moon 1,737.4 km, Sun 696,000 km; Moon mean distance 384,400 km (closest about 356,500 km, farthest about 406,700 km); 1 AU = 149.6 million km",
           "Own calculations: Earth's umbra length = 6,371 × 149.6 million / (696,000 − 6,371) = 1.38 million km, 3.6 times the Moon's distance; width at the Moon's distance = 9,200 km = 2.65 Moon diameters; the Moon's umbra = 374,000 km, while Earth's surface lies 350,000 to 400,000 km from the Moon",
           "Ohio State University astronomy lecture notes on eclipses: at the Moon's distance Earth's umbra is about 9,000 km wide, about 2.6 lunar diameters",
           "Shadow cones are drawn with their width stretched so they can be seen; the cross-section is to scale"]
