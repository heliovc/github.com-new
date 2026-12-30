# Scale Short #72 — A Jet Would Need 202 Days to Fly Around the Sun (Cosmic Scale)
# Format: everyday object (an airliner) + number in the title (week 21/12 guideline: space thing vs everyday object).
# Own assumption: jet cruising nonstop at 900 km/h (typical airliner cruise, about Mach 0.85).
# NASA fact sheets: Moon mean radius 1,737.4 km; Earth equatorial radius 6,378.1 km; Jupiter equatorial radius 71,492 km.
# IAU 2015 nominal solar radius 695,700 km. 1 AU = 149.6 million km.
# Own calc (2πr / 900 km/h): Moon 10,916 km = 12.1 h; Earth 40,075 km = 44.5 h; Jupiter 449,197 km = 20.8 days;
# Sun 4,371,212 km = 4,857 h = 202.4 days (Jan 1 -> Jul 22); Earth -> Sun 149.6e6 / 900 = 19.0 years.
# Visual NEW: "jetloop" (flight-tracker board + rotated jet on a dashed route that turns solid; zoom Jupiter -> Sun; calendar strip).
# Theme NEW: runway orange + sky cyan on deep teal.
TITLE = "A Jet Would Need 202 Days to Fly Around the Sun"
THEME = {"accent": (255, 170, 60), "accent2": (110, 220, 255), "tint": (6, 24, 32)}
BIG = {"num": "202 DAYS", "top": "TO FLY A JET AROUND THE SUN"}

BEATS = [
 {"say": "A jet would need two hundred and two days to fly around the Sun.", "vis": {"type": "jetloop", "mode": "hook"}},
 {"say": "Start small. Fly an airliner nonstop around the Moon, at nine hundred kilometers an hour. You land twelve hours later.",
  "vis": {"type": "jetloop", "mode": "moon", "head": {"num": "12 HOURS", "top": "AROUND THE MOON"}}},
 {"say": "Around Earth's equator, forty thousand kilometers. Almost two full days in your seat.",
  "vis": {"type": "jetloop", "mode": "earth", "head": {"num": "44 HOURS", "top": "AROUND EARTH"}}},
 {"say": "Jupiter? Twenty one days. Three weeks of airline food.",
  "vis": {"type": "jetloop", "mode": "jupiter", "head": {"num": "21 DAYS", "top": "AROUND JUPITER"}}},
 {"say": "Now the Sun. Four point four million kilometers around. Take off on January first, and you land on July twenty second.",
  "vis": {"type": "jetloop", "mode": "sun", "head": {"num": "202 DAYS", "top": "AROUND THE SUN"}}},
 {"say": "And just flying from Earth to the Sun would take nineteen years.",
  "vis": {"type": "jetloop", "mode": "far", "head": {"num": "19 YEARS", "top": "JUST TO GET THERE"}}},
 {"say": "Which world should our jet circle next? A jet would need two hundred and two days to fly around the Sun.", "vis": {"type": "jetloop", "mode": "tail"}},
]

SOURCES = ["Assumption: a jet cruising nonstop at 900 km/h, a typical airliner cruise speed (about Mach 0.85)",
           "NASA fact sheets: Moon mean radius 1,737.4 km; Earth equatorial radius 6,378.1 km; Jupiter equatorial radius 71,492 km",
           "IAU 2015 Resolution B3: nominal solar radius 695,700 km; 1 AU = 149.6 million km",
           "Own calculations (circumference ÷ 900 km/h): Moon 10,916 km = 12.1 h; Earth 40,075 km = 44.5 h; Jupiter 449,197 km = 20.8 days; Sun 4.37 million km = 202.4 days; Earth to Sun = 19.0 years",
           "Bodies drawn by code to scale with each other in each scene; the plane is not to scale"]
