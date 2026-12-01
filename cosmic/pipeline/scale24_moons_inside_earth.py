# Scale Short #24 — 50 Moons Fit Inside Earth (Cosmic Scale)
# Format: "X inside Y". NASA fact sheets: Earth mean diameter 12,742 km, Moon 3,474.8 km; Earth mass 5.972e24 kg, Moon 7.346e22 kg;
# mean density Earth 5.51 g/cm³, Moon 3.34 g/cm³. The Planetary Society: the Moon would fit inside Earth almost 50 times (by volume).
# Own calc: 12,742 / 3,474.8 = 3.67× wider; (12,742 / 3,474.8)³ = 49.3 Moons by volume; 5.972e24 / 7.346e22 = 81.3 Moons by mass.
# Visual NEW: "carve" (Earth carved into Moon-sized balls; volume grid vs mass grid). Loop: the tail returns to the hook frame.
TITLE = "50 Moons Fit Inside Earth"
THEME = {"accent": (150, 220, 255), "accent2": (255, 210, 120), "tint": (6, 18, 40)}
BIG = {"num": "50 MOONS", "top": "FIT INSIDE EARTH"}

BEATS = [
 {"say": "Fifty Moons fit inside Earth.", "vis": {"type": "carve", "mode": "hook"}},
 {"say": "Side by side, Earth is only about three point seven times wider than the Moon. Doesn't sound like much.",
  "vis": {"type": "carve", "mode": "width", "head": {"num": "3.7× WIDER", "top": "THAT'S ALL"}}},
 {"say": "But size grows in three directions at once. Carve Earth into Moon sized balls, and you get about forty nine of them.",
  "vis": {"type": "carve", "mode": "carve", "head": {"num": "49.3 MOONS", "top": "CARVED FROM ONE EARTH"}}},
 {"say": "Now weigh them. To match Earth's mass you'd need eighty one Moons, because the Moon is made of lighter rock, with only a tiny iron core.",
  "vis": {"type": "carve", "mode": "mass", "head": {"num": "81 MOONS", "top": "TO MATCH EARTH'S WEIGHT"}}},
 {"say": "So which number surprised you more? Fifty Moons fit inside Earth.",
  "vis": {"type": "carve", "mode": "tail"}},
]

SOURCES = ["NASA planetary fact sheets: Earth mean diameter 12,742 km, mass 5.972 × 10^24 kg, density 5.51 g/cm³; Moon diameter 3,474.8 km, mass 7.346 × 10^22 kg, density 3.34 g/cm³",
           "The Planetary Society: the Moon would fit inside Earth almost 50 times",
           "NASA: the Moon has a small iron-rich core",
           "Own calculations: 12,742 / 3,474.8 = 3.7 times wider; (12,742 / 3,474.8)^3 = 49.3 Moons by volume; 5.972e24 / 7.346e22 = 81.3 Moons by mass"]
