# Scale Short #35 — The Pillars of Creation Are Taller Than the Trip to the Nearest Star (Cosmic Scale)
# Format: "small vs giant". NASA/ESA Hubble (2014 release): the pillars are about 5 light-years tall (some NASA pages: 4–5), about
# 6,500 light-years away (Eagle Nebula, M16). Proxima Centauri: 4.24 light-years (NASA). Neptune's orbit: 30.07 AU radius (NASA NSSDC).
# Own calc: 5 ly × 63,241 AU = 316,206 AU / 60.1 AU = 5,260 solar systems (to Neptune) stacked; Voyager 1 at ~17 km/s (NASA/JPL):
# 5 × 9.4607e12 km / 17 km/s = 2.78e9 s = 88,200 years; light: 5 years. Earliest writing ~3,200 BC (5,200 years ago) < 6,500 years.
# Visual NEW: "pillars" (nebula + dust columns drawn by code with fbm noise and glowing rims; brackets in light-years; stacked solar systems).
TITLE = "The Pillars of Creation Are Taller Than the Trip to the Nearest Star"
THEME = {"accent": (255, 200, 110), "accent2": (120, 230, 220), "tint": (8, 26, 30)}
BIG = {"num": "5 LIGHT-YEARS", "top": "TALL. ONE DUST CLOUD."}

BEATS = [
 {"say": "This cloud is taller than the trip to the nearest star.", "vis": {"type": "pillars", "mode": "hook"}},
 {"say": "The tallest Pillar of Creation is about five light years tall. Proxima Centauri, our nearest star, is four point two four light years away.",
  "vis": {"type": "pillars", "mode": "ruler", "head": {"num": "5 vs 4.24", "top": "LIGHT-YEARS"}}},
 {"say": "Our whole solar system, out to Neptune, is sixty times the Earth Sun distance. You'd need over five thousand of them, stacked, to reach the top.",
  "vis": {"type": "pillars", "mode": "stack", "head": {"num": "5,260", "top": "SOLAR SYSTEMS, STACKED"}}},
 {"say": "Voyager one would need eighty eight thousand years to climb it.",
  "vis": {"type": "pillars", "mode": "voyager", "head": {"num": "88,000 YEARS", "top": "AT VOYAGER 1'S SPEED"}}},
 {"say": "And the light reaching us tonight left six thousand five hundred years ago, before anyone had invented writing.",
  "vis": {"type": "pillars", "mode": "light", "head": {"num": "6,500 YEARS", "top": "FOR ITS LIGHT TO REACH US"}}},
 {"say": "What should we measure next? This cloud is taller than the trip to the nearest star.",
  "vis": {"type": "pillars", "mode": "tail"}},
]

SOURCES = ["NASA / ESA Hubble (2014): the Pillars of Creation in the Eagle Nebula (M16) are about 5 light-years tall and about 6,500 light-years away",
           "NASA: Proxima Centauri, the nearest star to the Sun, is 4.24 light-years away",
           "NASA NSSDC: Neptune orbits at 30.07 AU; NASA/JPL: Voyager 1 travels at about 17 km/s",
           "Own calculations: 5 light-years = 316,206 AU = 5,260 solar systems 60.1 AU wide; 5 light-years / 17 km/s = about 88,200 years; the earliest known writing dates to about 3,200 BC",
           "Nebula and pillars are drawn by code and simplified"]
