# Ranking #34 — Top 5 Biggest Ring Systems (Cosmic Scale)
# Ranked by how far the rings reach from the center of their planet (outer edge).
# Uranus mu ring: centered at 97,700 km, ~17,000 km wide -> outer edge ~106,000 km (USGS Gazetteer of Planetary Nomenclature, ring table;
# Showalter & Lissauer, Science 2006). Jupiter: Thebe gossamer ring out to ~226,000 km (USGS ring table). Saturn E ring: ~180,000 to
# 480,000 km (USGS ring table). Saturn's Phoebe ring: found by NASA's Spitzer in 2009, outer edge ~12.5 million km or more, tilted ~27° to
# the main rings (Verbiscer, Skrutskie & Hamilton, Nature 2009). J1407b (candidate): eclipse model with ~37 rings out to ~0.6 AU = ~90 million
# km, ~200 times Saturn's rings (Kenworthy & Mamajek, ApJ 2015). Own calc: 384,400 km Moon distance -> 0.28, 0.59, 1.25, 32.5, 234 Moon trips;
# 90 million km = 0.60 AU (past Mercury's orbit, 0.39 AU, short of Venus, 0.72 AU).
# Visual NEW: "rings" (tilted code-drawn ring disks at per-item scale + same-scale Moon orbit + log reach ruler). Theme NEW: gold / ice on teal.
TITLE = "Top 5 Biggest Ring Systems"
THEME = {"accent": (255, 205, 110), "accent2": (140, 225, 255), "star_col": (255, 225, 170), "tint": (6, 40, 48),
         "bar": "TOP 5 BIGGEST RING SYSTEMS", "hook": "rings", "outro": "rings",
         "outro_note": "#1 would reach past Mercury from our Sun"}

HOOK = {"say": "These rings are two hundred times wider than Saturn's.",
        "big": "200×", "top": "wider than Saturn's rings", "sub": "and we never saw the thing they circle"}

ITEMS = [
 {"rank": 5, "name": "Uranus", "short": "Uranus", "tag": "the faint mu ring", "num": 106000, "unit": "km from the planet's center",
  "source": "USGS ring table; Showalter & Lissauer 2006", "vis": {"type": "rings", "kind": "main", "r0": 38000, "r1": 106000, "rp": 25559,
  "col": (150, 200, 255), "pcol": (160, 220, 225), "gaps": [(52000, 86000)], "note": "found by Hubble in 2003"},
  "say": "Number five. Uranus. Its faint outer ring, found by Hubble in two thousand three, reaches a hundred and six thousand kilometers from the planet's center."},
 {"rank": 4, "name": "Jupiter", "short": "Jupiter", "tag": "ghostly gossamer rings", "num": 226000, "unit": "km from the planet's center",
  "source": "USGS ring table (Thebe gossamer ring)", "vis": {"type": "rings", "kind": "dust", "r0": 92000, "r1": 226000, "rp": 71492,
  "col": (255, 170, 120), "pcol": (215, 175, 135), "note": "made of dust knocked off tiny moons"},
  "say": "Number four. Jupiter. Yes, it has rings. Ghostly dust, knocked off tiny moons, out to two hundred twenty six thousand kilometers."},
 {"rank": 3, "name": "Saturn's E ring", "short": "E ring", "tag": "fed by Enceladus' geysers", "num": 480000, "unit": "km from Saturn's center",
  "source": "USGS ring table", "vis": {"type": "rings", "kind": "dust", "r0": 67000, "r1": 480000, "rp": 60268,
  "col": (170, 230, 255), "pcol": (226, 192, 140), "note": "it reaches past our Moon's distance"},
  "say": "Number three. Saturn's E ring. Not the famous bright ones. This blue haze, fed by ice geysers on Enceladus, reaches four hundred eighty thousand kilometers. Farther than our Moon."},
 {"rank": 2, "name": "Phoebe ring", "short": "Phoebe", "tag": "Saturn's hidden giant", "num": 12.5, "dec": 1, "suffix": " million", "unit": "km from Saturn",
  "source": "Verbiscer et al., Nature 2009 (Spitzer)", "vis": {"type": "rings", "kind": "dust", "r0": 4.0e6, "r1": 12.5e6, "rp": 60268,
  "col": (255, 150, 120), "pcol": (226, 192, 140), "pname": "Saturn", "tilt2": 27, "squash": 2.2, "note": "32 trips to the Moon, tilted 27°"},
  "say": "Number two. Saturn again. In two thousand nine, an infrared telescope found a dark, tilted ring twelve and a half million kilometers out. Thirty two times the distance to our Moon."},
 {"rank": 1, "name": "J1407b", "short": "J1407b", "tag": "a world we have never seen", "num": 90, "suffix": " million", "unit": "km from the hidden world",
  "source": "Kenworthy & Mamajek, ApJ 2015", "vis": {"type": "rings", "kind": "many", "r0": 4.0e6, "r1": 90e6, "rp": 0, "unseen": True,
  "col": (255, 205, 110), "gaps": [(58e6, 64e6), (40e6, 42e6), (76e6, 78e6)], "note": "37 rings, seen only as a shadow"},
  "say": "And number one. J fourteen oh seven b. We have never seen it, only its shadow crossing a star. Thirty seven rings, reaching about ninety million kilometers. Two hundred times Saturn's rings."},
]

OUTRO = {"say": "Around our Sun, those rings would reach past Mercury. Which ring should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["USGS Gazetteer of Planetary Nomenclature, ring table: Uranus mu ring centered at 97,700 km, about 17,000 km wide (outer edge ~106,000 km; Showalter & Lissauer, Science 2006, Hubble images from 2003); Jupiter's Thebe gossamer ring out to about 226,000 km; Saturn's E ring from about 180,000 to 480,000 km",
           "Verbiscer, Skrutskie & Hamilton, Nature (2009): NASA's Spitzer found Saturn's Phoebe ring, reaching about 12.5 million km or more from Saturn and tilted about 27 degrees to the main rings",
           "Kenworthy & Mamajek, The Astrophysical Journal (2015): the candidate ring system of J1407b, modeled from a 2007 eclipse, has about 37 rings reaching about 0.6 AU (about 90 million km), roughly 200 times larger than Saturn's rings",
           "Own calculations: Moon distance 384,400 km; 480,000 km = 1.25, 12.5 million km = 32.5 Moon distances; 90 million km = 0.60 AU, past Mercury's orbit (0.39 AU)",
           "Ring systems are drawn by code and simplified; planets and rings are to scale within each scene"]
