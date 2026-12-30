# Scale Short #73 — The Space Station Is a Football Field Moving Nearly 8 km Every Second (Cosmic Scale)
# Format: everyday object (an American football field) + number in the title (week 21/12 guideline).
# NASA ISS facts and figures: 356 ft (109 m) end to end, one yard shy of a football field including the end zones; about five miles
# per second; 16 orbits / sunrises in 24 h; one orbit about every 90 minutes; orbits about 250 miles (400 km) up.
# Field: 120 yd × 53.3 yd = 109.7 × 48.8 m. Own calc: circular orbit at ~420 km = 7.66 km/s, 92.8 min; 109 m ÷ 7,660 m/s = 0.0142 s
# ≈ 1/70 s; New York -> Los Angeles ~3,940 km = 8.6 min; 400 km straight up at 100 km/h = 4 h.
# Visual NEW: "gridiron" (field drawn by code + simplified ISS top view to scale, slow-motion stopwatch pass, US ground track, drive-up
# column with a car, Earth with orbit + terminator + sunrise counter). Theme NEW: turf green + gold.
TITLE = "The Space Station Is a Football Field Moving Nearly 8 km Every Second"
THEME = {"accent": (255, 205, 70), "accent2": (120, 235, 160), "tint": (6, 22, 14)}
BIG = {"num": "8 KM/S", "top": "A FOOTBALL FIELD IN ORBIT"}

BEATS = [
 {"say": "The space station is a football field moving almost eight kilometers every second.", "vis": {"type": "gridiron", "mode": "hook"}},
 {"say": "End to end, it's one hundred nine meters. Just one yard shorter than a football field, end zones included.",
  "vis": {"type": "gridiron", "mode": "drop", "head": {"num": "109 M", "top": "END TO END"}}},
 {"say": "Now make it move. It crosses the entire field in about one seventieth of a second.",
  "vis": {"type": "gridiron", "mode": "speed", "head": {"num": "1/70 S", "top": "TO CROSS THE WHOLE FIELD"}}},
 {"say": "New York to Los Angeles? Under nine minutes.",
  "vis": {"type": "gridiron", "mode": "map", "head": {"num": "9 MIN", "top": "NEW YORK TO LOS ANGELES"}}},
 {"say": "And it's not even far. Drive straight up at highway speed, and you'd get there in four hours.",
  "vis": {"type": "gridiron", "mode": "up", "head": {"num": "400 KM", "top": "STRAIGHT UP"}}},
 {"say": "It laps the whole planet every ninety minutes. The crew sees sixteen sunrises a day.",
  "vis": {"type": "gridiron", "mode": "orbit", "head": {"num": "16 SUNRISES", "top": "EVERY DAY"}}},
 {"say": "What should we race it against next? The space station is a football field moving almost eight kilometers every second.", "vis": {"type": "gridiron", "mode": "tail"}},
]

SOURCES = ["NASA, Space Station Facts and Figures: 356 ft (109 m) end to end, one yard shy of a football field including the end zones; about five miles per second; 16 orbits and 16 sunrises in 24 hours, one orbit about every 90 minutes",
           "NASA: the station orbits about 250 miles (400 km) above Earth",
           "American football field: 120 yards (109.7 m) including end zones, 53.3 yards (48.8 m) wide",
           "Own calculations: circular orbit at ~420 km = 7.66 km/s and 92.8 min; 109 m ÷ 7,660 m/s = 0.014 s (about 1/70 s); New York to Los Angeles ~3,940 km = 8.6 min; 400 km at 100 km/h = 4 h",
           "Field and station drawn by code at the same scale (station simplified); map outline simplified"]
