# Scale Short #60 — Shrink the Milky Way to a Dinner Plate. Earth's Orbit Is Smaller Than an Atom (Cosmic Scale)
# Format: "shrink to an everyday object" (week 21/12 guideline queue #2). NASA: Milky Way ~100,000 ly across; Andromeda 2.5 million ly.
# 1 ly = 9.4607e15 m; 1 AU = 1.495978707e11 m (IAU). Dinner plate 26 cm. Hydrogen atom ~0.106 nm across (2 × Bohr radius 52.9 pm, CODATA).
# Own calc (k = 0.26 m / 9.4607e20 m = 2.748e-22): Earth's orbit 82 pm; Sun 0.38 pm (1/277 of the atom); Neptune's orbit 2.47 nm
# (23 hydrogen atoms); Proxima Centauri (4.2465 ly) 11.0 µm (human hair ~70 µm); Andromeda 6.5 m.
# Visual NEW: "plateatom" (navy glazed dinner plate with a spinning galaxy, powers-of-ten frames down to 2.9 nm, a row of 23
# atoms under the planet orbits, one atom with Earth's orbit inside, a hair with the Sun and Proxima, a table with two plates).
# Theme NEW: magenta / mint on ink blue.
TITLE = "Shrink the Milky Way to a Dinner Plate. Earth's Orbit Is Smaller Than an Atom"
THEME = {"accent": (255, 120, 200), "accent2": (140, 240, 200), "tint": (10, 14, 40)}
BIG = {"num": "82 PICOMETERS", "top": "EARTH'S WHOLE ORBIT"}

BEATS = [
 {"say": "Shrink the Milky Way to a dinner plate. Earth's orbit is smaller than an atom.", "vis": {"type": "plateatom", "mode": "hook"}},
 {"say": "A hundred thousand light years of stars, squeezed onto twenty six centimeters of china.",
  "vis": {"type": "plateatom", "mode": "plate", "head": {"num": "26 CM", "top": "THE WHOLE MILKY WAY"}}},
 {"say": "Now zoom in on us. Everything out to Neptune is two and a half nanometers. About twenty atoms side by side.",
  "vis": {"type": "plateatom", "mode": "zoom", "head": {"num": "2.5 NM", "top": "OUR WHOLE SOLAR SYSTEM"}}},
 {"say": "Earth's orbit is eighty picometers. One hydrogen atom is wider. And the Sun? Almost three hundred times smaller than that atom.",
  "vis": {"type": "plateatom", "mode": "atom", "head": {"num": "82 PM", "top": "EARTH'S ORBIT, BOTH SIDES"}}},
 {"say": "The nearest star is eleven micrometers away. A sixth of the width of a hair.",
  "vis": {"type": "plateatom", "mode": "star", "head": {"num": "11 µm", "top": "TO THE NEAREST STAR"}}},
 {"say": "And Andromeda, the next big galaxy? Another plate, six and a half meters down the table.",
  "vis": {"type": "plateatom", "mode": "andromeda", "head": {"num": "6.5 M", "top": "TO ANDROMEDA"}}},
 {"say": "What should we shrink next? Shrink the Milky Way to a dinner plate. Earth's orbit is smaller than an atom.", "vis": {"type": "plateatom", "mode": "tail"}},
]

SOURCES = ["NASA: the Milky Way is about 100,000 light-years across; the Sun is about 26,000 light-years from its centre; the Andromeda galaxy is about 2.5 million light-years away",
           "IAU: 1 astronomical unit = 149,597,870.7 km; NASA planetary fact sheets: Neptune orbits at 30.07 AU; the Sun is about 1,391,400 km wide",
           "Proxima Centauri: 4.2465 light-years away (Gaia parallax)",
           "CODATA: Bohr radius 52.9 picometres, so a hydrogen atom is about 0.106 nm across; a human hair is roughly 70 micrometres thick; dinner plate 26 cm",
           "Own calculations at 26 cm per 100,000 light-years: Earth's orbit 82 pm; Sun 0.38 pm (about 1/280 of a hydrogen atom); Neptune's orbit 2.47 nm (about 23 hydrogen atoms); Proxima 11 µm; Andromeda 6.5 m",
           "Plate, galaxy, atoms and hair are drawn by code; atoms shown as fuzzy clouds (illustration)"]
