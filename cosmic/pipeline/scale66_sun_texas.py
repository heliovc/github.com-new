# Scale Short #66 — The Sun's Surface Is Boiling. Each Bubble Is the Size of Texas (Cosmic Scale)
# Format: everyday map (a US state) on the Sun's surface. NSF Inouye Solar Telescope first images (Jan 2020): "cell-like structures —
# each about the size of Texas". NASA MSFC solar physics: granules about 1,000 km across, lasting about 20 minutes (8–20 min range).
# Texas ~1,240 km east–west, 695,662 km² (own outline ~1,230 km, ~688,000 km²). Sun radius 695,700 km -> surface 6.08e12 km².
# Own calc: cells ~1,100 km across (1.21 million km² each) -> about 5.0 million on the surface at once; Earth (12,742 km) spans ~12 of them; driving
# 1,240 km at 100 km/h takes ~12.5 h. Visual NEW: "granules" (animated cellular-noise photosphere on an infinite jittered grid, particle
# up/down flow, time-lapse with fading cells, log zoom to the full Sun, Texas outline). Theme NEW: solar gold / Gulf cyan on ember.
TITLE = "The Sun's Surface Is Boiling. Each Bubble Is the Size of Texas"
THEME = {"accent": (255, 200, 70), "accent2": (90, 230, 255), "tint": (40, 16, 4)}
BIG = {"num": "1 BUBBLE = TEXAS", "top": "THE SUN'S SURFACE, UP CLOSE"}

BEATS = [
 {"say": "The Sun's surface is boiling. And every bubble is the size of Texas.", "vis": {"type": "granules", "mode": "hook"}},
 {"say": "These bubbles are called granules. Hot plasma rises in the bright middle, cools down, and sinks back in the dark edges.",
  "vis": {"type": "granules", "mode": "flow", "head": {"num": "~1,000+ KM", "top": "ACROSS EACH GRANULE"}}},
 {"say": "Each one lives only about ten to twenty minutes. Then it fades, and a new one boils up in its place.",
  "vis": {"type": "granules", "mode": "life", "head": {"num": "~20 MIN", "top": "THE LIFE OF ONE BUBBLE"}}},
 {"say": "Zoom out, and the whole Sun is covered in them. About five million Texas sized bubbles, all at once.",
  "vis": {"type": "granules", "mode": "zoom", "head": {"num": "~5 MILLION", "top": "BUBBLES AT ANY MOMENT"}}},
 {"say": "Our entire planet would only span about a dozen of them.",
  "vis": {"type": "granules", "mode": "earth", "head": {"num": "EARTH ≈ 12", "top": "BUBBLES WIDE"}}},
 {"say": "How long would it take to drive across one? The Sun's surface is boiling, and every bubble is the size of Texas.",
  "vis": {"type": "granules", "mode": "tail"}},
]

SOURCES = ["NSF Daniel K. Inouye Solar Telescope, first images (January 2020): the Sun's surface shows cell-like structures, each about the size of Texas",
           "NASA Marshall Space Flight Center, solar physics: granules are about 1,000 km across and last about 20 minutes",
           "Texas is about 1,240 km wide east to west (695,662 km²)",
           "NASA Sun fact sheet: solar radius 695,700 km; Earth 12,742 km wide",
           "Own calculations: Sun surface 6.08 × 10^12 km² ÷ cells about 1,100 km across (1.21 million km² each) ≈ 5 million granules at once; Earth spans about 12"]
