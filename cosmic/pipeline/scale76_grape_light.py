# Scale Short #76 — Shrink Earth to a Grape. You Could Outwalk Sunlight (Cosmic Scale)
# Format: grape-scale series (28/12 guideline: the title ends on the viewer's body). Scale: Earth 12,742 km -> 2.0 cm (1 cm = 6,371 km).
# c = 299,792.458 km/s (exact, SI) -> 47.06 cm/s = 1.69 km/h. Typical walk ~1.4 m/s (5 km/h) = 3.0× faster; Usain Bolt 100 m in 9.58 s
# (World Athletics record, Berlin 2009) = 10.44 m/s = 37.6 km/h = 22×. 1 AU = 149,597,870.7 km -> 234.8 m; light 499 s = 8:19, walk 168 s
# = 2:48. Moon 384,400 km -> 60.3 cm, light 1.28 s. Earth's equator 40,075 km -> light does 7.5 laps/s. Proxima 4.2465 ly (ESA/Gaia) ×
# 9.4607e12 km -> 63,059 km at this scale; light 4.25 yr vs walking nonstop 1.43 yr (2.8 yr early).
# Visual NEW: "lightrace" (race lanes, real-time metre stick, top-down street with two clocks, speed bars, year timeline).
# Theme NEW: photon teal + walker pink on deep teal.
TITLE = "Shrink Earth to a Grape. You Could Outwalk Sunlight"
THEME = {"accent": (90, 240, 220), "accent2": (255, 120, 170), "tint": (6, 34, 38)}
BIG = {"num": "1.7 KM/H", "top": "THE SPEED OF LIGHT, SHRUNK"}

BEATS = [
 {"say": "Shrink Earth to a grape, and you could outwalk sunlight.", "vis": {"type": "lightrace", "mode": "hook"}},
 {"say": "Shrink everything the same way, and light crawls forty-seven centimeters a second.",
  "vis": {"type": "lightrace", "mode": "stick", "head": {"num": "47 CM/S", "top": "LIGHT AT GRAPE SCALE"}}},
 {"say": "From the grape to the Moon, a peppercorn sixty centimeters away: one point three seconds.",
  "vis": {"type": "lightrace", "mode": "moon", "head": {"num": "1.3 S", "top": "EARTH TO MOON"}}},
 {"say": "The Sun is a ball two meters wide, two hundred thirty five meters down the street. Light needs eight minutes. You'd walk it in under three.",
  "vis": {"type": "lightrace", "mode": "street", "head": {"num": "8:19 VS 2:48", "top": "LIGHT VS YOU, SUN TO EARTH"}}},
 {"say": "Usain Bolt would run twenty-two times faster than light.",
  "vis": {"type": "lightrace", "mode": "bolt", "head": {"num": "22×", "top": "FASTER THAN LIGHT"}}},
 {"say": "The nearest star is sixty-three thousand kilometers away. Walk nonstop, and you'd beat its light by nearly three years.",
  "vis": {"type": "lightrace", "mode": "star", "head": {"num": "2.8 YEARS", "top": "AHEAD OF STARLIGHT"}}},
 {"say": "What should race the light next? Shrink Earth to a grape, and you could outwalk sunlight.", "vis": {"type": "lightrace", "mode": "tail"}},
]

SOURCES = ["SI definition: the speed of light is exactly 299,792.458 km/s",
           "NASA: Earth's diameter 12,742 km, mean Earth–Moon distance 384,400 km; IAU: 1 AU = 149,597,870.7 km",
           "ESA/Gaia: Proxima Centauri is 4.2465 light-years away (1 light-year = 9.4607 trillion km)",
           "World Athletics: Usain Bolt's 100 m world record, 9.58 s (Berlin, 2009); typical walking pace about 1.4 m/s (5 km/h)",
           "Own calculations at 2 cm per 12,742 km: light 47 cm/s (1.7 km/h); Sun 234.8 m away, light 8 min 19 s vs walking 2 min 48 s; Moon 60.3 cm, 1.28 s; Proxima 63,059 km, light 4.25 years vs walking 1.43 years; Bolt 10.44 m/s = 22 times"]
