# Scale Short #47 — Earth Is Smoother Than a Pool Ball. It's Not Rounder (Cosmic Scale)
# Format: "small vs giant". WPA equipment specifications: pool balls 2¼ in (57.15 mm) ± 0.005 in (0.127 mm).
# NASA: Earth's mean diameter 12,742 km -> 1,000 km = 4.49 mm on the ball. Everest 8,848.86 m (2020 survey) -> 39.7 µm;
# Challenger Deep about 10,935 m (deepest point of the ocean) -> 49 µm; together 89 µm < 127 µm.
# WGS84 / NASA: equatorial radius 6,378.137 km, polar 6,356.752 km -> 42.8 km more across the equator -> 0.19 mm > 0.127 mm.
# Human hair: about 17 to 181 µm (Ley 1999), "roughly 70 microns" is typical.
# Visual NEW: "poolball" (code-drawn pool table with Earth as the ball; magnified edge profile at 1 µm = 4 px with Everest, the trench
# and a hair; the ±127 µm tolerance band; calipers on the equatorial bulge, 100× exaggerated, + DISQUALIFIED stamp).
# Theme NEW: felt green / chalk blue / stamp red.
TITLE = "Earth Is Smoother Than a Pool Ball. It's Not Rounder"
THEME = {"accent": (255, 225, 120), "accent2": (140, 220, 255), "tint": (6, 34, 26)}
BIG = {"num": "40 MICRONS", "top": "EVEREST ON A POOL-BALL EARTH"}

BEATS = [
 {"say": "Earth is smoother than a pool ball.", "vis": {"type": "poolball", "mode": "hook"}},
 {"say": "Shrink Earth to fifty seven millimeters, the size of a pool ball. Every thousand kilometers becomes four and a half millimeters.",
  "vis": {"type": "poolball", "mode": "shrink", "head": {"num": "57.15 MM", "top": "EARTH AS A POOL BALL"}}},
 {"say": "Mount Everest is now forty microns tall. Thinner than a human hair. The deepest ocean trench is a scratch forty nine microns deep.",
  "vis": {"type": "poolball", "mode": "edge", "head": {"num": "40 MICRONS", "top": "MOUNT EVEREST"}}},
 {"say": "Pool rules let a ball be off by a hundred twenty seven microns. Earth's bumps add up to eighty nine. It passes.",
  "vis": {"type": "poolball", "mode": "rule", "head": {"num": "89 < 127", "top": "MICRONS: EARTH vs THE RULES"}}},
 {"say": "But Earth spins, so it bulges. It's nineteen hundredths of a millimeter wider at the equator. Too squashed. Disqualified.",
  "vis": {"type": "poolball", "mode": "round", "head": {"num": "0.19 MM", "top": "TOO WIDE AT THE EQUATOR"}}},
 {"say": "What should we shrink next? Earth is smoother than a pool ball.", "vis": {"type": "poolball", "mode": "tail"}},
]

SOURCES = ["World Pool-Billiard Association equipment specifications: balls are 2¼ inches (57.15 mm) across, within 0.005 inch (0.127 mm)",
           "NASA Earth fact sheet: mean diameter 12,742 km; WGS84: equatorial radius 6,378.137 km, polar radius 6,356.752 km",
           "Mount Everest 8,848.86 m (joint Nepal–China survey, 2020); Challenger Deep, the deepest point of the ocean, about 10,935 m",
           "Own calculations: on a 57.15 mm Earth, 1,000 km = 4.5 mm; Everest = 40 µm; the trench = 49 µm; together 89 µm; the equator is 42.8 km wider than pole to pole = 0.19 mm",
           "A human hair is about 17 to 181 µm thick (Ley 1999)",
           "Table, ball and magnified edge are drawn by code (illustration); the bulge is drawn 100 times exaggerated"]
