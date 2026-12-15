# Ranking #39 — Top 5 Farthest Things You Can See With Your Naked Eye (Cosmic Scale)
# Ranked by distance; only objects visible without binoculars or a telescope (dark sky).
# 5 Omega Centauri: about 17,000 light-years, about 10 million stars (NASA Hubble). Lascaux cave paintings: about 17,000 years old
#   (French Ministry of Culture).
# 4 Large Magellanic Cloud: about 160,000 ly (NASA; Pietrzyński et al. 2019: 49.59 kpc = 162,000 ly).
# 3 Small Magellanic Cloud: about 200,000 ly (NASA). Homo sapiens: about 300,000 years (Smithsonian Human Origins, Jebel Irhoud).
# 2 Andromeda Galaxy (M31): about 2.5 million ly, about 1 trillion stars (NASA). Oldest known stone tools that are widespread
#   (Oldowan): about 2.6 million years (Smithsonian Human Origins).
# 1 Triangulum Galaxy (M33): about 3 million ly (NASA Hubble Messier catalog); ESO: "the most distant celestial object visible without
#   any instrument" (needs a very dark sky and sharp eyes). "Lucy" (Australopithecus afarensis): about 3.2 million years (Smithsonian).
# Visual NEW: "lookback" (night sky + stargazer, code-drawn cluster / irregular cloud / tilted spiral, light pulse to the eye,
#   "when this light set off" card with code-drawn icons, log light-year bar). Theme NEW: icy cyan / warm amber on midnight blue.
TITLE = "Top 5 Farthest Things You Can See With Your Naked Eye"
THEME = {"accent": (120, 225, 255), "accent2": (255, 200, 120), "star_col": (200, 210, 255), "tint": (8, 14, 44),
         "bar": "TOP 5 FARTHEST THINGS YOUR EYES CAN SEE", "hook": "lookback", "outro": "lookback",
         "outro_note": "all five, no telescope needed"}

HOOK = {"say": "The farthest thing your eyes can see is three million light-years away.",
        "big": "3,000,000 LY", "top": "the farthest thing your eyes can see", "sub": "no telescope · no binoculars"}

ITEMS = [
 {"rank": 5, "name": "Omega Centauri", "short": "Omega Cen", "tag": "about 10 million stars in one ball", "num": 17000, "unit": "light-years away",
  "source": "NASA (Hubble)", "vis": {"type": "lookback", "kind": "cluster", "ly": 17000, "col": (255, 225, 170), "size": 120, "era": "cave", "eralab": "cave paintings at Lascaux"},
  "say": "Number five. Omega Centauri, a ball of about ten million stars. Seventeen thousand light-years. That light set off around when people painted the caves of Lascaux."},
 {"rank": 4, "name": "Large Magellanic Cloud", "short": "LMC", "tag": "a small galaxy circling ours", "num": 160000, "unit": "light-years away",
  "source": "NASA", "vis": {"type": "lookback", "kind": "cloud", "ly": 160000, "col": (200, 215, 255), "size": 190, "tilt": -0.35, "era": "human", "eralab": "our species already existed"},
  "say": "Number four. The Large Magellanic Cloud, a small galaxy circling ours. A hundred sixty thousand light-years. When that light left, our species already existed."},
 {"rank": 3, "name": "Small Magellanic Cloud", "short": "SMC", "tag": "best seen from the southern hemisphere", "num": 200000, "unit": "light-years away",
  "source": "NASA", "vis": {"type": "lookback", "kind": "cloud", "ly": 200000, "col": (215, 200, 255), "size": 140, "tilt": 0.5, "era": "human", "eralab": "humans, still in Africa"},
  "say": "Number three. Its little sibling, the Small Magellanic Cloud. Two hundred thousand light-years, best seen from the southern hemisphere."},
 {"rank": 2, "name": "Andromeda Galaxy", "short": "Andromeda", "tag": "about a trillion stars", "num": 2.5, "dec": 1, "unit": "million light-years away",
  "source": "NASA", "vis": {"type": "lookback", "kind": "spiral", "ly": 2.5e6, "col": (210, 220, 255), "size": 230, "tilt": 0.6, "era": "tool", "eralab": "the first stone tools"},
  "say": "Number two. The Andromeda Galaxy, about a trillion stars. Two and a half million light-years. That light left around the time of the first stone tools."},
 {"rank": 1, "name": "Triangulum Galaxy", "short": "Triangulum", "tag": "needs a very dark sky and sharp eyes", "num": 3, "unit": "million light-years away",
  "source": "NASA; ESO", "vis": {"type": "lookback", "kind": "spiral", "ly": 3e6, "col": (180, 205, 255), "size": 160, "tilt": -0.2, "era": "lucy", "eralab": "Lucy walked in Africa"},
  "say": "And number one. The Triangulum Galaxy. About three million light-years. Under a perfectly dark sky you can just see it. That light left when Lucy walked in Africa."},
]

OUTRO = {"say": "Everything farther needs a telescope. What should we look for next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA (Hubble): Omega Centauri is about 17,000 light-years away and holds about 10 million stars; French Ministry of Culture: the Lascaux paintings are about 17,000 years old",
           "NASA: the Large Magellanic Cloud is about 160,000 light-years away (Pietrzyński et al. 2019: 49.59 kiloparsecs) and the Small Magellanic Cloud about 200,000 light-years",
           "Smithsonian Human Origins Program: Homo sapiens fossils from Jebel Irhoud are about 300,000 years old; Oldowan stone tools about 2.6 million years; Lucy (Australopithecus afarensis) about 3.2 million years",
           "NASA: the Andromeda Galaxy is about 2.5 million light-years away and has about a trillion stars",
           "NASA Hubble Messier catalog: the Triangulum Galaxy (M33) is about 3 million light-years away; ESO: the most distant object visible without any instrument, under very dark skies",
           "Sky, galaxies, clusters and icons are drawn by code (illustration); the light-year bar is to scale (logarithmic)"]
