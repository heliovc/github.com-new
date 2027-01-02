# Scale Short #78 — Squash Every Moon in the Solar System Into One Ball. It's Bigger Than Mars (Cosmic Scale)
# Format: "X fits inside / is bigger than Y" (the week's best performers were containment titles) + paradox in the payoff (same mass as Mars).
# NASA/JPL SSD planetary satellite physical parameters (mean radius km, mass kg): Ganymede 2,634.1 / 1.4819e23; Titan 2,574.7 / 1.3452e23;
# Callisto 2,410.3 / 1.0759e23; Io 1,821.6 / 8.932e22; Moon 1,737.4 / 7.346e22; Europa 1,560.8 / 4.800e22; Triton 1,353.4 / 2.139e22;
# + the next 13 (Titania, Rhea, Oberon, Iapetus, Charon, Umbriel, Ariel, Dione, Tethys, Enceladus, Miranda, Proteus, Mimas). The rest are
# tiny (< 0.1%). Mars (NASA fact sheet): mean radius 3,389.5 km, volume 16.318e10 km³, mass 6.4171e23 kg.
# Own calc: total volume 2.92e11 km³ = 1.79 × Mars, 27% of Earth; one ball 8,230 km wide; the 7 giants = 96% of the volume;
# total mass 6.39e23 kg = 99.6% of Mars; mean density 2.19 g/cm³ (Mars 3.93). Visual NEW: "moonball". Theme NEW: ice + rust on warm umber.
TITLE = "Squash Every Moon in the Solar System Into One Ball. It's Bigger Than Mars"
THEME = {"accent": (170, 225, 255), "accent2": (255, 125, 70), "tint": (26, 16, 10)}
BIG = {"num": "8,230 KM", "top": "EVERY MOON, ONE BALL"}

BEATS = [
 {"say": "Squash every moon into one ball. It's bigger than Mars.", "vis": {"type": "moonball", "mode": "hook"}},
 {"say": "There are hundreds of moons, but seven giants hold almost all of it. Ganymede, Titan, Callisto, Io, our Moon, Europa and Triton.",
  "vis": {"type": "moonball", "mode": "giants", "head": {"num": "7 GIANTS", "top": "96% OF ALL MOON"}}},
 {"say": "Roll them all together, and you get one ball, eight thousand two hundred kilometers wide.",
  "vis": {"type": "moonball", "mode": "squeeze", "head": {"num": "ONE BALL", "top": "EVERY MOON, SAME SCALE"}}},
 {"say": "Mars is only sixty eight hundred. By volume, the moon ball is almost two Mars.",
  "vis": {"type": "moonball", "mode": "mars", "head": {"num": "1.8× MARS", "top": "BY VOLUME"}}},
 {"say": "But put them on a scale, and they weigh almost exactly the same. Most moons are ice. Mars is rock and iron.",
  "vis": {"type": "moonball", "mode": "weigh", "head": {"num": "SAME WEIGHT", "top": "TO WITHIN 1%"}}},
 {"say": "Which moon should we measure next? Squash every moon into one ball. It's bigger than Mars.", "vis": {"type": "moonball", "mode": "tail"}},
]

SOURCES = ["NASA/JPL Solar System Dynamics, planetary satellite physical parameters: mean radii and masses of Ganymede, Titan, Callisto, Io, Europa, Triton and the 13 next-largest moons",
           "NASA Moon fact sheet: mean radius 1,737.4 km, mass 7.346 × 10²² kg",
           "NASA Mars fact sheet: mean radius 3,389.5 km (diameter 6,779 km), volume 16.318 × 10¹⁰ km³, mass 6.417 × 10²³ kg, density 3.93 g/cm³",
           "Own calculations: the 20 largest moons total 2.92 × 10¹¹ km³ (1.79 × Mars; one ball 8,230 km wide) and 6.39 × 10²³ kg (99.6% of Mars); the 7 giants are 96% of the volume; smaller moons add less than 0.1%"]
