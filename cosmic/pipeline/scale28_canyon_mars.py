# Scale Short #28 — 9 Grand Canyons Fit Inside This Canyon on Mars (Cosmic Scale)
# Format: "X inside Y". ESA (Mars Express, 2022): Valles Marineris is about 4,000 km long, 200 km wide and up to 7 km deep (NASA also
# gives ~4,000 km / up to ~7 km). US National Park Service: the Grand Canyon is 277 river miles (446 km) long, up to 18 miles (29 km) wide
# and about a mile deep (deepest ~1.8 km). NASA: Mars mean radius 3,389.5 km. Everest 8,849 m (Nepal/China 2020).
# Own calc: 4,000 / 446 = 9.0 Grand Canyons; 7 / 1.8 = 3.9× deeper; arc 4,000 / 3,389.5 rad = 67.6° = 18.8% of Mars' circumference;
# New York -> Los Angeles great-circle 3,936 km. Visual NEW: "canyon". Loop: tail returns to the hook.
TITLE = "9 Grand Canyons Fit Inside This Canyon on Mars"
THEME = {"accent": (255, 225, 70), "accent2": (130, 230, 255), "tint": (40, 12, 4)}
BIG = {"num": "9 GRAND CANYONS", "top": "INSIDE ONE CANYON ON MARS"}

BEATS = [
 {"say": "Nine Grand Canyons. One canyon on Mars.", "vis": {"type": "canyon", "mode": "hook"}},
 {"say": "This is Valles Marineris. A scar running a fifth of the way around Mars.",
  "vis": {"type": "canyon", "mode": "mars", "head": {"num": "VALLES MARINERIS", "top": "MARS"}}},
 {"say": "It's about four thousand kilometers long. The Grand Canyon is four hundred forty six. Line them up, and nine fit inside.",
  "vis": {"type": "canyon", "mode": "row", "head": {"num": "4,000 KM LONG", "top": "VS 446 KM"}}},
 {"say": "It's up to seven kilometers deep. Stand Mount Everest on the floor, and only its tip pokes out.",
  "vis": {"type": "canyon", "mode": "depth", "head": {"num": "7 KM DEEP", "top": "ALMOST SWALLOWS EVEREST"}}},
 {"say": "Drop it on Earth, and it would stretch all the way from New York to Los Angeles.",
  "vis": {"type": "canyon", "mode": "usa", "head": {"num": "COAST TO COAST", "top": "SAME LENGTH"}}},
 {"say": "What should we put inside it next? Nine Grand Canyons. One canyon on Mars.",
  "vis": {"type": "canyon", "mode": "tail"}},
]

SOURCES = ["ESA, Mars Express (2022): Valles Marineris is about 4,000 km long, 200 km wide and up to 7 km deep",
           "US National Park Service: the Grand Canyon is 277 river miles (446 km) long, up to 18 miles (29 km) wide and about a mile (1.6 to 1.8 km) deep",
           "NASA: Mars mean radius 3,389.5 km",
           "Nepal and China (2020): Mount Everest 8,849 m above sea level",
           "Own calculations: 4,000 / 446 = 9 Grand Canyons end to end; 7 / 1.8 = about 4 times deeper; 4,000 km is 67.6° of longitude on Mars, about a fifth of the way around; New York to Los Angeles is about 3,936 km in a straight line"]
