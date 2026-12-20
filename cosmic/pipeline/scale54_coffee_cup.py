# Scale Short #54 — Shrink the Milky Way to the USA and the Solar System Fits in a Coffee Cup (Cosmic Scale)
# Format: "X inside Y" (the solar system inside a coffee cup). NASA: the Milky Way is about 100,000 light-years across; the Sun is about
# 26,000 ly from the galactic centre. Contiguous United States ~4,500 km coast to coast. 1 ly = 9.4607e12 km; 1 AU = 149,597,871 km (IAU).
# Own calc: k = 4,500 / 9.4607e17 = 4.757e-15. Neptune's orbit (a = 30.07 AU, NASA) diameter 60.14 AU = 9.0e9 km -> 4.28 cm. Sun diameter
# 1,391,400 km (NASA) -> 6.6 µm; human red blood cell ~7.5 µm across. Earth 12,742 km -> 0.06 µm (60 nm, virus-sized). Voyager 1 ~173 AU
# (1 light-day, NASA, Nov 2026) -> 12.3 cm. Proxima Centauri 4.24 ly (NASA) -> 191 m. Galactic centre 26,000 ly -> 1,170 km.
# Visual NEW: "cupsys". Theme NEW: espresso brown / cream on midnight blue.
TITLE = "Shrink the Milky Way to the USA. Our Solar System Fits in a Coffee Cup"
THEME = {"accent": (255, 196, 120), "accent2": (150, 215, 255), "tint": (14, 22, 50)}
BIG = {"num": "4.3 CM", "top": "OUR WHOLE SOLAR SYSTEM"}

BEATS = [
 {"say": "Our whole solar system fits in a coffee cup.", "vis": {"type": "cupsys", "mode": "hook"}},
 {"say": "Take the Milky Way, a hundred thousand light years across, and shrink it to the width of the United States.",
  "vis": {"type": "cupsys", "mode": "map", "head": {"num": "4,500 KM", "top": "THE WHOLE GALAXY, COAST TO COAST"}}},
 {"say": "Now zoom in on us. Everything out to Neptune's orbit is just four centimeters wide.",
  "vis": {"type": "cupsys", "mode": "zoom", "head": {"num": "4.3 CM", "top": "SUN TO NEPTUNE, BOTH SIDES"}}},
 {"say": "The Sun itself shrinks to six micrometers. Smaller than one of your red blood cells.",
  "vis": {"type": "cupsys", "mode": "cell", "head": {"num": "6.6 µm", "top": "THE SUN AT THIS SCALE"}}},
 {"say": "Voyager one, after forty nine years, has flown twelve centimeters. It just left the cup.",
  "vis": {"type": "cupsys", "mode": "voyager", "head": {"num": "12 CM", "top": "VOYAGER 1'S WHOLE JOURNEY"}}},
 {"say": "And the nearest star? Another cup, almost two football fields away.",
  "vis": {"type": "cupsys", "mode": "star", "head": {"num": "191 M", "top": "TO THE NEXT STAR"}}},
 {"say": "What should we shrink next? Our whole solar system fits in a coffee cup.", "vis": {"type": "cupsys", "mode": "tail"}},
]

SOURCES = ["NASA: the Milky Way is about 100,000 light-years across; the Sun sits about 26,000 light-years from the galactic centre",
           "NASA planetary fact sheets: Neptune orbits at 30.07 AU; the Sun's diameter is 1,391,400 km; Earth's is 12,742 km",
           "NASA: Voyager 1 reached one light-day (about 173 AU) from Earth in November 2026; Proxima Centauri is 4.24 light-years away",
           "Contiguous United States: about 4,500 km coast to coast; a human red blood cell is about 7.5 micrometres across",
           "Own calculations: scale 4,500 km ÷ 100,000 light-years = 1 : 2.1×10^14 — Neptune's orbit 4.3 cm, Sun 6.6 µm, Earth 0.06 µm, Voyager 1 12.3 cm, Proxima 191 m, galactic centre 1,170 km",
           "Galaxy, map, cup and planets are drawn by code; orbits to scale, planet dots enlarged"]
