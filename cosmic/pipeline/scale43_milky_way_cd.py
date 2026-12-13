# Scale Short #43 — Our Galaxy Is as Thin as a CD (Cosmic Scale)
# Format: "small vs giant". NASA / Space.com: the Milky Way's disk is about 100,000 light-years across and about 1,000 light-years thick
# (ESA Gaia: the thin disc is ~700 ly high, inside a ~3,000 ly thick disc). CD standard (IEC 60908): 120 mm diameter, 1.2 mm thick.
# Both ratios = 100:1. NASA: the Sun is about 26,000 ly from the galactic centre -> 26,000 × 120 / 100,000 = 31.2 mm on the CD.
# Neptune's orbit: 2 × 30.07 AU = 60.1 AU = 9.5e-4 ly -> 1.14 nm on the CD (DNA double helix ~2 nm wide, NHGRI).
# Visual NEW: "disc" (numpy spiral galaxy + rainbow CD tilting edge-on at a true 100:1, "you are here", log size ladder).
# Theme NEW: silver / violet on deep plum.
TITLE = "Our Galaxy Is as Thin as a CD"
THEME = {"accent": (255, 225, 140), "accent2": (200, 170, 255), "tint": (36, 14, 48)}
BIG = {"num": "100 : 1", "top": "OUR GALAXY = A CD"}

BEATS = [
 {"say": "Our galaxy is as thin as a CD.", "vis": {"type": "disc", "mode": "hook"}},
 {"say": "The Milky Way is about a hundred thousand light-years across. Turn it on its side, and the disk of stars is only about a thousand light-years thick.",
  "vis": {"type": "disc", "mode": "face", "head": {"num": "100,000 LY", "top": "ACROSS THE MILKY WAY"}}},
 {"say": "A CD is a hundred twenty millimeters wide, and one point two thick. Same shape. A hundred to one.",
  "vis": {"type": "disc", "mode": "cd", "head": {"num": "120 × 1.2 MM", "top": "A COMPACT DISC"}}},
 {"say": "Shrink the galaxy onto that disc, and our Sun sits thirty one millimeters from the center.",
  "vis": {"type": "disc", "mode": "sun", "head": {"num": "31 MM", "top": "FROM THE CENTER TO US"}}},
 {"say": "And our whole solar system, out to Neptune, would be about one nanometer wide. Thinner than a strand of DNA.",
  "vis": {"type": "disc", "mode": "tiny", "head": {"num": "1 NANOMETER", "top": "THE WHOLE SOLAR SYSTEM"}}},
 {"say": "What should we shrink next? Our galaxy is as thin as a CD.", "vis": {"type": "disc", "mode": "tail"}},
]

SOURCES = ["NASA and Space.com: the Milky Way's disk is about 100,000 light-years across and about 1,000 light-years thick; ESA (Gaia): the thin disc is about 700 light-years high, inside a thick disc about 3,000 light-years high",
           "IEC 60908 (Compact Disc standard): 120 mm across, 1.2 mm thick, 15 mm centre hole",
           "NASA: the Sun is about 26,000 light-years from the centre of the galaxy",
           "NASA: Neptune orbits about 30.07 AU from the Sun; 1 light-year = 63,241 AU; NHGRI: the DNA double helix is about 2 nanometres wide",
           "Own calculations: 100,000 / 1,000 = 120 / 1.2 = 100; 26,000 × 120 mm / 100,000 = 31.2 mm; 60.1 AU = 0.00095 light-years = 1.1 nm on the CD",
           "The galaxy and the disc are drawn by code (illustration); the edge-on views are to scale (100:1)"]
