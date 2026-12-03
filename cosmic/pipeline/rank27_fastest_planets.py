# Ranking #27 — Top 5 Fastest Planets Around the Sun (Cosmic Scale)
# Ranked by mean orbital velocity (NASA Planetary Fact Sheet, km/s): Jupiter 13.1, Mars 24.1, Earth 29.8, Venus 35.0, Mercury 47.4.
# Twist: Earth is #3, so the viewer is in the race right now (about 107,000 km/h). Kepler: the closer to the Sun, the faster the orbit.
# Own calc: km/h = km/s × 3,600 (Mercury 170,640; Venus 126,000; Earth 107,280; Mars 86,760; Jupiter 47,160);
# New York -> London ≈ 5,570 km great-circle: Mercury 1.96 min, Venus 2.7, Earth 3.1, Mars 3.9, Jupiter 7.1.
# Visual NEW: "lap" (orbits from above, each planet laps the Sun at an on-screen speed proportional to its real speed, speed bar with
# bullet and space-station references). Theme NEW: hot pink / lime on a deep-teal tint.
TITLE = "Top 5 Fastest Planets Around the Sun"
THEME = {"accent": (255, 95, 175), "accent2": (190, 255, 100), "star_col": (220, 240, 235), "tint": (4, 34, 36),
         "bar": "TOP 5 FASTEST PLANETS", "hook": "lap", "outro": "lap",
         "outro_note": "the closer to the Sun, the faster you go"}

HOOK = {"say": "Earth is fast. Not the fastest.",
        "big": "170,000 KM/H", "top": "the fastest planet in the race", "sub": "and you're in this race right now"}

ITEMS = [
 {"rank": 5, "name": "Jupiter", "short": "Jupiter", "tag": "the giant, 5.2 times farther out than Earth", "num": 47200, "suffix": " km/h", "unit": "13.1 km every second",
  "source": "NASA Planetary Fact Sheet", "vis": {"type": "lap", "au": 5.203, "kms": 13.1, "col": (215, 170, 120), "r": 30, "ph": 0.6, "note": "one lap takes almost 12 years"},
  "say": "Number five. Jupiter. Forty seven thousand kilometers an hour. Fast, but it's the slowpoke of this list."},
 {"rank": 4, "name": "Mars", "short": "Mars", "tag": "the red planet", "num": 86800, "suffix": " km/h", "unit": "24.1 km every second",
  "source": "NASA Planetary Fact Sheet", "vis": {"type": "lap", "au": 1.524, "kms": 24.1, "col": (220, 110, 70), "r": 18, "ph": 2.3},
  "say": "Number four. Mars. Eighty seven thousand kilometers an hour. New York to London in under four minutes."},
 {"rank": 3, "name": "Earth", "short": "Earth", "tag": "yes, the one under your feet", "num": 107300, "suffix": " km/h", "unit": "29.8 km every second",
  "source": "NASA Planetary Fact Sheet", "vis": {"type": "lap", "au": 1.0, "kms": 29.8, "col": (80, 150, 240), "r": 20, "ph": 4.0, "you": True, "note": "you won't feel it: there's nothing to push against"},
  "say": "Number three. Earth. You. Right now. One hundred seven thousand kilometers an hour, and you can't feel a thing."},
 {"rank": 2, "name": "Venus", "short": "Venus", "tag": "Earth's scorching twin", "num": 126000, "suffix": " km/h", "unit": "35.0 km every second",
  "source": "NASA Planetary Fact Sheet", "vis": {"type": "lap", "au": 0.723, "kms": 35.0, "col": (235, 200, 130), "r": 19, "ph": 5.5},
  "say": "Number two. Venus. One hundred twenty six thousand kilometers an hour."},
 {"rank": 1, "name": "Mercury", "short": "Mercury", "tag": "closest to the Sun", "num": 170600, "suffix": " km/h", "unit": "47.4 km every second",
  "source": "NASA Planetary Fact Sheet", "vis": {"type": "lap", "au": 0.387, "kms": 47.4, "col": (190, 185, 180), "r": 15, "ph": 1.2, "note": "a full lap in just 88 days"},
  "say": "And number one. Mercury. One hundred seventy thousand kilometers an hour. New York to London in two minutes."},
]

OUTRO = {"say": "The closer to the Sun, the faster you run. What should we clock next? Subscribe to Cosmic Scale."}

SOURCES = ["NASA Planetary Fact Sheet (NSSDCA): mean orbital velocity Mercury 47.4 km/s, Venus 35.0 km/s, Earth 29.8 km/s, Mars 24.1 km/s, Jupiter 13.1 km/s; orbital periods Mercury 88 days, Jupiter 4,331 days (11.9 years)",
           "NASA: the International Space Station orbits at about 7.66 km/s",
           "Own calculations: km/h = km/s × 3,600 (Mercury 170,640, Venus 126,000, Earth 107,280, Mars 86,760, Jupiter 47,160 km/h); New York to London about 5,570 km: Mercury about 2 minutes, Mars about 3.9 minutes"]
