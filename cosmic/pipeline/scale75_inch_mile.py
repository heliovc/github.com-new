# Scale Short #75 — If Earth Were 1 Inch From the Sun, a Light-Year Would Be a Mile (Cosmic Scale)
# Format: everyday objects (an inch on a ruler, a mile of road, a room, a walk, a globe) — week 21/12 guideline.
# 1 light-year = 63,241.08 AU (IAU units; Wikipedia "Light-year"); 1 mile = 63,360 inches -> 1 ly at 1 AU = 1 in is 0.998 mile.
# Neptune 30.07 AU (NASA) = 30 in; Voyager 1 ~173 AU (1 light-day, NASA/JPL, late 2026) = 14.4 ft; Proxima Centauri 4.2465 ly = 4.24 mi
# (walk at 3 mph = 85 min); galactic centre ~26,000 ly (NASA) = 25,950 mi > Earth's equator 24,901 mi; Andromeda 2.5 million ly (NASA)
# = 2.5 million mi = 10.4 one-way trips of 238,855 mi (NASA mean Earth–Moon distance).
# Visual NEW: "inchmile" (wooden inch ruler + perspective road with a 1 MILE sign; log zoom-out of the ruler; room floor plan; town-map
# walk; great circle around Earth; Earth–Moon shuttle at true scale). Theme NEW: ruler yellow + sky blue.
TITLE = "If Earth Were 1 Inch From the Sun, a Light-Year Would Be a Mile"
THEME = {"accent": (255, 214, 90), "accent2": (120, 210, 255), "tint": (8, 14, 44)}
BIG = {"num": "1 INCH", "top": "SUN TO EARTH"}

BEATS = [
 {"say": "Earth, one inch from the Sun. A light-year? One mile.", "vis": {"type": "inchmile", "mode": "hook"}},
 {"say": "On this scale, Neptune is thirty inches out. About an arm's length.",
  "vis": {"type": "inchmile", "mode": "ruler", "head": {"num": "30 INCHES", "top": "TO NEPTUNE"}}},
 {"say": "Voyager One, after forty-nine years of flying, is fourteen feet away. Just across a room.",
  "vis": {"type": "inchmile", "mode": "room", "head": {"num": "14 FEET", "top": "OUR FARTHEST PROBE"}}},
 {"say": "The nearest star? Over four miles. An hour and a half on foot.",
  "vis": {"type": "inchmile", "mode": "walk", "head": {"num": "4.2 MILES", "top": "TO THE NEAREST STAR"}}},
 {"say": "The center of our galaxy? Twenty-six thousand miles. More than once around the Earth.",
  "vis": {"type": "inchmile", "mode": "globe", "head": {"num": "26,000 MI", "top": "TO THE GALAXY'S CENTER"}}},
 {"say": "And the Andromeda galaxy? Two and a half million miles. Ten trips to the Moon.",
  "vis": {"type": "inchmile", "mode": "moon", "head": {"num": "2.5 MILLION MI", "top": "TO ANDROMEDA"}}},
 {"say": "What should we measure next? Earth, one inch from the Sun. A light-year? One mile.", "vis": {"type": "inchmile", "mode": "tail"}},
]

SOURCES = ["IAU units / Wikipedia, Light-year: 1 light-year = 9.4607 trillion km = 63,241 astronomical units",
           "1 mile = 63,360 inches, so with 1 AU = 1 inch a light-year is 63,241 inches = 0.998 mile",
           "NASA: Neptune orbits at 30.07 AU; Voyager 1 reached about one light-day (173 AU) from Earth in late 2026",
           "Proxima Centauri: 4.2465 light-years (ESA/Gaia); galactic center about 26,000 light-years and Andromeda about 2.5 million light-years (NASA)",
           "Own calculations: 30.07 in ≈ 76 cm; 173 in = 14.4 ft (4.4 m); 4.24 mi at 3 mph ≈ 85 min; 26,000 mi vs Earth's equator 24,901 mi; 2.5 million mi ÷ 238,855 mi (mean Earth–Moon distance) ≈ 10.4 trips"]
