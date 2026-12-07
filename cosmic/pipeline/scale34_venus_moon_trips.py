# Scale Short #34 — Venus Is 99 Moon Trips Away. And That's as Close as It Gets (Cosmic Scale)
# Format: "X inside Y" / small vs giant by distance. NASA NSSDC Venus fact sheet: distance from Earth 38.2 (min) to 261.0 (max) million km.
# NASA: mean Earth-Moon distance 384,400 km. Own calc: 38.2e6 / 384,400 = 99.4 links; 261.0e6 / 384,400 = 679; Sun (149.6M km) at link 389.
# Apollo 11 launch -> lunar orbit about 76 hours (3.16 days) per link -> 99.4 × 3.16 = 314 days (illustrative pace, not a real Venus route).
# Average distance from Earth (own 10,000-year simulation, JPL mean elements; see EP23): Venus 170M km = 442 links; Mercury 155M km = 403.
# Visual NEW: "moonchain" (Earth-Moon links stacked into a vertical chain, log zoom, probe climb, far-side chain past the Sun, columns).
TITLE = "Venus Is 99 Moon Trips Away. And That's as Close as It Gets"
THEME = {"accent": (255, 215, 120), "accent2": (150, 190, 255), "tint": (14, 12, 34)}
BIG = {"num": "99 MOON TRIPS", "top": "TO VENUS, AT ITS CLOSEST"}

BEATS = [
 {"say": "Venus is ninety nine Moons away.", "vis": {"type": "moonchain", "mode": "hook"}},
 {"say": "The Moon is three hundred eighty four thousand kilometers from Earth. Call that one link.",
  "vis": {"type": "moonchain", "mode": "one", "head": {"num": "384,400 KM", "top": "ONE LINK: EARTH TO MOON"}}},
 {"say": "Stack the links, and you need ninety nine of them to reach Venus, on its very closest day.",
  "vis": {"type": "moonchain", "mode": "stack", "head": {"num": "38.2M KM", "top": "VENUS AT ITS CLOSEST"}}},
 {"say": "At Apollo eleven's pace, three days per link, that's about ten months.",
  "vis": {"type": "moonchain", "mode": "trip", "head": {"num": "~10 MONTHS", "top": "AT APOLLO 11'S PACE"}}},
 {"say": "But when Venus swings behind the Sun, the chain grows to six hundred seventy nine links.",
  "vis": {"type": "moonchain", "mode": "far", "head": {"num": "679 LINKS", "top": "VENUS BEHIND THE SUN"}}},
 {"say": "So on average, Mercury is actually closer.",
  "vis": {"type": "moonchain", "mode": "mercury", "head": {"num": "403 vs 442", "top": "MERCURY WINS, ON AVERAGE"}}},
 {"say": "Which planet should we chain next? Venus is ninety nine Moons away.",
  "vis": {"type": "moonchain", "mode": "tail"}},
]

SOURCES = ["NASA NSSDC Venus fact sheet: distance from Earth 38.2 million km (minimum) to 261.0 million km (maximum)",
           "NASA: the Moon's mean distance from Earth is 384,400 km",
           "NASA: Apollo 11 reached lunar orbit about 76 hours after launch",
           "Own calculations: 38.2 million / 384,400 = 99 links; 261.0 million / 384,400 = 679 links; 99 × 3.16 days = about 314 days (illustrative pace); average distance from Earth over 10,000 simulated years (JPL mean orbital elements): Venus 170 million km = 442 links, Mercury 155 million km = 403 links",
           "Chain drawn by code; the first link is drawn to scale"]
