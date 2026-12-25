# Scale Short #64 — Shrink the Solar System to a Soccer Field. Earth Is Smaller Than a Grain of Salt (Cosmic Scale)
# Format: everyday object (a soccer pitch). IFAB Laws of the Game: pitch 105 × 68 m (international), centre circle radius 9.15 m.
# Neptune's orbit (30.07 AU) reaches both goal lines -> 1 AU = 1.746 m. NASA fact sheets: semi-major axes and diameters.
# Own calc: Sun 16.2 mm (a marble); Earth 0.149 mm at 1.75 m; Jupiter 1.63 mm at 9.09 m (vs the 9.15 m centre circle); Uranus 33.5 m;
# Pluto 69 m (outside the pitch); Voyager 1 one light-day (NASA/JPL, Nov 2026, ~173 AU) = 302 m; Proxima 4.2465 ly = 469 km.
# Table salt crystal ~0.3 mm. Visual NEW: "pitch" (top-down pitch in metres, mowing stripes, IFAB markings, camera zoom).
# Theme NEW: floodlight gold / mint on pitch green.
TITLE = "Shrink the Solar System to a Soccer Field. Earth Is Smaller Than a Grain of Salt"
THEME = {"accent": (255, 215, 80), "accent2": (140, 240, 175), "tint": (6, 30, 16)}
BIG = {"num": "0.15 MM EARTH", "top": "SOLAR SYSTEM = SOCCER FIELD"}

BEATS = [
 {"say": "Shrink the solar system to a soccer field, and Earth is smaller than a grain of salt.", "vis": {"type": "pitch", "mode": "hook"}},
 {"say": "Put the Sun on the center spot. It's a marble. Now Neptune's orbit reaches both goal lines.",
  "vis": {"type": "pitch", "mode": "orbits", "head": {"num": "105 M", "top": "SUN TO NEPTUNE AND BACK"}}},
 {"say": "Earth circles just one point seven five meters from the marble. It's a speck, point one five millimeters. Half a grain of salt.",
  "vis": {"type": "pitch", "mode": "speck", "head": {"num": "1.75 M", "top": "FROM THE MARBLE TO EARTH"}}},
 {"say": "Jupiter is a pinhead, and its orbit almost exactly traces the center circle.",
  "vis": {"type": "pitch", "mode": "circle", "head": {"num": "9.09 M", "top": "JUPITER'S ORBIT"}}},
 {"say": "Voyager one, a full light day away, is three hundred meters out. The nearest star? Another marble, four hundred sixty nine kilometers away.",
  "vis": {"type": "pitch", "mode": "far", "head": {"num": "469 KM", "top": "TO THE NEAREST STAR"}}},
 {"say": "Where would Pluto land? Shrink the solar system to a soccer field, and Earth is smaller than a grain of salt.",
  "vis": {"type": "pitch", "mode": "tail"}},
]

SOURCES = ["IFAB Laws of the Game: international pitch 105 × 68 m; centre circle radius 9.15 m",
           "NASA planetary fact sheets: Neptune orbits at 30.07 AU, Jupiter 5.20 AU; Sun 1,391,400 km, Earth 12,742 km, Jupiter 139,820 km wide",
           "NASA/JPL: Voyager 1 reached one light-day from Earth in November 2026 (about 25.9 billion km); Proxima Centauri is 4.2465 light-years away",
           "A grain of table salt is about 0.3 mm",
           "Own calculations at 1 AU = 1.746 m: Sun 16.2 mm; Earth 0.15 mm at 1.75 m; Jupiter 1.6 mm at 9.09 m; Uranus 33.5 m; Pluto 69 m; Voyager 1 302 m; Proxima 469 km"]
