# Scale Short #61 — Shrink Earth to an Egg. The Crust Is Thinner Than the Shell (Cosmic Scale)
# Format: "shrink to an everyday object" (week 21/12 guideline). USGS "Inside the Earth": continental crust averages ~30 km, oceanic
# ~5 km. NASA: Earth mean radius 6,371 km (diameter 12,742). Hen's eggshell ~0.35 mm (poultry science measurements 0.35–0.40 mm);
# egg ~4.4 cm wide (illustrative). Human hair ~0.07 mm. Kármán line 100 km. Everest 8,849 m.
# Own calc (22 mm per 6,371 km = 0.003453 mm/km): continental crust 0.104 mm (shell 3.4× thicker); ocean crust 0.017 mm (~1/4 hair);
# Everest 0.031 mm; a 0.35 mm shell scaled up to Earth = 101 km.
# Visual NEW: "eggcrust" (numpy egg in a porcelain cup, clipped magnifier, tall cut columns at 1,600 px/mm, Earth with a 101 km shell).
# Theme NEW: yolk gold / porcelain blue on warm brown-black.
TITLE = "Shrink Earth to an Egg. The Crust Is Thinner Than the Shell"
THEME = {"accent": (255, 200, 90), "accent2": (140, 200, 255), "tint": (40, 22, 10)}
BIG = {"num": "0.1 MM", "top": "EARTH = EGG. ITS CRUST:"}

BEATS = [
 {"say": "Shrink Earth to an egg, and the crust is thinner than the shell.", "vis": {"type": "eggcrust", "mode": "hook"}},
 {"say": "Twelve thousand seven hundred kilometers of planet, squeezed down to a four centimeter egg.",
  "vis": {"type": "eggcrust", "mode": "shrink", "head": {"num": "4.4 CM", "top": "EARTH, SHRUNK"}}},
 {"say": "The continents ride on rock about thirty kilometers thick. On the egg, that's a tenth of a millimeter. The real shell is three times thicker.",
  "vis": {"type": "eggcrust", "mode": "crust", "head": {"num": "0.10 MM", "top": "30 KM OF CONTINENT"}}},
 {"say": "Under the oceans, the crust is only five kilometers. On the egg, a quarter of a human hair.",
  "vis": {"type": "eggcrust", "mode": "ocean", "head": {"num": "0.017 MM", "top": "THE OCEAN FLOOR"}}},
 {"say": "Now flip it. Give Earth a real eggshell, and it would be a hundred kilometers thick. All the way up to the edge of space.",
  "vis": {"type": "eggcrust", "mode": "space", "head": {"num": "101 KM", "top": "AN EGGSHELL FOR EARTH"}}},
 {"say": "What should we shrink next? Shrink Earth to an egg, and the crust is thinner than the shell.",
  "vis": {"type": "eggcrust", "mode": "tail"}},
]

SOURCES = ["USGS, \"Inside the Earth\": oceanic crust about 5 km thick; continental crust averages about 30 km",
           "NASA Earth fact sheet: mean radius 6,371 km (diameter about 12,742 km)",
           "Hen's eggshell thickness about 0.35 mm (poultry science measurements, typically 0.35–0.40 mm); egg about 4.4 cm wide",
           "Human hair about 0.07 mm thick; the Kármán line (edge of space) is 100 km up",
           "Own calculations at 22 mm per 6,371 km: continental crust 0.10 mm (the shell is 3.4× thicker); ocean crust 0.017 mm; a 0.35 mm shell scaled up to Earth = 101 km"]
