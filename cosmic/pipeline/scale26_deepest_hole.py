# Scale Short #26 — Our Deepest Hole Is 0.2% of the Way to Earth's Center (Cosmic Scale)
# Format: "small vs giant". Kola Superdeep Borehole (USSR, Kola Peninsula): 12,262 m reached in 1989, still the deepest artificial point
# on Earth (drilling began in 1970); about 23 cm wide; rock near the bottom about 180 °C (expected ~100 °C) — Guinness World Records, Scientific American.
# Challenger Deep about 10,935 m (NOAA). Earth mean radius 6,371 km (NASA). Crust ~35 km under continents (USGS, illustrative band).
# Own calc: 12.262 / 6,371 = 0.19% of the way; Earth as an 8 cm apple (radius 4 cm): 12.262 / 6,371 × 40 mm = 0.077 mm, thinner than
# a 0.1 mm sheet of paper. Visual NEW: "borehole". Loop: the tail zooms back to the hook frame.
TITLE = "Our Deepest Hole Is 0.2% of the Way to Earth's Center"
THEME = {"accent": (255, 110, 80), "accent2": (255, 210, 120), "tint": (30, 14, 6)}
BIG = {"num": "12.3 KM", "top": "OUR DEEPEST HOLE EVER"}

BEATS = [
 {"say": "Twelve kilometers. Our deepest hole.", "vis": {"type": "borehole", "mode": "hook"}},
 {"say": "In nineteen eighty nine, Soviet drillers reached twelve thousand two hundred sixty two meters. Deeper than the deepest ocean.",
  "vis": {"type": "borehole", "mode": "column", "head": {"num": "12,262 M", "top": "KOLA SUPERDEEP BOREHOLE"}}},
 {"say": "It took almost twenty years. Down there, the rock was about one hundred eighty degrees Celsius, so they stopped.",
  "vis": {"type": "borehole", "mode": "column", "temp": True, "head": {"num": "180 °C", "top": "AT THE BOTTOM"}}},
 {"say": "Now zoom out. The center of the Earth is six thousand three hundred seventy one kilometers down.",
  "vis": {"type": "borehole", "mode": "zoom", "head": {"num": "0.19%", "top": "OF THE WAY TO THE CENTER"}}},
 {"say": "Shrink Earth to an apple, and our deepest hole is thinner than a sheet of paper. We have barely scratched the skin.",
  "vis": {"type": "borehole", "mode": "apple", "head": {"num": "0.08 MM", "top": "ON AN APPLE-SIZED EARTH"}}},
 {"say": "How deep do you think we'll ever go? Twelve kilometers, our deepest hole.",
  "vis": {"type": "borehole", "mode": "tail"}},
]

SOURCES = ["Guinness World Records / Scientific American: the Kola Superdeep Borehole reached 12,262 m in 1989, the deepest artificial point on Earth; it is about 23 cm wide and rock near the bottom was about 180 °C",
           "NOAA: Challenger Deep, the deepest known point of the ocean, is about 10,935 m deep",
           "NASA Earth fact sheet: mean radius 6,371 km",
           "Own calculations: 12.262 / 6,371 = 0.19% of the way to the center; on an 8 cm apple-sized Earth the hole would be 0.077 mm deep, thinner than a 0.1 mm sheet of paper"]
