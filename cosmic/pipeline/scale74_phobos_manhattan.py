# Scale Short #74 — Mars Has a Moon You Could Lay Over Manhattan. It's 27 km Long (Cosmic Scale)
# Format: space object compared to an everyday/known place (week 21/12 guideline: "encolhida ou comparada a um objeto do dia a dia").
# NASA (Mars moons / Phobos facts): Phobos 27 × 22 × 18 km; orbits about 6,000 km (3,700 mi) above the Martian surface; whips around
# Mars three times a day; moving inward ~1.8 m (6 ft) every hundred years; in ~50 million years it crashes into Mars or breaks up into
# a ring; Stickney crater 9.7 km. Manhattan (WorldAtlas): 13.4 mi (21.6 km) long, 2.3 mi (3.7 km) at its widest.
# Own calc: overhang (27 − 21.6) / 2 = 2.7 km per end; Moon's mean altitude above Earth 384,400 − 6,371 − 1,737 = 376,300 km = 63 × 6,000.
# Visual NEW: "phobos" (Manhattan outline + Central Park + lights at 36 px/km under a translucent procedural Phobos; Mars + orbit to scale;
# 24 h lap clock; person = 1.8 m drop per century; tilted ring break-up). Theme NEW: rust orange + steel blue.
TITLE = "Mars Has a Moon You Could Lay Over Manhattan. It's 27 km Long"
THEME = {"accent": (255, 140, 80), "accent2": (130, 200, 255), "tint": (34, 14, 8)}
BIG = {"num": "27 KM", "top": "A MOON OVER MANHATTAN"}

BEATS = [
 {"say": "Mars has a moon you could lay over Manhattan.", "vis": {"type": "phobos", "mode": "hook"}},
 {"say": "This is Phobos. Twenty-seven kilometers long. Manhattan is twenty-two.",
  "vis": {"type": "phobos", "mode": "drop", "head": {"num": "27 KM", "top": "PHOBOS, END TO END"}}},
 {"say": "So it hangs off both ends of the island.",
  "vis": {"type": "phobos", "mode": "ends", "head": {"num": "+2.7 KM", "top": "PAST EACH END"}}},
 {"say": "And it's close. Just six thousand kilometers above Mars. Our own Moon sits sixty times higher.",
  "vis": {"type": "phobos", "mode": "close", "head": {"num": "6,000 KM", "top": "ABOVE THE SURFACE"}}},
 {"say": "So it whips around Mars three times a day.",
  "vis": {"type": "phobos", "mode": "laps", "head": {"num": "3 LAPS", "top": "EVERY DAY"}}},
 {"say": "And it's slowly falling. About one person's height closer, every century.",
  "vis": {"type": "phobos", "mode": "fall", "head": {"num": "1.8 M", "top": "LOWER EVERY 100 YEARS"}}},
 {"say": "In about fifty million years, it crashes into Mars, or shatters into a ring.",
  "vis": {"type": "phobos", "mode": "ring", "head": {"num": "50 MILLION", "top": "YEARS LEFT"}}},
 {"say": "Which moon should we drop on a city next? Mars has a moon you could lay over Manhattan.", "vis": {"type": "phobos", "mode": "tail"}},
]

SOURCES = ["NASA, Phobos in depth: 27 by 22 by 18 km; moving inward about 1.8 m (6 ft) every hundred years; in about 50 million years it will crash into Mars or break up into a ring",
           "NASA, Mars moons facts: Phobos orbits about 6,000 km (3,700 mi) above the Martian surface and goes around Mars three times a day",
           "WorldAtlas: Manhattan is about 13.4 miles (21.6 km) long and 2.3 miles (3.7 km) at its widest",
           "Own calculations: (27 − 21.6) ÷ 2 = 2.7 km past each end; the Moon's mean altitude above Earth, 384,400 − 6,371 − 1,737 = about 376,000 km, is about 63 times 6,000 km",
           "Manhattan outline simplified and drawn by code at the same scale as Phobos (shape of Phobos illustrative)"]
