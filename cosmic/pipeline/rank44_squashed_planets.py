# Ranking #44 — Top 5 Most Squashed Planets (Cosmic Scale)
# Ranked by ellipticity (flattening) from the NASA NSSDC planetary fact sheets, (equatorial − polar radius) / equatorial radius:
# Saturn 0.09796 (60,268 / 54,364 km), Jupiter 0.06487 (71,492 / 66,854), Uranus 0.02293 (25,559 / 24,973), Neptune 0.01708
# (24,764 / 24,341), Mars 0.00589 (3,396.2 / 3,376.2); Earth 0.00335 (6,378.1 / 6,356.8) is 6th. Own calc: diameter differences
# Saturn 11,808 km (93% of Earth's 12,742 km diameter), Jupiter 9,276, Uranus 1,172, Neptune 846, Mars 40 km.
# Sidereal rotation periods (NASA): Jupiter 9.9 h, Saturn 10.7 h, Neptune 16.1 h, Uranus 17.2 h, Mars 24.6 h. Saturn spins slower than
# Jupiter but is the least dense planet (0.687 g/cm³ vs 1.326), so its equator bulges more.
# Visual NEW: "squash". Theme NEW: coral / mint on deep teal.
TITLE = "Top 5 Most Squashed Planets"
THEME = {"accent": (255, 150, 120), "accent2": (150, 240, 210), "star_col": (230, 240, 255), "tint": (8, 44, 50),
         "bar": "TOP 5 MOST SQUASHED PLANETS", "hook": "squash", "outro": "squash",
         "outro_note": "the faster and lighter, the fatter the waist"}

HOOK = {"say": "This planet is squashed by almost one Earth.",
        "big": "11,808 km", "top": "#1 is shorter pole to pole", "sub": "the 5 most squashed planets"}

ITEMS = [
 {"rank": 5, "name": "Mars", "short": "Mars", "tag": "flatter than Earth", "num": 0.59, "dec": 2, "suffix": "%", "unit": "flatter at the poles",
  "source": "NASA Mars Fact Sheet (ellipticity)", "vis": {"type": "squash", "kind": "mars", "spin_h": 24.6, "gap_km": 40, "note": "half Earth's size, twice as squashed"},
  "say": "Number five. Mars. Zero point six percent. Half Earth's size, but almost twice as squashed."},
 {"rank": 4, "name": "Neptune", "short": "Neptune", "tag": "the windy blue one", "num": 1.71, "dec": 2, "suffix": "%", "unit": "flatter at the poles",
  "source": "NASA Neptune Fact Sheet (ellipticity)", "vis": {"type": "squash", "kind": "neptune", "spin_h": 16.1, "gap_km": 846, "note": "846 km shorter pole to pole"},
  "say": "Number four. Neptune. One point seven percent. Eight hundred kilometers shorter, pole to pole."},
 {"rank": 3, "name": "Uranus", "short": "Uranus", "tag": "it spins on its side", "num": 2.29, "dec": 2, "suffix": "%", "unit": "flatter at the poles",
  "source": "NASA Uranus Fact Sheet (ellipticity)", "vis": {"type": "squash", "kind": "uranus", "spin_h": 17.2, "gap_km": 1172, "note": "its poles point at the Sun"},
  "say": "Number three. Uranus. Two point three percent. And it rolls around the Sun on its side."},
 {"rank": 2, "name": "Jupiter", "short": "Jupiter", "tag": "the fastest spinner", "num": 6.49, "dec": 2, "suffix": "%", "unit": "flatter at the poles",
  "source": "NASA Jupiter Fact Sheet (ellipticity)", "vis": {"type": "squash", "kind": "jupiter", "spin_h": 9.9, "gap_km": 9276, "note": "a day lasts under 10 hours"},
  "say": "Number two. Jupiter. Six and a half percent. A day there lasts under ten hours, and the spin flings its middle outward."},
 {"rank": 1, "name": "Saturn", "short": "Saturn", "tag": "you can see it squashed", "num": 9.80, "dec": 2, "suffix": "%", "unit": "flatter at the poles",
  "source": "NASA Saturn Fact Sheet (ellipticity)", "vis": {"type": "squash", "kind": "saturn", "spin_h": 10.7, "gap_km": 11808, "note": "almost one Earth shorter, top to bottom"},
  "say": "And number one. Saturn. Almost ten percent. It spins slower than Jupiter, but it's so light, its waist bulges by almost an Earth."},
]

OUTRO = {"say": "And Earth? Only zero point three percent. Our equator sticks out just twenty one kilometers. Which planet should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA NSSDC Planetary Fact Sheets — ellipticity (equatorial minus polar radius, divided by equatorial radius): Saturn 0.09796, Jupiter 0.06487, Uranus 0.02293, Neptune 0.01708, Mars 0.00589, Earth 0.00335",
           "NASA NSSDC: equatorial / polar radii — Saturn 60,268 / 54,364 km, Jupiter 71,492 / 66,854 km, Uranus 25,559 / 24,973 km, Neptune 24,764 / 24,341 km, Mars 3,396.2 / 3,376.2 km, Earth 6,378.1 / 6,356.8 km",
           "NASA NSSDC: sidereal rotation periods — Jupiter 9.9 h, Saturn 10.7 h, Neptune 16.1 h, Uranus 17.2 h, Mars 24.6 h; mean densities Saturn 0.687 and Jupiter 1.326 g/cm³",
           "Own calculations: pole-to-pole versus equator diameter difference — Saturn 11,808 km (93% of Earth's diameter), Jupiter 9,276 km, Uranus 1,172 km, Neptune 846 km, Mars 40 km; Earth's equatorial radius exceeds its polar radius by 21 km",
           "Planets are drawn by code at the same width in their true shapes (not exaggerated); the magnifier zooms on the pole"]
