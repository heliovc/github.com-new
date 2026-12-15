# Scale Short #46 — The Sun Is 400 Times Wider Than the Moon. They Look the Same Size (Cosmic Scale)
# Format: "small vs giant". NASA fact sheets: Sun volumetric mean radius 695,700 km -> 1,391,400 km wide; Moon 3,474.8 km wide
# -> 400.4× wider. Moon mean distance 384,400 km; 1 AU = 149.6 million km -> 389× farther. Angular sizes: Sun 0.533°, Moon 0.518°
# (mean; own calc). NASA: the Moon moves away about 3.8 cm per year (lunar laser ranging since Apollo). NASA eclipse data:
# total solar eclipse of 2 August 2027, longest totality about 6 min 23 s. At its farthest the Moon cannot cover the Sun (annular eclipse).
# Visual NEW: "eclipse" (sky panel with code-drawn corona; 400 Moons to scale across the Sun with a lens; line-of-sight cone with a
# ×110 lens at the eye; totality timer; drifting Moon -> ring of fire). Theme NEW: corona white / gold on deep indigo.
TITLE = "The Sun Is 400 Times Wider Than the Moon. They Look the Same Size"
THEME = {"accent": (255, 205, 90), "accent2": (150, 200, 255), "tint": (14, 12, 46)}
BIG = {"num": "400×", "top": "THE SUN vs THE MOON"}

BEATS = [
 {"say": "The Sun is four hundred times wider than the Moon.", "vis": {"type": "eclipse", "mode": "hook"}},
 {"say": "Line up Moons across the Sun, to scale. You need about four hundred of them.",
  "vis": {"type": "eclipse", "mode": "row", "head": {"num": "1,391,400 KM", "top": "THE SUN, EDGE TO EDGE"}}},
 {"say": "But the Sun is also about three hundred ninety times farther away. So in our sky, the two look almost exactly the same size.",
  "vis": {"type": "eclipse", "mode": "cone", "head": {"num": "389× FARTHER", "top": "SAME SIZE IN THE SKY"}}},
 {"say": "That's why the Moon can cover the Sun perfectly. On August second, twenty twenty seven, it turns day into night for up to six minutes and twenty three seconds.",
  "vis": {"type": "eclipse", "mode": "total", "head": {"num": "6 MIN 23 S", "top": "THE NEXT LONG ECLIPSE"}}},
 {"say": "It won't last forever. The Moon drifts three point eight centimeters farther every year. At its farthest, it already leaves a ring of fire.",
  "vis": {"type": "eclipse", "mode": "drift", "head": {"num": "3.8 CM / YEAR", "top": "THE MOON IS LEAVING"}}},
 {"say": "Which coincidence should we measure next? The Sun is four hundred times wider than the Moon.", "vis": {"type": "eclipse", "mode": "tail"}},
]

SOURCES = ["NASA Sun and Moon fact sheets: the Sun's volumetric mean radius is 695,700 km (1,391,400 km wide); the Moon is 3,474.8 km wide and on average 384,400 km away; 1 AU = 149.6 million km",
           "Own calculations: 1,391,400 / 3,474.8 = 400 times wider; 149.6 million / 384,400 = 389 times farther; apparent sizes about 0.53° (Sun) and 0.52° (Moon, average)",
           "NASA eclipse data: the total solar eclipse of 2 August 2027 has a longest totality of about 6 minutes 23 seconds",
           "NASA: lunar laser ranging shows the Moon moving away from Earth by about 3.8 cm per year; when the Moon is near its farthest, eclipses are annular (a ring of fire)",
           "Sky, Sun, Moon and corona are drawn by code; the row of Moons is to scale, the line-of-sight drawing exaggerates the angles"]
