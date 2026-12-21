# Ranking #45 — Top 5 Most Oval Planet Orbits (Cosmic Scale)
# Ranked by orbital eccentricity, NASA NSSDC planetary fact sheets: Mercury 0.2056 (perihelion 46.0 / aphelion 69.8 million km), Mars 0.0935
# (206.6 / 249.2), Saturn 0.0565 (~1,353 / ~1,515), Jupiter 0.0489 (740.6 / 816.4), Uranus 0.0457 (2,741 / 3,004); Earth 0.0167, Neptune
# 0.0113, Venus 0.0068. Own calc: sunlight at nearest vs farthest = ((1 + e) / (1 − e))² — Mercury 2.30×, Mars 1.46×, Saturn 1.25×,
# Jupiter 1.22×, Uranus 1.20×; Earth 1.07×. Earth's 2027 perihelion: 3 Jan 2027 ~02:33 UTC, ~147.1 million km (USNO via EarthSky).
# Visual NEW: "oval". Theme NEW: lime / lilac on deep plum.
TITLE = "Top 5 Most Oval Planet Orbits"
THEME = {"accent": (200, 255, 110), "accent2": (215, 180, 255), "star_col": (240, 235, 255), "tint": (40, 14, 48),
         "bar": "TOP 5 MOST OVAL ORBITS", "hook": "oval", "outro": "oval",
         "outro_note": "Earth's orbit is almost a perfect circle"}

HOOK = {"say": "On this planet, the Sun more than doubles.",
        "big": "2.3×", "top": "more sunlight at its closest", "sub": "the 5 most oval planet orbits"}

ITEMS = [
 {"rank": 5, "name": "Uranus", "short": "Uranus", "num": 0.0457, "dec": 3, "unit": "orbit eccentricity (0 = circle)",
  "source": "NASA Uranus Fact Sheet", "vis": {"type": "oval", "col": (150, 225, 230), "near": "2,741 M km", "far": "3,004 M km", "note": "262 million km in and out", "period_s": 6.5},
  "say": "Number five. Uranus. Its distance from the Sun swings by two hundred sixty million kilometers."},
 {"rank": 4, "name": "Jupiter", "short": "Jupiter", "num": 0.0489, "dec": 3, "unit": "orbit eccentricity (0 = circle)",
  "source": "NASA Jupiter Fact Sheet", "vis": {"type": "oval", "col": (225, 185, 140), "near": "740.6 M km", "far": "816.4 M km", "note": "22% more sunlight at its closest", "period_s": 6.0},
  "say": "Number four. Jupiter. At its closest, it gets twenty two percent more sunlight."},
 {"rank": 3, "name": "Saturn", "short": "Saturn", "num": 0.0565, "dec": 3, "unit": "orbit eccentricity (0 = circle)",
  "source": "NASA Saturn Fact Sheet", "vis": {"type": "oval", "col": (235, 210, 150), "near": "~1,353 M km", "far": "~1,515 M km", "note": "25% more sunlight at its closest", "period_s": 6.0},
  "say": "Number three. Saturn. A quarter more sunlight at the near end."},
 {"rank": 2, "name": "Mars", "short": "Mars", "num": 0.0935, "dec": 3, "unit": "orbit eccentricity (0 = circle)",
  "source": "NASA Mars Fact Sheet", "vis": {"type": "oval", "col": (230, 110, 70), "near": "206.6 M km", "far": "249.2 M km", "note": "46% more sunlight at its closest", "period_s": 5.0},
  "say": "Number two. Mars. Forty six percent more sunlight. Its southern summers are short and hot."},
 {"rank": 1, "name": "Mercury", "short": "Mercury", "num": 0.2056, "dec": 3, "unit": "orbit eccentricity (0 = circle)",
  "source": "NASA Mercury Fact Sheet", "vis": {"type": "oval", "col": (200, 195, 190), "near": "46.0 M km", "far": "69.8 M km", "note": "2.3× more sunlight at its closest", "period_s": 4.0},
  "say": "And number one. Mercury. Forty six million kilometers at its closest, seventy at its farthest. The sunlight more than doubles."},
]

OUTRO = {"say": "And Earth? Almost a circle. We're closest to the Sun on January third, in the middle of northern winter. Which orbit should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA NSSDC Planetary Fact Sheets — orbital eccentricity: Mercury 0.2056, Mars 0.0935, Saturn 0.0565, Jupiter 0.0489, Uranus 0.0457, Earth 0.0167",
           "NASA NSSDC — perihelion / aphelion (million km): Mercury 46.0 / 69.8, Mars 206.6 / 249.2, Saturn ~1,353 / ~1,515, Jupiter 740.6 / 816.4, Uranus 2,741 / 3,004",
           "Own calculations: sunlight at nearest vs farthest point = ((1 + e) ÷ (1 − e))² — Mercury 2.30×, Mars 1.46×, Saturn 1.25×, Jupiter 1.22×, Uranus 1.20×, Earth 1.07×",
           "US Naval Observatory (via EarthSky): Earth's perihelion on 3 January 2027 (UTC), about 147.1 million km from the Sun",
           "Orbits are drawn by code at the same size in their true shapes; planets and Sun are not to scale"]
