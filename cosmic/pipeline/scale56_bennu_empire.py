# Scale Short #56 — This Asteroid Is Taller Than the Empire State Building. It's Half Empty (Cosmic Scale)
# Format: "small vs giant" (an asteroid next to a skyscraper at one scale). NASA / OSIRIS-REx: Bennu is about 565 × 535 × 508 m (about 500 m across); bulk density
# 1,190 kg/m³, volume 6.16e7 m³ (Lauretta et al. 2019) -> own calc 7.33e10 kg ≈ 73 million t; macroporosity ~40–50%. NASA (July 2022):
# the surface is like a plastic ball pit; the sampling head sank ~0.5 m and the spacecraft would have sunk without its back-away thrusters.
# NASA (2023): 1-in-2,700 chance of impact on 24 Sep 2182. Empire State Building: 443 m to the antenna tip (381 m roof).
# Visual NEW: "bennu" (reuses render._bennu29 from EP29). Theme NEW: sodium amber / sky cyan on night navy.
TITLE = "This Asteroid Is Taller Than the Empire State Building. It's Half Empty"
THEME = {"accent": (255, 190, 90), "accent2": (130, 215, 255), "tint": (10, 16, 40)}
BIG = {"num": "500 M", "top": "ONE ASTEROID, ONE SKYSCRAPER"}

BEATS = [
 {"say": "This asteroid is taller than the Empire State.", "vis": {"type": "bennu", "mode": "hook"}},
 {"say": "Bennu is about five hundred meters wide. The tower, antenna included, is four hundred forty three.",
  "vis": {"type": "bennu", "mode": "side", "head": {"num": "500 M vs 443 M", "top": "BENNU vs THE EMPIRE STATE"}}},
 {"say": "It weighs about seventy three million tonnes. Sounds solid. It isn't.",
  "vis": {"type": "bennu", "mode": "mass", "head": {"num": "73 MILLION T", "top": "THE WHOLE ASTEROID"}}},
 {"say": "It's a loose pile of boulders. Up to half of it is empty space.",
  "vis": {"type": "bennu", "mode": "cut", "head": {"num": "~HALF EMPTY", "top": "INSIDE BENNU"}}},
 {"say": "When NASA's probe touched it, the surface gave way like a ball pit.",
  "vis": {"type": "bennu", "mode": "touch", "head": {"num": "0.5 M DEEP", "top": "WHERE THE SAMPLER SANK"}}},
 {"say": "And on September twenty fourth, twenty one eighty two, it has a one in twenty seven hundred chance of hitting Earth.",
  "vis": {"type": "bennu", "mode": "odds", "head": {"num": "1 IN 2,700", "top": "24 SEPTEMBER 2182"}}},
 {"say": "Should we worry? This asteroid is taller than the Empire State.", "vis": {"type": "bennu", "mode": "tail"}},
]

SOURCES = ["NASA / OSIRIS-REx: Bennu is about 565 × 535 × 508 m (about 500 m across); bulk density 1,190 kg/m³ and volume 6.16 × 10^7 m³ (Lauretta et al. 2019); macroporosity ~40–50%",
           "Own calculation: 1,190 kg/m³ × 6.16 × 10^7 m³ ≈ 7.3 × 10^10 kg ≈ 73 million tonnes",
           "NASA (July 2022): Bennu's surface behaves like a plastic ball pit; the sampling head sank about 0.5 m and the spacecraft would have sunk without firing its thrusters",
           "NASA (2023): about a 1-in-2,700 chance of impact on 24 September 2182",
           "Empire State Building: 443 m to the tip of the antenna (381 m roof)",
           "Asteroid, tower and skyline are drawn by code at one scale; Bennu's shape is simplified"]
