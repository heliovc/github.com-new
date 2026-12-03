# Scale Short #27 — All of Earth's Water Fits in a Ball 1,385 km Wide (Cosmic Scale)
# Format: "small vs giant". USGS Water Science School: all water on, in and above Earth ≈ 1,386 million km³ -> a sphere about 1,385 km
# (860 mi) across; liquid fresh water (groundwater, lakes, swamps, rivers) ≈ 10.6 million km³ -> 272.8 km; lakes and rivers -> 56.2 km.
# NASA: Earth mean diameter 12,742 km; Moon 3,474.8 km; Ceres ~939 km (Dawn); Europa 3,121.6 km; Europa's ocean may hold about twice the
# water of all of Earth's oceans (NASA Europa Clipper). Own calc: 12,742 / 1,385 = 9.2; 3,474.8 / 1,385 = 2.5; Earth's oceans
# ≈ 1,338 million km³ (USGS) × 2 -> sphere ≈ 1,720 km. Visual NEW: "waterball". Loop: tail returns to the hook.
TITLE = "All of Earth's Water Fits in a Ball 1,385 km Wide"
THEME = {"accent": (120, 210, 255), "accent2": (255, 205, 90), "tint": (4, 18, 40)}
BIG = {"num": "1,385 KM", "top": "ALL OF EARTH'S WATER"}

BEATS = [
 {"say": "All of Earth's water. This tiny ball.", "vis": {"type": "waterball", "mode": "hook"}},
 {"say": "Take every ocean, every glacier, every river, even the rain in the clouds, and pull it into one sphere.",
  "vis": {"type": "waterball", "mode": "drain", "head": {"num": "1.4 BILLION KM³", "top": "EVERY DROP"}}},
 {"say": "It's only one thousand three hundred eighty five kilometers wide. Bigger than the dwarf planet Ceres, but two and a half times smaller than the Moon.",
  "vis": {"type": "waterball", "mode": "moon", "head": {"num": "1,385 KM WIDE", "top": "SMALLER THAN THE MOON"}}},
 {"say": "And the fresh water we can actually reach? Lakes and rivers make a ball just fifty six kilometers wide.",
  "vis": {"type": "waterball", "mode": "fresh", "head": {"num": "56 KM", "top": "ALL LAKES AND RIVERS"}}},
 {"say": "Meanwhile, Jupiter's moon Europa may hide twice as much water as all our oceans, under its ice.",
  "vis": {"type": "waterball", "mode": "europa", "head": {"num": "2× OUR OCEANS", "top": "EUROPA (ESTIMATE)"}}},
 {"say": "Which world should we squeeze next? All of Earth's water. This tiny ball.",
  "vis": {"type": "waterball", "mode": "tail"}},
]

SOURCES = ["USGS Water Science School, How Much Water Is There on Earth?: all water on, in and above the Earth is about 1,386,000,000 km³, a sphere about 1,385 km (860 miles) in diameter; liquid fresh water about 10,633,450 km³, a sphere about 272.8 km across; fresh water in lakes and rivers forms a sphere about 56.2 km across",
           "NASA: Earth mean diameter 12,742 km; Moon diameter 3,474.8 km; Europa diameter 3,121.6 km; NASA / Dawn: Ceres about 940 km across",
           "NASA Europa Clipper: Europa's ocean, 60 to 150 km deep under an ice shell, may hold about twice as much water as all of Earth's oceans",
           "Own calculations: 12,742 / 1,385 = 9.2 times narrower than Earth; 3,474.8 / 1,385 = 2.5; twice Earth's oceans (about 1,338 million km³, USGS) would make a sphere about 1,720 km wide"]
