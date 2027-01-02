# Scale Short #79 — Shrink the Solar System to a Pizza. The Sun Is Thinner Than a Hair (Cosmic Scale)
# Format: everyday object (a 30 cm pizza) + the title ends on the viewer's body (a hair). Scale: Neptune's orbit (30.07 AU radius, NASA)
# = the 15 cm pizza radius -> 1 AU = 4.99 mm (IAU: 1 AU = 149,597,870.7 km).
# Own calc: Sun 1,391,400 km -> 46 µm (human hair ~50–100 µm); Earth 12,742 km -> 0.42 µm (E. coli ~0.5 µm wide, BioNumbers);
# Earth's orbit 5.0 mm from the centre; Jupiter 2.6 cm; Saturn 4.8 cm; Uranus 9.6 cm; Voyager 1 ~173 AU (Jan 2027, NASA/JPL) -> 86 cm;
# Proxima Centauri 4.2465 ly (ESA/Gaia; 1 ly = 63,241 AU) -> 1.34 km; Milky Way ~100,000 ly (NASA) -> 31,500 km = 2.5 Earths.
# Visual NEW: "pizza". Theme NEW: cheese gold + sky blue on dark wine.
TITLE = "Shrink the Solar System to a Pizza. The Sun Is Thinner Than a Hair"
THEME = {"accent": (255, 205, 80), "accent2": (120, 210, 255), "tint": (30, 8, 16)}
BIG = {"num": "46 MICRONS", "top": "THE SUN, ON A 30 CM PIZZA"}

BEATS = [
 {"say": "Shrink the solar system to a pizza. The Sun is thinner than a hair.", "vis": {"type": "pizza", "mode": "hook"}},
 {"say": "Neptune's orbit is the crust. Uranus, ten centimeters from the middle. Jupiter, two and a half. And Earth? Five millimeters.",
  "vis": {"type": "pizza", "mode": "orbits", "head": {"num": "30 CM", "top": "NEPTUNE'S ORBIT = THE CRUST"}}},
 {"say": "Earth itself is less than half a micron. About as wide as a single bacterium.",
  "vis": {"type": "pizza", "mode": "micro", "head": {"num": "0.4 MICRONS", "top": "EARTH, ON THE PIZZA"}}},
 {"say": "Voyager 1, after forty nine years in flight, is less than a meter from the pizza. The nearest star? One point three kilometers down the road.",
  "vis": {"type": "pizza", "mode": "far", "head": {"num": "1.3 KM", "top": "TO THE NEXT STAR"}}},
 {"say": "And the Milky Way, at this scale, is two and a half times wider than the real Earth.",
  "vis": {"type": "pizza", "mode": "galaxy", "head": {"num": "31,500 KM", "top": "THE MILKY WAY, SHRUNK"}}},
 {"say": "What should we shrink next? Shrink the solar system to a pizza. The Sun is thinner than a hair.", "vis": {"type": "pizza", "mode": "tail"}},
]

SOURCES = ["NASA: Neptune orbits about 30.07 times the Earth–Sun distance; IAU: 1 AU = 149,597,870.7 km",
           "NASA fact sheets: Sun diameter 1,391,400 km; Earth 12,742 km; Jupiter 5.20 AU, Saturn 9.54 AU, Uranus 19.19 AU from the Sun",
           "NASA/JPL: Voyager 1, launched in 1977, is about 173 AU from the Sun (one light-day, reached November 2026)",
           "ESA/Gaia: Proxima Centauri is 4.2465 light-years away; NASA: the Milky Way's disk is about 100,000 light-years across",
           "Typical sizes: a human hair is about 50–100 microns thick; an E. coli bacterium is about 0.5 microns wide (BioNumbers)",
           "Own calculations with a 30 cm pizza = Neptune's orbit (1 AU = 4.99 mm): Sun 46 µm; Earth 0.42 µm, 5 mm from the centre; Jupiter 2.6 cm; Uranus 9.6 cm; Voyager 1 86 cm; Proxima 1.34 km; Milky Way 31,500 km = 2.5 Earths"]
