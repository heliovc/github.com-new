# Scale Short #48 — The Moon Is Running Away. 2.2 Meters Since Apollo 11 (Cosmic Scale)
# Format: "small vs giant". NASA Goddard: lunar laser ranging to the Apollo retroreflectors shows the Moon receding about 3.8 cm per year.
# Apollo 11 placed its laser ranging retroreflector on 21 July 1969 -> December 2026 = 57.4 years -> 2.18 m (own calc).
# Mean distance 384,400 km (NASA) -> light round trip 2.56 s; 2.18 m / 384,400 km = 1 part in 176 million.
# Fingernails grow about 3.47 mm per month = 4.2 cm per year (Yaemsiri et al. 2010). Neil Armstrong was about 1.80 m tall.
# Visual NEW: "drift" (laser beam to the Moon, code-drawn retroreflector on regolith with an echo timer, fingertip vs drift ruler,
# 2.5 m ruler vs an astronaut, Earth–Moon line to scale with a magnifier). Theme NEW: laser green / lunar grey / amber.
TITLE = "The Moon Is Running Away. 2.2 Meters Since Apollo 11"
THEME = {"accent": (255, 200, 90), "accent2": (140, 255, 170), "tint": (16, 22, 20)}
BIG = {"num": "2.2 METERS", "top": "FARTHER AWAY SINCE APOLLO 11"}

BEATS = [
 {"say": "The Moon is running away from us.", "vis": {"type": "drift", "mode": "hook"}},
 {"say": "In 1969, Apollo 11 left a mirror on the Moon. We still fire lasers at it. The echo comes back in two and a half seconds.",
  "vis": {"type": "drift", "mode": "mirror", "head": {"num": "2.56 S", "top": "LASER ECHO, THERE AND BACK"}}},
 {"say": "And it keeps getting longer. The Moon drifts three point eight centimeters farther every year. About as fast as your fingernails grow.",
  "vis": {"type": "drift", "mode": "nail", "head": {"num": "3.8 CM", "top": "FARTHER EVERY YEAR"}}},
 {"say": "Since Apollo 11, that adds up to two point two meters. Taller than the astronauts who left the mirror.",
  "vis": {"type": "drift", "mode": "ruler", "head": {"num": "2.2 M", "top": "SINCE JULY 1969"}}},
 {"say": "Out of three hundred eighty four thousand kilometers, that's one part in a hundred seventy six million. And it's slowly braking Earth's spin.",
  "vis": {"type": "drift", "mode": "ratio", "head": {"num": "1 IN 176 M", "top": "OF THE WAY TO THE MOON"}}},
 {"say": "How far will it be when you're old? The Moon is running away from us.", "vis": {"type": "drift", "mode": "tail"}},
]

SOURCES = ["NASA Goddard (lunar laser ranging): the Moon is receding from Earth by about 3.8 cm per year, measured with retroreflectors left by Apollo astronauts",
           "NASA: Apollo 11 set up its laser ranging retroreflector on 21 July 1969; the Moon's mean distance is 384,400 km",
           "Own calculations: 57.4 years × 3.8 cm = 2.18 m by December 2026; light round trip 2 × 384,400 km / c = 2.56 s; 2.18 m / 384,400 km = 1 part in 176 million",
           "Yaemsiri et al. (2010, J. Eur. Acad. Dermatology & Venereology): fingernails grow about 3.47 mm per month, about 4.2 cm per year",
           "The receding Moon and the lengthening day both come from tidal friction (Stephenson et al. 2016: about 2.3 ms per century from tides)",
           "Earth, Moon, mirror, finger, ruler and astronaut are drawn by code (illustration); the Earth–Moon line is to scale"]
