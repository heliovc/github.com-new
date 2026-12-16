# Ranking #40 — Top 5 Smallest Worlds We've Ever Touched (Cosmic Scale)
# Ranked by longest dimension; only bodies a spacecraft has landed on or touched down on (crashes excluded).
# 433 Eros: 34.4 × 11.2 × 11.2 km (NASA NSSDC asteroid fact sheet); NEAR Shoemaker landed on 12 Feb 2001, the first landing on an asteroid.
# Comet 67P/Churyumov–Gerasimenko: about 4 km across (ESA: "4 km-wide"; large lobe 4.1 × 3.3 × 1.8 km); Philae landed (and bounced) 12 Nov 2014.
# 162173 Ryugu: 1.04 × 1.02 × 0.88 km (Watanabe et al. 2019, Science); Hayabusa2 touchdowns 22 Feb and 11 Jul 2019.
# 101955 Bennu: 565 × 535 × 508 m (Lauretta et al. 2019, Nature); OSIRIS-REx touch-and-go 20 Oct 2020.
# 25143 Itokawa: 535 × 294 × 209 m (Fujiwara et al. 2006, Science); Hayabusa touchdowns in Nov 2005.
# Dimorphos (about 160 m, NASA DART) is smaller but DART crashed into it on purpose -> outro twist. Burj Khalifa 828 m; Everest 8,849 m.
# Visual NEW: "touchdown". Theme NEW: regolith tan / thruster blue on slate.
TITLE = "Top 5 Smallest Worlds We've Ever Touched"
THEME = {"accent": (255, 186, 100), "accent2": (120, 200, 255), "star_col": (210, 190, 160), "tint": (20, 26, 40),
         "bar": "TOP 5 SMALLEST WORLDS WE'VE TOUCHED", "hook": "touchdown", "outro": "touchdown",
         "outro_note": "each one drawn by code at its own scale"}

HOOK = {"say": "We landed on a rock smaller than a skyscraper.",
        "big": "535 M", "top": "#1, end to end", "sub": "the five smallest worlds a spacecraft has touched"}

ITEMS = [
 {"rank": 5, "name": "Eros", "short": "Eros", "tag": "asteroid · the first landing", "num": 34.4, "dec": 1, "suffix": " km", "unit": "long, a banana-shaped rock",
  "source": "NASA (NEAR Shoemaker)", "vis": {"type": "touchdown", "shape": "banana", "m": 34400, "ref": "everest", "col": (190, 160, 120), "craft": "NEAR Shoemaker", "year": 2001, "seed": 5, "toph": 0.2},
  "say": "Number five. Eros. Thirty four kilometers long. In 2001, NEAR Shoemaker wasn't built to land, but it touched down anyway, and kept talking."},
 {"rank": 4, "name": "Comet 67P", "short": "67P", "tag": "the first comet landing", "num": 4, "suffix": " km", "unit": "across, shaped like a rubber duck",
  "source": "ESA (Rosetta / Philae)", "vis": {"type": "touchdown", "shape": "duck", "m": 4100, "ref": "burj", "col": (120, 115, 112), "craft": "Philae", "year": 2014, "seed": 7, "toph": 0.3},
  "say": "Number four. Comet sixty seven P. About four kilometers. In 2014, the Philae lander touched it, bounced twice, and ended up in a shadow."},
 {"rank": 3, "name": "Ryugu", "short": "Ryugu", "tag": "asteroid · a spinning top", "num": 1.04, "dec": 2, "suffix": " km", "unit": "wide",
  "source": "JAXA; Watanabe et al. (2019)", "vis": {"type": "touchdown", "shape": "top", "m": 1040, "ref": "burj", "col": (110, 100, 95), "craft": "Hayabusa2", "year": 2019, "seed": 9, "toph": 0.42},
  "say": "Number three. Ryugu. One kilometer, shaped like a spinning top. Hayabusa two touched it twice in 2019 and brought samples home."},
 {"rank": 2, "name": "Bennu", "short": "Bennu", "tag": "asteroid · touch-and-go", "num": 565, "suffix": " m", "unit": "wide at the equator",
  "source": "NASA; Lauretta et al. (2019)", "vis": {"type": "touchdown", "shape": "top", "m": 565, "ref": "burj", "col": (95, 92, 98), "craft": "OSIRIS-REx", "year": 2020, "seed": 11, "toph": 0.42},
  "say": "Number two. Bennu. Five hundred sixty five meters. OSIRIS REx tapped it for six seconds and sank in, like it was a ball pit."},
 {"rank": 1, "name": "Itokawa", "short": "Itokawa", "tag": "asteroid · a peanut of rubble", "num": 535, "suffix": " m", "unit": "end to end, shorter than the Burj Khalifa",
  "source": "JAXA; Fujiwara et al. (2006)", "vis": {"type": "touchdown", "shape": "peanut", "m": 535, "ref": "burj", "col": (170, 150, 120), "craft": "Hayabusa", "year": 2005, "seed": 13, "toph": 0.22},
  "say": "And number one. Itokawa. Five hundred thirty five meters end to end. Shorter than the world's tallest building. Hayabusa landed there in 2005."},
]

OUTRO = {"say": "Smaller still? DART hit a hundred sixty meter moonlet, but that was a crash, on purpose. Where should we land next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA NSSDC asteroid fact sheet: 433 Eros is 34.4 × 11.2 × 11.2 km; NASA: NEAR Shoemaker touched down on Eros on 12 February 2001, the first landing on an asteroid, and kept sending data",
           "ESA: comet 67P/Churyumov–Gerasimenko is about 4 km wide (large lobe 4.1 × 3.3 × 1.8 km); the Philae lander touched down on 12 November 2014, bounced and came to rest in a shadowed spot",
           "Watanabe et al. (2019, Science): Ryugu is 1.04 × 1.02 × 0.88 km; JAXA: Hayabusa2 touched down on 22 February and 11 July 2019 and returned samples in 2020",
           "Lauretta et al. (2019, Nature): Bennu is about 565 m across at its equator; NASA: OSIRIS-REx touched Bennu on 20 October 2020, contact lasted about 6 seconds and the arm sank into loose rubble",
           "Fujiwara et al. (2006, Science): Itokawa is 535 × 294 × 209 m; JAXA: Hayabusa touched down in November 2005 and returned samples in 2010",
           "Emaar: Burj Khalifa is 828 m tall; Mount Everest 8,848.86 m (2020 survey); NASA: DART deliberately hit Dimorphos (about 160 m) on 26 September 2022",
           "Asteroids, comet, landmarks and spacecraft are drawn by code (illustration); each body is shown at the same scale as its landmark; spacecraft not to scale; the length bar is logarithmic"]
