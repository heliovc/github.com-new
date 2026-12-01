# Ranking #25 — Top 5 Heaviest Skies You Could Stand Under (Cosmic Scale)
# Worlds with a solid surface, ranked by surface air pressure:
# Venus 92 bar (NASA Venus fact sheet), about the pressure ~900 m under the ocean; Soviet Venera 13 survived 127 minutes on the surface (NASA NSSDC).
# Titan ~1.5 bar (Huygens probe, 2005: 1,467 mbar; NASA: about 50% higher than Earth's).
# Earth 1.014 bar (NASA Earth fact sheet); 101,325 Pa / 9.81 m/s² = about 10.3 tonnes of air over every square metre.
# Mars ~0.006 bar (NASA Mars fact sheet: 6.36 mbar, under 1% of Earth's); below the Armstrong limit (~0.063 bar), body fluids boil at 37 °C.
# Triton ~14 microbar = 0.000014 bar (Voyager 2, 1989), about 1/70,000 of Earth's; Voyager 2 saw dark plumes rising ~8 km.
# Own calc: Venus water equivalent (92 − 1) bar / ~0.1 bar per metre of seawater ≈ 900 m; 1.014 / 0.000014 ≈ 72,000.
# Visual NEW: "pressure" (analog gauge on a log dial + ground/sky strip).
TITLE = "Top 5 Heaviest Skies You Could Stand Under"
THEME = {"accent": (255, 120, 70), "accent2": (140, 230, 210), "star_col": (255, 200, 160), "tint": (8, 26, 30),
         "bar": "TOP 5 HEAVIEST SKIES", "hook": "pressure", "outro": "pressure",
         "outro_note": "Jupiter beats them all, but it has no ground"}

HOOK = {"say": "Ninety two times Earth's air pressure.",
        "big": "92×", "top": "the air you'd stand under", "sub": "on a world you could actually land on"}

ITEMS = [
 {"rank": 5, "name": "Triton", "tag": "Neptune's biggest moon", "num": "0.000014", "unit": "bar at the surface (Voyager 2, 1989)",
  "source": "NASA / Voyager 2", "vis": {"type": "pressure", "bar": 0.000014, "col": (200, 175, 170), "sky": (40, 50, 90),
  "note": "about 70,000 times thinner than ours", "eq": "still enough for 8 km tall plumes"},
  "say": "Number five. Triton, Neptune's biggest moon. Its air is about seventy thousand times thinner than ours. Yet Voyager 2 saw dark plumes rising eight kilometers through it."},
 {"rank": 4, "name": "Mars", "tag": "the red planet", "num": 0.006, "dec": 3, "unit": "bar at the surface",
  "source": "NASA Mars fact sheet", "vis": {"type": "pressure", "bar": 0.0064, "col": (190, 100, 60), "sky": (210, 160, 120),
  "note": "less than 1% of Earth's air", "eq": "unprotected, your saliva would boil"},
  "say": "Number four. Mars. Less than one percent of Earth's pressure. Without a pressure suit, the water on your tongue would start to boil."},
 {"rank": 3, "name": "Earth", "tag": "home", "num": 1.01, "dec": 2, "unit": "bar at sea level",
  "source": "NASA Earth fact sheet", "vis": {"type": "pressure", "bar": 1.014, "col": (80, 140, 80), "sky": (110, 170, 240),
  "note": "about 10 tonnes of air on every square meter", "eq": "and you never feel it"},
  "say": "Number three. Home. About ten tonnes of air pressing on every square meter of you, and you never feel a thing."},
 {"rank": 2, "name": "Titan", "tag": "Saturn's giant moon", "num": 1.5, "dec": 1, "unit": "bar at the surface",
  "source": "ESA Huygens / NASA Cassini", "vis": {"type": "pressure", "bar": 1.47, "col": (150, 110, 60), "sky": (230, 160, 70),
  "note": "50% more air pressure than Earth", "eq": "thick air + weak gravity"},
  "say": "Number two. Titan, Saturn's giant moon. Fifty percent more pressure than Earth, with gravity so weak that scientists say you could fly with wings on your arms."},
 {"rank": 1, "name": "Venus", "tag": "our closest neighbor", "num": 92, "unit": "bar at the surface",
  "source": "NASA Venus fact sheet", "vis": {"type": "pressure", "bar": 92, "col": (170, 120, 70), "sky": (240, 190, 90),
  "note": "like 900 m under the ocean", "eq": "the toughest lander lasted 127 minutes"},
  "say": "And number one. Venus. Ninety two times Earth's pressure. Like standing nine hundred meters under the ocean. The toughest Soviet lander survived just two hours."},
]

OUTRO = {"say": "Jupiter would beat them all, but there's no ground to stand on. Which sky should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA Venus fact sheet: surface pressure 92 bar; at that pressure you would feel what you feel about 900 m under the ocean",
           "NASA NSSDC: the Soviet Venera 13 lander survived 127 minutes on the surface of Venus (1982)",
           "ESA/NASA Huygens probe (2005): Titan's surface pressure about 1.47 bar, about 50% higher than Earth's",
           "NASA Earth fact sheet: surface pressure 1.014 bar",
           "NASA Mars fact sheet: average surface pressure 6.36 mbar, less than 1% of Earth's; below about 0.063 bar (the Armstrong limit) water boils at body temperature",
           "NASA / Voyager 2 (1989): Triton's surface pressure about 14 microbar; Voyager 2 imaged dark plumes rising about 8 km",
           "Own calculations: 101,325 Pa / 9.81 m/s² = about 10.3 tonnes of air per square metre; Earth / Triton = 1.014 / 0.000014 = about 72,000"]
