# Ranking #38 — Top 5 Densest Things We Know (Cosmic Scale)
# Ranked by mean density. One golf ball = 42.67 mm across (R&A / USGA minimum) = 40.7 cm³.
# Earth's inner core: about 13 g/cm³ (PREM, Dziewonski & Anderson 1981: 12.76–13.09) -> 529 g.
# Osmium: 22.59 g/cm³, the densest element at room conditions (Royal Society of Chemistry) -> 919 g.
# The Sun's core: about 150 g/cm³ (NASA) -> 6.1 kg (a bowling ball weighs up to 7.26 kg).
# Sirius B (white dwarf): mass 1.018 Suns, radius 0.008098 Suns = 5,634 km (Bond et al. 2017) -> mean 2.7 million g/cm³ (own calc)
#   -> 110 tonnes = about 73 cars of 1.5 t.
# Neutron star: about 1.4 Suns in a sphere about 20 km across (NASA) -> mean 6.6 × 10^14 g/cm³ (own calc) -> 27 billion tonnes
#   = about 4,500 Great Pyramids of about 6 million tonnes each.
# Black holes are left out: no surface, so no meaningful mean density (said in the outro).
# Visual NEW: "golfball" (dimpled golf ball of each material on a platform scale + code-drawn "weighs as much as" + log density bar).
# Theme NEW: lime LCD / hot pink on graphite.
TITLE = "Top 5 Densest Things We Know"
THEME = {"accent": (255, 110, 180), "accent2": (160, 255, 170), "star_col": (255, 170, 220), "tint": (24, 22, 30),
         "bar": "TOP 5 DENSEST THINGS WE KNOW", "hook": "golfball", "outro": "golfball",
         "outro_note": "one golf ball of each, on the same scale"}

HOOK = {"say": "This golf ball weighs twenty seven billion tonnes.",
        "big": "27 BILLION T", "top": "one golf ball of the #1", "sub": "the five densest things we know"}

ITEMS = [
 {"rank": 5, "name": "Earth's Inner Core", "short": "inner core", "tag": "5,150 km under your feet", "num": 13, "unit": "grams per cm³, 13 times water",
  "source": "PREM Earth model (Dziewonski & Anderson 1981)", "vis": {"type": "golfball", "rho": 13, "col": (230, 200, 150), "eq": "sugar", "eqlab": "half a kilo of sugar"},
  "say": "Number five. Earth's inner core. Solid iron and nickel, thirteen grams per cubic centimeter. A golf ball of it weighs half a kilo."},
 {"rank": 4, "name": "Osmium", "short": "osmium", "tag": "the densest element", "num": 22.6, "dec": 1, "unit": "grams per cm³, heavier than gold",
  "source": "Royal Society of Chemistry", "vis": {"type": "golfball", "rho": 22.59, "col": (170, 190, 215), "eq": "bottle", "eqlab": "a bottle of water"},
  "say": "Number four. Osmium, the densest element you could hold. Twenty two point six. The golf ball now weighs almost as much as a liter of water."},
 {"rank": 3, "name": "The Sun's Core", "short": "Sun's core", "tag": "15 million °C", "num": 150, "unit": "grams per cm³",
  "source": "NASA", "vis": {"type": "golfball", "rho": 150, "col": (255, 236, 170), "glow": True, "eq": "bowling", "eqlab": "a bowling ball"},
  "say": "Number three. The core of the Sun. A hundred fifty grams per cubic centimeter. One golf ball of it weighs six kilos, like a bowling ball."},
 {"rank": 2, "name": "A White Dwarf", "short": "white dwarf", "tag": "Sirius B: the Sun's mass, Earth's size", "num": 2.7, "dec": 1, "unit": "million grams per cm³",
  "source": "Bond et al. (2017); own calculation", "vis": {"type": "golfball", "rho": 2.7e6, "col": (215, 230, 255), "glow": True, "eq": "cars", "eqn": 73, "eqlab": "about 73 cars"},
  "say": "Number two. A white dwarf, like Sirius B. The mass of the Sun, squeezed to the size of Earth. Our golf ball now weighs a hundred ten tonnes. About seventy three cars."},
 {"rank": 1, "name": "A Neutron Star", "short": "neutron star", "tag": "1.4 Suns, 20 km wide", "num": "27 BILLION T", "unit": "for one golf ball",
  "source": "NASA; own calculation", "vis": {"type": "golfball", "rho": 6.6e14, "col": (190, 170, 255), "glow": True, "eq": "pyramids", "eqn": 4500, "eqlab": "about 4,500 Great Pyramids"},
  "say": "And number one. A neutron star. More mass than the Sun, in a ball twenty kilometers wide. One golf ball weighs twenty seven billion tonnes. Four thousand five hundred Great Pyramids."},
]

OUTRO = {"say": "Black holes? No surface, so no density to measure. What should we weigh next? Subscribe to Cosmic Scale."}

SOURCES = ["A golf ball is at least 42.67 mm across (R&A and USGA rules), a volume of 40.7 cm³",
           "PREM model of Earth (Dziewonski and Anderson 1981): the inner core is about 12.8 to 13.1 g/cm³",
           "Royal Society of Chemistry: osmium, 22.59 g/cm³, the densest naturally occurring element",
           "NASA: the Sun's core is about 150 g/cm³ and about 15 million °C; a bowling ball weighs up to 7.26 kg (USBC)",
           "Bond et al. (2017), Hubble astrometry of Sirius: Sirius B has 1.018 solar masses and a radius of 0.008098 solar radii (about 5,630 km); own calculation: mean density about 2.7 million g/cm³",
           "NASA: a neutron star packs about 1.4 times the Sun's mass into a sphere about 20 km across; own calculation: mean density about 6.6 × 10^14 g/cm³",
           "Own calculations: golf-ball masses 529 g, 919 g, 6.1 kg, 110 tonnes (about 73 cars of 1.5 t) and 27 billion tonnes (about 4,500 Great Pyramids of about 6 million tonnes)",
           "Golf balls, scales, cars and pyramids are drawn by code (illustration)"]
