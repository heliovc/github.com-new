# Ranking #31 — Top 5 Biggest Magnets Among the Planets (Cosmic Scale)
# Magnetic dipole moment relative to Earth (NASA GSFC "Exploration of the Earth's Magnetosphere" planetary table): Jupiter 20,000,
# Saturn 600 (other sources ~580), Uranus 50, Neptune 25, Earth 1. Dipole tilt from the spin axis (Voyager / NASA): Earth ~11°,
# Jupiter ~10°, Saturn under 1°, Uranus ~59° (centre offset ~0.3 planet radii), Neptune ~47° (offset ~0.55 radii).
# Mercury's field is about 1% of Earth's at the surface (MESSENGER); Venus and Mars have no global field today.
# Visual NEW: "magnet" (dipole field lines + particles + auroras + compass + log bar × Earth). Theme NEW: aurora green / magenta.
TITLE = "Top 5 Biggest Magnets Among the Planets"
THEME = {"accent": (120, 255, 170), "accent2": (255, 120, 220), "star_col": (220, 240, 255), "tint": (6, 30, 30),
         "bar": "TOP 5 PLANET MAGNETS", "hook": "magnet", "outro": "magnet",
         "outro_note": "magnetic strength, Earth = 1"}

HOOK = {"say": "Earth's magnet? Only number five.",
        "big": "20,000×", "top": "Earth's magnetic strength", "sub": "and Earth only makes #5"}

ITEMS = [
 {"rank": 5, "name": "Earth", "short": "Earth", "tiny": "1×", "tag": "the strongest rocky planet", "num": 1, "suffix": "×", "unit": "the baseline: Earth's magnet",
  "source": "NASA GSFC planetary magnetospheres table", "vis": {"type": "magnet", "kind": "earth", "col": (80, 150, 240), "m": 1, "tilt": 11, "r": 100,
  "note": "Mercury: ~1% · Venus and Mars: no global field"},
  "say": "Number five. Earth. The strongest magnet of all the rocky planets, so it's our baseline. Venus and Mars don't even have a global field today."},
 {"rank": 4, "name": "Neptune", "short": "Neptune", "tiny": "25×", "tag": "tipped 47° off its spin", "num": 25, "suffix": "×", "unit": "Earth's magnetic strength",
  "source": "NASA GSFC planetary magnetospheres table · Voyager 2", "vis": {"type": "magnet", "kind": "ice", "col": (80, 120, 235), "m": 25, "tilt": 47, "off": 0.55, "r": 120},
  "say": "Number four. Neptune. About twenty five times Earth, and its magnet is tipped forty seven degrees and pushed far off center."},
 {"rank": 3, "name": "Uranus", "short": "Uranus", "tiny": "50×", "tag": "tipped 59° off its spin", "num": 50, "suffix": "×", "unit": "Earth's magnetic strength",
  "source": "NASA GSFC planetary magnetospheres table · Voyager 2", "vis": {"type": "magnet", "kind": "ice", "col": (150, 215, 225), "m": 50, "tilt": 59, "off": 0.3, "r": 120},
  "say": "Number three. Uranus. About fifty times Earth, tipped fifty nine degrees. Voyager two found its field wobbling like a lopsided top."},
 {"rank": 2, "name": "Saturn", "short": "Saturn", "tiny": "600×", "tag": "lined up with its spin", "num": 600, "suffix": "×", "unit": "Earth's magnetic strength (about)",
  "source": "NASA GSFC planetary magnetospheres table · Cassini", "vis": {"type": "magnet", "kind": "ringed", "col": (225, 205, 150), "m": 600, "tilt": 0, "r": 120},
  "say": "Number two. Saturn. About six hundred times Earth, and lined up almost perfectly with its spin axis."},
 {"rank": 1, "name": "Jupiter", "short": "Jupiter", "tiny": "20,000×", "tag": "the king of magnets", "num": 20000, "suffix": "×", "unit": "Earth's magnetic strength",
  "source": "NASA GSFC planetary magnetospheres table · Juno", "vis": {"type": "magnet", "kind": "gas", "col": (215, 175, 130), "m": 20000, "tilt": 10, "r": 140,
  "note": "its magnetic bubble would look bigger than the full Moon"},
  "say": "And number one. Jupiter. Twenty thousand times Earth's magnet. If you could see its magnetic bubble, it would look bigger than the full Moon."},
]

OUTRO = {"say": "So Earth only makes number five, and it's still enough to shield us. Which planet should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA Goddard (Exploration of the Earth's Magnetosphere), planetary magnetic moments relative to Earth: Jupiter 20,000, Saturn 600, Uranus 50, Neptune 25",
           "NASA / Voyager 2: Uranus's magnetic axis is tilted about 59 degrees and Neptune's about 47 degrees from their spin axes, both offset from the planet's centre",
           "NASA / Cassini: Saturn's magnetic field is aligned with its spin axis to within a fraction of a degree",
           "NASA / MESSENGER: Mercury's magnetic field is about 1 percent as strong as Earth's; Venus and Mars have no global magnetic field today",
           "NASA: if Jupiter's magnetosphere were visible from Earth, it would appear larger than the full Moon"]
