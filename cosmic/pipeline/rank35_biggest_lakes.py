# Ranking #35 — Top 5 Biggest Lakes in the Solar System (Cosmic Scale)
# Ranked by surface area. Earth: Lake Victoria 69,484 km² (Britannica), Lake Superior 82,100 km² (Britannica), Caspian Sea about
# 371,000 km² (Britannica; a lake by definition, fully enclosed). Titan: Ligeia Mare about 130,000 km², "about 50 percent larger than
# Lake Superior" (NASA/JPL, 2016); Kraken Mare about 400,000 km² (Hayes, Annual Review of Earth and Planetary Sciences 2016; larger
# estimates up to 500,000 km² include its bays), slightly bigger than the Caspian. Titan's seas are liquid methane and ethane (NASA).
# Visual NEW: "lake" (code-drawn lake outlines at one common area scale on Earth / Titan terrain + previous lakes dashed + area bar).
# Theme NEW: methane amber / lake blue on dark umber.
TITLE = "Top 5 Biggest Lakes in the Solar System"
THEME = {"accent": (255, 160, 70), "accent2": (130, 200, 255), "star_col": (255, 200, 150), "tint": (48, 26, 10),
         "bar": "TOP 5 BIGGEST LAKES IN THE SOLAR SYSTEM", "hook": "lake", "outro": "lake",
         "outro_note": "2 of the top 3 are on a moon of Saturn"}

HOOK = {"say": "The biggest lake we know isn't on Earth.",
        "big": "400,000 km²", "top": "the biggest lake we know", "sub": "and it isn't even water"}

ITEMS = [
 {"rank": 5, "name": "Lake Victoria", "short": "Victoria", "tag": "Africa's biggest lake", "num": 69484, "unit": "square kilometers",
  "source": "Britannica", "vis": {"type": "lake", "world": "earth", "seed": 5, "stretch": 1.1, "note": "bigger than Sri Lanka"},
  "say": "Number five. Lake Victoria, the biggest lake in Africa. Sixty nine thousand square kilometers."},
 {"rank": 4, "name": "Lake Superior", "short": "Superior", "tag": "biggest freshwater lake by area", "num": 82100, "unit": "square kilometers",
  "source": "Britannica", "vis": {"type": "lake", "world": "earth", "seed": 14, "stretch": 0.45, "note": "the largest freshwater lake on Earth"},
  "say": "Number four. Lake Superior. The largest freshwater lake on Earth, eighty two thousand square kilometers."},
 {"rank": 3, "name": "Ligeia Mare", "short": "Ligeia", "tag": "on Saturn's moon Titan", "num": 130000, "unit": "square kilometers",
  "source": "NASA/JPL, Cassini (2016)", "vis": {"type": "lake", "world": "titan", "seed": 23, "stretch": 1.2, "rot": 0.4, "note": "liquid methane, at minus 179 °C"},
  "say": "Number three. Ligeia Mare, on Saturn's moon Titan. Not water. Liquid methane. About fifty percent bigger than Lake Superior."},
 {"rank": 2, "name": "Caspian Sea", "short": "Caspian", "tag": "called a sea, but it's a lake", "num": 371000, "unit": "square kilometers",
  "source": "Britannica", "vis": {"type": "lake", "world": "earth", "seed": 31, "stretch": 1.35, "note": "no river carries it to the ocean"},
  "say": "Number two. The Caspian Sea. It's called a sea, but it's completely enclosed. The biggest lake on Earth, three hundred seventy one thousand square kilometers."},
 {"rank": 1, "name": "Kraken Mare", "short": "Kraken", "tag": "Titan again", "num": 400000, "unit": "square kilometers, about",
  "source": "Hayes 2016, Annual Review of Earth and Planetary Sciences", "vis": {"type": "lake", "world": "titan", "seed": 41, "stretch": 1.15, "rot": 0.5, "note": "methane and ethane, on a moon"},
  "say": "And number one. Kraken Mare, back on Titan. About four hundred thousand square kilometers of liquid methane and ethane. Bigger than the Caspian."},
]

OUTRO = {"say": "Two of the three biggest lakes we know are on a moon of Saturn. Which world should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["Britannica: Lake Victoria 69,484 km² (26,828 sq mi); Lake Superior 82,100 km² (31,700 sq mi); Caspian Sea about 371,000 km² (143,200 sq mi), the world's largest inland body of water",
           "NASA/JPL (2016, Cassini): Ligeia Mare, Titan's second-largest sea, is roughly 130,000 km² (50,000 sq mi), about 50 percent larger than Lake Superior; Titan's lakes and seas are liquid methane and ethane",
           "Hayes, Annual Review of Earth and Planetary Sciences (2016), 'The Lakes and Seas of Titan': Kraken Mare about 400,000 km²; larger estimates (up to about 500,000 km²) include its bays and channels",
           "Lake outlines are drawn by code (simplified shapes) at one common area scale; Sri Lanka about 65,600 km² (Britannica)"]
