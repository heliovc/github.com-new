# Scale Short #69 — Two Moons Fit Side by Side Inside Earth's Core. Barely (Cosmic Scale)
# Format: "[X] Fits Inside [Y]'s Core" (week 21/12 guideline: Mars-in-core 815, Jupiter-in-Sun's-core 618 views).
# NASA Earth fact sheet: mean radius 6,371 km, core radius 3,485 km -> core 6,970 km across, 2,886 km of rock above it.
# NASA Moon fact sheet: mean radius 1,737.4 km (diameter 3,474.8 km). USGS: solid inner core radius ~1,220 km.
# Own calc: 2 × 3,474.8 = 6,949.6 km -> 20.4 km to spare in total (~10 km each side); volume (3,485 / 1,737.4)^3 = 8.07 Moons;
# inner core 2,440 / 3,474.8 = 70% of the Moon's width.
# Visual NEW: "twomoons" (x-ray Earth: wireframe globe, translucent mantle, glowing core; two Moons drop in side by side with an edge
# magnifier showing the 10 km gap; eight Moons melt into the core level; inner core vs the Moon side by side).
# Theme NEW: x-ray cyan / molten orange on deep navy.
TITLE = "Two Moons Fit Side by Side Inside Earth's Core. Barely"
THEME = {"accent": (255, 160, 60), "accent2": (120, 230, 255), "tint": (6, 14, 32)}
BIG = {"num": "2 MOONS", "top": "INSIDE EARTH'S CORE"}

BEATS = [
 {"say": "Two Moons fit side by side inside Earth's core.", "vis": {"type": "twomoons", "mode": "hook"}},
 {"say": "Dig down almost three thousand kilometers, through solid rock, and you reach a ball of iron. Six thousand nine hundred seventy kilometers wide.",
  "vis": {"type": "twomoons", "mode": "xray", "head": {"num": "6,970 KM", "top": "EARTH'S CORE, EDGE TO EDGE"}}},
 {"say": "Our Moon is three thousand four hundred seventy five. Drop in two, and they fit. Barely. About ten kilometers to spare on each side.",
  "vis": {"type": "twomoons", "mode": "drop", "head": {"num": "2 × 3,475 KM", "top": "= 6,950 KM OF MOON"}}},
 {"say": "Melt them down instead, and the core holds the volume of eight Moons.",
  "vis": {"type": "twomoons", "mode": "volume", "head": {"num": "8 MOONS", "top": "OF VOLUME IN THE CORE"}}},
 {"say": "But the solid ball at the very center is only seventy percent as wide as one Moon.",
  "vis": {"type": "twomoons", "mode": "inner", "head": {"num": "70%", "top": "INNER CORE VS THE MOON"}}},
 {"say": "Which world should we drop in next? Two Moons fit side by side inside Earth's core.", "vis": {"type": "twomoons", "mode": "tail"}},
]

SOURCES = ["NASA Earth fact sheet: mean radius 6,371 km; core radius 3,485 km",
           "NASA Moon fact sheet: mean radius 1,737.4 km (diameter 3,474.8 km)",
           "USGS: Earth's solid inner core has a radius of about 1,220 km",
           "Own calculations: core 6,970 km across vs two Moons 6,949.6 km = about 20 km to spare (10 km each side); core volume = (3,485 ÷ 1,737.4)³ = 8.1 Moons; inner core 2,440 km = 70% of the Moon's width; rock above the core 2,886 km",
           "Earth's layers are drawn by code in an x-ray style (simplified); Earth, core and Moons are to scale with each other"]
