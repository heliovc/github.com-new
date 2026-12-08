# Ranking #32 — Top 5 Oldest Things We've Ever Found (Cosmic Scale)
# Ranked by age (or, for light, how long ago it left). Jack Hills zircon 4.404 ± 0.008 billion years (Wilde et al., Nature 2001; atom-probe
# confirmation 2014, Valley et al.). Calcium-aluminium-rich inclusions in the Allende / Efremovka meteorites 4.5673 billion years (Pb-Pb,
# Connelly et al. 2012). HD 140283, the "Methuselah star", about 190 light-years away: about 12 billion years (Tang & Joyce 2021: 12.0;
# Guillaume et al. 2024: 12.3). MoM-z14 (NASA/ESA Webb, confirmed 2025–26, redshift 14.44): light from about 280 million years after the Big Bang
# -> left about 13.5 billion years ago. Cosmic microwave background: released about 380,000 years after the Big Bang, 13.8 billion years ago
# (NASA/ESA Planck). Earth formed 4.54 billion years ago (USGS).
# Visual NEW: "ages" (cosmic timeline bar Big Bang -> today + objects drawn by code: crystal, meteorite with white inclusions, old star,
# pixel galaxy, mottled oval sky map). Theme NEW: ember orange / ice blue.
TITLE = "Top 5 Oldest Things We've Ever Found"
THEME = {"accent": (255, 170, 80), "accent2": (130, 190, 255), "star_col": (255, 200, 150), "tint": (34, 16, 8),
         "bar": "TOP 5 OLDEST THINGS", "hook": "ages", "outro": "ages",
         "outro_note": "age, or how long ago the light left"}

HOOK = {"say": "The oldest thing we've ever seen? Thirteen point eight billion years.",
        "big": "13.8 BILLION", "top": "years old", "sub": "and you can pick it up on an old TV"}

ITEMS = [
 {"rank": 5, "name": "A Zircon Crystal", "short": "Zircon", "tiny": "4.4 bn", "tag": "the oldest piece of Earth", "num": 4.4, "dec": 1, "unit": "billion years old",
  "source": "Wilde et al., Nature 2001 · Valley et al. 2014", "vis": {"type": "ages", "kind": "zircon", "col": (230, 140, 170), "gyr": 4.404,
  "note": "smaller than a grain of sand · Jack Hills, Australia"},
  "say": "Number five. A zircon crystal from the Jack Hills of Australia. Smaller than a grain of sand, and four point four billion years old. The oldest piece of Earth."},
 {"rank": 4, "name": "Meteorite Grains", "short": "Meteorite", "tiny": "4.567 bn", "tag": "older than Earth itself", "num": 4.567, "dec": 3, "unit": "billion years old",
  "source": "Connelly et al., Science 2012 (Pb-Pb dating)", "vis": {"type": "ages", "kind": "meteorite", "col": (235, 230, 215), "gyr": 4.567,
  "note": "the first solids of the solar system"},
  "say": "Number four. The white grains inside some meteorites. Four point five six seven billion years. They're older than Earth. The first solid stuff around the Sun."},
 {"rank": 3, "name": "The Methuselah Star", "short": "Star", "tiny": "~12 bn", "tag": "HD 140283, 190 light-years away", "num": "~12", "unit": "billion years old",
  "source": "Tang & Joyce 2021 · Guillaume et al. 2024", "vis": {"type": "ages", "kind": "oldstar", "col": (255, 170, 90), "gyr": 12.0,
  "note": "once estimated older than the universe"},
  "say": "Number three. The Methuselah star. About twelve billion years old. An early estimate even made it older than the universe, until better models fixed it."},
 {"rank": 2, "name": "Galaxy MoM-z14", "short": "Galaxy", "tiny": "13.5 bn", "tag": "seen by the Webb telescope", "num": 13.5, "dec": 1, "unit": "billion years ago, its light left",
  "source": "NASA / ESA Webb, Naidu et al. (z = 14.44)", "vis": {"type": "ages", "kind": "galaxy", "col": (255, 110, 70), "gyr": 13.5,
  "note": "just 280 million years after the Big Bang"},
  "say": "Number two. Galaxy MoM z fourteen. Its light left thirteen and a half billion years ago, only two hundred eighty million years after the Big Bang."},
 {"rank": 1, "name": "The First Light", "short": "First light", "tiny": "13.8 bn", "tag": "the cosmic microwave background", "num": 13.8, "dec": 1, "unit": "billion years old",
  "source": "NASA / ESA Planck", "vis": {"type": "ages", "kind": "cmb", "col": (130, 190, 255), "gyr": 13.8,
  "note": "a bit of the old TV static came from here"},
  "say": "And number one. The first light. Released three hundred eighty thousand years after the Big Bang, thirteen point eight billion years ago. A little of the static on old TVs came from it."},
]

OUTRO = {"say": "Everything you're made of is younger than that light. What should we date next? Subscribe to Cosmic Scale."}

SOURCES = ["Wilde et al., Nature (2001); Valley et al., Nature Geoscience (2014): a Jack Hills zircon from Western Australia is 4.4 billion years old (4,404 ± 8 million years)",
           "Connelly et al., Science (2012): calcium-aluminium-rich inclusions in primitive meteorites formed 4,567.3 million years ago, the oldest solids of the solar system",
           "Tang & Joyce (2021) and Guillaume et al. (2024): HD 140283, the 'Methuselah star', is about 12 to 12.3 billion years old; Bond et al. (2013) had estimated 14.5 ± 0.8",
           "NASA / ESA Webb, Naidu et al.: galaxy MoM-z14, redshift 14.44, seen as it was about 280 million years after the Big Bang",
           "NASA / ESA Planck: the cosmic microwave background was released about 380,000 years after the Big Bang, 13.8 billion years ago; NASA: about 1 percent of old analog TV static came from it",
           "USGS: Earth is about 4.54 billion years old"]
