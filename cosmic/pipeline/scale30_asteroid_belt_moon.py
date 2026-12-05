# Scale Short #30 — Every Asteroid in the Belt Combined Weighs 3% of the Moon (Cosmic Scale)
# Format: "small vs giant" by mass. Pitjeva & Pitjev (2018, Astronomy Letters): main-belt total mass ~2.39e21 kg; NASA Moon Fact Sheet:
# Moon mass 7.342e22 kg; NASA/JPL (Dawn): Ceres 9.38e20 kg, Vesta 2.59e20 kg; NASA Ceres: 939 km wide. Astronomy magazine: average
# distance between asteroids ~600,000 miles (965,600 km); NASA: mean Earth-Moon distance 384,400 km.
# Own calc: 2.39e21 / 7.342e22 = 3.3% (about 31 belts = 1 Moon); Ceres 39%, Vesta 11% of the belt; one ball of all of it at Ceres'
# density (2.16 g/cm³) = ~1,280 km wide; 965,600 / 384,400 = 2.5 Earth-Moon distances. Visual NEW: "beltball". Teaser for EP14.
TITLE = "Every Asteroid in the Belt Combined Weighs 3% of the Moon"
THEME = {"accent": (255, 196, 90), "accent2": (150, 205, 255), "tint": (22, 14, 30)}
BIG = {"num": "3% OF THE MOON", "top": "EVERY ASTEROID, COMBINED"}

BEATS = [
 {"say": "Every asteroid. Three percent of a Moon.", "vis": {"type": "beltball", "mode": "hook"}},
 {"say": "Between Mars and Jupiter, there are millions of rocks. In movies, it's a crowded field you have to dodge.",
  "vis": {"type": "beltball", "mode": "belt", "head": {"num": "MILLIONS OF ROCKS", "top": "BETWEEN MARS AND JUPITER"}}},
 {"say": "Now pull every single one together. The whole belt weighs about three percent of our Moon.",
  "vis": {"type": "beltball", "mode": "squeeze", "head": {"num": "3.3%", "top": "OF THE MOON'S MASS"}}},
 {"say": "Roll it into one ball, and it's about thirteen hundred kilometers wide. Thirty one of those make one Moon.",
  "vis": {"type": "beltball", "mode": "row", "head": {"num": "31 BELTS", "top": "TO MAKE ONE MOON"}}},
 {"say": "And half of that mass is just two objects. Ceres and Vesta.",
  "vis": {"type": "beltball", "mode": "split", "head": {"num": "HALF = 2 ROCKS", "top": "CERES + VESTA"}}},
 {"say": "The rest is so spread out, the average gap is about a million kilometers. Spacecraft fly right through.",
  "vis": {"type": "beltball", "mode": "gap", "head": {"num": "~1 MILLION KM", "top": "BETWEEN ASTEROIDS"}}},
 {"say": "What should we weigh next? Every asteroid. Three percent of a Moon.",
  "vis": {"type": "beltball", "mode": "tail"}},
]

SOURCES = ["Pitjeva & Pitjev (2018), Astronomy Letters: total mass of the main asteroid belt about 2.39 × 10^21 kg",
           "NASA Moon Fact Sheet: Moon mass 7.342 × 10^22 kg, diameter 3,474.8 km",
           "NASA/JPL, Dawn mission: Ceres mass about 9.38 × 10^20 kg (939 km wide), Vesta about 2.59 × 10^20 kg",
           "Astronomy magazine: average distance between asteroids about 600,000 miles (965,600 km); NASA: mean Earth-Moon distance 384,400 km",
           "Own calculations: 2.39e21 / 7.342e22 = 3.3% (about 31 belts per Moon); Ceres 39% and Vesta 11% of the belt; all of it as one ball at Ceres' density (2.16 g/cm³) is about 1,280 km wide"]
