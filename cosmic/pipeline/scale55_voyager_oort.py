# Scale Short #55 — Voyager 1 Is a Light-Day Away. It's Still Inside the Solar System (Cosmic Scale)
# Format: "X inside Y" (Voyager inside the solar system). NASA (Oort Cloud facts / Voyager): at about a million miles (1.5 million km) a day,
# Voyager 1 won't enter the Oort Cloud for about 300 years and may need about 30,000 years to exit its outer edge; the Oort Cloud's outer
# edge is estimated at ~100,000 AU (inner edge estimates 1,000–5,000 AU). NASA/JPL: Voyager 1 crossed the heliopause (edge of the
# solar-wind bubble) on 25 Aug 2012 at ~121 AU, and reached one light-day from Earth in November 2026. Own calc: 1 light-day =
# 299,792.458 km/s × 86,400 s = 2.59e10 km = 173.1 AU; 17 km/s = 3.59 AU/yr -> 100,000 AU in ~27,900 years (consistent with NASA's
# ~30,000); linear scale: 100,000 AU = 470 px -> 173 AU = 0.8 px. Last glacial period ("Ice Age"): ~115,000 to ~11,700 years ago.
# Visual NEW: "oort". Theme NEW: signal green / ice blue on deep navy.
TITLE = "Voyager 1 Is a Light-Day Away. It's Still Inside the Solar System"
THEME = {"accent": (140, 255, 170), "accent2": (150, 205, 255), "tint": (10, 20, 46)}
BIG = {"num": "30,000 YRS", "top": "TO LEAVE THE SOLAR SYSTEM"}

BEATS = [
 {"say": "Voyager one is still inside our solar system.", "vis": {"type": "oort", "mode": "hook"}},
 {"say": "It's now a full light-day from Earth. A radio signal takes twenty four hours to reach it.",
  "vis": {"type": "oort", "mode": "light", "head": {"num": "1 LIGHT-DAY", "top": "VOYAGER 1, NOVEMBER 2026"}}},
 {"say": "It left the Sun's wind bubble in twenty twelve. But the Sun's gravity holds on to a cloud of icy comets, maybe a hundred thousand times farther out than Earth.",
  "vis": {"type": "oort", "mode": "oort", "head": {"num": "100,000 AU", "top": "THE OORT CLOUD'S OUTER EDGE"}}},
 {"say": "At a million and a half kilometers a day, Voyager reaches its inner edge in about three hundred years.",
  "vis": {"type": "oort", "mode": "edge", "head": {"num": "300 YEARS", "top": "JUST TO REACH THE CLOUD"}}},
 {"say": "Crossing it could take thirty thousand years. Go that far back, and our ancestors were living through the Ice Age.",
  "vis": {"type": "oort", "mode": "cross", "head": {"num": "30,000 YRS", "top": "TO CROSS IT"}}},
 {"say": "So where do you think the solar system ends? Voyager one is still inside our solar system.", "vis": {"type": "oort", "mode": "tail"}},
]

SOURCES = ["NASA, Oort Cloud facts: at about a million miles a day, Voyager 1 won't enter the Oort Cloud for about 300 years and may not exit its outer edge for about 30,000 years; outer edge estimated near 100,000 AU",
           "NASA/JPL: Voyager 1 crossed the heliopause (the edge of the solar wind's bubble) in August 2012 at about 121 AU, and reached one light-day from Earth in November 2026",
           "Own calculations: one light-day = 299,792 km/s × 86,400 s ≈ 25.9 billion km ≈ 173 AU; at 17 km/s (3.6 AU per year) 100,000 AU takes roughly 28,000 years",
           "The last glacial period lasted from about 115,000 to 11,700 years ago",
           "Ladder, comets and probe are drawn by code; the ladder is logarithmic, the cloud view is linear"]
