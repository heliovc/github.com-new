# Scale Short #29 — Earth Moves Its Own Width Every 7 Minutes (Cosmic Scale)
# Format: "small vs giant" in time: one planet-width per 7 minutes. NASA Earth Fact Sheet: mean orbital velocity 29.78 km/s, mean diameter
# 12,742 km; NASA: mean Earth-Moon distance 384,400 km; Sun diameter 1,392,700 km (about 109 Earths).
# Own calc: 12,742 / 29.78 = 427.9 s = 7 min 8 s; 384,400 / 29.78 = 12,908 s = 3 h 35 min (30.2 Earth widths); 1,392,700 / 29.78 =
# 46,767 s = 12 h 59 min; 29.78 × 86,400 = 2,573,000 km per day = 202 Earth widths. Visual NEW: "ownwidth". Loop: the tail returns to the hook. Teaser for EP22 (how fast you move sitting still).
TITLE = "Earth Moves Its Own Width Every 7 Minutes"
THEME = {"accent": (120, 255, 190), "accent2": (255, 120, 170), "tint": (4, 18, 34)}
BIG = {"num": "7 MINUTES", "top": "FOR EARTH TO MOVE ITS OWN WIDTH"}

BEATS = [
 {"say": "Seven minutes. One whole Earth.", "vis": {"type": "ownwidth", "mode": "hook"}},
 {"say": "Earth races around the Sun at thirty kilometers every second. So twelve thousand seven hundred kilometers of planet slides out of its own spot in seven minutes and eight seconds.",
  "vis": {"type": "ownwidth", "mode": "clock", "head": {"num": "7 MIN 8 S", "top": "ONE EARTH WIDTH"}}},
 {"say": "The distance to the Moon, thirty Earths lined up? About three and a half hours.",
  "vis": {"type": "ownwidth", "mode": "moon", "head": {"num": "3.5 HOURS", "top": "THE DISTANCE TO THE MOON"}}},
 {"say": "The whole width of the Sun, a hundred and nine Earths? About thirteen hours. And you feel none of it.",
  "vis": {"type": "ownwidth", "mode": "sun", "head": {"num": "13 HOURS", "top": "THE WIDTH OF THE SUN"}}},
 {"say": "And in one day? Two and a half million kilometers. More than two hundred Earths, lined up end to end.",
  "vis": {"type": "ownwidth", "mode": "day", "head": {"num": "202 EARTHS", "top": "EVERY SINGLE DAY"}}},
 {"say": "Where will you be in seven minutes? One whole Earth away.",
  "vis": {"type": "ownwidth", "mode": "tail"}},
]

SOURCES = ["NASA Earth Fact Sheet: mean orbital velocity 29.78 km/s, mean diameter 12,742 km",
           "NASA: mean Earth-Moon distance 384,400 km",
           "NASA Sun Fact Sheet: Sun diameter about 1,392,700 km, about 109 times Earth's",
           "Own calculations: 12,742 ÷ 29.78 = 428 seconds = 7 min 8 s; 384,400 ÷ 29.78 = 3 h 35 min (30 Earth widths); 1,392,700 ÷ 29.78 = about 13 hours; 29.78 km/s × 86,400 s = 2.57 million km per day = 202 Earth widths"]
