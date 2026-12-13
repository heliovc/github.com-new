# Ranking #37 — Top 5 Brightest Supernovae Ever Seen (Cosmic Scale)
# Ranked by peak apparent magnitude (smaller = brighter). SN 1987A: peak about +2.9 (May 1987), in the Large Magellanic Cloud, about
# 168,000 light-years away (NASA). Kepler's supernova (SN 1604): peak about -2.5 (Stephenson & Green, "The Historical Supernovae", 2002),
# about 20,000 light-years away (NASA/Chandra); the last supernova seen with the naked eye in our own galaxy. Tycho's (SN 1572): peak about
# -4.0, compared with Venus and seen in daylight; visible to the naked eye from November 1572 until March 1574, about 16 months
# (Stephenson & Green; Astronomy magazine). SN 1054: seen in daylight for 23 days (ESA; Chinese records); peak estimates -3.5 to -7,
# traditional value about -5/-6; its remnant is the Crab Nebula. SN 1006: about -7.5, the brightest supernova on record (NASA APOD
# 2003-03-17; Winkler, Gupta & Long 2003). Own calculation: vs Venus at about -4.6 -> 10^(0.4 × 2.9) ≈ 14× (over 10× even if Venus is -4.9).
# Visual NEW: "nova" (sky panel with a guest star drawn on the same brightness rule as Sirius and Venus, day/night switch, magnitude bar).
# Theme NEW: pale gold / rose on indigo.
TITLE = "Top 5 Brightest Supernovae Ever Seen From Earth"
THEME = {"accent": (255, 214, 120), "accent2": (255, 160, 190), "star_col": (255, 240, 210), "tint": (20, 16, 60),
         "bar": "TOP 5 BRIGHTEST SUPERNOVAE EVER SEEN", "hook": "nova", "outro": "nova",
         "outro_note": "five dying stars, seen by human eyes"}

HOOK = {"say": "A star ten times brighter than Venus.",
        "big": "10× VENUS", "top": "the brightest star in history", "sub": "and then it vanished"}

ITEMS = [
 {"rank": 5, "name": "Supernova 1987A", "short": "1987A", "tag": "in a neighbor galaxy", "num": 168000, "unit": "light-years away, seen without a telescope",
  "source": "NASA", "vis": {"type": "nova", "mag": 2.9, "date": "February 1987", "where": "Chile", "site": "dome", "col": (200, 220, 255),
  "note": "the closest one seen in centuries"},
  "say": "Number five. Supernova nineteen eighty seven A. It blew up in a neighbor galaxy, a hundred sixty eight thousand light-years away, and you could still see it with your own eyes."},
 {"rank": 4, "name": "Kepler's Supernova", "short": "1604", "tag": "October 1604", "num": 20000, "unit": "light-years away, inside our galaxy",
  "source": "NASA/Chandra; Stephenson & Green (2002)", "vis": {"type": "nova", "mag": -2.5, "date": "October 1604", "where": "Europe", "site": "tower", "col": (255, 235, 200),
  "note": "the last one we've seen in the Milky Way"},
  "say": "Number four. Kepler's supernova, sixteen oh four. Brighter than any star in the night sky. Nobody has seen one explode in our own galaxy since."},
 {"rank": 3, "name": "Tycho's Supernova", "short": "1572", "tag": "November 1572", "num": 16, "unit": "months visible to the naked eye",
  "source": "Stephenson & Green (2002)", "vis": {"type": "nova", "mag": -4.0, "date": "November 1572", "where": "Europe", "site": "tower", "col": (255, 250, 230), "day": True,
  "note": "as bright as Venus"},
  "say": "Number three. Tycho's supernova, fifteen seventy two. As bright as Venus, and visible in daylight. It stayed in the sky for sixteen months."},
 {"rank": 2, "name": "The Supernova of 1054", "short": "1054", "tag": "it made the Crab Nebula", "num": 23, "unit": "days visible in broad daylight",
  "source": "ESA; Chinese court records", "vis": {"type": "nova", "mag": -6.0, "date": "July 1054", "where": "China", "site": "pagoda", "col": (255, 225, 190), "day": True,
  "note": "peak: about −6 (estimates vary)"},
  "say": "Number two. The supernova of ten fifty four. Chinese astronomers saw it in daylight for twenty three days. What's left of it today is the Crab Nebula."},
 {"rank": 1, "name": "The Supernova of 1006", "short": "1006", "tag": "the brightest on record", "num": "OVER 10×", "unit": "brighter than Venus at its brightest",
  "source": "NASA (APOD 2003); own calculation", "vis": {"type": "nova", "mag": -7.5, "date": "May 1006", "where": "China, Egypt, Europe", "site": "pagoda", "col": (255, 252, 240), "day": True,
  "note": "magnitude −7.5"},
  "say": "And number one. The supernova of ten oh six. More than ten times brighter than Venus. The brightest star ever recorded in human history."},
]

OUTRO = {"say": "Every one of them was a star dying. Which one would you want to see? Subscribe to Cosmic Scale."}

SOURCES = ["NASA: Supernova 1987A, in the Large Magellanic Cloud about 168,000 light-years away, peaked near magnitude +2.9 and was visible to the naked eye",
           "NASA/Chandra: Kepler's supernova remnant is about 20,000 light-years away; Stephenson and Green, The Historical Supernovae (2002): peak about −2.5; it is the most recent supernova seen with the naked eye in the Milky Way",
           "Stephenson and Green (2002) and Astronomy magazine: Tycho's supernova peaked near −4.0, was compared with Venus, was seen in daylight, and stayed visible to the naked eye from November 1572 to March 1574",
           "ESA and Chinese court records: the supernova of 1054 was visible in daylight for 23 days; peak estimates range from about −3.5 to −7; its remnant is the Crab Nebula",
           "NASA Astronomy Picture of the Day (17 March 2003) and Winkler, Gupta and Long (2003): SN 1006 reached about magnitude −7.5, the brightest supernova on record",
           "Own calculation: Venus at its brightest is about −4.6; a difference of 2.9 magnitudes is 10^(0.4 × 2.9) ≈ 14 times brighter (more than 10 times even with Venus at −4.9)",
           "Skies and landmarks are drawn by code; star sizes follow brightness on one shared rule (illustration)"]
