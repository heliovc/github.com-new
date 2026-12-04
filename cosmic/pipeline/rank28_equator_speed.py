# Ranking #28 — Top 5 Fastest-Spinning Planet Equators (Cosmic Scale)
# Ranked by the speed of the ground (or cloud tops) at the equator = 2π × equatorial radius / sidereal rotation period
# (NASA Planetary Fact Sheet): Jupiter 71,492 km / 9.925 h; Saturn 60,268 km / 10.656 h; Neptune 24,764 km / 16.11 h;
# Uranus 25,559 km / 17.24 h; Earth 6,378 km / 23.93 h. Mars (867 km/h) and Venus (6.5 km/h) fall off the list.
# Own calc: Jupiter 45,259 km/h; Saturn 35,536; Neptune 9,658; Uranus 9,315; Earth 1,674 (quoted as 1,670 as in EP22).
# Twist: you are on #5 right now. Visual NEW: "equator" (runner on the equator, on-screen speed ∝ real km/h, speed bar with references).
# Theme NEW: electric cyan / tangerine on a plum tint. Points to EP22 (how fast you move while sitting still).
TITLE = "Top 5 Fastest-Spinning Planet Equators"
THEME = {"accent": (70, 230, 255), "accent2": (255, 150, 60), "star_col": (230, 225, 245), "tint": (34, 8, 40),
         "bar": "TOP 5 FASTEST EQUATORS", "hook": "equator", "outro": "equator",
         "outro_note": "bigger planet + shorter day = faster ground"}

HOOK = {"say": "You're spinning right now. Others spin faster.",
        "big": "45,000 KM/H", "top": "the fastest planet equator", "sub": "and you're on the list"}

ITEMS = [
 {"rank": 5, "name": "Earth", "short": "Earth", "tag": "yes, the ground under you", "num": 1670, "suffix": " km/h", "unit": "one turn every 23 h 56 min",
  "source": "NASA Earth Fact Sheet (own calc)", "vis": {"type": "equator", "km_r": 6378, "kmh": 1670, "kind": "earth", "col": (80, 150, 240), "day": "23 h 56 min", "you": True},
  "say": "Number five. Earth. Sixteen hundred seventy kilometers an hour at the equator. Faster than an airliner, and you feel nothing."},
 {"rank": 4, "name": "Uranus", "short": "Uranus", "tag": "the sideways planet", "num": 9320, "suffix": " km/h", "unit": "one turn every 17 h 14 min",
  "source": "NASA Planetary Fact Sheet (own calc)", "vis": {"type": "equator", "km_r": 25559, "kmh": 9320, "kind": "ice", "col": (150, 215, 225), "day": "17 h 14 min"},
  "say": "Number four. Uranus. Nine thousand three hundred kilometers an hour."},
 {"rank": 3, "name": "Neptune", "short": "Neptune", "tag": "the windy blue giant", "num": 9660, "suffix": " km/h", "unit": "one turn every 16 h 7 min",
  "source": "NASA Planetary Fact Sheet (own calc)", "vis": {"type": "equator", "km_r": 24764, "kmh": 9660, "kind": "ice", "col": (80, 120, 235), "day": "16 h 7 min"},
  "say": "Number three. Neptune. Slightly smaller than Uranus, but it spins faster. Nine thousand six hundred sixty."},
 {"rank": 2, "name": "Saturn", "short": "Saturn", "tag": "the ringed giant", "num": 35500, "suffix": " km/h", "unit": "one turn every 10 h 39 min",
  "source": "NASA Planetary Fact Sheet (own calc)", "vis": {"type": "equator", "km_r": 60268, "kmh": 35500, "kind": "ringed", "col": (225, 205, 150), "day": "10 h 39 min",
  "note": "it spins so fast it bulges 10% at the middle"},
  "say": "Number two. Saturn. Thirty five thousand five hundred kilometers an hour. Faster than the space station."},
 {"rank": 1, "name": "Jupiter", "short": "Jupiter", "tag": "the king of the planets", "num": 45300, "suffix": " km/h", "unit": "one turn every 9 h 56 min",
  "source": "NASA Planetary Fact Sheet (own calc)", "vis": {"type": "equator", "km_r": 71492, "kmh": 45300, "kind": "gas", "col": (215, 175, 130), "day": "9 h 56 min",
  "note": "a whole day in under 10 hours"},
  "say": "And number one. Jupiter. Eleven Earths wide, and a day of under ten hours. Forty five thousand kilometers an hour."},
]

OUTRO = {"say": "Which planet should we spin next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA Planetary Fact Sheet (NSSDCA): equatorial radius and sidereal rotation period — Jupiter 71,492 km and 9.925 h; Saturn 60,268 km and 10.656 h; Neptune 24,764 km and 16.11 h; Uranus 25,559 km and 17.24 h; Earth 6,378 km and 23.93 h",
           "NASA: Saturn's equatorial diameter is about 10 percent larger than its polar diameter",
           "NASA: the International Space Station orbits at about 27,600 km/h",
           "Own calculations: equator speed = 2π × equatorial radius ÷ sidereal day: Jupiter 45,259 km/h, Saturn 35,536 km/h, Neptune 9,658 km/h, Uranus 9,315 km/h, Earth 1,674 km/h (usually quoted as 1,670)"]
