# Scale Short #39 — 7 Planets Fit Inside Mercury's Orbit (Cosmic Scale)
# Format: "X inside Y". NASA: all seven TRAPPIST-1 planets could easily fit inside the orbit of Mercury; the star is ~40 light-years away.
# Agol et al. 2021, Planetary Science Journal 2:1: semi-major axes 0.01154 (b) … 0.06189 AU (h); periods 1.511 … 18.773 days; radii b 1.116,
# c 1.097 Earths; star radius 0.1192 Suns. NASA: Mercury's orbit 0.387 AU. Own calc: 0.387 / 0.0619 = 6.25; star radius 82,900 km = 1.19
# Jupiter radii (69,911 km); b–c closest gap 637,000 km -> planet c spans 1.26° seen from b, 2.4× the full Moon (0.52°).
# Visual NEW: "trappist" (orbit-in-orbit with log zoom and real period ratios, star vs Jupiter, alien sky). Theme NEW: coral / lime on wine.
TITLE = "7 Planets Fit Inside Mercury's Orbit"
THEME = {"accent": (255, 130, 110), "accent2": (190, 255, 120), "tint": (40, 8, 22)}
BIG = {"num": "7 PLANETS", "top": "INSIDE MERCURY'S ORBIT"}

BEATS = [
 {"say": "Seven planets fit inside Mercury's orbit.", "vis": {"type": "trappist", "mode": "hook"}},
 {"say": "This is TRAPPIST-1, a small star forty light-years away. Zoom in six times, and all seven worlds circle closer than Mercury circles our Sun.",
  "vis": {"type": "trappist", "mode": "zoom", "head": {"num": "6.25×", "top": "SMALLER THAN MERCURY'S ORBIT"}}},
 {"say": "A year on the closest one lasts a day and a half. On the farthest, under nineteen days.",
  "vis": {"type": "trappist", "mode": "years", "head": {"num": "1.5 DAYS", "top": "ONE FULL YEAR"}}},
 {"say": "The star itself is barely wider than Jupiter.",
  "vis": {"type": "trappist", "mode": "star", "head": {"num": "1.19×", "top": "JUPITER'S WIDTH"}}},
 {"say": "Packed this tight, from planet b, its neighbor can look more than twice as wide as our full Moon.",
  "vis": {"type": "trappist", "mode": "sky", "head": {"num": "2.4×", "top": "WIDER THAN OUR FULL MOON"}}},
 {"say": "Which star system should we shrink next? Seven planets fit inside Mercury's orbit.", "vis": {"type": "trappist", "mode": "tail"}},
]

SOURCES = ["NASA: all seven planets of TRAPPIST-1 could easily fit inside the orbit of Mercury; TRAPPIST-1 is about 40 light-years away",
           "Agol et al., Planetary Science Journal (2021): orbits from 0.0115 AU (planet b) to 0.0619 AU (planet h); years from 1.51 to 18.77 days; planet b 1.12 and c 1.10 Earth radii; star radius 0.119 Suns",
           "NASA: Mercury orbits the Sun at 0.387 AU; Jupiter's radius is 69,911 km; the full Moon spans about 0.52 degrees",
           "Own calculations: 0.387 / 0.0619 = 6.25; star radius 82,900 km = 1.19 Jupiters; closest gap between b and c 637,000 km, so planet c spans 1.26 degrees from planet b, 2.4 times the full Moon",
           "Orbits drawn to scale; planet dots enlarged; the alien sky is an illustration"]
