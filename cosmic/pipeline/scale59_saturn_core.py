# Scale Short #59 — Saturn Fits Inside the Sun's Core. Rings and All (Cosmic Scale)
# Format: "[X] Fits Inside [Y]'s Core" (week 21/12 guideline queue #2). Different angle from scale45 (Jupiter): the RINGS fit too.
# NASA: Sun mean radius 695,700 km; NASA/MSFC solar interior: the core reaches about 20–25% of the radius; UCAR: about a quarter.
# NASA Saturn fact sheet: equatorial diameter 120,536 km (polar 108,728). PDS Rings Node: A ring outer edge 136,775 km from Saturn's centre.
# Own calc: core (0.25 R) = 347,850 km wide; 347,850 / 120,536 = 2.9 Saturns; rings 273,550 km wide -> 37,150 km spare each side;
# smallest estimate (0.20 R) = 278,280 km -> still 2,365 km spare per side. Rings / Earth–Moon (384,400 km) = 71%.
# Visual NEW: "ringcore" (seething ridged-plasma core cross-faded, Saturn + rings from the real radial profile, sun window zoom,
# rings growing outward, rings laid between Earth and Moon). Theme NEW: coral / ice blue on deep crimson.
TITLE = "Saturn Fits Inside the Sun's Core. Rings and All"
THEME = {"accent": (255, 140, 90), "accent2": (170, 230, 255), "tint": (40, 8, 16)}
BIG = {"num": "2.9 SATURNS", "top": "ACROSS THE SUN'S CORE"}

BEATS = [
 {"say": "Saturn fits inside the Sun's core. Rings and all.", "vis": {"type": "ringcore", "mode": "hook"}},
 {"say": "The core is the inner quarter of the Sun, where hydrogen fuses into helium. Three hundred forty eight thousand kilometers across.",
  "vis": {"type": "ringcore", "mode": "sun", "head": {"num": "347,900 KM", "top": "THE SUN'S CORE, EDGE TO EDGE"}}},
 {"say": "Saturn is a hundred twenty thousand. Almost three of them fit side by side.",
  "vis": {"type": "ringcore", "mode": "row", "head": {"num": "2.9 SATURNS", "top": "ACROSS THE CORE"}}},
 {"say": "Now add the rings. Two hundred seventy four thousand kilometers, edge to edge. They still fit, with thirty seven thousand to spare on each side. Even with the smallest estimate of the core.",
  "vis": {"type": "ringcore", "mode": "rings", "head": {"num": "273,550 KM", "top": "SATURN'S RINGS, EDGE TO EDGE"}}},
 {"say": "Lay those rings down next to Earth, and they'd reach seventy percent of the way to the Moon.",
  "vis": {"type": "ringcore", "mode": "moon", "head": {"num": "71%", "top": "OF THE WAY TO THE MOON"}}},
 {"say": "Which planet should we drop in next? Saturn fits inside the Sun's core. Rings and all.", "vis": {"type": "ringcore", "mode": "tail"}},
]

SOURCES = ["NASA Sun fact sheet: mean radius 695,700 km; NASA Marshall solar physics: the core extends to about 20–25% of the solar radius",
           "NASA Saturn fact sheet: equatorial diameter 120,536 km",
           "PDS Rings Node (NASA), Saturn's rings: A ring outer edge 136,775 km from Saturn's centre",
           "NASA Moon fact sheet: mean Earth–Moon distance 384,400 km",
           "Own calculations: core 0.25 × 695,700 km × 2 = 347,850 km (2.9 Saturns); rings 273,550 km wide, 37,150 km spare per side; at 20% the core is 278,280 km wide, still 2,365 km spare per side; 273,550 / 384,400 = 71%",
           "The Sun's core, Saturn and its rings are drawn by code, to scale with each other (Earth and Moon dots enlarged)"]
