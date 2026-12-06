# Scale Short #32 — This Star Weighs 1.4 Suns. It's Shorter Than a Marathon (Cosmic Scale)
# Format: "small vs giant". NASA Goddard (NICER, 2019): pulsar PSR J0030+0451 is about 1.4 times the Sun's mass and about 26 km (16 miles)
# across. NASA Sun fact sheet: Sun diameter 1,391,400 km, mass 1.989e30 kg. World Athletics: marathon = 42.195 km.
# Own calc: 2-hour marathon pace = 21.1 km/h -> 26 km in ~74 min; Newtonian surface gravity GM/R² with M = 1.4 Suns, R = 13 km
# = 1.1e12 m/s² -> pen dropped from 1 m hits at sqrt(2gh) ≈ 1,480 km/s (Earth: 4.4 m/s = 16 km/h). Visual NEW: "marathon". Teaser for EP17.
TITLE = "This Star Weighs 1.4 Suns. It's Shorter Than a Marathon"
THEME = {"accent": (150, 210, 255), "accent2": (255, 120, 90), "tint": (8, 18, 30)}
BIG = {"num": "26 KM WIDE", "top": "A STAR HEAVIER THAN THE SUN"}

BEATS = [
 {"say": "This star is only twenty six kilometers wide.", "vis": {"type": "marathon", "mode": "hook"}},
 {"say": "But it holds one point four times the mass of our Sun. It's a neutron star, measured by NASA's NICER telescope.",
  "vis": {"type": "marathon", "mode": "mass", "head": {"num": "1.4 SUNS", "top": "OF MASS"}}},
 {"say": "The Sun is one point four million kilometers wide. Squeeze even more than that into a ball smaller than a city.",
  "vis": {"type": "marathon", "mode": "squeeze", "head": {"num": "1.4M → 26 KM", "top": "SQUEEZED"}}},
 {"say": "Put it on a map. A marathon is forty two kilometers. This whole star is twenty six.",
  "vis": {"type": "marathon", "mode": "map", "head": {"num": "26 < 42 KM", "top": "SHORTER THAN A MARATHON"}}},
 {"say": "At two hour marathon pace, you'd run across it in about seventy five minutes.",
  "vis": {"type": "marathon", "mode": "run", "head": {"num": "~75 MIN", "top": "TO RUN ACROSS IT"}}},
 {"say": "You couldn't, though. Drop a pen from one meter, and it hits the ground at nearly fifteen hundred kilometers per second.",
  "vis": {"type": "marathon", "mode": "drop", "head": {"num": "1,480 KM/S", "top": "A PEN DROPPED FROM 1 METER"}}},
 {"say": "Which star should we shrink next? This star is only twenty six kilometers wide.",
  "vis": {"type": "marathon", "mode": "tail"}},
]

SOURCES = ["NASA Goddard, NICER (2019): pulsar PSR J0030+0451 is about 1.4 times the Sun's mass and about 26 km (16 miles) across",
           "NASA Sun fact sheet: Sun diameter 1,391,400 km, mass 1.989 × 10^30 kg",
           "World Athletics: marathon distance 42.195 km",
           "Own calculations: 2-hour marathon pace = 21.1 km/h, so 26 km takes about 74 minutes; surface gravity GM/R² with 1.4 Suns and a 13 km radius ≈ 1.1 × 10^12 m/s² (simple Newtonian estimate); a pen dropped from 1 m lands at about 1,480 km/s (on Earth: about 16 km/h)",
           "Map and star are illustrations drawn by code, at the same scale"]
