# Scale Short #70 — Mars Is Half as Wide as Earth. It Has as Much Land (Cosmic Scale)
# Format: comparison to something familiar (Earth's continents), paradox title (week 21/12 guideline).
# NASA Mars facts: radius 3,389.5 km (6,779 km wide); "its surface has nearly the same area as Earth's dry land".
# NASA Earth: 12,742 km mean diameter. CIA World Factbook: Earth surface 510.072 million km², land 148.94 million km² (29.2%), water 70.8%.
# Own calc: Mars surface 4π·3,389.5² = 144.37 million km² = 96.9% of Earth's land; width ratio 6,779 / 12,742 = 53%;
# 1 tile = 5.10 million km² -> Earth's land 29.2 tiles, Mars 28.3 tiles; leftover land 4.57 million km² (3%).
# Visual NEW: "landmars" (Earth peeled into a 10×10 tile board, land tiles regroup beside a Mars block, Mars wrapped by a green sweep).
# Theme NEW: rust + sea green on dark brown.
TITLE = "Mars Is Half as Wide as Earth. It Has as Much Land"
THEME = {"accent": (255, 130, 70), "accent2": (110, 225, 150), "tint": (34, 14, 8)}
BIG = {"num": "HALF AS WIDE", "top": "SAME LAND AS EARTH"}

BEATS = [
 {"say": "Mars is half as wide as Earth. It has just as much land.", "vis": {"type": "landmars", "mode": "hook"}},
 {"say": "Mars is six thousand seven hundred seventy nine kilometers across. Earth is twelve thousand seven hundred forty two. Barely more than half.",
  "vis": {"type": "landmars", "mode": "width", "head": {"num": "6,779 KM", "top": "VS EARTH'S 12,742 KM"}}},
 {"say": "But peel off Earth's surface, and seventy one percent of it is ocean. All the dry land adds up to a hundred forty nine million square kilometers.",
  "vis": {"type": "landmars", "mode": "tiles", "head": {"num": "29% LAND", "top": "149 MILLION KM²"}}},
 {"say": "Mars has no oceans. Its whole surface is a hundred forty four million. Ninety seven percent of all the land on Earth.",
  "vis": {"type": "landmars", "mode": "mars", "head": {"num": "97%", "top": "ALL OF MARS VS EARTH'S LAND"}}},
 {"say": "So peel off every continent, and you could wrap the entire planet Mars, with a little left over.",
  "vis": {"type": "landmars", "mode": "cover", "head": {"num": "EVERY CONTINENT", "top": "WRAPS ALL OF MARS"}}},
 {"say": "Which planet should we unwrap next? Mars is half as wide as Earth. It has just as much land.", "vis": {"type": "landmars", "mode": "tail"}},
]

SOURCES = ["NASA Mars facts: radius 3,389.5 km; \"its surface has nearly the same area as Earth's dry land\"",
           "NASA Earth fact sheet: mean diameter 12,742 km",
           "CIA World Factbook: Earth's surface 510.072 million km², land 148.94 million km² (29.2%), water 70.8%",
           "Own calculations: Mars surface 4π × 3,389.5² = 144.4 million km² = 97% of Earth's land; width 6,779 ÷ 12,742 = 53%; 1 tile = 5.1 million km²",
           "Tiles and globes drawn by code; the land/ocean tile pattern is illustrative, the tile counts are to scale"]
