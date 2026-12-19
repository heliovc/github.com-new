# Scale Short #52 — 57 Earths Fit Inside Neptune. You'd Weigh Only 14% More (Cosmic Scale)
# Format: "X inside Y". NASA NSSDC Neptune fact sheet (Neptune/Earth ratios): volume 57.74, mass 17.15, volumetric mean radius 24,622 km
# (3.88 Earth radii), equatorial gravity at the 1-bar level 11.15 m/s² = 1.14 g (ESA lists the same 11.15 / 1.14). Own calc: 3.883³ = 58.5
# (the volume ratio uses the oblate shape, 57.74); g ratio = 17.15 / 3.883² = 1.14; 70 kg × 1.138 = 79.6 kg read on a scale.
# Neptune is mostly a hot dense fluid of "icy" materials (water, methane, ammonia) over a small rocky core (NASA Science), so per litre it
# is far lighter than Earth (1.64 vs 5.51 g/cm³). Visual NEW: "neptune". Theme NEW: deep ocean blue / ice cyan with a coral accent.
TITLE = "57 Earths Fit Inside Neptune. You'd Weigh Only 14% More"
THEME = {"accent": (255, 150, 120), "accent2": (130, 230, 255), "tint": (8, 26, 60)}
BIG = {"num": "57 EARTHS", "top": "FIT INSIDE NEPTUNE"}

BEATS = [
 {"say": "Fifty seven Earths fit inside Neptune.", "vis": {"type": "neptune", "mode": "hook"}},
 {"say": "It's almost four times wider than Earth, so by volume it swallows fifty seven point seven Earths.",
  "vis": {"type": "neptune", "mode": "fill", "head": {"num": "57.7×", "top": "EARTH'S VOLUME"}}},
 {"say": "But it's made of gas and ices, not solid rock. So it only weighs seventeen Earths.",
  "vis": {"type": "neptune", "mode": "bars", "head": {"num": "17×", "top": "EARTH'S MASS"}}},
 {"say": "And its cloud tops sit almost four times farther from the center. So gravity up there is just one point one four times ours.",
  "vis": {"type": "neptune", "mode": "why", "head": {"num": "1.14 g", "top": "AT THE CLOUD TOPS"}}},
 {"say": "Step on a scale up there, and seventy kilos reads about eighty. Only fourteen percent more.",
  "vis": {"type": "neptune", "mode": "weigh", "head": {"num": "+14%", "top": "ON THE SCALE"}}},
 {"say": "Which planet should we stand on next? Fifty seven Earths fit inside Neptune.", "vis": {"type": "neptune", "mode": "tail"}},
]

SOURCES = ["NASA NSSDC Neptune fact sheet (ratio to Earth): volume 57.74, mass 17.15, volumetric mean radius 24,622 km (3.88 Earth radii), gravity 11.15 m/s² (1.14) at the 1-bar level",
           "ESA Neptune fact sheet: gravity at the equator, 1-bar level, 11.15 m/s² (1.14 × Earth)",
           "NASA Science, Neptune: most of its mass is a hot, dense fluid of icy materials (water, methane, ammonia) above a small rocky core",
           "Own calculations: 17.15 ÷ 3.88² = 1.14; a 70 kg person would read about 79.6 kg; 57.7 Earths by volume (the Earths in the animation are drawn smaller so the pile fits)",
           "Neptune, Earths and the scale are drawn by code"]
