# Ranking #26 — Top 5 Biggest Storms in the Solar System (Cosmic Scale)
# Ranked by width (km). Every storm is drawn from above TO SCALE with an Earth disc at the same km per pixel, plus a log width bar.
# Typhoon Tip (1979): circulation about 2,220 km across, the largest tropical cyclone on record (JTWC post-analysis, Dunnavan & Dierks 1980;
#   Guinness World Records); lowest sea-level pressure ever measured, 870 hPa (NOAA).
# Neptune's Great Dark Spot (Voyager 2, 1989): about 13,000 × 6,600 km (NASA), about as wide as Earth; gone when Hubble looked in 1994.
# Jupiter's Great Red Spot: about 16,350 km wide (NASA, April 2017; Juno), 1.3 Earths; observed since at least 1830, shrinking.
# Saturn's north-pole hexagon: a six-sided jet stream about 30,000 km across with a hurricane at its centre (NASA/JPL Cassini).
# Saturn's Great Storm of 2010-2011 (NASA/JPL PIA14903): it wrapped around the planet at about 35° N, where the circumference is
#   about 300,000 km; it lasted about 200 days (Sayanagi et al. 2013).
# Own calc: 16,350 / 12,742 = 1.28 Earths; 30,000 / 12,742 = 2.4 Earths; 300,000 / 12,742 = 23.5 Earth-widths; 300,000 / 40,075 = 7.5 × Earth's equator.
# Visual NEW: "storm". Hook: big number in frame 0 + "?" storm spinning.
TITLE = "Top 5 Biggest Storms in the Solar System"
THEME = {"accent": (120, 225, 255), "accent2": (255, 225, 120), "star_col": (200, 230, 255), "tint": (10, 22, 40),
         "bar": "TOP 5 BIGGEST STORMS", "hook": "storm", "outro": "storm",
         "outro_note": "Earth's record storm is the smallest by far"}

HOOK = {"say": "This storm wrapped around an entire planet.",
        "big": "300,000 KM", "top": "one storm, all the way around", "sub": "the 5 biggest storms in the solar system"}

ITEMS = [
 {"rank": 5, "name": "Typhoon Tip", "short": "Tip", "tag": "Pacific Ocean, Earth, 1979", "num": 2220, "suffix": " km", "unit": "across, the biggest storm on Earth",
  "source": "JTWC 1979 analysis / Guinness", "vis": {"type": "storm", "kind": "spiral", "km": 2220, "on_earth": True, "col": (235, 240, 250), "note": "half as wide as the United States"},
  "say": "Number five. Typhoon Tip, nineteen seventy nine. Two thousand two hundred kilometers across. The biggest storm Earth has ever measured."},
 {"rank": 4, "name": "Great Dark Spot", "short": "Dark Spot", "tag": "Neptune, 1989", "num": 13000, "suffix": " km", "unit": "long, about as wide as Earth",
  "source": "NASA / Voyager 2", "vis": {"type": "storm", "kind": "oval", "km": 13000, "col": (40, 60, 150), "note": "it vanished within five years"},
  "say": "Number four. Neptune's Great Dark Spot. Thirteen thousand kilometers long. About one whole Earth. Five years later, it was gone."},
 {"rank": 3, "name": "Great Red Spot", "short": "Red Spot", "tag": "Jupiter", "num": 16350, "suffix": " km", "unit": "wide in 2017, 1.3 Earths",
  "source": "NASA / Juno", "vis": {"type": "storm", "kind": "oval", "km": 16350, "col": (215, 110, 70), "note": "watched since at least 1830"},
  "say": "Number three. Jupiter's Great Red Spot. Sixteen thousand kilometers wide. One point three Earths, and it has been spinning for nearly two centuries."},
 {"rank": 2, "name": "The Hexagon", "short": "Hexagon", "tag": "Saturn's north pole", "num": 30000, "suffix": " km", "unit": "across, a six-sided jet stream",
  "source": "NASA / JPL Cassini", "vis": {"type": "storm", "kind": "hex", "km": 30000, "col": (240, 205, 120), "note": "a hurricane spins at its center"},
  "say": "Number two. Saturn's hexagon. A six sided jet stream thirty thousand kilometers wide, with a hurricane spinning in the middle."},
 {"rank": 1, "name": "Great Storm of 2011", "short": "Saturn 2011", "tag": "Saturn", "num": 300000, "suffix": " km", "unit": "around: it circled the whole planet",
  "source": "NASA / JPL Cassini", "vis": {"type": "storm", "kind": "band", "km": 300000, "planet_km": 116460, "col": (250, 250, 235), "note": "it lasted about 200 days"},
  "say": "And number one. Saturn's great storm of twenty eleven. It grew until its tail wrapped all the way around the planet. Three hundred thousand kilometers."},
]

OUTRO = {"say": "Which storm should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["Joint Typhoon Warning Center 1979 post-analysis (Dunnavan and Dierks 1980), Guinness World Records: Typhoon Tip's circulation reached about 2,220 km across, the largest tropical cyclone on record",
           "NASA / Voyager 2 (1989): Neptune's Great Dark Spot was about 13,000 by 6,600 km; Hubble images in 1994 showed it had disappeared",
           "NASA (2017, Juno): Jupiter's Great Red Spot measured about 16,350 km wide, 1.3 times as wide as Earth; it has been observed since at least 1830",
           "NASA/JPL Cassini: Saturn's north polar hexagon is a six-sided jet stream about 30,000 km across with a hurricane at its center",
           "NASA/JPL PIA14903 and Sayanagi et al. (2013), Icarus: Saturn's Great Storm of 2010-2011 wrapped around the planet near 35° N, where the circumference is about 300,000 km; its active phase lasted about 200 days",
           "Own calculations: 16,350 / 12,742 = 1.3 Earths; 300,000 km = 23.5 Earth widths"]
