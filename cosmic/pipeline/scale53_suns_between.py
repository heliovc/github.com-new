# Scale Short #53 — 107 Suns Fit Between Earth and the Sun (Cosmic Scale)
# Format: "X inside Y" (Suns inside the gap). IAU 2012: 1 au = 149,597,870.7 km. NASA NSSDC Sun fact sheet: volumetric mean radius
# 695,700 km (diameter 1,391,400 km); Sun = 109 Earths wide (NASA). Own calc: 149,597,871 / 1,391,400 = 107.5 Suns; light: 1,391,400 /
# 299,792.458 = 4.64 s per Sun; 1 au / c = 499.0 s = 8 min 19 s; apparent size 2·atan(695,700 / 1 au) = 0.533°, 360 / 0.533 = 675 Suns
# around a full circle. (Edge-to-edge the gap is 1 au minus both radii: 106.5 Suns; we quote centre to centre, 107.)
# Visual NEW: "sunrow". Theme NEW: dawn amber on violet dusk.
TITLE = "107 Suns Fit Between Earth and the Sun"
THEME = {"accent": (255, 190, 80), "accent2": (190, 160, 255), "tint": (36, 16, 60)}
BIG = {"num": "107 SUNS", "top": "FIT BETWEEN US AND THE SUN"}

BEATS = [
 {"say": "A hundred and seven Suns fit in this gap.", "vis": {"type": "sunrow", "mode": "hook"}},
 {"say": "Line up copies of the Sun, side by side, from the Sun to Earth. You need a hundred and seven to bridge the distance.",
  "vis": {"type": "sunrow", "mode": "row", "head": {"num": "107.5", "top": "SUN-WIDTHS TO EARTH"}}},
 {"say": "And each Sun is already a hundred and nine Earths wide.",
  "vis": {"type": "sunrow", "mode": "earth", "head": {"num": "109 EARTHS", "top": "ACROSS ONE SUN"}}},
 {"say": "Even light needs eight minutes and nineteen seconds to cross that gap. Four point six seconds for every Sun.",
  "vis": {"type": "sunrow", "mode": "light", "head": {"num": "8 MIN 19 S", "top": "FOR SUNLIGHT TO REACH US"}}},
 {"say": "Now bend that line into a circle around you. Six hundred seventy five Suns would wrap all the way around your sky.",
  "vis": {"type": "sunrow", "mode": "sky", "head": {"num": "675 SUNS", "top": "AROUND YOUR WHOLE SKY"}}},
 {"say": "What should we line up next? A hundred and seven Suns fit in this gap.", "vis": {"type": "sunrow", "mode": "tail"}},
]

SOURCES = ["IAU 2012 Resolution B2: 1 astronomical unit = 149,597,870.7 km (Earth's average distance from the Sun)",
           "NASA NSSDC Sun fact sheet: volumetric mean radius 695,700 km (diameter 1,391,400 km); NASA: the Sun is about 109 Earths wide",
           "Own calculations: 149,597,871 ÷ 1,391,400 = 107.5 Sun-widths (centre to centre); light at 299,792 km/s crosses one Sun-width in 4.64 s and 1 au in 499 s (8 min 19 s); the Sun spans 0.53° of sky, so about 675 Suns make a full circle",
           "Sun, Earth and sky are drawn by code; the column is to scale (the Earth would be 0.1 px)"]
