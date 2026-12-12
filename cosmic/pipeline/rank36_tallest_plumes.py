# Ranking #36 — Top 5 Tallest Plumes in the Solar System (Cosmic Scale)
# Ranked by height. Triton: Voyager 2 (1989) saw geyser plumes rising about 8 km, then drifting ~150 km downwind (NASA/JPL PIA14449;
# Soderblom et al., Science 1990). Hunga Tonga-Hunga Ha'apai (15 Jan 2022): 57 km, the highest volcanic plume ever recorded, first into
# the mesosphere (Carr, Horvath, Wu & Friberg, Science 2022 / University of Oxford; NASA Earth Observatory gives 58 km). Europa: Hubble
# ultraviolet data consistent with two water-vapour plumes about 200 km high (Roth et al., Science 2013; NASA: 125 miles) — tentative.
# Io: Pele's plume about 390 km high (NASA/JPL, Galileo + Cassini, 2000-2001); Tvashtar 290-385 km depending on the date and method.
# Enceladus: JWST (2023) mapped a water-vapour plume stretching more than 9,600 km (6,000 miles), more than 20 times the moon's 504 km
# width (NASA/ESA; Villanueva et al., Nature Astronomy 2023).
# Visual NEW: "plume" (log height axis 1 -> 20,000 km, particle fountains by kind, world-to-scale inset). Theme NEW: sulphur yellow / ice blue on charcoal.
TITLE = "Top 5 Tallest Plumes in the Solar System"
THEME = {"accent": (255, 214, 70), "accent2": (140, 215, 255), "star_col": (255, 230, 160), "tint": (30, 30, 36),
         "bar": "TOP 5 TALLEST PLUMES IN THE SOLAR SYSTEM", "hook": "plume", "outro": "plume",
         "outro_note": "the tallest one comes from a moon 504 km wide"}

HOOK = {"say": "This plume is nine thousand kilometers tall.",
        "big": "9,600 km", "top": "the tallest plume we know", "sub": "it isn't on Earth"}

ITEMS = [
 {"rank": 5, "name": "Triton's Geysers", "short": "Triton", "label": "8 km", "tag": "Neptune's biggest moon", "num": 8, "unit": "kilometers high",
  "source": "NASA/JPL, Voyager 2 (1989)", "vis": {"type": "plume", "kind": "column", "km": 8, "col": (60, 55, 60), "ground": "triton", "r_km": 1353, "body": (200, 170, 170),
  "note": "nitrogen gas, at minus 235 °C"},
  "say": "Number five. Triton, Neptune's moon. Voyager two saw geysers of nitrogen gas and dark dust rising eight kilometers."},
 {"rank": 4, "name": "Hunga Tonga", "short": "Tonga", "label": "57 km", "tag": "Earth, January 2022", "num": 57, "unit": "kilometers high",
  "source": "Carr et al., Science (2022)", "vis": {"type": "plume", "kind": "mushroom", "km": 57, "col": (170, 160, 150), "ground": "earth", "r_km": 6371, "body": (70, 120, 200),
  "note": "the highest volcanic plume ever recorded"},
  "say": "Number four. Hunga Tonga, in the Pacific. In twenty twenty two its ash shot up fifty seven kilometers. The highest volcanic plume ever measured on Earth."},
 {"rank": 3, "name": "Europa", "short": "Europa", "label": "200 km", "tag": "Jupiter's icy moon", "num": 200, "unit": "kilometers high, possibly",
  "source": "Roth et al., Science (2013), Hubble", "vis": {"type": "plume", "kind": "spray", "km": 200, "col": (190, 225, 255), "ground": "europa", "r_km": 1561, "body": (205, 190, 170),
  "note": "seen once, still not confirmed"},
  "say": "Number three. Europa. Hubble may have caught water vapor two hundred kilometers above its ice. It's still not confirmed."},
 {"rank": 2, "name": "Pele, on Io", "short": "Io", "label": "390 km", "tag": "the most volcanic world we know", "num": 390, "unit": "kilometers high",
  "source": "NASA/JPL, Galileo and Cassini", "vis": {"type": "plume", "kind": "umbrella", "km": 390, "col": (255, 200, 90), "ground": "io", "r_km": 1822, "body": (225, 200, 90),
  "note": "as high as the space station flies"},
  "say": "Number two. Pele, a volcano on Jupiter's moon Io. Its sulfur fountain climbs about three hundred ninety kilometers. As high as the space station flies."},
 {"rank": 1, "name": "Enceladus", "short": "Enceladus", "label": "9,600 km", "tag": "a tiny moon of Saturn", "num": 9600, "unit": "kilometers of water vapor",
  "source": "NASA/ESA, James Webb (2023)", "vis": {"type": "plume", "kind": "fan", "km": 9600, "col": (170, 225, 255), "ground": "enceladus", "r_km": 252, "body": (235, 240, 248),
  "note": "20 times wider than the moon itself"},
  "say": "And number one. Enceladus, a moon of Saturn only five hundred kilometers wide. Webb found its water plume stretching more than nine thousand six hundred kilometers."},
]
for _it in ITEMS: _it["vis"]["note"] = _it["vis"].get("note", "")

OUTRO = {"say": "The tallest plume comes from one of the smallest moons. Which one surprised you? Subscribe to Cosmic Scale."}

SOURCES = ["NASA/JPL (Voyager 2, 1989; PIA14449) and Soderblom et al., Science (1990): Triton's geyser-like plumes rise about 8 km, then drift about 150 km downwind",
           "Carr, Horvath, Wu and Friberg, Science (2022), University of Oxford: the January 2022 Hunga Tonga-Hunga Ha'apai eruption plume reached 57 km, the highest volcanic plume ever recorded (NASA Earth Observatory estimate: 58 km)",
           "Roth et al., Science (2013), Hubble Space Telescope: ultraviolet data consistent with two water-vapor plumes about 200 km high near Europa's south pole; the detection is tentative",
           "NASA/JPL (Galileo and Cassini, 2000-2001): the plume of Io's volcano Pele reaches about 390 km; NASA: the space station orbits about 400 km up",
           "NASA/ESA (2023), James Webb Space Telescope; Villanueva et al., Nature Astronomy (2023): Enceladus's water-vapor plume extends more than 9,600 km (6,000 miles), more than 20 times the size of the moon; Enceladus is about 504 km across",
           "Plumes are drawn by code; heights on a log scale; the small insets show each world and its plume to scale"]
