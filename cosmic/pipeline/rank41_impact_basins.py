# Ranking #41 — Top 5 Biggest Impact Scars in the Solar System (Cosmic Scale)
# Ranked by rim-to-rim diameter of confirmed impact basins.
# Caloris (Mercury): about 1,550 km (NASA MESSENGER); hilly, jumbled terrain at its antipode is thought to come from the impact's shock waves (NASA).
# Argyre (Mars): about 1,800 km wide, up to 5 km deep (ESA / DLR, Mars Express).
# Hellas (Mars): about 2,300 km wide; its floor is the lowest point on Mars (ESA / NASA).
# South Pole–Aitken (Moon): about 2,500 km wide, up to ~8 km deep, the Moon's largest and oldest basin (NASA); Artemis candidate landing
# regions lie near the south pole around its rim.
# Utopia (Mars): about 3,300 km, the largest known impact basin in the Solar System (ESA, Mars Express); largely buried; Viking 2 (1976)
# and China's Zhurong rover (2021) landed in Utopia Planitia. Own calc: 3,300 / 3,474.8 = 95% of the Moon's width; 1,550 / 4,879 = 32%.
# Outro: Mars' northern lowlands (~10,600 × 8,500 km) may be an even bigger impact scar (Andrews-Hanna et al. 2008, Nature) — unconfirmed.
# Visual NEW: "basin". Theme NEW: ember orange / ice blue on rust-brown.
TITLE = "Top 5 Biggest Impact Scars in the Solar System"
THEME = {"accent": (255, 150, 90), "accent2": (150, 210, 255), "star_col": (200, 180, 160), "tint": (46, 20, 12),
         "bar": "TOP 5 BIGGEST IMPACT SCARS", "hook": "basin", "outro": "basin"}

HOOK = {"say": "One impact left a scar almost as wide as the Moon.",
        "big": "3,300 KM", "top": "#1, rim to rim", "sub": "the 5 biggest impact scars in the Solar System"}

ITEMS = [
 {"rank": 5, "name": "Caloris", "short": "Caloris", "tag": "Mercury · Caloris Basin", "num": 1550, "suffix": " km", "unit": "wide, a third of Mercury",
  "source": "NASA (MESSENGER)", "vis": {"type": "basin", "world": "mercury", "wname": "Mercury", "col": (255, 200, 120)},
  "say": "Number five. Caloris, on Mercury. Fifteen hundred fifty kilometers. The blast may have jumbled the ground on the far side of the planet."},
 {"rank": 4, "name": "Argyre", "short": "Argyre", "tag": "Mars · Argyre Basin", "num": 1800, "suffix": " km", "unit": "wide, up to 5 km deep",
  "source": "ESA / DLR (Mars Express)", "vis": {"type": "basin", "world": "mars", "wname": "Mars", "col": (150, 210, 255)},
  "say": "Number four. Argyre, on Mars. About eighteen hundred kilometers wide, and five kilometers deep."},
 {"rank": 3, "name": "Hellas", "short": "Hellas", "tag": "Mars · Hellas Basin", "num": 2300, "suffix": " km", "unit": "wide, the lowest place on Mars",
  "source": "ESA (Mars Express)", "vis": {"type": "basin", "world": "mars", "wname": "Mars", "col": (255, 225, 140)},
  "say": "Number three. Hellas, also on Mars. Twenty three hundred kilometers. Its floor is the lowest place on the whole planet."},
 {"rank": 2, "name": "South Pole–Aitken", "short": "SPA", "tag": "our Moon · its oldest scar", "num": 2500, "suffix": " km", "unit": "wide, on a Moon 3,475 km wide",
  "source": "NASA", "vis": {"type": "basin", "world": "moon", "wname": "the Moon", "col": (255, 140, 110)},
  "say": "Number two. South Pole Aitken, on our Moon. Twenty five hundred kilometers, the Moon's biggest and oldest scar. Artemis is headed for the region near its rim."},
 {"rank": 1, "name": "Utopia", "short": "Utopia", "tag": "Mars · buried under the plains", "num": 3300, "suffix": " km", "unit": "wide, 95% of the Moon's width",
  "source": "ESA (Mars Express)", "vis": {"type": "basin", "world": "mars", "wname": "Mars", "col": (255, 120, 80), "buried": True, "note": "Viking 2 (1976) and Zhurong (2021) landed inside"},
  "say": "And number one. Utopia, on Mars. Thirty three hundred kilometers. Ninety five percent of the Moon's width. It's so old it's buried, and two landers have touched down inside it."},
]

OUTRO = {"say": "And there may be a bigger one: Mars' whole northern half could be a single impact. Which scar should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA (MESSENGER): the Caloris basin on Mercury is about 1,550 km across; the jumbled, hilly terrain on the opposite side of Mercury is thought to come from the impact's shock waves; NASA: Mercury is 4,879 km wide",
           "ESA / DLR (Mars Express): the Argyre basin on Mars is about 1,800 km wide and up to 5 km deep",
           "ESA (Mars Express): the Hellas basin on Mars is about 2,300 km wide; its floor is the lowest point on Mars",
           "NASA: the South Pole–Aitken basin, about 2,500 km wide, is the Moon's largest and oldest impact basin; Artemis candidate landing regions near the lunar south pole lie around its rim; the Moon is 3,474.8 km wide",
           "ESA (Mars Express): Utopia, about 3,300 km across, is the largest known impact basin in the Solar System; NASA: Viking 2 landed in Utopia Planitia in 1976; CNSA: the Zhurong rover landed in southern Utopia Planitia in 2021",
           "Andrews-Hanna, Zuber & Banerdt (2008, Nature): Mars' northern lowlands, about 10,600 × 8,500 km, may be a giant impact basin (not confirmed)",
           "Own calculations: 3,300 / 3,474.8 = 95% of the Moon's width; 1,550 / 4,879 = 32% of Mercury's width",
           "Planets and basins are drawn by code (illustration); all five are shown at the same scale; on the globes the basin is drawn as it looks from straight above (curved surface)"]
