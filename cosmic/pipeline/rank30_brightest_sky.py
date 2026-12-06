# Ranking #30 — Top 5 Brightest Things in Our Sky (Cosmic Scale)
# Brightness compared with Sirius (V = −1.46, the brightest night-time star): factor = 10^(0.4 × (−1.46 − m)).
# NASA NSSDC fact sheets: Jupiter max visual magnitude −2.94 -> 3.9×; Venus max −4.8 (fact sheet updated Jan 2024) -> 22×; full Moon
# −12.74 -> 32,500×; Sun V = −26.74 -> 1.3 × 10^10 (13 billion ×). ISS: NASA "Spot the Station": the third brightest object in the sky;
# about −5.9 at its best (widely used estimate) -> ~60×. Sun / full Moon = 10^(0.4 × 14) = 398,000× (~400,000).
# Visual NEW: "lux" (sky panel that brightens with log brightness + object drawn by code + log bar × Sirius). Theme NEW: dusk violet / gold.
TITLE = "Top 5 Brightest Things in Our Sky"
THEME = {"accent": (255, 214, 120), "accent2": (190, 160, 255), "star_col": (255, 240, 210), "tint": (24, 14, 52),
         "bar": "TOP 5 BRIGHTEST IN OUR SKY", "hook": "lux", "outro": "lux",
         "outro_note": "Sun vs full Moon: ~400,000× brighter"}

HOOK = {"say": "Number three was built by people.",
        "big": "13 BILLION×", "top": "brighter than the brightest star", "sub": "and #3 on this list was built by people"}

ITEMS = [
 {"rank": 5, "name": "Jupiter", "short": "Jupiter", "tiny": "4×", "tag": "the giant planet", "num": 4, "suffix": "×", "unit": "brighter than Sirius, at its best",
  "source": "NASA planetary fact sheet (magnitude −2.9) · own calculation", "vis": {"type": "lux", "kind": "jupiter", "f": 3.9, "col": (255, 225, 180)},
  "say": "Number five. Jupiter. At its best, about four times brighter than Sirius, the brightest star of the night."},
 {"rank": 4, "name": "Venus", "short": "Venus", "tiny": "22×", "tag": "the evening star", "num": 22, "suffix": "×", "unit": "brighter than Sirius, at its best",
  "source": "NASA planetary fact sheet (magnitude −4.8) · own calculation", "vis": {"type": "lux", "kind": "venus", "f": 22, "col": (255, 245, 215)},
  "say": "Number four. Venus, the evening star. About twenty two times brighter than Sirius."},
 {"rank": 3, "name": "Space Station", "short": "ISS", "tiny": "~60×", "tag": "built by people", "num": 60, "suffix": "×", "unit": "brighter than Sirius, at its best (about)",
  "source": "NASA Spot the Station · magnitude about −5.9 at best", "vis": {"type": "lux", "kind": "iss", "f": 60, "col": (200, 220, 255)},
  "say": "Number three. The International Space Station. Its huge solar panels catch the sunlight, and at its best it's about sixty times brighter than Sirius. NASA calls it the third brightest object in the sky."},
 {"rank": 2, "name": "Full Moon", "short": "Moon", "tiny": "32,000×", "tag": "reflected sunlight", "num": 32000, "suffix": "×", "unit": "brighter than Sirius",
  "source": "NASA Moon fact sheet (magnitude −12.7) · own calculation", "vis": {"type": "lux", "kind": "moon", "f": 32500, "col": (215, 220, 240)},
  "say": "Number two. The full Moon. About thirty two thousand times brighter than Sirius."},
 {"rank": 1, "name": "The Sun", "short": "Sun", "tiny": "13B×", "tag": "our own star", "num": 13, "suffix": " billion×", "unit": "brighter than Sirius",
  "source": "NASA Sun fact sheet (magnitude −26.7) · own calculation", "vis": {"type": "lux", "kind": "sun", "f": 1.3e10, "col": (255, 215, 110)},
  "say": "And number one. The Sun. Thirteen billion times brighter than Sirius, and about four hundred thousand times brighter than the full Moon."},
]

OUTRO = {"say": "So the third brightest thing in your sky is a machine. What should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA NSSDC Jupiter fact sheet: maximum visual magnitude −2.94",
           "NASA NSSDC Venus fact sheet: maximum visual magnitude −4.8",
           "NASA Spot the Station: the space station is the third brightest object in the sky; magnitude about −5.9 at its best (common estimate)",
           "NASA NSSDC Moon fact sheet: full Moon visual magnitude −12.74",
           "NASA NSSDC Sun fact sheet: visual magnitude −26.74; Sirius: magnitude −1.46",
           "Own calculations: brightness ratio = 10^(0.4 × magnitude difference): Jupiter 3.9×, Venus 22×, station ~60×, full Moon 32,500×, Sun 1.3 × 10^10 × Sirius; Sun / full Moon ≈ 400,000×"]
