# Scale Short #62 — Fold a Sheet of Paper 42 Times and It Reaches the Moon (Cosmic Scale)
# Format: everyday object (a sheet of paper) vs a known distance. Office paper ~0.1 mm thick. Thickness after n folds = 0.1 mm × 2^n.
# NASA: Moon mean distance 384,400 km; 1 AU 149.6 million km; Everest 8,849 m; Kármán line 100 km; Proxima 4.2465 ly;
# Milky Way ~100,000 ly; observable universe ~93 billion ly across. Guinness: most times to fold a piece of paper = 12 (Britney Gallivan).
# Own calc: 10 folds 10.24 cm; 27 -> 13.4 km (26 = 6.7 km); 30 -> 107 km; 41 -> 219,902 km; 42 -> 439,805 km; 51 -> 225 million km;
# 69 -> 6.2 ly; 83 -> 102,000 ly; 103 -> 107 billion ly (102 = 54 billion).
# Visual NEW: "paperfold" (side-view fold with a hinge flip on a cm ruler; log "fold ladder" where every fold is one equal step).
# Theme NEW: coral / paper cream on night navy.
TITLE = "Fold a Sheet of Paper 42 Times and It Reaches the Moon"
THEME = {"accent": (255, 120, 95), "accent2": (255, 232, 180), "tint": (12, 18, 40)}
BIG = {"num": "42 FOLDS", "top": "ONE SHEET OF PAPER TO THE MOON"}

BEATS = [
 {"say": "Fold a sheet of paper forty two times, and it reaches the Moon.", "vis": {"type": "paperfold", "mode": "hook"}},
 {"say": "Every fold doubles it. A tenth of a millimeter. Then two tenths, four, eight. After ten folds, about ten centimeters.",
  "vis": {"type": "paperfold", "mode": "double", "head": {"num": "×2", "top": "EVERY SINGLE FOLD"}}},
 {"say": "Twenty seven folds, and it's taller than Mount Everest. Thirty, and it pokes out into space.",
  "vis": {"type": "paperfold", "mode": "climb", "head": {"num": "30 FOLDS", "top": "PAPER IN SPACE"}}},
 {"say": "Forty one folds gets you more than halfway. Fold forty two: four hundred forty thousand kilometers. Past the Moon.",
  "vis": {"type": "paperfold", "mode": "moon", "head": {"num": "439,805 KM", "top": "FOLD NUMBER 42"}}},
 {"say": "Fifty one folds reaches the Sun. A hundred and three is wider than the observable universe. The real record? Twelve.",
  "vis": {"type": "paperfold", "mode": "far", "head": {"num": "103 FOLDS", "top": "WIDER THAN THE UNIVERSE"}}},
 {"say": "Guess how many folds to the nearest star. Fold a sheet of paper forty two times, and it reaches the Moon.",
  "vis": {"type": "paperfold", "mode": "tail"}},
]

SOURCES = ["Standard office paper is about 0.1 mm thick; after n folds the stack is 0.1 mm × 2^n",
           "NASA Moon fact sheet: mean Earth–Moon distance 384,400 km; IAU: 1 AU = 149.6 million km",
           "Mount Everest 8,849 m; the Kármán line (edge of space) is 100 km up",
           "Proxima Centauri 4.2465 light-years (Gaia); NASA: the Milky Way is about 100,000 light-years across; the observable universe is about 93 billion light-years across",
           "Guinness World Records: most times to fold a piece of paper = 12 (Britney Gallivan)",
           "Own calculations: 10 folds = 10.2 cm; 27 = 13.4 km; 30 = 107 km; 41 = 219,902 km; 42 = 439,805 km; 51 = 225 million km; 69 = 6.2 light-years; 83 = 102,000 light-years; 103 = 107 billion light-years"]
