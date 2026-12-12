# Scale Short #42 — Mars Would Fit Inside Earth's Core (Cosmic Scale)
# Format: "X inside Y". NASA planetary fact sheets: Earth mean radius 6,371 km, core radius 3,485 km; Mars mean radius 3,389.5 km
# -> 95 km to spare. USGS: inner core radius about 1,220 km; NASA (New Horizons): Pluto radius 1,188.3 km -> about 32 km to spare;
# Moon radius 1,737.4 km (too big for the inner core). Mantle thickness 6,371 − 3,485 = 2,886 km.
# Visual NEW: "core" (numpy cutaway of Earth, Mars dropped into the core with an edge magnifier, zoom to the inner core with Pluto vs the Moon).
# Theme NEW: molten orange / basalt red / white-hot on dark brown.
TITLE = "Mars Would Fit Inside Earth's Core"
THEME = {"accent": (255, 190, 70), "accent2": (255, 245, 210), "tint": (40, 14, 6)}
BIG = {"num": "95 KM TO SPARE", "top": "MARS INSIDE EARTH'S CORE"}

BEATS = [
 {"say": "Mars would fit inside Earth's core.", "vis": {"type": "core", "mode": "hook"}},
 {"say": "Cut Earth open. Under the crust and almost three thousand kilometers of rock, there's a ball of iron. Three thousand four hundred eighty five kilometers from the center to its edge.",
  "vis": {"type": "core", "mode": "peel", "head": {"num": "3,485 KM", "top": "EARTH'S CORE, CENTER TO EDGE"}}},
 {"say": "Mars is three thousand three hundred ninety. Drop it in, and there's about ninety five kilometers to spare.",
  "vis": {"type": "core", "mode": "drop", "head": {"num": "3,390 KM", "top": "MARS, CENTER TO SURFACE"}}},
 {"say": "Go deeper. The solid inner core is twelve hundred twenty kilometers. Pluto fits in there too, just barely. Our Moon doesn't.",
  "vis": {"type": "core", "mode": "inner", "head": {"num": "1,220 KM", "top": "THE SOLID INNER CORE"}}},
 {"say": "Which world should we drop in next? Mars would fit inside Earth's core.", "vis": {"type": "core", "mode": "tail"}},
]

SOURCES = ["NASA planetary fact sheets: Earth mean radius 6,371 km, core radius 3,485 km; Mars mean radius 3,389.5 km; Moon mean radius 1,737.4 km",
           "USGS: Earth's solid inner core has a radius of about 1,220 km",
           "NASA (New Horizons): Pluto's radius is 1,188.3 km",
           "Own calculations: 3,485 − 3,389.5 = 95 km to spare; 1,220 − 1,188.3 = about 32 km; Earth's crust and mantle together are about 2,886 km thick",
           "Earth's layers are drawn by code (simplified colours); all bodies are to scale with each other"]
