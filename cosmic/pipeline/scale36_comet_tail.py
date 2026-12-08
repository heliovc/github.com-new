# Scale Short #36 — A 3 km Comet Grew a 570 Million km Tail (Cosmic Scale)
# Format: "small vs giant". Comet Hyakutake (C/1996 B2). Nucleus: NASA/JPL Goldstone radar, March 1996: about 1–3 km (Science 1997: 2–3 km).
# Tail: Ulysses crossed its ion tail on 1 May 1996 more than 3.8 AU (~570 million km) from the nucleus (Jones et al., Gloeckler et al.,
# Nature, April 2000; Science News: "at least 571 million km") — the longest comet tail ever recorded; the tail there was at least
# 7 million km wide. Own calc: 570e6 / 149.6e6 = 3.8 AU; scale 3 km -> 1 cm (pea) = 1 : 300,000 -> 570e6 km / 3e5 = 1,900 km; walking 3 km
# at 5 km/h = 36 min. Data from 1996, published 2000 = noticed 4 years later.
# Visual NEW: "cometail" (wavy ion streaks + curved dust tail drawn by code; potato nucleus with jets; AU ruler; Ulysses + magnetometer trace).
TITLE = "A 3 km Comet Grew a Tail 570 Million km Long"
THEME = {"accent": (150, 215, 255), "accent2": (255, 210, 130), "tint": (6, 14, 34)}
BIG = {"num": "570 MILLION KM", "top": "ONE COMET'S TAIL"}

BEATS = [
 {"say": "This comet's tail was five hundred seventy million kilometers long.", "vis": {"type": "cometail", "mode": "hook"}},
 {"say": "The comet was Hyakutake, in nineteen ninety six. Its solid core was only about three kilometers wide. A half hour walk.",
  "vis": {"type": "cometail", "mode": "rock", "head": {"num": "~3 KM", "top": "THE SOLID CORE"}}},
 {"say": "But sunlight blew its gas into a tail almost four times the distance from Earth to the Sun.",
  "vis": {"type": "cometail", "mode": "grow", "head": {"num": "3.8× EARTH–SUN", "top": "THE LONGEST TAIL EVER RECORDED"}}},
 {"say": "Shrink the core to a pea, and the tail still stretches nineteen hundred kilometers.",
  "vis": {"type": "cometail", "mode": "pea", "head": {"num": "1,900 KM", "top": "IF THE CORE WERE A PEA"}}},
 {"say": "Nobody saw it. A spacecraft called Ulysses flew through the tail by accident, and scientists only noticed four years later.",
  "vis": {"type": "cometail", "mode": "ulysses", "head": {"num": "BY ACCIDENT", "top": "ULYSSES, 1 MAY 1996"}}},
 {"say": "Which comet should we measure next? This comet's tail was five hundred seventy million kilometers long.",
  "vis": {"type": "cometail", "mode": "tail"}},
]

SOURCES = ["NASA/JPL Goldstone radar (March 1996): the nucleus of Comet Hyakutake is about 1 to 3 km across (Science, 1997: 2 to 3 km)",
           "Jones et al. and Gloeckler et al., Nature (April 2000): the Ulysses spacecraft crossed Hyakutake's ion tail on 1 May 1996, more than 3.8 AU (about 570 million km) from the nucleus, the longest comet tail ever recorded",
           "IAU: 1 AU = 149.6 million km",
           "Own calculations: 570 million km / 149.6 million km = 3.8 AU; at a scale where 3 km = 1 cm, the tail is 1,900 km; 3 km at 5 km/h = 36 minutes",
           "Comet, tail and spacecraft are drawn by code; the inner solar system view is to scale, tail width exaggerated"]
