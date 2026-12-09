# Scale Short #37 — The Moon Fits in a Gap in Saturn's Rings (Cosmic Scale)
# Format: "X inside Y". Cassini Division: NASA Photojournal "The Great Divide": 4,800 km (2,980 miles) wide, linked to Mimas
# (particles at its inner edge orbit twice per Mimas orbit, 2:1 resonance). Discovered by Giovanni Cassini in 1675.
# Moon diameter 3,474.8 km (NASA). Ceres mean diameter ~940 km (NASA/Dawn). Mimas ~396 km wide (NASA), orbit 185,539 km.
# Own calc: 4,800 - 3,474.8 = 1,325 km to spare; 4,800 - 3,474.8 - 939.4 = 386 km left.
# Visual NEW: "ringgap" (per-pixel radial ring profile; close-up with A ring above, B ring below; eyepiece view; 2:1 resonance top view).
TITLE = "The Moon Fits in a Gap in Saturn's Rings (With 1,325 km to Spare)"
THEME = {"accent": (255, 196, 150), "accent2": (110, 232, 210), "tint": (22, 12, 20)}
BIG = {"num": "4,800 KM", "top": "ONE GAP IN SATURN'S RINGS"}

BEATS = [
 {"say": "Our Moon fits inside this gap.", "vis": {"type": "ringgap", "mode": "hook"}},
 {"say": "It's the Cassini Division in Saturn's rings. In a small telescope, it's just a thin dark line.",
  "vis": {"type": "ringgap", "mode": "scope", "head": {"num": "SINCE 1675", "top": "THE CASSINI DIVISION"}}},
 {"say": "Zoom in, and that line is four thousand eight hundred kilometers wide.",
  "vis": {"type": "ringgap", "mode": "zoom", "head": {"num": "4,800 KM", "top": "THE THIN DARK LINE"}}},
 {"say": "The whole Moon is three thousand four hundred seventy five. It drops right in, with thirteen hundred kilometers to spare.",
  "vis": {"type": "ringgap", "mode": "drop", "head": {"num": "3,475 KM", "top": "THE WHOLE MOON"}}},
 {"say": "Push it to one edge, and Ceres, the biggest thing in the asteroid belt, still fits next to it.",
  "vis": {"type": "ringgap", "mode": "ceres", "head": {"num": "+ CERES", "top": "AND STILL ROOM LEFT"}}},
 {"say": "What cleared it? Mimas, a moon only four hundred kilometers wide. For every lap Mimas makes, ice at the gap's edge makes two, and the tugs add up.",
  "vis": {"type": "ringgap", "mode": "mimas", "head": {"num": "2 : 1", "top": "A TINY MOON CLEARED IT"}}},
 {"say": "Which gap should we measure next? Our Moon fits inside this gap.", "vis": {"type": "ringgap", "mode": "tail"}},
]

SOURCES = ["NASA Photojournal, 'The Great Divide': the Cassini Division in Saturn's rings is 4,800 km (2,980 miles) wide; ring particles at its inner edge orbit Saturn twice for every orbit of the moon Mimas",
           "Giovanni Cassini discovered the division in 1675",
           "NASA: the Moon is 3,474.8 km across; Ceres is about 940 km across; Mimas is about 396 km across and orbits 185,539 km from Saturn",
           "Own calculations: 4,800 - 3,475 = 1,325 km to spare; with Ceres beside it, 4,800 - 3,475 - 939 = 386 km left",
           "Saturn and its rings are drawn by code from published ring radii; ringlets inside the division are simplified"]
