# Scale Short #63 — Shrink Earth to a Grape. The Sun Is Taller Than You (Cosmic Scale)
# Format: everyday objects (a fruit stand). Scale: Earth 12,742 km -> 2.0 cm grape (1 cm = 6,371 km).
# NASA planetary fact sheet (equatorial diameters, km): Sun 1,391,400; Jupiter 139,820; Saturn 116,460; Uranus 50,724; Neptune 49,244;
# Venus 12,104; Mars 6,779; Mercury 4,879; Moon 3,474.8; Pluto 2,376.6. Moon distance 384,400 km; 1 AU = 149.6 million km.
# Own calc: Sun 2.18 m; Jupiter 21.9 cm; Saturn 18.3 cm; Uranus 8.0 cm; Neptune 7.7 cm; Venus 1.9 cm; Mars 1.06 cm; Mercury 7.7 mm;
# Moon 5.4 mm at 60 cm; Pluto 3.7 mm; Sun–Earth 235 m (about 3 minutes' walk at 5 km/h).
# Visual NEW: "fruitstand" (numpy fruit spheres, wooden shelves, side view with person silhouette). Theme NEW: tangerine / lime on warm dark.
TITLE = "Shrink Earth to a Grape. The Sun Is Taller Than You"
THEME = {"accent": (255, 150, 50), "accent2": (170, 235, 110), "tint": (34, 22, 10)}
BIG = {"num": "2.2 m SUN", "top": "IF EARTH WERE A GRAPE"}

BEATS = [
 {"say": "Shrink Earth to a grape, and the Sun is taller than you.", "vis": {"type": "fruitstand", "mode": "hook"}},
 {"say": "Earth: two centimeters. The Moon is a peppercorn, sixty centimeters away.",
  "vis": {"type": "fruitstand", "mode": "moon", "head": {"num": "60 CM", "top": "EARTH TO MOON"}}},
 {"say": "Venus, another grape. Mars, a blueberry. Mercury, a pea. Uranus and Neptune, two oranges.",
  "vis": {"type": "fruitstand", "mode": "stand", "before": ["Earth", "Moon"], "add": ["Venus", "Mars", "Mercury", "Uranus", "Neptune"],
          "head": {"num": "THE FRUIT STAND", "top": "EVERY PLANET, SAME SCALE"}}},
 {"say": "Saturn is a melon. And Jupiter? A watermelon, twenty two centimeters wide.",
  "vis": {"type": "fruitstand", "mode": "big", "before": ["Earth", "Moon", "Venus", "Mars", "Mercury", "Uranus", "Neptune"], "add": ["Saturn", "Jupiter"],
          "head": {"num": "22 CM", "top": "JUPITER = A WATERMELON"}}},
 {"say": "The Sun is a ball over two meters tall. And the grape sits two hundred thirty five meters down the street.",
  "vis": {"type": "fruitstand", "mode": "sun", "head": {"num": "235 M", "top": "FROM THE SUN TO THE GRAPE"}}},
 {"say": "So which fruit is Pluto? Shrink Earth to a grape, and the Sun is taller than you.",
  "vis": {"type": "fruitstand", "mode": "tail"}},
]

SOURCES = ["NASA planetary fact sheets: equatorial diameters (km) Sun 1,391,400; Jupiter 139,820; Saturn 116,460; Uranus 50,724; Neptune 49,244; Earth 12,742; Venus 12,104; Mars 6,779; Mercury 4,879; Moon 3,474.8",
           "NASA: mean Earth–Moon distance 384,400 km; IAU: 1 AU = 149.6 million km",
           "Own calculations at 2 cm per 12,742 km: Sun 2.18 m; Jupiter 21.9 cm; Saturn 18.3 cm; Uranus 8.0 cm; Neptune 7.7 cm; Venus 1.9 cm; Mars 1.06 cm; Mercury 7.7 mm; Moon 5.4 mm, 60 cm away; Sun to Earth 235 m",
           "Fruit sizes are typical, for comparison; all fruit, planets and the person are drawn by code at one scale per scene"]
