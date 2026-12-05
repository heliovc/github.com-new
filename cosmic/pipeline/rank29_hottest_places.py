# Ranking #29 — Top 5 Hottest Places Ever Measured in the Solar System (Cosmic Scale)
# Only places with a measured temperature (the Sun's core, ~15 million °C, is calculated from models, so it is the outro twist).
# NASA (Mercury): day side up to ~430 °C (800 °F). NASA (Venus): ~475 °C (900 °F) day and night. NASA/JPL, Galileo (1997–98): lava at
# Io's Pillan Patera above 1,700 K (~1,430 °C), hotter than lava on Earth today. NASA Sun lithograph: photosphere ~5,500 °C; corona up to
# ~2 million °C; core ~15 million °C. Mercury 0.39 AU, Venus 0.72 AU (NASA fact sheets) -> Venus ~1.85× farther. Lead melts at 327 °C.
# Twist: the Sun's thin outer air is ~360× hotter than its surface. Visual NEW: "heatlog" (log heat bar 100 °C -> 10 million °C coloured
# like glowing metal + each place drawn by code with heat shimmer). Theme NEW: white-hot / magenta on a dark ember tint. Points to EP17.
TITLE = "Top 5 Hottest Places Ever Measured in the Solar System"
THEME = {"accent": (255, 214, 90), "accent2": (255, 110, 180), "star_col": (255, 220, 190), "tint": (46, 10, 4),
         "bar": "TOP 5 HOTTEST PLACES", "hook": "heatlog", "outro": "heatlog"}

HOOK = {"say": "The Sun's surface isn't number one.",
        "big": "2,000,000 °C", "top": "the hottest place ever measured", "sub": "and it's not the surface of the Sun"}

ITEMS = [
 {"rank": 5, "name": "Mercury", "short": "Mercury", "tag": "the side facing the Sun", "num": 430, "suffix": " °C", "unit": "hot enough to melt lead",
  "source": "NASA", "vis": {"type": "heatlog", "kind": "mercury", "c": 430, "col": (175, 170, 165)},
  "say": "Number five. Mercury's day side. Four hundred thirty degrees. Hot enough to melt lead."},
 {"rank": 4, "name": "Venus", "short": "Venus", "tag": "twice as far out, and hotter", "num": 475, "suffix": " °C", "unit": "day and night, under thick CO₂ air",
  "source": "NASA", "vis": {"type": "heatlog", "kind": "venus", "c": 475, "col": (230, 200, 130)},
  "say": "Number four. Venus. Almost twice as far from the Sun as Mercury, and still hotter. Four hundred seventy five degrees, day and night."},
 {"rank": 3, "name": "Io's lava", "short": "Io", "tag": "a moon of Jupiter", "num": 1400, "suffix": "+ °C", "unit": "hotter than any lava on Earth today",
  "source": "NASA/JPL, Galileo spacecraft", "vis": {"type": "heatlog", "kind": "io", "c": 1430, "col": (235, 205, 90)},
  "say": "Number three. Io, a moon of Jupiter. Its volcanoes erupt lava above fourteen hundred degrees. Hotter than any lava on Earth today."},
 {"rank": 2, "name": "Sun's surface", "short": "Surface", "tag": "the part we can see", "num": 5500, "suffix": " °C", "unit": "the photosphere",
  "source": "NASA", "vis": {"type": "heatlog", "kind": "surface", "c": 5500, "col": (255, 200, 90)},
  "say": "Number two. The surface of the Sun. Five thousand five hundred degrees."},
 {"rank": 1, "name": "Sun's corona", "short": "Corona", "tag": "the Sun's thin outer air", "num": 2000000, "suffix": " °C", "unit": "up to · 360× hotter than the surface",
  "source": "NASA", "vis": {"type": "heatlog", "kind": "corona", "c": 2000000, "col": (210, 225, 255)},
  "say": "And number one. The Sun's outer air, the corona. Up to two million degrees. Hotter than the surface below it, and scientists are still working out why."},
]

OUTRO = {"say": "The core is even hotter, about fifteen million degrees, but no one can measure it directly. Where should we take the temperature next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA (Mercury): day-side temperatures reach about 430 °C (800 °F); Mercury orbits at 0.39 AU",
           "NASA (Venus): surface about 475 °C (900 °F) day and night, under a thick carbon dioxide atmosphere; Venus orbits at 0.72 AU",
           "NASA/JPL, Galileo spacecraft (1997–1998): lava at Io's Pillan Patera above 1,700 kelvin (about 1,430 °C), hotter than lava erupting on Earth today",
           "NASA Sun lithograph: photosphere about 5,500 °C; corona up to about 2 million °C; core about 15 million °C (calculated)",
           "Lead melts at 327 °C",
           "Own calculations: 0.72 / 0.39 = 1.85 times farther; 2,000,000 / 5,500 = about 360 times hotter"]
