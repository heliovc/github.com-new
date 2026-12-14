# Scale Short #45 — Jupiter Fits Inside the Sun's Core (Cosmic Scale)
# Format: "X inside Y". NASA: the Sun's radius is 695,700 km; UCAR (NCAR/NASA-funded): the core reaches about a quarter of the way to the
# surface and holds about half the Sun's mass -> core radius ~173,900 km, ~347,900 km wide. NASA: Jupiter mean radius 69,911 km
# (139,820 km wide) -> 347,900 / 139,820 = 2.49 Jupiters across. Core volume 0.25³ = 1.6% of the Sun. Core temperature ~15 million °C (NASA).
# Earth (12,742 km wide) -> 27 Earths across the core, ~20,000 by volume.
# Visual NEW: "suncore" (numpy cutaway of the Sun: core, radiative zone, convective cells; zoom into the core; Jupiters in a row).
# Theme NEW: white-hot gold / cyan on deep teal.
TITLE = "Jupiter Fits Inside the Sun's Core"
THEME = {"accent": (255, 214, 110), "accent2": (120, 220, 255), "tint": (4, 22, 34)}
BIG = {"num": "2.5 JUPITERS", "top": "ACROSS THE SUN'S CORE"}

BEATS = [
 {"say": "Jupiter fits inside the Sun's core.", "vis": {"type": "suncore", "mode": "hook"}},
 {"say": "Cut the Sun open. The core, where the fusion happens, reaches about a quarter of the way out. That's almost three hundred fifty thousand kilometers wide.",
  "vis": {"type": "suncore", "mode": "cut", "head": {"num": "347,900 KM", "top": "THE SUN'S CORE, EDGE TO EDGE"}}},
 {"say": "Jupiter, the biggest planet, is a hundred forty thousand. Line them up, and two and a half Jupiters fit across.",
  "vis": {"type": "suncore", "mode": "row", "head": {"num": "139,820 KM", "top": "JUPITER, EDGE TO EDGE"}}},
 {"say": "The core is less than two percent of the Sun's volume, but it holds about half its mass, at fifteen million degrees.",
  "vis": {"type": "suncore", "mode": "heavy", "head": {"num": "1.6% vs 50%", "top": "VOLUME vs MASS"}}},
 {"say": "Which star should we cut open next? Jupiter fits inside the Sun's core.", "vis": {"type": "suncore", "mode": "tail"}},
]

SOURCES = ["NASA Sun fact sheet: the Sun's volumetric mean radius is 695,700 km",
           "UCAR Center for Science Education: the Sun's core extends about a quarter of the way to the surface and holds about half of the Sun's mass; NASA: the core is about 15 million °C",
           "NASA Jupiter fact sheet: mean radius 69,911 km",
           "Own calculations: 0.25 × 695,700 km = 173,900 km, so the core is about 347,900 km wide; 347,900 / 139,820 = about 2.5 Jupiters across; 0.25³ = 1.6% of the Sun's volume",
           "The Sun's layers are drawn by code (simplified colours); the Sun, its core and Jupiter are to scale with each other"]
