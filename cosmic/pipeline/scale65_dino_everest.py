# Scale Short #65 — The Asteroid That Killed the Dinosaurs Was Taller Than Mount Everest (Cosmic Scale)
# Format: everyday landmark (Everest + an airliner) at one scale. Impactor: at least ~10 km wide (NASA / Space.com 2024: ~10 km if an
# asteroid; Collins et al. 2020, Nature Communications, simulated 17 km at 12 km/s and also 20 km/s runs, preferred angle ~60°).
# Everest 8,849 m (Nepal–China survey, 2020). Airliners cruise ~10.7 km (35,000 ft). Rifle bullet ~1 km/s. Airliner ~900 km/h = 0.25 km/s.
# Own calc: from the 100 km line at 60° and 20 km/s -> 100 / sin 60° / 20 = 5.8 s; speed = 20× a bullet, 80× a jet.
# Visual NEW: "dinorock" (side-view landscape, code-drawn cratered rock, Everest silhouette, jet line, speed lanes, atmosphere column).
# Theme NEW: magma orange / glacier ice on deep rust.
TITLE = "The Asteroid That Killed the Dinosaurs Was Taller Than Mount Everest"
THEME = {"accent": (255, 120, 50), "accent2": (150, 220, 255), "tint": (40, 14, 8)}
BIG = {"num": "10+ KM TALL", "top": "THE DINOSAUR KILLER"}

BEATS = [
 {"say": "The asteroid that killed the dinosaurs was taller than Mount Everest.", "vis": {"type": "dinorock", "mode": "hook"}},
 {"say": "It was at least ten kilometers wide. Set it down next to the mountain, and its top reaches almost where jets cruise.",
  "vis": {"type": "dinorock", "mode": "drop", "head": {"num": "10+ KM", "top": "AT LEAST THIS WIDE"}}},
 {"say": "And it was moving at around twenty kilometers per second. That's twenty times faster than a rifle bullet.",
  "vis": {"type": "dinorock", "mode": "speed", "head": {"num": "~20 KM/S", "top": "IMPACT SPEED"}}},
 {"say": "So it crossed the entire sky in about six seconds. When the bottom hit the ground, the top was still up where planes fly.",
  "vis": {"type": "dinorock", "mode": "fall", "head": {"num": "~6 SECONDS", "top": "EDGE OF SPACE TO GROUND"}}},
 {"say": "Which mountain should we line up next? The asteroid that killed the dinosaurs was taller than Mount Everest.",
  "vis": {"type": "dinorock", "mode": "tail"}},
]

SOURCES = ["NASA / Space.com (2024): the Chicxulub impactor was about 10 km wide if it was an asteroid; estimates range up to ~17 km",
           "Collins et al. (2020), Nature Communications: steep impact at about 60°; simulations at 12 and 20 km/s (20 km/s is a typical impact speed)",
           "Nepal–China survey (2020): Mount Everest is 8,849 m tall",
           "Airliners typically cruise around 35,000 ft (10.7 km); a rifle bullet flies at roughly 1 km/s",
           "Own calculations: 100 km of atmosphere at 60° and 20 km/s takes about 5.8 s; 20 km/s = 20× a rifle bullet, 80× a jet at 900 km/h"]
