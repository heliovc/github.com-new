# Scale Short #31 — Voyager Saw Earth as 0.12 of a Pixel (Cosmic Scale)
# Format: "small vs giant" (a whole planet inside a fraction of one pixel). NASA/JPL (PIA00452, "Pale Blue Dot"): Voyager 1 took the
# picture on 14 Feb 1990 from about 6 billion km (3.7 billion miles); Earth is a crescent only 0.12 pixel in size, caught in a ray of
# scattered sunlight; it was part of the "Family Portrait", among the last images Voyager took (cameras later turned off to save power).
# NASA: Voyager 1 reaches one light-day from Earth (~25.9 billion km) in Nov 2026 (EP15).
# Own calc: 25.9 / 6 = 4.3× farther; 0.12 / 4.3 = 0.028 pixel. Visual NEW: "pixel" (zoomed pixel grid drawn by code; no NASA image used).
TITLE = "Voyager Saw Earth as 0.12 of a Pixel"
THEME = {"accent": (120, 200, 255), "accent2": (255, 170, 120), "tint": (6, 10, 26)}
BIG = {"num": "0.12 PIXEL", "top": "THAT'S HOW BIG EARTH LOOKED"}

BEATS = [
 {"say": "Earth. Twelve hundredths of one pixel.", "vis": {"type": "pixel", "mode": "hook"}},
 {"say": "In 1990, Voyager 1 turned its camera back toward home, from six billion kilometers away.",
  "vis": {"type": "pixel", "mode": "trip", "head": {"num": "6 BILLION KM", "top": "FROM HOME · 1990"}}},
 {"say": "In that photo, our whole planet didn't even fill a single pixel. It sat in a ray of scattered sunlight.",
  "vis": {"type": "pixel", "mode": "photo", "head": {"num": "1 PIXEL", "top": "AND EARTH DIDN'T FILL IT"}}},
 {"say": "Every ocean, every city, everyone who ever lived. All inside that speck.",
  "vis": {"type": "pixel", "mode": "speck", "head": {"num": "EVERYONE", "top": "INSIDE THIS SPECK"}}},
 {"say": "Voyager is now more than four times farther away. From there, Earth would be under three hundredths of a pixel.",
  "vis": {"type": "pixel", "mode": "now", "head": {"num": "0.03 PIXEL", "top": "FROM WHERE VOYAGER IS TODAY"}}},
 {"say": "How small would we look from the nearest star? Earth. Twelve hundredths of one pixel.",
  "vis": {"type": "pixel", "mode": "tail"}},
]

SOURCES = ["NASA/JPL, PIA00452 \"Pale Blue Dot\": taken by Voyager 1 on 14 February 1990 from about 6 billion km; Earth is a crescent only 0.12 pixel in size, in a ray of scattered sunlight",
           "NASA: Voyager 1 is about one light-day (about 25.9 billion km) from Earth in November 2026",
           "Own calculations: 25.9 / 6 = 4.3 times farther; 0.12 / 4.3 = about 0.03 pixel",
           "Illustration drawn by code; it is not the NASA photograph"]
