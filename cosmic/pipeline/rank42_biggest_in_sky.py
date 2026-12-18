# Ranking #42 — Top 5 Biggest Planets in Our Sky (Cosmic Scale)
# Ranked by the largest apparent diameter each planet reaches as seen from Earth (NASA NSSDC fact sheets, "apparent diameter from
# Earth, maximum", arcseconds): Venus 66.0″, Jupiter 50.1″, Mars 25.1″, Saturn 19.9″ (ball only; older sheet 20.1″), Mercury 13.0″
# (Uranus 4.1″, Neptune 2.4″). Venus' minimum distance 38.2 million km, Jupiter's 588.5 million km (NSSDC). Venus and Mercury look
# biggest near inferior conjunction, as thin crescents. Own calc: full Moon ~1,865″ (3,474.8 km at 384,400 km) / 66 = 28 Venuses across;
# Saturn's main rings 2.269 × its radius -> ~45″. Teaser for EP28 (planets in the Moon's place: Jupiter 41 Moons wide).
# Visual NEW: "eyepiece". Theme NEW: telescope brass / crescent cream on deep navy.
TITLE = "Top 5 Biggest Planets in Our Sky"
THEME = {"accent": (255, 196, 90), "accent2": (190, 225, 255), "star_col": (255, 230, 190), "tint": (14, 20, 54),
         "bar": "TOP 5 BIGGEST PLANETS IN OUR SKY", "hook": "eyepiece", "outro": "eyepiece",
         "outro_note": "all five at one magnification"}

HOOK = {"say": "The biggest planet in our sky isn't Jupiter.",
        "big": "66″", "top": "#1 at its biggest, in arcseconds", "sub": "the 5 planets that look biggest from Earth"}

ITEMS = [
 {"rank": 5, "name": "Mercury", "short": "Mercury", "tag": "closest to the Sun", "num": 13.0, "dec": 1, "suffix": "″", "unit": "arcseconds at most",
  "source": "NASA Mercury fact sheet", "vis": {"type": "eyepiece", "kind": "rock", "phase": 0.35, "note": "biggest as a thin crescent"},
  "say": "Number five. Mercury. Thirteen arcseconds at most, and by then it's a thin crescent."},
 {"rank": 4, "name": "Saturn", "short": "Saturn", "tag": "the ball, without its rings", "num": 19.9, "dec": 1, "suffix": "″", "unit": "arcseconds, about 45 with rings",
  "source": "NASA Saturn fact sheet", "vis": {"type": "eyepiece", "kind": "saturn", "ring_arc": 45, "note": "the rings more than double it"},
  "say": "Number four. Saturn. Under twenty arcseconds for the planet, about forty five with its rings."},
 {"rank": 3, "name": "Mars", "short": "Mars", "tag": "only at its closest passes", "num": 25.1, "dec": 1, "suffix": "″", "unit": "arcseconds at most",
  "source": "NASA Mars fact sheet", "vis": {"type": "eyepiece", "kind": "mars", "note": "most years it looks far smaller"},
  "say": "Number three. Mars. Twenty five arcseconds, but only on its closest passes. Most of the time it's much smaller."},
 {"rank": 2, "name": "Jupiter", "short": "Jupiter", "tag": "the biggest planet, only #2", "num": 50.1, "dec": 1, "suffix": "″", "unit": "arcseconds at most",
  "source": "NASA Jupiter fact sheet", "vis": {"type": "eyepiece", "kind": "jupiter", "note": "never closer than 588 million km"},
  "say": "Number two. Jupiter. Fifty arcseconds. The biggest planet, but it never comes closer than about five hundred ninety million kilometers."},
 {"rank": 1, "name": "Venus", "short": "Venus", "tag": "our closest neighbour", "num": 66.0, "dec": 1, "suffix": "″", "unit": "arcseconds at its closest",
  "source": "NASA Venus fact sheet", "vis": {"type": "eyepiece", "kind": "venus", "phase": 0.8, "note": "38 million km away, a thin crescent"},
  "say": "And number one. Venus. Sixty six arcseconds. It swings closer than any other planet, thirty eight million kilometers. Still, twenty eight of it would fit across the full Moon."},
]

OUTRO = {"say": "Now put them where the Moon is, and Jupiter would be forty one Moons wide. Which planet would you put there? Subscribe to Cosmic Scale."}

SOURCES = ["NASA NSSDC planetary fact sheets, apparent diameter from Earth (maximum, seconds of arc): Venus 66.0, Jupiter 50.1, Mars 25.1, Saturn 19.9 (ball only; earlier editions 20.1), Mercury 13.0; Uranus 4.1 and Neptune 2.4",
           "NASA NSSDC: minimum distance from Earth: Venus 38.2 million km, Jupiter 588.5 million km",
           "Venus and Mercury look largest near inferior conjunction, when only a thin crescent is lit; Mars reaches about 25 arcseconds only at its closest oppositions",
           "Own calculations: the full Moon is about 1,865 arcseconds wide (3,474.8 km at 384,400 km), so about 28 Venuses at their biggest would fit across it; Saturn's main rings reach 2.27 times its radius, about 45 arcseconds; at the Moon's distance Jupiter would be 21.4 degrees wide, 41 Moons (see the full episode)",
           "Eyepiece views are drawn by code at one common magnification; planet phases are illustrative"]
